# Tables: gross edge versus cost by horizon (FX-HORIZON-COST-2026-12-17)

All figures in R (multiples of the 1x ATR stop). Full sample 2003-2025; in-sample 2003-2016; hold-out 2017-2025.

Cost in R = round-turn transaction cost (EURUSD 3.5 pips, GBPUSD 4.0 pips) divided by the trade's own ATR(14).

## Table 1. The ratio itself: ATR, cost in R, and the break-even hurdle

| pair | horizon | median ATR (pips) | mean ATR (pips) | cost in R (mean) | cost in R (median) | hurdle as x M15 | trades | trades/yr |
|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 8.0 | 9.1 | 0.4952 | 0.4383 | 1.000 | 541,340 | 23,537 |
| EURUSD | H1 | 16.9 | 18.8 | 0.2233 | 0.2076 | 0.451 | 137,188 | 5,965 |
| EURUSD | H4 | 35.3 | 38.8 | 0.1055 | 0.0991 | 0.213 | 34,227 | 1,488 |
| EURUSD | D1 | 94.8 | 101.9 | 0.0435 | 0.0411 | 0.088 | 4,786 | 208 |
| GBPUSD | M15 | 10.2 | 11.5 | 0.4366 | 0.3931 | 1.000 | 545,874 | 23,734 |
| GBPUSD | H1 | 21.6 | 23.8 | 0.1954 | 0.1855 | 0.448 | 137,859 | 5,994 |
| GBPUSD | H4 | 44.9 | 48.8 | 0.0931 | 0.0892 | 0.213 | 34,287 | 1,491 |
| GBPUSD | D1 | 120.6 | 128.5 | 0.0379 | 0.0365 | 0.087 | 4,792 | 208 |

Cost in R is transaction cost plus swap. Swap applies only at D1 (0.4 pip adverse per night), so the D1 column is 0.0435 EURUSD and 0.0379 GBPUSD of which 0.0045 and 0.0034 is swap; transaction-only cost at D1 is 0.0390 and 0.0345. The M15, H1 and H4 columns contain no swap, because a bar-anchored holding window never contains the 17:00 New York rollover.

## Table 2. Full sample 2003-2025, gross and net per trade

| pair | horizon | trades | win % | gross R | sd(R) | t | t Newey-West(1) | cost R | net R | t(net) |
|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 541,340 | 45.1 | -0.0171 | 0.667 | -18.86 | -18.91 | 0.4952 | -0.5123 | -526.0 |
| EURUSD | H1 | 137,188 | 45.9 | -0.0106 | 0.651 | -6.03 | -6.04 | 0.2233 | -0.2339 | -131.7 |
| EURUSD | H4 | 34,227 | 47.9 | +0.0002 | 0.652 | +0.06 | +0.06 | 0.1055 | -0.1053 | -29.8 |
| EURUSD | D1 | 4,786 | 47.7 | -0.0045 | 0.639 | -0.49 | -0.49 | 0.0435 | -0.0480 | -5.2 |
| GBPUSD | M15 | 545,874 | 45.7 | -0.0136 | 0.671 | -14.94 | -14.99 | 0.4366 | -0.4502 | -472.7 |
| GBPUSD | H1 | 137,859 | 46.3 | -0.0107 | 0.655 | -6.09 | -6.08 | 0.1954 | -0.2062 | -116.3 |
| GBPUSD | H4 | 34,287 | 48.0 | +0.0031 | 0.657 | +0.87 | +0.87 | 0.0931 | -0.0900 | -25.4 |
| GBPUSD | D1 | 4,792 | 50.3 | +0.0057 | 0.631 | +0.62 | +0.62 | 0.0379 | -0.0322 | -3.5 |

## Table 3. In-sample (2003-2016) and hold-out (2017-2025)

| pair | horizon | IS n | IS gross | IS cost | IS net | OOS n | OOS gross | OOS cost | OOS net | OOS t |
|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 325,164 | -0.0191 | 0.4116 | -0.4307 | 216,176 | -0.0140 | 0.6210 | -0.6351 | -9.83 |
| EURUSD | H1 | 83,502 | -0.0098 | 0.1871 | -0.1969 | 53,686 | -0.0119 | 0.2795 | -0.2914 | -4.25 |
| EURUSD | H4 | 20,720 | +0.0030 | 0.0880 | -0.0850 | 13,507 | -0.0040 | 0.1323 | -0.1363 | -0.71 |
| EURUSD | D1 | 2,909 | -0.0124 | 0.0364 | -0.0488 | 1,877 | +0.0078 | 0.0545 | -0.0467 | +0.52 |
| GBPUSD | M15 | 329,017 | -0.0146 | 0.3870 | -0.4016 | 216,857 | -0.0120 | 0.5118 | -0.5239 | -8.49 |
| GBPUSD | H1 | 84,145 | -0.0129 | 0.1729 | -0.1857 | 53,714 | -0.0074 | 0.2308 | -0.2382 | -2.64 |
| GBPUSD | H4 | 20,779 | +0.0031 | 0.0821 | -0.0790 | 13,508 | +0.0030 | 0.1100 | -0.1070 | +0.53 |
| GBPUSD | D1 | 2,909 | +0.0133 | 0.0335 | -0.0202 | 1,883 | -0.0062 | 0.0447 | -0.0508 | -0.42 |

## Table 4. How the trades end

| pair | horizon | time exit % | stop % | target % |
|---|---|---|---|---|
| EURUSD | M15 | 85.1 | 12.7 | 2.2 |
| EURUSD | H1 | 85.3 | 12.3 | 2.4 |
| EURUSD | H4 | 85.2 | 12.7 | 2.0 |
| EURUSD | D1 | 87.2 | 11.9 | 0.8 |
| GBPUSD | M15 | 84.7 | 13.0 | 2.3 |
| GBPUSD | H1 | 85.0 | 12.7 | 2.4 |
| GBPUSD | H4 | 84.8 | 13.1 | 2.1 |
| GBPUSD | D1 | 87.2 | 11.9 | 0.9 |

## Table 5. The registered bar, scored

Bar: mean gross R > mean cost R on BOTH instruments (full sample), t(gross R) >= 2.0 on BOTH instruments (full sample), and mean net R > 0 on BOTH instruments (hold-out).

| horizon | gross>cost EURUSD | gross>cost GBPUSD | t>=2 EURUSD | t>=2 GBPUSD | OOS net>0 EURUSD | OOS net>0 GBPUSD | tradeable |
|---|---|---|---|---|---|---|---|
| M15 | no | no | no | no | no | no | no |
| H1 | no | no | no | no | no | no | no |
| H4 | no | no | no | no | no | no | no |
| D1 | no | no | no | no | no | no | no |
