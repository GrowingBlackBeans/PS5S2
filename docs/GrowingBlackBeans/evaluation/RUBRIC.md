# The comparison rubric (v1, 4 Dec 2026): fixed before any cycle runs

Step 5 compares the sealed holistic read (Fable A) with Claude's joined assessment. Both are cut into **claims**, then
each claim is scored. The rubric is fixed here so the alignment is a count, not an impression.

## 1. Cutting into claims
- A claim is one sentence that could be wrong. It names a **domain** (speed, smooth, stable, holistic), a **place or
  scope** (era, route, place), and a **direction or size** ("the back is the limit", "about 30 ms").
- Each report's preliminary conclusion is cut first; then each section's numbered findings.
- Both reports are cut by the same hand (Claude) and checked by the key holder before scoring. The cut is saved as
  `cycles/<cycle>/claims.csv` (id, source A/C, text, domain, scope, seam-map row).

## 2. Matching
- Two claims match if they speak to the same domain, scope and seam-map row.
- A claim with no match on the other side is **one-sided**.

## 3. Scoring each match
| Score | Meaning |
|---|---|
| **Agree** | Same direction, and sizes within the spread both report (or within 10% where no spread is given). |
| **Partly agree** | Same direction, different size; or one is a narrower case of the other. |
| **Disagree** | Opposite direction, or sizes whose spreads don't overlap. |
| **One-sided** | Only one report makes it. Not counted against either; listed for the next cycle's briefs. |

Each scored match is then checked against the snapshot (the numbers, not either report's prose). A side whose number
the snapshot doesn't support is marked **unsupported**, whatever the score.

## 4. The result
- **Alignment** = (agree + ½ × partly agree) ÷ matched claims, reported with the counts behind it.
- **Disagreements and unsupported claims** are listed in full with the evidence. They are the most useful output: each
  becomes a question for the next cycle or a correction to (a).
- One-sided claims from the sealed read that the domain reads missed are listed as **blind spots of the domain briefs**.
