# The management axis, stop side: a descriptive map with the cell's entries frozen

The user's point at 106743498: his edge came from trade management, by which he means how he manages risk
parameters, and what he looks for is certain movements in price action used as context rather than as a signal.
Every rule in this programme so far is an entry plus one fixed management, so the entries have been varied ten
times while the management stood still. This map varies the management and freezes the entries.

**Entries:** the frozen cell's own 3,973 entries, 2005-2025, unchanged in every variant.
**Exit:** the clock, the close of the last bar of the session, unchanged in every variant except the time stop.
**R** is measured against each variant's own initial risk.
**Parameters were fixed before any number was computed and were not tuned afterwards.**

| variant | rule |
|---|---|
| S0 baseline | stop at the opposite extreme of the 90-minute range |
| S1 volatility | stop at 1.5 x ATR60, Wilder ATR14 of 60-minute bars, last bar closed before the entry |
| S2 breakeven 0.5R | S0's stop, moved to the entry once the trade is 0.5R in front |
| S3 breakeven 1.0R | S0's stop, moved to the entry once the trade is 1.0R in front |
| S4 trail | S0's stop, trailed 1.0 x the initial risk behind the best price reached |
| S5 time stop | S0's stop, exit 120 minutes after the entry instead of at the clock |

## 2005-2015, 1,540 entries

| variant | mean R | t | total R | max drawdown | vs S0 | total / drawdown |
|---|---|---|---|---|---|---|
| S0 baseline | +0.1169 | +3.12 | +180.0 | 31.0 | | 5.81 |
| S1 volatility | +0.0965 | +2.95 | +148.7 | 23.8 | -0.0203 | 6.24 |
| S2 breakeven 0.5R | +0.0754 | +2.56 | +116.1 | 23.3 | -0.0414 | 4.99 |
| S3 breakeven 1.0R | +0.0988 | +2.88 | +152.1 | 29.1 | -0.0181 | 5.23 |
| S4 trail | +0.0774 | +3.22 | +119.2 | 22.3 | -0.0394 | 5.35 |
| S5 time stop | +0.0925 | +4.72 | +142.4 | 18.2 | -0.0244 | 7.84 |

## 2016-2025, 2,432 entries

| variant | mean R | t | total R | max drawdown | vs S0 | total / drawdown |
|---|---|---|---|---|---|---|
| S0 baseline | +0.1512 | +5.05 | +367.8 | 25.2 | | 14.63 |
| S1 volatility | +0.1361 | +4.93 | +330.9 | 22.1 | -0.0152 | 14.96 |
| S2 breakeven 0.5R | +0.1293 | +5.46 | +314.5 | 16.8 | -0.0219 | 18.70 |
| S3 breakeven 1.0R | +0.1448 | +5.26 | +352.1 | 24.6 | -0.0065 | 14.30 |
| S4 trail | +0.0987 | +5.00 | +240.0 | 18.4 | -0.0526 | 13.08 |
| S5 time stop | +0.0575 | +3.79 | +139.9 | 12.7 | -0.0937 | 11.02 |

Full span, 3,973 entries: baseline +0.1376R at t 5.88, and every variant is negative against it, between
-0.0110R (breakeven 1.0R) and -0.0668R (time stop).

## Recomputed on the objective: months to target

**This map was first computed on the wrong metric and is corrected here rather than tidied away.** Ranking on
mean R, and then on return per unit of drawdown, is not the objective. The objective every route figure in this
programme uses is months to target:

    months = target% / (mean R per month x risk% per R),  with risk% per R = 8 / |drawdown in R|

so months is proportional to **drawdown divided by mean R**, lower being faster. A variant that loses mean R and
wins drawdown can still be faster, and one of them is. Index: baseline = 100.

| variant | design mean R | design DD | design months index | held-out mean R | held-out DD | held-out months index |
|---|---|---|---|---|---|---|
| S0 baseline | +0.1169 | 31.0R | 100.0 | +0.1512 | 25.2R | 100.0 |
| S1 volatility | +0.0965 | 23.8R | **93.1** | +0.1361 | 22.1R | **97.8** |
| S2 breakeven 0.5R | +0.0754 | 23.3R | 116.5 | +0.1293 | 16.8R | **78.2** |
| S3 breakeven 1.0R | +0.0988 | 29.1R | 111.2 | +0.1448 | 24.6R | 102.3 |
| S4 trail | +0.0774 | 22.3R | 108.6 | +0.0987 | 18.4R | 111.9 |
| S5 time stop | +0.0925 | 18.2R | **74.2** | +0.0575 | 12.7R | 132.7 |

Full span: S0 100.0, S1 87.9, S2 95.6, S3 102.1, S4 109.8, S5 114.1.

**The metric does not simply reward drawdown reduction, and the two extremes prove it.** Breakeven at 0.5R is 22
percent faster than the baseline out of window on a variant whose mean R fell by 14 percent, because its
drawdown fell by a third. The time stop, which cuts the drawdown hardest, is 33 percent *slower*, because it
gives up 62 percent of the mean.

## Does anything survive on the objective

Design-decade ranking, fastest first: S5 (74.2), S1 (93.1), S0 (100.0), S4 (108.6), S3 (111.2), S2 (116.5).
Held-out ranking: S2 (78.2), S1 (97.8), S0 (100.0), S3 (102.3), S4 (111.9), S5 (132.7).

**The variant chosen on the design decade, the time stop, is 33 percent slower on the decade it was not chosen
on. On the objective the stop axis closes.** Breakeven at 0.5R is the fastest out of window and was the slowest
in window, which is a post-hoc pick and does not count, exactly as C3 did not count this afternoon.

**One variant is faster in both decades: the volatility stop, at 93.1 and 97.8.** It was second best in the
design decade, not the best, so it is not selectable by the rule either. It is recorded because it is the only
one whose sign does not reverse, and the honest note is that 2 percent out of window is inside noise. If it is
ever to count it must be declared in advance as its own object with its own count, not promoted from this map.

## Discipline

This is measurement of an existing object at the first stage. It adds nothing to the trial count and produces no
candidate. A variant would become a candidate only if declared in advance on one decade and holding on the other,
with the count attached; none is declared here. The frozen cell is untouched and its forward record runs
unconditioned. The exits and sizing axes are not in this document; sizing waits for the user's answer on which he
meant by risk parameters.
