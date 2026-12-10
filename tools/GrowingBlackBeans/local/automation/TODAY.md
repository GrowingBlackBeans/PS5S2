# Automated starts: setup today (24 Nov 2026)

The decision (the user, 24 Nov): Vampinity's runner from draft PR 38 at commit 31ace18 (23 Nov), before the
rename-aside change: `--warm-copy` deletes the old cache, as the hand steps do. It launches through websrv.
It runs on the Pi, cabled straight to the PS5. You do every step: Claude doesn't touch the console or the network.

This folder, to carry to the Pi on a USB stick:
- `runner-31ace18/`: the runner at that commit, with one file swapped: `restore-save.py` from 634a2b0 (23 Nov), so
  `--save` moves save slots that aren't in the backup to `/data/eglantineps5/old-save-slots/` instead of deleting them.
- `proving-one-control.json`: one control start. The pinned control's 170 lines; the runner adds EDEN_TEST_BOOT and
  EDEN_TEST_SCRIPT itself.
- `field-to-past-field.txt`: the route (sha1 c4fada64155f).

## 1. Backups (about 30 min, safe any time)
Part A of `sessions/2026-11-22/findings/AUTOMATION-CHECKLIST.md`. Don't skip it: the runner hasn't run on a console yet.

## 2. Console, still on your home network as today
1. Get two payloads, both from ps5-payload-dev's releases pages: `ftpsrv.elf` (ps5-payload-dev/ftpsrv) and
   `websrv.elf` (ps5-payload-dev/websrv). The runner needs both: websrv starts the app and lists files, ftpsrv
   (port 2121) writes env.txt, the route script, test-quit and the warm cache. Add both to Payload Manager's
   autoload, ftpsrv then websrv, and load them once now. Neither asks for a password: until the cable (step 4)
   anything on your home network can reach them.
2. Check from the Mac: `http://<PS5 address>:8080` in the browser shows the console's files, and an FTP client
   reaches `<PS5 address>` on port 2121.
3. Part B of the checklist (updates off, rest mode off, HDMI power-off link off, Payload Manager auto-updates off).
4. One last hand restore of the warm cache (step 0 of WARM-RUN-STEPS.md), app closed. Don't open the app afterwards:
   the runner's warm copy is taken from exactly this state.
5. Note the free space on the PS5. The runner deletes each start's cache, so only about 5 GB spare is needed.

## 3. The Pi
1. Raspberry Pi OS, 64-bit. `python3 --version` must say 3.10 or newer. At least 10 GB free on the card.
2. Copy this folder from the stick to the Pi's home folder.
3. Offline tests (they check that nothing reaches the network):
   `cd ~/automation/runner-31ace18 && python3 -m unittest discover -s tests -v`
4. `cp runner-config.example.json runner-config.json`, then edit it:
   - `console.host`: `<console-address>`, the PS5's cable address (step 4).
   - `capture.enabled`: `false`.
   - `game.save_dir`: your profile's save folder for the game (see it in websrv's file view; never post it). Needed
     only for `--save`. Before the first `--save` start, export your own play save (step 1) and make the route's
     backup with `python3 backup-save.py field-start`.
5. `python3 runner_config.py --check` should report nothing missing except what is noted above.
6. Then Wi-Fi and Bluetooth off, SSH off.

## 4. The cable
The cable is its own small network: Pi `<pi-address>`, PS5 `<console-address>`. Until this step the PS5 is still on Wi-Fi
(`192.168.1.x`) and the Pi can't reach it, cable or not: the PS5 doesn't use its cable port while Wi-Fi is set up,
and the Pi has no route to the home network with its Wi-Fi off. That is expected.

After this step the Mac can't reach the PS5 at all: no PS5Upload, no FTP client, no websrv in the browser. Do
everything that needs the Mac (step 2, the last hand warm restore above all) first. To use the Mac again later, join
the Wi-Fi again (no runner running), do it, then forget the Wi-Fi and set up the cable again (2 and 3 below).

1. Pi, before the PS5 (fixed address on the Ethernet port, never a gateway for anyone):
       sudo nmcli con add type ethernet ifname eth0 con-name ps5-link ipv4.method manual ipv4.addresses <pi-address>/24 ipv4.never-default yes ipv6.method disabled
       sudo nmcli con up ps5-link
       sysctl net.ipv4.ip_forward        # must print = 0
2. PS5: Settings > Network > Settings > Set Up Internet Connection. Highlight your Wi-Fi network, Options, Forget.
3. One cable, PS5 to Pi, no switch or router. On the PS5, set up a wired connection manually:
   | Field | Value |
   |---|---|
   | IP address | `<console-address>` (this is `console.host` in `runner-config.json`) |
   | Subnet mask | `255.255.255.0` |
   | Default gateway | `<pi-address>` (the Pi; it forwards nothing) |
   | Primary DNS | `127.0.0.2` (as Y2JB says) |
   | Secondary DNS | `127.0.0.2`, or empty |
   | MTU / Proxy | Automatic / Don't use |
   The connection test says the internet failed: expected. The LAN should show as connected.
4. Jailbreak as usual; your payloads load from the autoloader. If Y2JB or a payload doesn't come up, stop and put
   the Wi-Fi back.
5. From the Pi, both answer:
       curl -s -m 5 -o /dev/null -w '%{http_code}\n' http://<console-address>:8080/     # prints 200
       curl -s -m 5 -o /dev/null -w '%{response_code}\n' ftp://<console-address>:2121/  # prints 226 (a listing; nc isn't on the Pi)
   From the Mac, both fail (the safety test):
       nc -vz -G 3 <home-address> 8080
       nc -vz -G 3 <home-address> 2121

## 5. The warm copy (reads only)
    python3 auto-run-wait.py --make-warm-copy ~/ghb-runs/warm-copies/ws2 --go
    python3 auto-run-wait.py --check-warm-copy ~/ghb-runs/warm-copies/ws2
Bring `~/ghb-runs/warm-copies/ws2/SHA256SUMS` back on the stick. Claude compares it with runWS2's list. They must match
file for file, or the copy isn't the warm store.

## 6. The first start, watched
    cd ~/automation/runner-31ace18
    cp ../proving-one-control.json ../field-to-past-field.txt .
    python3 auto-run-wait.py proving-one-control.json                  # prints the plan, sends nothing
    python3 auto-run-wait.py proving-one-control.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
The route's save must be the newest entry, as for a hand start. Watch the TV. Afterwards, bring the result folder
(`~/ghb-runs/logs/auto-...`) back on the stick. It holds the console's address, so it stays local. Claude scores it: it
counts if `control_eligible` is true and the boot reads 80770 / 80770 / 3 / 4.

## 7. If it counts
Done 25 Nov: two watched starts (the first eligible, the second ran clean but its close was cut by the app). Batch B
now runs on the runner, from the Batch B session: plans and the import are in `automation/batch-b/`. Each batch brings
its own 12 interleaved controls, so changing method between batches leaves the read sound. Never switch inside a batch.

## What could stop the day
- websrv doesn't load, or `/launch` doesn't start PPSA98515: back to hand starts, nothing lost.
- Y2JB fails on the cable: put the old network back.
- The runner's first console start is ours, unless Vampinity's proving slot comes first.
