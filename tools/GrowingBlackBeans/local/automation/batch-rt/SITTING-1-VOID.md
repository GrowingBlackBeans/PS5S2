# Batch RT, sitting 1 (5 Dec, 09:13): void, rerun in full

All 12 starts loaded a save that wasn't the field save. In every start:
- the title (line 32) and the load screen (lines 35, 42) were met;
- the field minimap (line 46) never appeared in 240 s;
- the script stopped (`wait_timeout line=46` at ~292 s) and the start ended 45 s later.

The route never ran, and no start reached the gate load. The field ran at ~111k ring words and ~30 fps: another place's
picture, not the field's (the field walk runs ~19 fps). One start (C8, 109.9k) crossed the FAST line; that is the same
wrong place, not the FAST state.

**Cause (most likely):** the play sessions (runPlay9-ahead, -bank) saved last, so the newest entry was the play save.
RUN.md's step "import the field save again" was missed or didn't take. `EDEN_TEST_DISCARD_SAVE=1` was on in every start,
so the play save was not written.

**Count:** 0 of 12. Nothing was imported into the batch folders (after.py stopped at step 1), so the folders are as made.
The frozen rules (sha1 94587af6c674) don't change: a start that didn't run the route never counts. All 12 run again as
sitting 2, in one sitting, in the same order.

**Process:** the runner didn't stop. A WAIT that times out ends the start but not the batch, and one gate miss in a batch
can happen. Proposed for the runner: stop the batch when the route stops at the same WAIT in the first two starts.
