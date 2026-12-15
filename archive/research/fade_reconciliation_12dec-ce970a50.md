# fadeL10 reconciled: the sweep file is the specification's Leg A, the book's list is a different construction

Run 12 December 2026. Code `fade_A.py`, `fade_reconcile2.py`.

## 1. A fresh implementation from the specification

`fade_A.py`, written from `SPEC_eurusd_arm.md` section 2: daily bars resampled from the one-minute London
series to calendar days in Europe/London with empty days dropped first, prior 10-day high and low from the ten
bars before today, a strict close beyond it, fade direction, entry at that close, risk 2 x ATR(14) with the
window ending on the signal bar, target 1R, time exit at the fifth bar, stop wins a tie and is tested from the
bar after entry, skips on a non-finite or non-positive ATR or a risk under 1bp, cost 0.55bp of price per round
turn.

Result: **n 1,147, gross +0.0325R, cost 0.00428R, net +0.0282R, t 1.46, 591 long and 556 short.**

## 2. Reconciled against both stored lists, trade by trade

| comparison | joined | gross identical | max abs gross difference |
|---|---|---|---|
| my implementation against the **sweep** list | 1,145 | **1,145** | **0.0000** |
| my implementation against the **book's** list | 1,145 | 308 | 1.6231 |

**The sweep file is the specification's Leg A, exactly.** Every one of its 1,145 trades matches a trade my
implementation produced, on the same date, same direction, same gross to the last digit; its cost of 0.004276R
per trade matches mine at 0.00428R. My list carries two extra trades the sweep does not, a bar-count edge at
the start or end of the sample, named rather than chased.

**The book's fade leg is a different construction.** Same 1,145 dates, but the gross differs on 837 of them, up
to 1.62R, and its implied cost is 0.0182R per trade against the specification's 0.0043R, a factor of 4.2. Its
net mean is +0.0147R at t 0.82 against the specification's +0.0282R at t 1.46.

## 3. What it settles

The ten declared combinations used the sweep list, so they were computed on the specification's rule and none of
them needs recomputing. The inventory's row labelled "fadeL10 EURUSD (book leg)" is a different object from the
specification's Leg A and should carry that name rather than the family's: 1,090 rows at +0.0152R with a cost
basis 4.2 times the specification's, and it should never be quoted as the fade family's result.

## 4. My own error in the first attempt, and its class

The first reconciliation joined on 648 of 1,147 and I read that as a boundary offset. It was not: I had
formatted my London calendar-day keys as UTC strings, which shifts them by the London offset, and converting to
Europe/London before formatting gives an exact join. That is the fourth timezone defect in this programme and
the fourth caught by a second construction rather than by inspection, which is the only reason it is worth
naming: the class keeps recurring and the control that keeps working is the independent build.
