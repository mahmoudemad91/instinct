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
