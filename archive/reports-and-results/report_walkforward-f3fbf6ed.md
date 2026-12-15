# Walk-forward, S3 grid, symbols, third splits

8 Dec 2026. Follow-up to report_resolve.md. No recommendation.

## 0. Sharpe column rebuilt

Exit-booked daily series, per unit of notional, 2018-2026. The old column spread
each trade's P&L evenly over its hold, which conserves total return and
understates daily variance. The old figures are void.

| book | trades | per notional | vol | Sharpe |
| --- | --- | --- | --- | --- |
| S1 turtle20_10 | 449 | -7.19 | 5.96 | -1.21 |
| S2 turtle55_20 | 211 | 0.26 | 5.45 | 0.05 |
| S3 chandelier f0.0 | 341 | 15.07 | 19.01 | 0.79 |
| S3 chandelier f0.25 | 341 | 9.73 | 10.82 | 0.90 |
| S3 chandelier f0.5 | 341 | 7.29 | 9.69 | 0.75 |
| S3 ma5 f0.0 | 341 | 47.09 | 33.76 | 1.39 |
| S3 ma5 f0.25 | 341 | 36.50 | 20.37 | 1.79 |
| S3 ma5 f0.5 | 341 | 30.76 | 19.09 | 1.61 |
| S11 rsi2 | 110 | 2.91 | 25.41 | 0.11 |
| S13 tsmom | 332 | 57.80 | 283.49 | 0.20 |

## 1. The S3 number I sent at 09:11 was the forbidden construction

The preregistration (01_preregistration.md line 106, and analysis_S3.py line 54)
REJECTS a trade whose protective stop is closer than 0.25N. It does not floor the
risk. The reason is written in the code: a floor silently shrinks losses below 1R
and manufactures payoff.

The 9.73% per notional, halves 9.23/10.23, z 2.69 that I reported came from the
FLOORED book, 341 trades. Under the registered reject rule the same cell has 176
trades and earns -0.76% per notional, z -0.18.

| construction | trades | per notional | vol | Sharpe | H1 | H2 | z |
| floored 0.25N (not allowed) | 341 | 9.73 | 10.82 | 0.90 | 9.23 | 10.23 | 2.69 |
| reject below 0.25N (registered) | 176 | -0.76 | 12.25 | -0.06 | 0.81 | -2.33 | -0.18 |

The preregistration fixes two exit proxies and says count both: a 2N chandelier
trail, and the first daily close beyond the 5-day SMA. The exit decides the sign.

| exit, reject 0.25N | trades | per notional | Sharpe | H1 | H2 | z |
| chandelier 2N | 176 | -0.76 | -0.06 | 0.81 | -2.33 | -0.18 |
| first close beyond 5-SMA | 176 | 10.29 | 0.47 | 8.72 | 11.86 | 1.35 |

## 2. Walk-forward

Financing 1.5%/yr on gross notional inside the objective, gross normalised to 1.
A fit on the first half and applied to the second, B the reverse, C rolling refit
every 12 months on a trailing 36-month window with a one-month gap.

| subset | A | B | pooled | C rolling | C days |
| --- | --- | --- | --- | --- | --- |
| carry + IBS | 0.794 | 0.075 | 0.447 | 0.031 | 1080 |
| + S3 chandelier (reject) | 0.235 | 0.093 | 0.178 | -0.597 | 1058 |
| + S3 ma5 (reject) | 0.487 | 0.224 | 0.378 | -0.111 | 1058 |
| + S3 floored 0.25N | 0.813 | 0.559 | 0.684 | -0.338 | 1058 |
| + S3 chandelier + S13 | -0.587 | -0.336 | -0.475 | 0.380 | 808 |

S3 fails the stated test on both registered exits: it loses to the pair on A, on
the pooled halves and on the rolling curve. It wins only on B for the ma5 exit.

The pair's own rolling figure is 0.031, and the reason is visible in the refits:
the 2022 refit, trained on 2018-12 to 2021-11, shorts carry at -62% and loses
7.41% that year. The 2023-2026 refits all hold carry between +65% and +91% and
earn 5.53%, -1.76%, +1.46%, +2.86%. The max-Sharpe fit flips sign on its own
largest leg.

## 3. Parameter grid

80 cells: lookback 10/20/40/55, exit ma5 or chandelier 1.5/2.0/3.0 at ATR 20 or
40, stop threshold 0.10/0.25/0.50/1.00 as a reject. Per-notional min -25.66,
median 7.19, max 46.63. 58 of 80 clear the 1.5% screen; 38 of 80 clear it with
both halves positive.

The chosen cell across the threshold axis (lookback 20):

| threshold | chandelier 2N | H1 / H2 | ma5 | H1 / H2 |
| --- | --- | --- | --- | --- |
| 0.10 | 8.37 | 6.33 / 10.42 | 35.10 | 25.69 / 44.49 |
| 0.25 | -0.76 | 0.81 / -2.33 | 10.29 | 8.72 / 11.86 |
| 0.50 | -4.53 | -6.60 / -2.45 | 14.65 | -5.09 / 34.36 |
| 1.00 | 8.38 | 6.22 / 10.53 | 7.22 | -34.95 / 49.40 |

Across the lookback axis at 0.25 and the chandelier exit: L10 4.04, L20 -0.76,
L40 3.05, L55 0.83. At the ma5 exit: L10 14.66, L20 10.29, L40 7.06, L55 11.76.

The edge rises as the stop threshold falls. It is largest in the region the
preregistration excludes. One cell clears the project's |t| 4.2 bar: lookback 20,
ma5 exit, threshold 0.10, per notional 35.10, vol 22.5, z 4.75. That cell was
found by searching the grid, it sits in the tight-stop region where notional runs
several hundred percent of capital, and at 22.5% vol it is not runnable on a 10%
static floor without scaling.

## 4. Symbols

S3 trades EURUSD, GBPUSD, USDJPY, AUDUSD and XAUUSD. Four FX majors and gold.
All five sit inside the challenge universe of FX, metals and indices. No index
leg exists, so the book as tested is narrower than the universe but fully
runnable inside it. Trade counts on the registered reject basis: AUDUSD 51,
USDJPY 35, GBPUSD 33, XAUUSD 29, EURUSD 28.

## 5. Third splits and vol regimes

| split | chandelier | ma5 |
| --- | --- | --- |
| third 1 (2018-03 to 2020-11) | -3.87 | -5.25 |
| third 2 (2020-11 to 2023-07) | 4.16 | 20.95 |
| third 3 (2023-07 to 2026-03) | -2.58 | 15.18 |
| before 2020-03 | 0.81 | 2.90 |
| after 2020-03 | -1.26 | 12.64 |
| low vol tercile | -1.54 | 2.86 |
| mid vol tercile | 6.01 | 8.12 |
| high vol tercile | -8.28 | 30.56 |

The two halves of 9.23 and 10.23 that looked like the tightest split in the table
were the floored book. Under the registered rule the chandelier exit is negative
in two of three thirds and the ma5 exit is negative in the first and positive in
the last two. Neither is a structural edge across the sample.
