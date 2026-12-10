# A free night: L6 then I1, one plan

One plan, one `--go`, 30 starts, **about 5.7 h**: L6's 12 (lane 6c, the kernel resource cap; `automation/batch-l6/`,
rules `BATCH-L6-RULES.md`) and then I1's 18 (three log-only instruments; `automation/batch-i1/`, rules
`BATCH-I1-RULES.md`, sha1 b850d5cfb460, frozen 1 Dec 14:40 UTC), each batch in its own frozen order.
`night-l6-i1.json` (sha1 52931469bcf1) is the two plans joined; `field-to-past-field.txt` is the route (c4fada64155f).
Both batches' folders checked 1 Dec (`batch_kit.py check`: L6 OK 12, I1 OK 18). Run it on a night after L4S and L7W.

## Before you start
As `automation/batch-l4s/RUN.md`: the previous batch's result is off the Pi; the field save is the newest entry (import
it again if you played); the app's menu is the control's; the app is closed fully. No build swap, no reboot unless the
console froze.

## On the Pi
Copy **`night-l6-i1.json`** into `runner-31ace18/`, then:

    python3 auto-run-wait.py night-l6-i1.json                                                      # prints, sends nothing
    python3 auto-run-wait.py night-l6-i1.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-... folder>`, then copy the folder here.

## After (desk)
Each batch's import takes only its own starts from the one result:
    python3 -I automation/batch-l6/import-run.py PKG automation/night-l6-i1/<auto-...>
    python3 -I automation/batch-i1/after.py PKG automation/night-l6-i1/<auto-...> ~/Desktop/work/gbb-tools/stk
then `batch_kit.py read PKG L6 PKG <stk>` for L6, and for I1, beside after.py's cost read, each arm's readings:
    python3 -I automation/batch-i1/instruments.py pairs|listwait|shape|passes PKG/runM1I1-NN-X#
(passes: arm s's per-pass GPU time, BATCH-I1-AMENDMENT-1.md)
