#!/usr/bin/env python3
"""Shared single-run scorer (stk_score.py) for EglantinePS5 Ocarina of Time runs.

Reads one complete run directory (eden_log.txt, stderr.log, heap.log, env.txt,
run.json, crash-*.txt) and emits a standardized JSON or CSV row with the 10
dossier metrics, run conditions, and explicit per-field source attribution.

Design rules (per post-alpha dossier):
- Never invent data: missing measurements are None (null/empty), never 0.
- Preserve fps_mean alongside fps_median (do not silently redefine mean as median).
- Record the exact source that answered each field (e.g. EDEN_MEM_CENSUS vs RADV_PS5_MEMORY).
- Avoid mixing incompatible sampling windows (explicitly record sampling_window).
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import math
import os
import re
import statistics as st
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_check  # contract item 3: did the run actually run its route

# Default stock alpha v4.0 reference env path (if present locally)
DEFAULT_ALPHA_ENV = (
    "~/antigravity/eglantineps5-build-artifacts/alpha-t186/x/PPSA98515/env.txt"
)
HARNESS_KEYS = {"EDEN_TEST_SCRIPT", "EDEN_TEST_BOOT", "EDEN_TEST_DISCARD_SAVE"}

VI2_RE = re.compile(
    r"\[\s*([\d.]+)\].*?nx2:vi2 5 s:\s*(\d+)\s*frames,\s*([\d.]+)\s*fps,\s*"
    r"mean\s*([\d.]+)\s*ms,\s*1% low\s*([\d.]+)\s*ms,\s*worst\s*([\d.]+)\s*ms"
)
STAMP_RE = re.compile(
    r"SOURCE_STAMP:\s*id\s+(\S+).*?store\s+(prep_\w+)\s+(reused|created)\s+\((\d+)\s+pipelines\)(?:,\s*build\s+(\d+))?"
)
SDK_RE = re.compile(r"sdk_version\s+0x([0-9a-fA-F]+)")
CENSUS_RE = re.compile(
    r"^EDEN_MEM_CENSUS\s+n=(\d+)\s+why=(\S+)\s+t_s=([\d.]+)\s+largest=(\d+)"
)
RADV_MEM_RE = re.compile(r"^RADV_PS5_MEMORY\s+t_s=([\d.]+)\s+pool_mib=(\d+)\s+available_mib=(\d+)")
POOL_MEM_RE = re.compile(r"EDEN_MEMORY\s+pool\s+largest\s+free\s+block\s+(\d+)\s+MiB")
FLASH_RE = re.compile(r"\[\s*([\d.]+)\].*EDEN_UP_FLASH\s+frame")
RUNTIME_PIPE_RE = re.compile(r"\[\s*([\d.]+)\].*ReportRuntimePipeline:\s*Graphics pipeline built on the GPU thread")
HITCH_LINE_RE = re.compile(r"EDEN_UP_HITCH(?:_TRACE)?\b.*?(?:hitch_ms|total_ms)=([\d.]+)")
GAME_SPEED_RE = re.compile(r"(?:EDEN_GAME_SPEED|game_speed)[=:\s]+([\d.]+)")


def parse_env(path: Path) -> tuple[dict[str, str], str | None]:
    if not path.is_file():
        return {}, None
    items: dict[str, str] = {}
    canonical_lines: list[str] = []
    for raw in path.read_text(errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        items[k.strip()] = v.strip()
        if k.strip() not in HARNESS_KEYS:
            canonical_lines.append(f"{k.strip()}={v.strip()}")
    digest = hashlib.sha256("\n".join(sorted(canonical_lines)).encode("utf-8")).hexdigest()[:12]
    return items, digest


def percentile(values: list[float], p: float) -> float:
    if not values:
        raise ValueError("empty")
    s = sorted(values)
    pos = (len(s) - 1) * p
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return s[int(pos)]
    return s[lo] * (hi - pos) + s[hi] * (pos - lo)


def decode_sdk_version(hex_str: str) -> str:
    # e.g. 09400008 -> 9.40, 13600007 -> 13.60
    val = hex_str.zfill(8)
    major = int(val[0:2], 16) if not val[0:2].isdigit() else int(val[0:2])
    # PS5 sdk_version encodes BCD: 0x09400008 -> 9.40, 0x13600007 -> 13.60
    return f"{int(val[0:2])}.{val[2:4]}"


def classify_settings(
    env: dict[str, str], alpha_env: dict[str, str]
) -> tuple[str, list[str]]:
    if not env:
        return "unknown_no_env", []
    if not alpha_env:
        return "env_present_no_ref", []
    diffs = [
        k
        for k in sorted(set(env) | set(alpha_env))
        if k not in HARNESS_KEYS and env.get(k) != alpha_env.get(k)
    ]
    if not diffs:
        return "stock_alpha_v40", []
    if diffs == ["EDEN_GUEST_SWAP_AHEAD_MIB"] and env.get("EDEN_GUEST_SWAP_AHEAD_MIB") == "2048":
        return "stock_alpha_v40_13x", diffs
    return f"custom_diff_{len(diffs)}", diffs


def score_run(
    run_dir: str | Path, alpha_env_path: str | Path | None = DEFAULT_ALPHA_ENV
) -> dict[str, Any]:
    d = Path(run_dir).resolve()
    if not d.is_dir():
        raise FileNotFoundError(f"Run directory not found: {d}")

    eden_path = d / "eden_log.txt"
    stderr_path = d / "stderr.log"
    env_path = d / "env.txt"
    run_json_path = d / "run.json"
    crash_files = sorted(Path(p) for p in glob.glob(str(d / "crash-*.txt")) if not p.endswith(("-eden_log.txt", "-stderr.log", "-heap.log")))

    eden_text = eden_path.read_text(errors="replace") if eden_path.is_file() else ""
    stderr_text = stderr_path.read_text(errors="replace") if stderr_path.is_file() else ""
    eden_lines = eden_text.splitlines() if eden_text else []
    stderr_lines = stderr_text.splitlines() if stderr_text else []

    run_meta: dict[str, Any] = {}
    if run_json_path.is_file():
        try:
            run_meta = json.loads(run_json_path.read_text(errors="replace"))
        except Exception:
            run_meta = {}

    env, env_hash = parse_env(env_path)
    alpha_env, _ = parse_env(Path(alpha_env_path)) if alpha_env_path and Path(alpha_env_path).is_file() else ({}, None)
    settings_profile, env_diffs = classify_settings(env, alpha_env)

    # --- Conditions ---
    firmware = None
    firmware_source = "missing"
    for l in (eden_lines + stderr_lines):
        m = SDK_RE.search(l)
        if m:
            firmware = decode_sdk_version(m.group(1))
            firmware_source = "log.sdk_version"
            break
    if firmware is None and run_meta.get("host"):
        host = run_meta["host"]
        if host == "10.0.0.133":
            firmware, firmware_source = "9.40", "run_json.host_map"
        elif host == "10.0.0.7":
            firmware, firmware_source = "13.60", "run_json.host_map"

    build = None
    build_source = "missing"
    shader_store = None
    cache_state = None
    cache_source = "missing"
    for l in eden_lines[:1000]:
        m = STAMP_RE.search(l)
        if m:
            tx_id, store_id, state, pipe_cnt, bnum = m.groups()
            shader_store = f"{store_id} ({pipe_cnt} pipelines, id={tx_id[:8]})"
            cache_state = f"warm_{state}" if state == "reused" else "fresh_created"
            cache_source = "eden_log.SOURCE_STAMP"
            if bnum:
                build = f"build_{bnum}"
                build_source = "eden_log.SOURCE_STAMP"
            break
    if build is None and run_meta.get("build"):
        build = str(run_meta["build"])
        build_source = "run_json.build"

    route = env.get("EDEN_TEST_SCRIPT")
    route_source = "env.EDEN_TEST_SCRIPT" if route else "missing_or_manual"
    if not route:
        for l in stderr_lines[:200]:
            m = re.search(r"EDEN_TEST_SCRIPT=(\S+)", l)
            if m:
                route = m.group(1)
                route_source = "stderr.EDEN_TEST_SCRIPT"
                break

    crash_text = crash_files[-1].read_text(errors="replace") if crash_files else ""
    mode_resolution = None
    mode_source = "missing_not_logged_in_eden_log"
    if crash_text:
        m = re.search(r"^running:\s*game\s+.*?,\s*Vulkan,\s*(.+)$", crash_text, re.M)
        if m:
            mode_resolution = m.group(1).strip()
            mode_source = f"crash_file.{crash_files[-1].name}"

    # Session age (seconds)
    session_age_s = None
    session_age_source = "missing"
    max_t = []
    for l in reversed(eden_lines[-200:]):
        m = re.match(r"\[\s*([\d.]+)\]", l)
        if m:
            max_t.append(("eden_log.last_timestamp", float(m.group(1))))
            break
    for l in reversed(stderr_lines[-200:]):
        m = re.search(r"t_s=([\d.]+)", l)
        if m:
            max_t.append(("stderr.last_t_s", float(m.group(1))))
            break
    if crash_text:
        m = re.search(r",\s*(\d+)\s*s after the app started", crash_text)
        if m:
            max_t.append((f"crash_file.{crash_files[-1].name}", float(m.group(1))))
    if max_t:
        session_age_source, session_age_s = max(max_t, key=lambda x: x[1])

    # --- Play window bounds ---
    guest_start_t = None
    for l in eden_lines[:1500]:
        if "EDEN_GUEST_START" in l:
            m = re.match(r"\[\s*([\d.]+)\]", l)
            if m:
                guest_start_t = float(m.group(1))
                break

    vi_windows: list[tuple[float, int, float, float, float, float]] = []
    for l in eden_lines:
        m = VI2_RE.search(l)
        if m:
            t, frames, fps, mean_ms, low1_ms, worst_ms = (float(x) for x in m.groups())
            vi_windows.append((t, int(frames), fps, mean_ms, low1_ms, worst_ms))

    # Filter out boot/menu windows: after EDEN_GUEST_START + 5s if known, else > 65s
    play_start = (guest_start_t + 5.0) if guest_start_t is not None else 65.0
    play_windows = [w for w in vi_windows if w[0] >= play_start]
    sampling_window = (
        f"nx2:vi2_5s_t>={play_start:.1f}s (n={len(play_windows)})"
        if play_windows
        else "none"
    )

    # 1-3: FPS (median, mean preserved, p10, worst frame time)
    fps_mean = fps_median = fps_p10 = worst_frame_ms = None
    fps_source = "missing_no_vi2_5s_windows"
    if play_windows:
        fps_vals = [w[2] for w in play_windows]
        worst_vals = [w[5] for w in play_windows]
        fps_mean = round(st.mean(fps_vals), 2)
        fps_median = round(st.median(fps_vals), 2)
        fps_p10 = round(percentile(fps_vals, 0.10), 2)
        worst_frame_ms = round(max(worst_vals), 1)
        fps_source = "eden_log.nx2_vi2_5s"

    # 4: Shader builds during play
    shader_builds_in_play = None
    shader_builds_source = "missing_no_eden_log"
    if eden_lines:
        cnt = 0
        for l in eden_lines:
            m = RUNTIME_PIPE_RE.match(l)
            if m and float(m.group(1)) >= play_start:
                cnt += 1
        shader_builds_in_play = cnt
        shader_builds_source = "eden_log.ReportRuntimePipeline_after_play_start"

    # 5: Largest contiguous free-memory block at load peak / run minimum
    largest_free_block_mib = None
    largest_free_block_source = "missing"
    census_vals = []
    for l in stderr_lines:
        m = CENSUS_RE.match(l)
        if m:
            census_vals.append((float(m.group(3)), m.group(2), int(m.group(4))))
    if census_vals:
        largest_free_block_mib = min(x[2] for x in census_vals)
        largest_free_block_source = "stderr.EDEN_MEM_CENSUS_min"
    else:
        radv_vals = [int(m.group(3)) for l in stderr_lines for m in [RADV_MEM_RE.match(l)] if m]
        if radv_vals:
            largest_free_block_mib = min(radv_vals)
            largest_free_block_source = "stderr.RADV_PS5_MEMORY_min"
        else:
            pool_vals = [int(m.group(1)) for l in stderr_lines for m in [POOL_MEM_RE.search(l)] if m]
            if pool_vals:
                largest_free_block_mib = min(pool_vals)
                largest_free_block_source = "stderr.EDEN_MEMORY_pool_min"
            elif crash_text:
                m = re.search(r"largest free block\s+(\d+)\s+MiB", crash_text)
                if m:
                    largest_free_block_mib = int(m.group(1))
                    largest_free_block_source = f"crash_file.{crash_files[-1].name}"

    # 6: Hitch ms per minute
    hitch_ms_per_min = None
    hitch_source = "missing_no_flight_recorder_or_hitch_trace"
    hitch_vals = [float(m.group(1)) for l in (eden_lines + stderr_lines) for m in [HITCH_LINE_RE.search(l)] if m]
    if hitch_vals and session_age_s and session_age_s > 0:
        hitch_ms_per_min = round(sum(hitch_vals) / (session_age_s / 60.0), 2)
        hitch_source = "log.EDEN_UP_HITCH"

    # 7: Flashes per minute (only calibrated 60fps capture or explicit log counter if enabled)
    flashes_per_min = None
    flashes_source = "missing_no_60fps_capture_and_counter_off"
    if env.get("EDEN_UP_FLASH_COUNT") == "1" and eden_lines:
        flash_ts = [float(m.group(1)) for l in eden_lines for m in [FLASH_RE.match(l)] if m and float(m.group(1)) >= play_start]
        play_dur_min = max((play_windows[-1][0] - play_start) / 60.0, 1e-6) if play_windows else (session_age_s / 60.0 if session_age_s else None)
        if play_dur_min and play_dur_min > 0:
            flashes_per_min = round(len(flash_ts) / play_dur_min, 2)
            flashes_source = "eden_log.EDEN_UP_FLASH_uncalibrated_log_only"

    # 8: Game speed
    game_speed = None
    game_speed_source = "missing_not_instrumented_in_t186"
    gs_vals = [float(m.group(1)) for l in (eden_lines + stderr_lines) for m in [GAME_SPEED_RE.search(l)] if m]
    if gs_vals:
        game_speed = round(st.median(gs_vals), 3)
        game_speed_source = "log.game_speed_median"

    # 9 & 10: Survival result & Crash classification
    end_lines = [
        l[l.find("EDEN_TEST") :]
        for l in stderr_lines
        if "EDEN_TEST" in l and any(w in l for w in ("script_end", "script_done", "timeout", "script_stopped"))
    ]
    oom_device = sum("OUT_OF_DEVICE_MEMORY" in l for l in (eden_lines + stderr_lines))
    radv_oom = sum("EDEN_RADV_OUT_OF_MEMORY" in l for l in stderr_lines)

    survival_result = "unknown"
    survival_source = "missing"
    crash_class = "none"
    crash_source = "no_crash_evidence"

    if crash_files:
        survival_result = "crashed"
        survival_source = f"crash_file.{crash_files[-1].name}"
        m_reason = re.search(r"^reason:\s*(.+)$", crash_text, re.M)
        m_what = re.search(r"^what:\s*(.+)$", crash_text, re.M)
        if m_reason:
            crash_class = m_reason.group(1).strip()
        elif m_what:
            crash_class = m_what.group(1).strip()
        else:
            crash_class = "crash_file_present"
        crash_source = f"crash_file.{crash_files[-1].name}"
    elif oom_device > 0:
        survival_result = "crashed"
        survival_source = "log.OUT_OF_DEVICE_MEMORY"
        crash_class = "VK_ERROR_OUT_OF_DEVICE_MEMORY"
        crash_source = "log.OUT_OF_DEVICE_MEMORY"
    elif end_lines:
        last_end = end_lines[-1]
        if "script_done" in last_end or "script_end" in last_end:
            survival_result = "completed"
            survival_source = "stderr.EDEN_TEST_script_done"
        elif "timeout" in last_end:
            survival_result = "timeout"
            survival_source = "stderr.EDEN_TEST_timeout"
        else:
            survival_result = "stopped_early"
            survival_source = "stderr.EDEN_TEST_stopped"
    elif run_meta.get("was_running_at_stop"):
        survival_result = "running_at_pull"
        survival_source = "run_json.was_running_at_stop"
    elif run_meta.get("end"):
        end_str = str(run_meta["end"])
        if "stopped by itself" in end_str or "before script_end" in end_str:
            survival_result = "crashed_or_killed"
            survival_source = "run_json.end"
            crash_class = "os_oom_or_external_kill"
            crash_source = "run_json.end_no_crash_file"
        else:
            survival_result = end_str[:40]
            survival_source = "run_json.end"

    return {
        "run_id": d.name,
        "run_path": str(d),
        "firmware": firmware,
        "firmware_source": firmware_source,
        "build": build,
        "build_source": build_source,
        "route": route,
        "route_source": route_source,
        "settings_profile": settings_profile,
        "env_hash": env_hash,
        "env_diff_keys": ";".join(env_diffs) if env_diffs else "",
        "cache_state": cache_state,
        "shader_store": shader_store,
        "cache_source": cache_source,
        "mode_resolution": mode_resolution,
        "mode_source": mode_source,
        "session_age_s": round(session_age_s, 1) if session_age_s is not None else None,
        "session_age_source": session_age_source,
        "sampling_window": sampling_window,
        "fps_mean": fps_mean,
        "fps_median": fps_median,
        "fps_p10": fps_p10,
        "worst_frame_ms": worst_frame_ms,
        "fps_source": fps_source,
        "shader_builds_in_play": shader_builds_in_play,
        "shader_builds_source": shader_builds_source,
        "largest_free_block_min_mib": largest_free_block_mib,
        "largest_free_block_source": largest_free_block_source,
        "radv_oom_events": radv_oom if stderr_lines else None,
        "hitch_ms_per_min": hitch_ms_per_min,
        "hitch_source": hitch_source,
        "flashes_per_min": flashes_per_min,
        "flashes_source": flashes_source,
        "game_speed": game_speed,
        "game_speed_source": game_speed_source,
        "survival_result": survival_result,
        "survival_source": survival_source,
        "crash_class": crash_class,
        "crash_source": crash_source,
        **_route_fields(d, route, stderr_text),
    }


def _route_fields(run_dir: Path, route: str | None, stderr_text: str) -> dict[str, Any]:
    """route_result / route_reason / legs (route_check.py). The route file is looked for next to the run, in the
    track folder and in a routes/ folder; without it the result rests on the harness's end line alone."""
    path = route_check.find_route(Path(run_dir), route)
    r = route_check.check(stderr_text or "", path.read_text(errors="replace") if path else None)
    r["route_file_found"] = bool(path)
    return r


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Score one or more EglantinePS5 run directories.")
    ap.add_argument("run_dirs", nargs="+", help="Path(s) to run directories")
    ap.add_argument("--format", choices=("json", "csv"), default="json")
    ap.add_argument("--alpha-env", default=DEFAULT_ALPHA_ENV)
    ap.add_argument("--out", help="Optional output file path")
    args = ap.parse_args(argv)

    rows = [score_run(p, args.alpha_env) for p in args.run_dirs]
    if args.format == "json":
        txt = json.dumps(rows[0] if len(rows) == 1 else rows, indent=2) + "\n"
    else:
        import io
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
        txt = buf.getvalue()

    if args.out:
        Path(args.out).write_text(txt)
    else:
        sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
