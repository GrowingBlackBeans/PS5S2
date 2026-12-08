# run2592-r1b-b2a-load

Never-run switch screens: two starts an arm against controls, a screen and never a verdict. Rounds r2 and r1b on T217 stopped after their first starts; round r2a ran whole on T191bsqW.

- **Kit:** r1b
- **Arm:** B2: EDEN_PE_GC_BLOCK_ORDER=1 + EDEN_NX2_LIST_FAST=2 + EDEN_NX2_A2C_REFRESH=1
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ended:** time limit (305 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-05
- **Result:** Arm B2 (EDEN_PE_GC_BLOCK_ORDER=1, EDEN_NX2_LIST_FAST=2, EDEN_NX2_A2C_REFRESH=1): the store was RESET at boot ('1 of 826 pipelines built at boot translate differently', then 'store new'), store gate 5, so the read marks B2 as HARM by store reset. The cause is not split (LIST_FAST=2 is the lead; A2C_REFRESH is ruled out by its code). The 300 s time limit ended inside the town load; worst frame 31,352 ms.
- **Counted:** no (store gate 5: the store reset at boot. That reset is the finding (arm B2 read as HARM); its town load was cut by the 300 s time limit)
