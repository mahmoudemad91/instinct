# Register: {{TITLE}}

Frozen {{DATE}} EET, BEFORE any return in this cell was computed. Adds {{CELLS}} cell(s) to the trial
count, taking it to {{TRIALS}}. Nothing changes after the first number is seen.

## 1. The rule

{{RULE}}

Holding period: {{HOLDING}}. Entry: {{ENTRY}}. Exit: {{EXIT}}. Instrument: {{INSTRUMENT}}.
Tape: {{TAPE}}, {{SESSIONS}} sessions, {{FROM}} to {{TO}}.

## 2. The wall, measured before the cell

From `wall.py measure` on this tape with this cost model: the shortest holding period whose expected
net return beats zero is **{{WALL}}**. This cell holds {{HOLDING}}, which is {{SIDE_OF_WALL}} the wall.
If the cell sits below the wall, it is rejected here without being run, and the reason is arithmetic
rather than statistical.

## 3. Cost, his, on both fills

- Spread {{SPREAD}}
- Commission {{COMMISSION}}
- Swap / carry {{SWAP}}
- No slippage, no other charge.

## 4. The control

{{CONTROL}}
Selection rule stated above, windows non-overlapping, pair count reported as part of the result, and
the entry-weekday mix printed beside the mean (method 9.1).

## 5. The bar, and why it is {{BAR}}

Derived, not typed. With **{{TRIALS}}** trials accumulated, a {{FWER}}% family-wise error rate allows a
per-trial two-sided p of {{PER_TRIAL_P}}, which is |t| = {{BONFERRONI_Z}}. The expected-maximum route
sqrt(2 ln N) gives {{EXPECTED_MAX}}, so the stricter of the two is used and rounded up:
**|t| >= {{BAR}} on the net excess.**

A bar carried over from an earlier cell is not a bar. It is re-derived from the count every time.

## 6. What is reported

Event count, gross, cost, net, plain t, control mean with its weekday mix, excess, Welch t, and a
verdict with the number that decided it.

## 7. Forbidden

No varying the holding period, entry, exit or any threshold. No second window after seeing a result.
No adding cells. No promoting a control or a decomposition into a candidate. No dropping the early
sample.

---
Frozen {{DATE}} EET. SHA-256 in the sidecar file.

### Control construction, mandatory since 2026-12-11

The control draws its side from the same distribution as the cell. For a both-side cell the control's long
share equals the cell's long share, and the control is built as w x long-control + (1 - w) x short-control
over the same segment, with the same hold and the same cost. A pooled 50/50 control against a cell that is
not 50/50 carries the mix difference inside the excess and is not acceptable. Print the cell's long share and
the control's long share beside every excess number, so a reader can see what the comparison was without
opening the code.
