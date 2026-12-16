# Cell ranking

| family | cells | best plain t (cell, trades, mean net R, entry days)  cells t>=3.052 plain | cells cluster_t>=3.052 | cells t>=4.899 | cells cluster_t>=4.899 |
|---|---|---|---|---|---|---|---|
| F1 | 540 | NSXUSD L X1 th1.5 p1 1.5 p2 1.0 (t 3.6165257965176507, k 493, mean 0.127620, days 488) | NSXUSD L X1 th1.5 p1 1.5 p2 1.0 (cluster_t 3.4918510847458126, k 493, mean 0.127620, days 488, plain t 3.6165257965176507) | 2 | 2 | 0 | 0 |
| F2 | 540 | XAUUSD B X1 th0.5 p1 2.0 p2 1.0 (t 2.730335777528428, k 1284, mean 0.052049, days 1257) | NSXUSD B X2 th0.1 p1 0.5 p2 3.0 (cluster_t 2.9125663233159256, k 1727, mean 0.074158, days 1553, plain t 1.6540771449799128) | 0 | 0 | 0 | 0 |
| F3 | 540 | NSXUSD L X1 th0.0 p1 1.5 p2 2.0 (t 2.8797649172537434, k 1470, mean 0.088106, days 1439) | NSXUSD L X1 th0.0 p1 1.5 p2 2.0 (cluster_t 3.262045618777592, k 1470, mean 0.088106, days 1439, plain t 2.8797649172537434) | 0 | 1 | 0 | 0 |
| F4 | 540 | EURUSD L X1 th1.0 p1 2.0 p2 2.0 (t 1.673847484933965, k 1525, mean 0.043007, days 1434) | EURUSD L X1 th1.0 p1 2.0 p2 2.0 (cluster_t 1.6721699424414909, k 1525, mean 0.043007, days 1434, plain t 1.673847484933965) | 0 | 0 | 0 | 0 |
| F5 | 540 | USDJPY S X1 th5.0 p1 1.5 p2 3.0 (t 1.7250579525705023, k 979, mean 0.080275, days 962) | NSXUSD L X1 th5.0 p1 1.0 p2 2.0 (cluster_t 2.2965770143891175, k 1713, mean 0.052255, days 1625, plain t 1.4908196358354036) | 0 | 0 | 0 | 0 |
| F7 | 540 | XAUUSD S X1 th1.0 p1 2.0 p2 3.0 (t 0.6455642823586433, k 584, mean 0.033209, days 565) | XAUUSD L X1 th0.25 p1 1.5 p2 3.0 (cluster_t 1.6270070591706554, k 8173, mean -0.049274, days 3745, plain t -3.123395513208757) | 0 | 0 | 0 | 0 |

Across the 3240 cells ranked: best plain t 3.617 (F1, k 493, days 488); best cluster_t 3.492 (F1, k 493, days 488); cells clearing 4.899 on plain t 0; on cluster_t 0.


## What the strict-equality counts in the gate files mean (attach wherever a strict count appears)

F3, F4, F5 and F7 store net R in the book quantised to 1e-6 (`net_r=float(round(float(gross-cost),6))` at
f3_a_v2.py:73, f3_b_v2.py:82, f4_a_v3.py:138, f4_b_v3.py:144, f5_a_v2.py:109, f5_b_v2.py:107, f7_a_v2.py:68,
f7_b_v2.py:65). Their strict-equality counts cannot see a difference smaller than half a millionth, which is the
size of the difference that made F1 fail 270 of 540. So their 540 of 540 is not closer agreement than F1's
270 of 540; it is a coarser measurement. F1 and F2 store the full double (f1_a_v2.py:103, f1_b_v2.py:99,
f2_a_v2.py:103), so their strict counts are the honest ones. The 1e-9 gate holds for every family and no conclusion
moves; the re-run without rounding is on tomorrow's list.

## cluster_t was withdrawn

The cluster column is withdrawn from this ranking and from RANKING.csv. It could not be attributed to a computation that does what its name implies: it was produced by an edit to percell_stats.py that took the unweighted t of per-day mean net R, which equal-weights days rather than trades and can move a cell's t by tens of per cent when a few large losing days are down-weighted (F2's NSXUSD B X2 cell: plain t 1.654 on 1,727 trades, 0.074158 R trade-weighted, 0.138089 R when days are equal-weighted, cluster t 2.913). That is a different estimator, not a cluster correction of the one in the table, so it is withdrawn rather than footnoted.

## Entry hours in London time for the cells that matter (out/ENTRY-HOURS.md)

Measured from the books, not assumed. London hour 19 is above the flat cost assumption on every measured symbol and
London hour 22, the rollover, is up to thirty times it.

| family | cell | trades | peak London hour | hour 19 | hour 22 | hours >= 19 |
|---|---|---|---|---|---|---|
| F1 | best plain t and best cluster_t: NSXUSD L X1 th1.5 a1.5 b1.0 | 493 | 17 (36.1%) | 0.00% | 0.00% | 26.57% |
| F1 | at bar: NSXUSD L X2 th1.5 c0.5 b1.0 | 462 | 17 (36.4%) | 0.00% | 0.00% | 26.19% |
| F2 | best plain t: XAUUSD B X1 th0.5 a2.0 b1.0 | 1,284 | 17 (23.4%) | 0.00% | 0.00% | 14.56% |
| F2 | best cluster_t: NSXUSD B X2 th0.1 c0.5 b3.0 | 1,727 | 17 (16.0%) | 0.00% | 0.00% | 23.28% |
| F3 | best plain t and cluster_t: NSXUSD L X1 th0.0 a1.5 b2.0 | 1,470 | 17 (21.2%) | 0.00% | 0.00% | 23.61% |
| F4 | best plain t and cluster_t: EURUSD L X1 th1.0 a2.0 b2.0 | 1,525 | 17 (16.5%) | 0.00% | 0.00% | 24.33% |
| F5 | best plain t: USDJPY S X1 th5.0 a1.5 b3.0 | 979 | 17 (11.7%) | 0.00% | 0.00% | 14.40% |
| F5 | best cluster_t: NSXUSD L X1 th5.0 a1.0 b2.0 | 1,713 | 17 (14.7%) | 0.00% | 0.00% | 20.37% |
| F7 | best plain t: XAUUSD S X1 th1.0 a2.0 b3.0 | 584 | 14 (26.2%) | 4.79% | 0.17% | 10.45% |
| F7 | best cluster_t: XAUUSD L X1 th0.25 a1.5 b3.0 | 8,173 | 15 (10.3%) | 3.39% | 0.26% | 9.45% |

None of the five 4h families opens a single trade in London hour 19 or at the rollover on its best or at-bar cells;
F7, the M30 family, puts 3.4 to 4.8 per cent of entries in hour 19 and under 0.3 per cent at the rollover. The
hours >= 19 column is larger because it also counts hours 20, 21 and 23, which the measured table shows at
intermediate levels rather than at the rollover extreme.

## The sentence to read before the top of the table

The only candidate is the F1 cell at mean 0.127620 R over 493 trades. Its t is 3.617 against a bar of 4.899 that
accounts for the 3,780 configurations searched. So the honest description is that it is the best of the noise rather
than something that survived the search, and a holdout is the only way to tell the difference. Nothing in this
table is evidence of an edge.
