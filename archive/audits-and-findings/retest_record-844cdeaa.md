# Session-timed retests on the corrected clock

9 December 2026, 00:05. Rows T483-T496 in `trial_ledger.csv`. Next free id T497.
Trial count for the correction: M was 6,200 before these rows, so **M = 6,214** and the
single-cell bar stays at |t| about 4.3.

## What was re-run, and on what

Panel: HistData M1, GBPUSD and GBPJPY, 2005-2025, built with the corrected clock
(naive stamp -> `America/New_York` -> UTC; sessions read in `Europe/London`; no constant offset).
Stamp test passes: the last Friday bar prints 21:59 London in both January and July for 2008,
2011, 2014, 2019 and 2024.

Engine: `rebuild_day` to the addendum's conventions, cost `cost_bp / risk_in_bp` at 0.62bp GBPUSD
and 0.89bp GBPJPY. Mean cost per trade 0.038-0.043R, against the addendum's 0.0413R.

**Engine check.** On the old (defective) clock the unfiltered book gives 2015-2024 n 4,935,
+0.0731R, Sharpe 0.84, max drawdown -67.6R against the ledger's T357 n 5,159, +0.067R, Sharpe 0.78,
-67.4R. The season split reproduces T393 almost exactly: winter +0.0943R (n 5,051), summer +0.0347R
(n 5,026), gap +0.0596R, against the ledger's +0.095 (n 5,160), +0.030 (n 5,215), gap +0.064.
Absolute levels are this rebuild, not the programme engine; the clock-to-clock delta is the finding.

## What moved

| row | family | old clock | corrected clock |
|---|---|---|---|
| T495 | base book, 2005-2025 | +0.0623R, Sharpe 0.75, t 3.44 | **+0.0837R, Sharpe 1.07, t 4.92** |
| T495 | base book, 2015-2024 | +0.0731R, Sharpe 0.84 | **+0.0906R, Sharpe 1.13, t 3.55** |
| T487 | season gap, Oct-Mar minus Apr-Sep | +0.0596R | **+0.0257R** |
| T484 | GBPUSD ORB, 30-minute range, exit 16:00 | +0.0222R, t 0.73 | **+0.1110R, t 3.81** |
| T483 | GBPUSD ORB, 60-minute range, exit 16:00 | +0.0582R, t 2.53 | **+0.0836R, t 3.87** |
| T485 | GBPUSD ORB, 30-minute range, 2R target | +0.0234R, t 1.16 | +0.0409R, t 2.10 |
| T486 | GBPUSD ORB, 60-minute range, 2R target | +0.0310R, t 1.76 | +0.0702R, t 4.02 |

Nothing flipped from dead to alive.

- The one near-miss in the ledger, GBPJPY big-figure fade (T480, +0.0813R t 1.87), **dies** on the
  corrected clock: +0.0190R t 0.36 in the reconstruction, -0.0075R t -0.14 corrected (T492).
- V2 trail and V3 time exit stay worse than V0 in every period on both clocks (T490).
- GBPUSD big-figure fade stays dead: -0.1189R t -2.57 old, -0.1259R t -2.71 corrected (T491).

## What could not be reproduced, and was left alone

- **S38 prior_R conditioning (T488).** My prior_R keeps 51.5% of pair-days at the 0.9074 cut against
  the ledger's 36%, and my quintile means are not monotone (Q1 +0.114, Q2 +0.109, Q3 -0.034,
  Q4 +0.112, Q5 +0.057) where T363-T367 run -0.211 to +0.591. `m1_lib.py` is not in the bundle, so the
  conditioning variable cannot be pinned. Not reconstructed.
- **S40 V1 partial at 2R (T489).** Two readings tried: stop unchanged gives dev -0.0063R t -0.88, stop to
  breakeven gives -0.0092R t -1.09. The ledger has +0.117R t 5.37. The row does not state the detail that
  produces that, so it was left rather than invented.
- **S42 sweep and reclaim (T496).** The sweep level is not stated, and the family is cost-dominated
  (gross -0.012 to +0.006R against cost 0.054-0.059R). A clock shift moves entry and cost together and
  cannot turn a zero gross edge positive.
- **S5/S6 session time-of-day (T041-T052).** Still `preregistered`, never run, so there is no verdict to move.

## What this means

1. The clock defect cost the incumbent book about a fifth of its edge: +0.0623R becomes +0.0837R over
   2005-2025, and the daily Sharpe goes from 0.75 to 1.07. The published +0.0608R headline is on the
   defective clock.
2. The "winter decay" that justified a seasonal cut is more than half clock. The Oct-Mar minus Apr-Sep
   gap falls from +0.0596R to +0.0257R, and in 2015-2024 there is no gap on either clock
   (winter +0.0715 against summer +0.0748 old; +0.0820 against +0.0994 corrected).
3. The 30-minute London range with a clock exit is the cell the clock fix helped most (+0.0222R to
   +0.1110R). It was buried in the grid because the defective panel read the range an hour late.
