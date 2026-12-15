# Audit: was every control matched on side, and what does that do to the verdicts

2026-12-11 07:45, written after the F3 both-side cells turned out to be measured against a 50/50 pooled
control while running 59% to 84% long. The question was asked of every wave in the programme.

## 1. How the bias was measured

For a both-side cell with long share w, measured against a control that pools long and short equally, the
excess carries a bias of (w - 0.5) x (L - S), where L and S are the unconditional long and short control
means over the same segment. L and S are read from the long cell's and the short cell's own ctrl_net at the
same venue, family and hold, so the number is read off the table rather than modelled.

A positive bias means the cell is more long than its control in a market that rose, so its excess is
overstated and its null is conservative. A negative bias means the cell is more short than its control, its
excess is understated, and a null there is less safe. Both directions are counted below.

Long-only and short-only cells are matched by construction in every wave: their control is the same side.
Only both-side cells are exposed. The both-side count and the mix are printed for every artefact below.

## 2. Every artefact

| artefact | control | both cells | long share min / median / max | overstated | understated | materially understated (<-5bp) | max excess t among those | largest |bias| |
|---|---|---|---|---|---|---|---|---|
| wave one, pre-FOMC R18 (three runs) | unconditional same-window return, long only | 0 | - | - | - | - | - | - |
| wave one, screen R24-R27 | unconditional same-hold, long only | 0 | - | - | - | - | - | - |
| 609-cell sweep | mix-matched per cell: control = w_long x long + w_short x short, weights from the cell's own trade mix | all 609 cells, 0 unmatched | 0.00 / 0.50 / 1.00 | 0 | 0 | 0 | - | 0bp |
| wave two, conditioning | unconditional same-hold, long only | 0 | - | - | - | - | - | - |
| wave four, cross-venue portfolio | random-weight control over the same legs, so the side mix is carried by the leg set | 0 exposed | - | - | - | - | - | - |
| wave three in-sample | pooled 50/50 for both cells | 210 | 0.00 / 0.51 / 1.00 | 106 | 91 | 20 | 1.79 | 318.4bp |
| wave three holdout | pooled 50/50 for both cells | 210 | 0.00 / 0.50 / 1.00 | 113 | 84 | 30 | 2.08 | 206.7bp |
| wave five modern, carry block in-sample | pooled 50/50 for both cells | 105 | 0.00 / 0.50 / 1.00 | 44 | 29 | 3 | 0.49 | 24.3bp |
| wave five modern, carry block holdout | pooled 50/50 for both cells | 105 | 0.00 / 0.49 / 1.00 | 42 | 44 | 7 | 1.11 | 42.3bp |
| wave five modern, B search | pooled 50/50 for both cells | 30 | 0.39 / 0.48 / 0.56 | 12 | 12 | 1 | -0.11 | 12.2bp |
| wave five modern, B holdout | pooled 50/50 for both cells | 30 | 0.34 / 0.52 / 0.71 | 25 | 5 | 0 | none | 19.4bp |
| wave five old, B search | pooled 50/50 for both cells | 18 | 0.45 / 0.55 / 0.64 | 7 | 9 | 1 | 0.10 | 5.5bp |
| wave five old, B holdout | pooled 50/50 for both cells | 18 | 0.46 / 0.53 / 0.58 | 11 | 6 | 0 | none | 6.9bp |
| wave six in-sample | pooled 50/50 for both cells | 48 | 0.00 / 0.58 / 1.00 | 22 | 13 | 10 | 1.59 | 173.8bp |
| F3 in-sample | pooled 50/50 for both cells | 12 | 0.50 / 0.68 / 0.93 | 11 | 0 | 0 | none | 261.4bp |

Wave three's 630 cells are 210 long, 210 short and 210 both, so 210 of 630 were exposed. Wave five's
153 both-side cells across six tables are all exposed. Wave six's 48 both cells are exposed. F3's 12 are
exposed. The 609-cell sweep is the one wave that matched its control by construction, and it is the model
the rest should have followed.

## 3. What it does to the verdicts

The direction is the reassuring one, and it is earned rather than asserted. In a market that rose, a cell
that is more long than its control shows excess that is too high, so its null is conservative: the true
excess is lower than the printed number and a zero stands harder.

The cells where the bias runs the other way, more short than the control, are the ones to worry about, and
they were counted: 91 in wave three in-sample and 84 on its holdout, 29, 44, 12, 5, 9 and 6 across the six
wave-five tables, 13 in wave six, none in F3. Of those, only 20, 30, 3, 7, 1, 0, 1, 0, 10 and 0 were
materially understated at more than 5bp. Their best excess t is 1.79 in wave three in-sample, 2.08 on its
holdout, 1.11 in the wave-five holdout, 1.59 in wave six, and nothing in F3. The bar is 4.53.

So every zero-qualifier verdict in waves one to six stands, and the near misses stand with them: the
closest any materially understated cell came to the bar was 2.08, and the cells that did reach 3.22 and
3.77 carried a bias of about zero, which means they were measured fairly.

## 4. The identity that validates the whole calculation

F3 is the only wave where the same cells were measured twice, once against the pooled control and once
against a control matched to the cell's own mix. The bias formula predicted the change exactly:
SPX n=63 h=5 both, w=0.84, predicted bias +16.43bp, observed change in excess 72.37 to 55.94, which is
-16.43bp. The same identity holds for the other three cells. The formula is not an approximation, so the
counts in section 2 are arithmetic rather than judgement.

## 5. One cell that cannot be attributed

fx5/A_carry_holdout.csv has a both cell with excess t 3.04 whose long share is 0.00 and whose bias is
undeterminable, because the long side of that cell has no windows so there is no L to compare against. It
is all-short, so if the market fell its excess would be understated. It is on a spent tape, it did not
qualify, and its own holdout is the table it sits in. It is recorded rather than resolved.

## 6. The fix, for every future wave

What a matched control is, in a form that can be implemented from the sentence alone:

The control draws its side from the same distribution as the cell. For a both-side cell that means the
control's long share equals the cell's long share, and the control is built as w x long-control +
(1 - w) x short-control over the same segment, with the same hold and the same cost. The cell's long share
and the control's long share are printed beside every excess number, so a reader can see what the
comparison was without opening the code.

That rule is now in PREREG_TEMPLATE.md, so a register written from the template cannot omit it.

## 7. The programme is data-blocked, not method-blocked

As of 2026-12-11: gold has no validated daily tape (the only public source fails its own high-low check on
6.5% of rows and has no documented roll); FX has no tape with a high and a low, so no range family can run
there, and the one OHLC EURUSD series on disk failed validation at 0.395 return correlation; and both index
tapes are spent, with SPX 1988-2026 the only virgin history left and it is held back for a qualifier that
does not exist. The next honest step on daily bars is not available tonight, and anyone looking at this
later should not spend an hour rediscovering it.

## 8. Files

- `audit_control_side_matching.csv`, sha256 cccfab8cd7110b6374559f8eeb52d6dfac11397b081a62fe42c10e6509ad32d9
- `f3/side_matched_control.csv`, the four F3 cells re-measured

## 5a. Correction: L and S are properties of the tape, not of the cell

2026-12-11 07:46. Section 5 above said the all-short cell in fx5/A_carry_holdout.csv had an
undeterminable bias because its long side has no windows, so there is no L. That reasoning is wrong. L is
the unconditional long control mean over the segment: random long entries, same venue, same hold, same
cost, drawn whether or not the condition ever fired long. It does not require the cell to have taken a long
trade. Reading L off the long-only cell's own ctrl_net row makes it undefined exactly when the condition
never fires on that side, which is the case where the bias is largest.

The first audit therefore had two defects: three cells in wave six were left with no bias at all, and every
extreme-mix cell was relying on a value that happened to exist rather than on one computed from the tape.
Both are now fixed. L and S are computed unconditionally from each tape over the cell's own segment, with
the same hold and the same cost model, and stored independently of any cell.

### The cell, re-attributed

fx5/A_carry_holdout.csv, panel M, EURUSD, F2_n10_k2.0, hold 63, all short, 3 windows.
On the holdout segment the unconditional controls are L = -10.74bp and S = +7.17bp per 63-session window.
So L is below S: the carry-adjusted long side of EURUSD lost money over that segment, which means an
all-short cell was flattered by a pooled control, not penalised by it.

Printed: net 136.62bp, excess 138.40bp against the pooled control, t 3.04.
Matched: excess 129.45bp against the short control, t 2.13.
The correction is 8.96bp, and it runs DOWN, not up.

The prediction was that an all-short cell in a market that rose would have a negative bias and a true
excess higher than printed. The first half is right and the second half depends on the sign of L - S, which
is a property of the tape and the segment, not of the direction of the condition. Here L - S is negative,
the bias is positive, and the true excess is lower. The general rule stands and this cell is the case where
the market did not rise for the side the control was drawn from.

129.45bp at t 2.13 is the closest any cell in this programme comes to the bar on a matched control, and it
cannot qualify: it is on a spent tape, it sits in its own holdout, and it rests on three windows.

### Every cell in waves three to six with a long share of 0.00 or 1.00: 32 of them

`audit_extreme_share_cells.csv` sha256 654e5a32e4116015fa0463a34945b74ed9d940b9c21082b4d4cd718c53970276

| source | cell | w | L | S | bias recorded first | bias unconditional | excess printed | excess corrected | t printed |
|---|---|---|---|---|---|---|---|---|---|
| wave3_insample.csv | GAS F2_n10_k2.0|h63 | 1.00 | 290.18 | -346.69 | 318.43 | 318.43 | 4300.98 | 3982.55 | nan |
| wave3_insample.csv | GAS F4b_n63_b0.5|h63 | 0.00 | 290.18 | -346.69 | -318.44 | -318.44 | -1728.40 | -1409.96 | nan |
| wave3_insample.csv | CAD F2_n10_k2.0|h63 | 0.00 | 6.61 | -9.88 | -8.24 | -8.24 | 91.95 | 100.19 | 0.84 |
| wave3_insample.csv | CAD F4b_n21_b0.5|h63 | 1.00 | 6.61 | -9.88 | 8.24 | 8.24 | -98.35 | -106.59 | -1.63 |
| wave3_insample.csv | CAD F4b_n63_b0.5|h63 | 1.00 | 6.61 | -9.88 | 8.24 | 8.24 | -98.35 | -106.59 | -1.63 |
| wave3_insample.csv | UST10 F4b_n63_b0.5|h63 | 1.00 | 17.31 | -30.11 | 23.71 | 23.71 | 0.98 | -22.73 | nan |
| wave3_holdout.csv | WTI F2_n10_k2.0|h21 | 0.00 | 0.68 | -27.11 | -13.89 | -13.89 | -459.48 | -445.59 | -1.11 |
| wave3_holdout.csv | WTI F2_n10_k2.0|h63 | 0.00 | 44.86 | -71.13 | -57.99 | -57.99 | -1489.50 | -1431.51 | nan |
| wave3_holdout.csv | WTI F4b_n63_b0.5|h63 | 1.00 | 44.86 | -71.13 | 58.00 | 58.00 | -52.10 | -110.10 | -0.04 |
| wave3_holdout.csv | BRENT F4b_n63_b0.5|h63 | 1.00 | 193.68 | -219.73 | 206.71 | 206.71 | -1271.53 | -1478.24 | -1.11 |
| wave3_holdout.csv | CAD F2_n10_k2.0|h63 | 0.00 | 43.79 | -47.14 | -45.46 | -45.46 | 35.13 | 80.59 | 0.35 |
| wave3_holdout.csv | CAD F4b_n21_b0.5|h63 | 1.00 | 43.79 | -47.14 | 45.47 | 45.47 | -82.59 | -128.06 | -0.74 |
| wave3_holdout.csv | CAD F4b_n63_b0.5|h63 | 1.00 | 43.79 | -47.14 | 45.47 | 45.47 | -75.09 | -120.56 | nan |
| wave3_holdout.csv | CHF F2_n10_k2.0|h63 | 1.00 | -47.32 | 43.16 | -45.24 | -45.24 | -277.70 | -232.46 | -1.03 |
| A_carry_insample.csv | M EURUSD F2_n10_k2.0|h63 | 1.00 | 17.25 | -20.61 | 18.93 | 18.93 | -402.97 | -421.90 | nan |
| A_carry_insample.csv | M USDJPY F4b_n63_b0.5|h63 | 1.00 | 54.86 | -58.70 | 56.78 | 56.78 | -45.63 | -102.41 | nan |
| A_carry_insample.csv | M USDCAD F4b_n21_b0.5|h63 | 0.00 | -9.94 | 6.59 | 8.26 | 8.26 | -322.24 | -330.50 | -1.60 |
| A_carry_insample.csv | M USDCHF F2_n10_k2.0|h63 | 1.00 | -21.15 | 17.64 | -19.40 | -19.40 | nan | nan | nan |
| A_carry_insample.csv | M USDCHF F4b_n63_b0.5|h63 | 0.00 | -21.15 | 17.64 | 19.40 | 19.40 | nan | nan | nan |
| A_carry_holdout.csv | M EURUSD F2_n10_k2.0|h21 | 0.00 | -4.64 | 1.07 | 2.86 | 2.86 | 88.38 | 85.52 | 1.31 |
| A_carry_holdout.csv | M EURUSD F2_n10_k2.0|h63 | 0.00 | -10.74 | 7.17 | 8.96 | 8.96 | 138.40 | 129.44 | 3.04 |
| A_carry_holdout.csv | M USDJPY F4b_n21_b0.5|h63 | 1.00 | 163.02 | -166.32 | 164.67 | 164.67 | 166.05 | 1.38 | 0.40 |
| A_carry_holdout.csv | M USDJPY F4b_n63_b0.5|h21 | 1.00 | 52.95 | -56.23 | 54.59 | 54.59 | 143.42 | 88.83 | 1.96 |
| A_carry_holdout.csv | M USDJPY F4b_n63_b0.5|h63 | 1.00 | 163.02 | -166.32 | 164.67 | 164.67 | 166.05 | 1.38 | 0.40 |
| A_carry_holdout.csv | M GBPUSD F2_n10_k2.0|h63 | 0.00 | 13.10 | -16.19 | -14.64 | -14.64 | -35.35 | -20.71 | nan |
| A_carry_holdout.csv | M GBPUSD F4b_n21_b0.5|h63 | 0.00 | 13.10 | -16.19 | -14.64 | -14.64 | -651.00 | -636.36 | nan |
| A_carry_holdout.csv | M GBPUSD F4b_n63_b0.5|h63 | 0.00 | 13.10 | -16.19 | -14.64 | -14.64 | -651.00 | -636.36 | nan |
| A_carry_holdout.csv | M USDCAD F4b_n21_b0.5|h21 | 0.00 | 9.21 | -12.23 | -10.72 | -10.72 | -55.66 | -44.94 | nan |
| A_carry_holdout.csv | M USDCAD F4b_n63_b0.5|h21 | 0.00 | 9.21 | -12.23 | -10.72 | -10.72 | -55.66 | -44.94 | nan |
| wave6_insample.csv | SPX F3_n21_r0.5|both|h5 | 1.00 | -6.61 | -50.83 | missing | 22.11 | 7.79 | -14.32 | 0.12 |
| wave6_insample.csv | NDX F3_n21_r0.5|both|h5 | 0.00 | -9.47 | -69.71 | missing | -30.12 | 455.99 | 486.11 | 2.63 |
| wave6_insample.csv | NDX F3_n21_r0.5|both|h21 | 0.00 | 86.22 | -165.66 | missing | -125.94 | 266.17 | 392.11 | nan |

What the sweep found: 32 cells across the four waves carry a share of exactly 0.00 or 1.00. 29 of them
already had a bias that matches the unconditional recomputation to the penny, because their absent side
happened to have a control row anyway. Three were left with no bias at all, all of them wave-six F3 cells
whose one-sided control row was nan: SPX F3_n21 both h5 (+22.11bp), NDX F3_n21 both h5 (-30.12bp) and NDX
F3_n21 both h21 (-125.94bp). None of the 32 was quietly treated as zero, and none was given a number
derived from an absent side; where the side was absent the value was nan and it stayed nan until now.

None of the 32 comes near the bar after correction. The highest printed t among them is 3.04, which
corrects to 2.13. The next is a four-window NDX cell at 2.63 whose corrected excess is 486.11bp, up from
455.99, and which is under both the 50-window floor and the 200-window flag, so it is not a statistic.
