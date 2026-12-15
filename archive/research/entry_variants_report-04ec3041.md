# Entry and confirmation variants on a holdout

Fit 2018-01-01 to 2022-12-31. Holdout 2023-01-01 to the end of each instrument's data.
Data: `/downloads/fx5_m15-ed25c544.parquet` (EURUSD, GBPUSD, USDJPY, AUDUSD, XAUUSD, M15).
Fit window is 2018-2022 only for AUDUSD; the other four instruments start 2020-01-01, so their
fit window is 2020-01-01 to 2022-12-31. Holdout ends 2026-03-30 (EURUSD, USDJPY), 2026-03-23
(GBPUSD), 2026-04-27 (AUDUSD), 2025-12-31 (XAUUSD). The holdout is 3.2 to 3.3 years for FX and
3.0 years for gold, so it is not short.

## 1. Headline

One cell survived the holdout in sign: the Asian range break with the range-side stop, taken only
when ATR20 is above its median, at +0.398R in sample (n=1326, t 2.99) and +0.191R out of sample
(n=1190, t 1.38). It is inside the noise band for the number of cells tested, so it is a candidate,
not a finding.

## 2. Base rules actually run

| id | rule | instruments | IS n |
|---|---|---|---|
| RV15 | Book B's z-reversion (60-bar z of log close, entry abs(z)>1.75 against the move, exit abs(z)<0.25 or 120 bars) evaluated on M15 bars | 4 FX | 6,321 |
| RVD | Book B verbatim timing: signal on the 17:00 New York daily close, 60-day z | 4 FX | 58 |
| RB | Asian range 00:00-07:00 UTC, stop entry on the break in the first hour after 07:00 UTC, **2.0 ATR stop + 3.0 ATR chandelier trail**, flat 16:00 London | 4 FX | 3,436 |
| RB2 | same entry, **stop at the opposite side of the range**, flat 16:00 London | 4 FX | 3,436 |
| R3 | gold NY open continues London, reconstruction | XAUUSD | 769 |

R = ATR20 of M15 over the 20 bars ending at the signal bar (RVD uses Book B's own unit, a 100bp
move). Cost = one full spread taken from the entry bar.

Not run: Book B's actual pairs (GBPCHF, EURCHF, CADCHF, EURGBP) are not in the file, so neither
Book B nor the 14-pair fitted version could be reproduced. The 306-trade frozen list cannot be
rebuilt without the original trade list. Gold R5 is dropped: the published rule has n=380 and
every range and window definition I tried produced 1,380 to 1,490 trades, so I could not identify
the rule that was tested.

## 3. Deferral (the variant with a mechanism)

Median lift against the same rule's own base entry, across the four primary base rules:

| variant | median lift in sample | median lift out of sample | rules improved IS / OOS |
|---|---|---|---|
| defer one bar (V2) | -0.053R | -0.021R | 1 / 4, 0 / 4 |
| defer one hour (V3) | -0.020R | -0.048R | 2 / 4, 0 / 4 |

Per rule, deferring one hour:

| rule | base IS | +1h IS | base OOS | +1h OOS |
|---|---|---|---|---|
| RB2 | +0.280R | +0.198R | +0.132R | +0.082R |
| RB | -0.247R | -0.296R | -0.419R | -0.465R |
| RV15 | -0.103R | -0.094R | +0.032R | -0.025R |
| RVD | -0.192R | -0.168R | +0.103R | +0.099R |

Deferral does not help systematically. It hurts the one rule that works and helps the two that are
underpowered, and out of sample it helps none of the four.

The mechanism is real but the magnitude is wrong for these rules. Spread actually charged at each
candidate entry:

| rule | signal bar | +1 bar | +1 hour |
|---|---|---|---|
| RV15 | 0.216 bp | 0.218 bp | 0.219 bp |
| RB2 | 0.220 bp | 0.220 bp | 0.212 bp |
| RVD | 0.583 bp | **1.393 bp** | 0.532 bp |

Only RVD enters at the roll, and there the next bar costs 2.4x the signal bar while an hour later
costs less than the signal bar. That is the effect described. But in R it is 0.008R, 0.019R and
0.006R, not 0.044R, because ATR20(M15) on FX is 10 to 20 times the spread. On M15 bars the spread
is 1.6 to 6 percent of an R, so there is very little cost left to remove. The deferral fix applies
to a rule that enters at the 17:00 roll, and it is worth about 0.01R there, not 0.03R.

Measured directly on the bars: the first bar of each trading day carries a median spread of 1.71 bp
on EURUSD against a 0.09 bp all-bar median, 19x. The same bar opens at its own low 12 to 20 percent
of the time on all five instruments against 3 to 5 percent for a normal bar (20.2 percent on gold, 12.5 to 15.2 on the four FX majors). Entering at the daily
open is expensive and stale, and it is worth avoiding. That is a reason to move a roll-timed entry,
not evidence that these rules gain from deferral.

## 4. Cell count and noise band

74 cells: 4 base rules x 15 variants, plus the 15 gold R3 reconstruction cells. 59 of them have
trades in the fit window (RVD with the ATR-below-median filter has none).

- Best-of-74 under pure noise: expected max t = 2.40, 95th percentile 3.20, Bonferroni two-sided
  bar 3.40.
- Winner's in-sample t is 2.99. Above the expected max, below the 95th percentile.
- Empirically, drawing each cell's in-sample mean from its own standard error: the best of 59
  noise cells averages +0.303R, 95th percentile +0.487R. The observed winner at +0.398R sits at the
  84th percentile.

**The winner is inside the noise band.** At 74 cells, a +0.40R in-sample cell is what noise
produces about one time in six.

## 5. Did the variants improve the base rules, or only the best cell

Median lift across all four base rules, in sample and out of sample:

| variant | median IS | median OOS | improved IS / OOS |
|---|---|---|---|
| V11 exit on z crossing zero | +0.110R | -0.059R | 3/4, 1/4 |
| V10 fixed holding window | +0.078R | -0.053R | 3/4, 1/4 |
| V6 ATR above median | +0.064R | +0.029R | 3/4, 2/4 |
| V14 fixed window at 2K | +0.051R | +0.008R | 3/4, 2/4 |
| V5 spread below hour median | +0.008R | +0.052R | 2/4, 4/4 |
| V3 defer one hour | -0.020R | -0.048R | 2/4, 0/4 |
| V1 next bar open | -0.045R | -0.056R | 0/4, 0/4 |
| V2 defer one bar | -0.053R | -0.021R | 1/4, 0/4 |
| V4 second bar confirmation | -0.139R | +0.026R | 1/4, 3/4 |
| V8 pullback to midpoint | -0.279R | -0.210R | 1/4, 0/4 |

Nothing helps on average in both periods. The two exit variants with the largest in-sample lift
lose it out of sample. The only variant positive in both periods on every rule is the spread
filter, and its in-sample median lift is +0.008R, which is nothing.

## 6. What actually moved the numbers

One execution choice dominates every entry and confirmation filter in the grid, and the second candidate does not survive a proper check.

**The stop.** Same entries, same exit time, only the stop differs:

| rule | stop | IS net R | OOS net R | stop distance | IS net per unit risk |
|---|---|---|---|---|---|
| RB2 | opposite side of the range | +0.280R | +0.132R | 4.6-5.6 R | +0.070 to +0.114 |
| RB | 2.0 ATR + 3.0 ATR chandelier | -0.247R | -0.419R | 2.0 R | -0.124 |

The 2.0 ATR stop costs about 0.53R per trade against the range-side stop, and the sign flips. It is
better on a per-unit-of-risk basis too, so this is not an R-denomination artefact.

**The entry window: checked, and it does not hold.** Gross R for the same break rule with no
stop, flat at 16:00 London, split by which part of the London session produced the break:

| instrument | first hour after 07:00 UTC | later breaks | whole session |
|---|---|---|---|
| EURUSD | +0.264R (n=540) / **-0.145R** (n=571) | +0.348R (n=234) / +0.213R (n=266) | +0.289R / -0.031R |
| GBPUSD | +0.615R (n=557) / +0.059R (n=601) | +0.217R (n=217) / **-0.621R** (n=227) | +0.504R / -0.127R |
| USDJPY | +0.518R (n=404) / +0.016R (n=408) | +0.448R (n=337) / +0.573R (n=385) | +0.486R / +0.286R |
| AUDUSD | +0.023R (n=648) / +0.199R (n=389) | +0.029R (n=574) / -0.341R (n=406) | +0.026R / -0.077R |

Each cell is in sample then out of sample. Early breaks are not systematically better than late
ones, and the gross edge itself decays out of sample on three of the four instruments. An earlier
draft of this section reported the whole-session figure as strongly negative; that came from a bug
in the check, which allowed entries after the 16:00 London exit and so measured multi-day holds.
The grid itself was not affected: every cell in it used the first-hour entry.

So the stop is the only execution choice in this exercise that changed an answer, and the entry
window, which looked like the biggest lever, is not one.

## 7. The winner at 3x and 5x spread

FX spreads in this file are ECN-tight: medians 0.09 bp (EURUSD), 0.14 bp (USDJPY), 0.23 bp
(GBPUSD), 0.91 bp (AUDUSD). The winner's cost is 0.040R in sample, about 10 percent of gross.

| RB2 + ATR filter | 1x | 3x | 5x |
|---|---|---|---|
| in sample | +0.398R | +0.319R | +0.240R |
| out of sample | +0.191R | +0.125R | +0.060R |

It survives 5x the feed's spread. It is the only cell in the grid that does.

Its weakness: the ATR filter is a regime bet, not a stable filter. It removes 90 percent of
GBPUSD's holdout trades and keeps 91 percent of USDJPY's, so the holdout result is 59 percent
USDJPY. The unfiltered base (RB2 V0) is positive in both periods on three of four instruments
(+0.327/+0.230 EURUSD, +0.352/+0.167 GBPUSD, +0.635/+0.329 USDJPY) and negative on AUDUSD
(-0.009/-0.210). That version has a lower in-sample number and a more stable shape.

## 8. Data defect found and corrected

Gold's `spread_tk` is not on the same scale as its price. At the stated 1e-2 the median gold
spread is $2.08, and 48.8 percent of gold M15 bars have a high-low range narrower than the spread,
which cannot happen. At 1e-3 the median is $0.208 and only 0.11 percent of bars violate it, in
line with the 1.0 to 1.4 percent the FX instruments show. Gold's spread is charged at 1e-3
throughout this run. An earlier gold report that divided the spread by 1,000 while dividing price
by 100 was right about the spread and wrong about the price; its cost-per-R figures are unaffected.

## 9. What I did not get to

- Book B itself and the 14-pair fitted version: their pairs are not in the file. Only a 4-major
  proxy (RVD, 58 fit trades, 70 holdout) and the M15-resolution adaptation (RV15) could run.
- The 306-trade frozen list: no way to rebuild it.
- Gold R5: could not reproduce the published rule, dropped.
- No per-year walk-forward inside the fit window, no bootstrap confidence intervals on the winner,
  no transaction-cost model beyond the spread (no slippage, no commission, no swap).

## 10. Day-clustered significance

Trades on the same day across the four instruments are correlated, so the plain per-trade t is
too generous. Clustering by date and bootstrapping the daily means (4,000 draws):

| cell | period | n | days | mean | t naive | t clustered | 95% CI |
|---|---|---|---|---|---|---|---|
| winner RB2+ATR | in sample | 1326 | 620 | +0.398R | 2.99 | 2.50 | +0.101 to +0.734 |
| winner RB2+ATR | out of sample | 1190 | 738 | +0.191R | 1.38 | 1.50 | -0.071 to +0.552 |
| RB2 base | in sample | 3436 | 1246 | +0.280R | 2.92 | 1.58 | -0.048 to +0.403 |
| RB2 base | out of sample | 3173 | 861 | +0.132R | 1.31 | 0.75 | -0.148 to +0.365 |
| RV15 base | in sample | 6321 | 1332 | -0.103R | -1.58 | -4.82 | -0.635 to -0.265 |

The winner's in-sample interval excludes zero even clustered. Its holdout interval does not, and
neither does the unfiltered base in either period. The M15 reversion rule is reliably negative in
sample once the days are clustered, which is the only cell in this exercise whose interval excludes
zero in the direction of a real effect, and it points the wrong way for the hypothesis.
