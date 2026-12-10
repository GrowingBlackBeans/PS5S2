# Shared Run Scorer & Results Table (`tools/stk/`)

Reproducible single-run scorer (`stk_score.py`) and batch results-table generator (`stk_index.py`) implementing the **EglantinePS5 post-alpha dossier** measurement schema.

## Usage

Score one run directory as JSON or CSV:
```bash
python3 tools/stk/stk_score.py /path/to/run_dir --format json
python3 tools/stk/stk_score.py /path/to/run_dir --format csv
```

Build `scores.csv` across all local saved runs:
```bash
python3 tools/stk/stk_index.py
```

Run unit tests (against real saved 9.40 and 13.60 baseline runs + synthetic edge cases):
```bash
python3 -m unittest discover -s tools/stk -p 'test_*.py' -v
```

## Schema & Rules
- **Conditions**: `firmware`, `build`, `route`, `settings_profile` (`stock_alpha_v40`, `stock_alpha_v40_13x`, `custom_diff_<n>`), `env_hash`, `env_diff_keys`, `cache_state`, `shader_store`, `mode_resolution`, `session_age_s`, `sampling_window`.
- **10 Dossier Metrics**: `fps_median`, `fps_p10`, `worst_frame_ms`, `shader_builds_in_play`, `largest_free_block_min_mib`, `hitch_ms_per_min`, `flashes_per_min`, `game_speed`, `survival_result`, `crash_class`.
- **Preserved legacy column**: `fps_mean` is computed and kept alongside `fps_median` rather than silently redefining mean as median.
- **Missing vs. zero**: Uninstrumented or absent inputs emit `null`/empty with an explicit `*_source` reason (e.g., `missing_no_flight_recorder_or_hitch_trace`, `missing_not_instrumented_in_t186`, `missing_no_60fps_capture_and_counter_off`), never `0`.
- **Memory reader fallback order**: `stderr.EDEN_MEM_CENSUS_min` → `stderr.RADV_PS5_MEMORY_min` → `stderr.EDEN_MEMORY_pool_min` → `crash_file`.
