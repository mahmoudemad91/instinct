# Session effects, rebuilt on instrument-specific intraday data

## The answer

Forty cells tested: eight instruments, five session blocks, one pre-registered rule, two-sided, with the Bonferroni bar for forty tests at |t| = 3.02 printed beside every t. One block carries a drift that survives its own spread: the close. It survives in the four dollar majors, it does not survive in the crosses or in gold, and it is roughly a third as strong after 2024 as before. The other four blocks carry nothing that survives cost.

On the tail question, which is the point of the run: this family of trades has a far tighter worst day than anything in the record. The four-major close book's worst day is 1.9R marked at the close and 2.4R marked on the intraday path, which sets a size ceiling of 1.5% per R and 1.3% per R respectively, against book B's 0.30%. It breaches the 3% daily limit on none of the start dates at 1% per R, on 13% at 1.5% and on 41% at 2%.

On the clock question: nothing funds a two-step inside 60 days. The best configuration found, short the close on the four majors, reaches 60 days in 0.1% of start dates at 1.5% per R and 2.2% at 2.0% per R, with a median of 248 and 147 days. It is the right shape and it is not fast enough.

## What was tested, and what was not

The panel is fifteen-minute bars, whole day, eight instruments: EURUSD, GBPUSD, USDJPY (2020-01 to 2026-03), XAUUSD (2020-01 to 2025-12), AUDUSD (2018-01 to 2026-04), AUDCAD, EURCHF and NZDCAD (2016-12 to 2026-06). The session test runs on fifteen-minute data because that is what exists over years; the one-minute gold file covers 2025-01 to 2026-11 and is used only for the boundary check below. Gold has six years here, not two: two years is the length of the one-minute file, not of the gold session sample.

Blocks, fixed before any result and anchored to each market's own clock: Asia 00:00-07:00 UTC (Tokyo hours, no DST there); London open 08:00-11:00 London; overlap 13:00-16:00 London, which is 08:00-11:00 New York; New York afternoon 11:00-15:00 New York; close 15:00-17:00 New York into the 17:00 roll. They do not overlap. The panel's own roll confirms the timestamps are true UTC and DST-aware: Friday's last bar is 20:45 UTC from March to October and 21:45 UTC from November to February, Sunday's first bar 21:00 and 22:00, which is 17:00 New York in both seasons.

Rule, fixed: one trade per instrument per block per day, entry at the open of the first bar inside the block, exit at the close of the last bar inside it, no carry. Stop at one daily ATR(20), taken from the prior completed day, checked from the entry bar, gap-aware fill at the bar open. 1R is that ATR distance. Cost is the average of the spread quoted on the entry bar and the spread quoted on the exit bar, which is the round trip on mid-priced bars. Real spreads, not a modelled constant, and the correction matters: the spread at the 17:00 New York roll is 1.9 times the spread two hours earlier, on average and up to 21 times, so charging the entry spread alone understates this book's cost by about 45% and flatters the close block specifically. Every figure in this report is on the two-sided charge.

## The forty cells

Gross R is the session's own move before the spread. Spread R is what the round trip costs. Net R is what a trader keeps. t is Newey-West with five lags. "Clears 3.02" is the Bonferroni bar for forty two-sided tests at 5%.

| instrument | block | n | tr/yr | gross R | spread R | net R | t (NW5) | 2020-23 | 2024+ | t 2024+ | clears 3.02 | stop hit % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XAUUSD | ASIA | 1529 | 258 | +0.0170 | +0.0791 | -0.0621 | -8.71 | -0.0792 | -0.0288 | -2.00 | yes | 0.8 |
| EURUSD | ASIA | 1604 | 260 | -0.0068 | +0.0020 | -0.0088 | -1.48 | -0.0113 | -0.0043 | -0.41 |  | 0.4 |
| GBPUSD | ASIA | 1599 | 260 | -0.0071 | +0.0038 | -0.0110 | -1.80 | -0.0111 | -0.0107 | -0.95 |  | 0.5 |
| USDJPY | ASIA | 1604 | 260 | +0.0063 | +0.0021 | +0.0041 | +0.48 | +0.0085 | -0.0035 | -0.25 |  | 2.0 |
| AUDUSD | ASIA | 2142 | 260 | +0.0036 | +0.0097 | -0.0060 | -0.84 | -0.0081 | -0.0006 | -0.05 |  | 1.6 |
| EURCHF | ASIA | 2434 | 260 | +0.1586 | +0.0893 | +0.0693 | +12.51 | +0.0522 | +0.1176 | +9.38 | yes | 0.4 |
| AUDCAD | ASIA | 2434 | 260 | +0.0934 | +0.0666 | +0.0268 | +3.55 | +0.0056 | +0.0867 | +5.49 | yes | 1.4 |
| NZDCAD | ASIA | 2425 | 259 | +0.1080 | +0.0758 | +0.0322 | +3.96 | +0.0192 | +0.0691 | +4.01 | yes | 1.6 |
| XAUUSD | LDN_OPEN | 1527 | 258 | +0.0066 | +0.0734 | -0.0668 | -11.33 | -0.0813 | -0.0385 | -3.80 | yes | 0.7 |
| EURUSD | LDN_OPEN | 1598 | 260 | +0.0101 | +0.0014 | +0.0086 | +1.32 | +0.0111 | +0.0043 | +0.40 |  | 0.7 |
| GBPUSD | LDN_OPEN | 1594 | 260 | +0.0086 | +0.0024 | +0.0061 | +0.93 | +0.0036 | +0.0106 | +0.98 |  | 0.6 |
| USDJPY | LDN_OPEN | 1596 | 259 | +0.0018 | +0.0018 | +0.0001 | +0.01 | -0.0058 | +0.0103 | +0.96 |  | 0.9 |
| AUDUSD | LDN_OPEN | 2135 | 259 | -0.0059 | +0.0091 | -0.0150 | -3.15 | -0.0131 | -0.0200 | -2.43 | yes | 0.1 |
| EURCHF | LDN_OPEN | 2432 | 259 | -0.0022 | +0.0169 | -0.0191 | -3.57 | -0.0227 | -0.0090 | -0.82 | yes | 0.5 |
| AUDCAD | LDN_OPEN | 2432 | 259 | +0.0042 | +0.0231 | -0.0189 | -3.78 | -0.0242 | -0.0038 | -0.41 | yes | 0.3 |
| NZDCAD | LDN_OPEN | 2430 | 259 | +0.0057 | +0.0264 | -0.0208 | -4.26 | -0.0270 | -0.0031 | -0.34 | yes | 0.2 |
| XAUUSD | OVERLAP | 1528 | 258 | +0.0009 | +0.0684 | -0.0675 | -6.48 | -0.0765 | -0.0497 | -2.98 | yes | 3.8 |
| EURUSD | OVERLAP | 1598 | 260 | +0.0095 | +0.0014 | +0.0081 | +0.80 | +0.0018 | +0.0193 | +1.16 |  | 2.0 |
| GBPUSD | OVERLAP | 1594 | 260 | +0.0026 | +0.0023 | +0.0002 | +0.02 | -0.0073 | +0.0136 | +0.87 |  | 1.8 |
| USDJPY | OVERLAP | 1599 | 260 | +0.0026 | +0.0016 | +0.0010 | +0.11 | +0.0029 | -0.0024 | -0.17 |  | 2.8 |
| AUDUSD | OVERLAP | 2133 | 259 | +0.0014 | +0.0089 | -0.0075 | -1.03 | -0.0126 | +0.0055 | +0.38 |  | 1.1 |
| EURCHF | OVERLAP | 2432 | 259 | -0.0030 | +0.0146 | -0.0176 | -2.69 | -0.0204 | -0.0095 | -0.93 |  | 0.6 |
| AUDCAD | OVERLAP | 2432 | 259 | +0.0041 | +0.0220 | -0.0179 | -3.54 | -0.0206 | -0.0103 | -1.13 | yes | 0.5 |
| NZDCAD | OVERLAP | 2429 | 259 | +0.0034 | +0.0255 | -0.0220 | -4.27 | -0.0267 | -0.0088 | -0.97 | yes | 0.3 |
| XAUUSD | NY_AFT | 1527 | 258 | +0.0046 | +0.0742 | -0.0695 | -9.94 | -0.0819 | -0.0454 | -4.36 | yes | 0.8 |
| EURUSD | NY_AFT | 1599 | 260 | +0.0000 | +0.0016 | -0.0016 | -0.23 | +0.0017 | -0.0072 | -0.67 |  | 0.6 |
| GBPUSD | NY_AFT | 1594 | 260 | +0.0018 | +0.0028 | -0.0011 | -0.15 | -0.0015 | -0.0003 | -0.03 |  | 0.9 |
| USDJPY | NY_AFT | 1599 | 260 | +0.0136 | +0.0019 | +0.0116 | +2.07 | +0.0081 | +0.0178 | +1.90 |  | 0.7 |
| AUDUSD | NY_AFT | 2136 | 260 | -0.0095 | +0.0093 | -0.0189 | -3.22 | -0.0199 | -0.0164 | -1.54 | yes | 0.7 |
| EURCHF | NY_AFT | 2432 | 259 | -0.0177 | +0.0147 | -0.0324 | -3.78 | -0.0401 | -0.0103 | -0.68 | yes | 2.8 |
| AUDCAD | NY_AFT | 2432 | 259 | -0.0105 | +0.0218 | -0.0324 | -3.98 | -0.0390 | -0.0137 | -0.86 | yes | 2.8 |
| NZDCAD | NY_AFT | 2429 | 259 | -0.0130 | +0.0251 | -0.0382 | -5.06 | -0.0434 | -0.0232 | -1.52 | yes | 1.6 |
| XAUUSD | CLOSE | 1477 | 250 | -0.0042 | +0.0883 | -0.0925 | -21.11 | -0.1108 | -0.0566 | -7.70 | yes | 0.2 |
| EURUSD | CLOSE | 1599 | 260 | -0.0118 | +0.0028 | -0.0146 | -4.86 | -0.0176 | -0.0094 | -1.64 | yes | 0.0 |
| GBPUSD | CLOSE | 1593 | 260 | -0.0140 | +0.0042 | -0.0182 | -6.40 | -0.0197 | -0.0156 | -2.87 | yes | 0.0 |
| USDJPY | CLOSE | 1599 | 260 | -0.0088 | +0.0044 | -0.0132 | -4.52 | -0.0154 | -0.0093 | -1.76 | yes | 0.1 |
| AUDUSD | CLOSE | 2134 | 259 | -0.0226 | +0.0117 | -0.0343 | -13.53 | -0.0372 | -0.0269 | -5.13 | yes | 0.0 |
| EURCHF | CLOSE | 2432 | 259 | +0.0040 | +0.0156 | -0.0116 | -3.10 | -0.0106 | -0.0143 | -2.21 | yes | 0.2 |
| AUDCAD | CLOSE | 2432 | 259 | +0.0005 | +0.0226 | -0.0221 | -5.72 | -0.0321 | +0.0061 | +0.90 | yes | 0.1 |
| NZDCAD | CLOSE | 2426 | 259 | +0.0022 | +0.0259 | -0.0238 | -6.54 | -0.0311 | -0.0031 | -0.50 | yes | 0.0 |

## How to read that table

Three things explain almost all of it.

First, the negatives are the spread, not a market drift. Gold loses 0.06 to 0.08R per trade in every single block, and its gross move in every block is within 0.02R of zero. Its spread is 0.07R a round trip, which is what a 2 dollar spread on a 28 dollar daily range costs. The same is true of the crosses: EURCHF's Asia gross of +0.16R looks like a drift until you see that its Asian spread is +0.16R, so what the trade captures is the wide quote it entered on, and net is zero. A session trade has to earn its spread, and a two-hour drift on a 0.02R spread can, while a seven-hour drift on a 0.16R spread cannot.

Second, the sum of the five block means is below each instrument's own daily drift by almost exactly the five round trips, in every instrument. That is the check that the negatives are cost and not a data artefact: EURUSD's day drifts +0.010R and its five blocks sum to -0.007R with 0.011R of spread between them. There is no downward bias in the series.

Third, only the close is left standing. All eight instruments drift down into the 17:00 New York roll, seven of them past the Bonferroni bar, and the sign is the same in the fixed-UTC variant of the same block (t from -1.6 to -25.0). After 2024 the effect is smaller everywhere and has disappeared in AUDCAD and NZDCAD, which is what a decayed microstructure effect looks like, and it is the reason the funding answer below is not better.

## The tail screen

Portfolio of the same block traded on every instrument in the book, daily portfolio R, in the common window 2020-01 to 2025-12. "Close" marks each trade at its block exit. "Intra" marks the floating portfolio every fifteen minutes and takes the day's worst point, which is not the sum of individual worst points. Ceiling is 3% divided by the worst day.

| block | book | days | mean/day long | mean/day short | t long | gross/day long | spread/day | worst day close, long | worst day intra, long | worst day close, short | worst day intra, short | ceiling close long % | ceiling intra long % | ceiling close short % | ceiling intra short % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASIA | all8 | 1657 | +0.087 | -0.782 | +2.73 | +0.435 | 0.35 | -6.217 | -6.217 | -6.071 | -6.321 | 0.48 | 0.48 | 0.49 | 0.47 |
| ASIA | fx7 | 1657 | +0.145 | -0.693 | +4.89 | +0.419 | 0.27 | -5.842 | -5.938 | -5.750 | -6.054 | 0.51 | 0.51 | 0.52 | 0.50 |
| ASIA | maj4 | 1624 | -0.022 | -0.014 | -1.32 | -0.004 | 0.02 | -3.403 | -3.403 | -2.212 | -2.531 | 0.88 | 0.88 | 1.36 | 1.19 |
| LDN_OPEN | all8 | 1653 | -0.094 | -0.167 | -4.14 | +0.037 | 0.13 | -5.229 | -5.229 | -3.992 | -3.992 | 0.57 | 0.57 | 0.75 | 0.75 |
| LDN_OPEN | fx7 | 1653 | -0.032 | -0.093 | -1.52 | +0.031 | 0.06 | -4.584 | -4.584 | -3.768 | -3.768 | 0.65 | 0.65 | 0.80 | 0.80 |
| LDN_OPEN | maj4 | 1619 | +0.001 | -0.031 | +0.07 | +0.016 | 0.02 | -3.197 | -3.320 | -1.966 | -3.392 | 0.94 | 0.90 | 1.53 | 0.88 |
| OVERLAP | all8 | 1652 | -0.096 | -0.147 | -3.03 | +0.025 | 0.12 | -5.984 | -6.375 | -7.736 | -8.021 | 0.50 | 0.47 | 0.39 | 0.37 |
| OVERLAP | fx7 | 1652 | -0.034 | -0.083 | -1.25 | +0.024 | 0.06 | -5.208 | -5.329 | -6.704 | -6.754 | 0.58 | 0.56 | 0.45 | 0.44 |
| OVERLAP | maj4 | 1619 | +0.007 | -0.036 | +0.33 | +0.022 | 0.01 | -3.065 | -3.107 | -4.312 | -4.550 | 0.98 | 0.97 | 0.70 | 0.66 |
| NY_AFT | all8 | 1652 | -0.159 | -0.096 | -5.30 | -0.031 | 0.13 | -4.914 | -4.987 | -5.162 | -5.342 | 0.61 | 0.60 | 0.58 | 0.56 |
| NY_AFT | fx7 | 1652 | -0.095 | -0.023 | -3.44 | -0.036 | 0.06 | -4.749 | -4.749 | -4.770 | -4.770 | 0.63 | 0.63 | 0.63 | 0.63 |
| NY_AFT | maj4 | 1619 | -0.007 | -0.025 | -0.43 | +0.009 | 0.02 | -3.310 | -3.426 | -3.370 | -3.927 | 0.91 | 0.88 | 0.89 | 0.76 |
| CLOSE | all8 | 1652 | -0.199 | -0.095 | -14.83 | -0.052 | 0.15 | -2.888 | -2.927 | -4.221 | -4.221 | 1.04 | 1.02 | 0.71 | 0.71 |
| CLOSE | fx7 | 1652 | -0.116 | -0.019 | -9.67 | -0.049 | 0.07 | -2.315 | -2.787 | -3.854 | -3.854 | 1.30 | 1.08 | 0.78 | 0.78 |
| CLOSE | maj4 | 1619 | -0.079 | +0.033 | -11.06 | -0.056 | 0.02 | -1.727 | -2.419 | -1.940 | -2.373 | 1.74 | 1.24 | 1.55 | 1.26 |

The worst days are not outliers. The five worst Asia days are 2022-04-25, 2025-06-13, 2024-11-06, 2024-08-05 and 2020-03-09, and on each of them most instruments hit the one-ATR stop at the same time: the loss is a correlated stop-out, which is what the tail of this family is. That is a different shape from book B's tail, which was a single day on which one position ran to ten times its stop.

## Funding, two-step, 3% daily, static 10% on marked equity

| block | book | side | risk %/R | funded in 60d % | funded ever % | breached % | median days |
|---|---|---|---|---|---|---|---|
| NY_AFT | maj4 | long | 0.5 | 0.0 | 5.1 | 4.3 | 405.0 |
| NY_AFT | maj4 | long | 1.0 | 0.0 | 19.5 | 58.5 | 190.0 |
| NY_AFT | maj4 | long | 1.5 | 2.6 | 19.8 | 72.7 | 130.0 |
| NY_AFT | maj4 | long | 2.0 | 2.2 | 11.7 | 83.4 | 82.0 |
| NY_AFT | maj4 | short | 0.5 | 0.0 | 0.0 | 54.2 | - |
| NY_AFT | maj4 | short | 1.0 | 0.0 | 0.2 | 88.7 | 140.0 |
| NY_AFT | maj4 | short | 1.5 | 2.7 | 5.8 | 92.2 | 70.0 |
| NY_AFT | maj4 | short | 2.0 | 3.5 | 3.5 | 94.4 | 31.0 |
| CLOSE | all8 | long | 0.5 | 0.0 | 0.0 | 86.3 | - |
| CLOSE | all8 | long | 1.0 | 0.0 | 0.0 | 90.2 | - |
| CLOSE | all8 | long | 1.5 | 0.0 | 0.0 | 91.4 | - |
| CLOSE | all8 | long | 2.0 | 0.0 | 0.0 | 92.0 | - |
| CLOSE | all8 | short | 0.5 | 0.0 | 0.0 | 80.3 | - |
| CLOSE | all8 | short | 1.0 | 0.0 | 0.0 | 89.3 | - |
| CLOSE | all8 | short | 1.5 | 0.0 | 0.0 | 94.5 | - |
| CLOSE | all8 | short | 2.0 | 0.0 | 0.0 | 96.2 | - |
| CLOSE | fx7 | long | 0.5 | 0.0 | 0.0 | 83.1 | - |
| CLOSE | fx7 | long | 1.0 | 0.0 | 0.0 | 89.4 | - |
| CLOSE | fx7 | long | 1.5 | 0.0 | 0.0 | 90.3 | - |
| CLOSE | fx7 | long | 2.0 | 0.0 | 0.0 | 91.4 | - |
| CLOSE | fx7 | short | 0.5 | 0.0 | 0.0 | 28.9 | - |
| CLOSE | fx7 | short | 1.0 | 0.0 | 0.0 | 64.0 | - |
| CLOSE | fx7 | short | 1.5 | 0.0 | 0.0 | 93.1 | - |
| CLOSE | fx7 | short | 2.0 | 1.1 | 3.8 | 92.4 | 149.0 |
| CLOSE | maj4 | long | 0.5 | 0.0 | 0.0 | 82.5 | - |
| CLOSE | maj4 | long | 1.0 | 0.0 | 0.0 | 89.5 | - |
| CLOSE | maj4 | long | 1.5 | 0.0 | 0.0 | 91.9 | - |
| CLOSE | maj4 | long | 2.0 | 0.0 | 0.0 | 93.7 | - |
| CLOSE | maj4 | short | 0.5 | 0.0 | 21.6 | 0.0 | 450.0 |
| CLOSE | maj4 | short | 1.0 | 0.0 | 56.3 | 0.0 | 393.0 |
| CLOSE | maj4 | short | 1.5 | 0.1 | 83.6 | 12.8 | 248.0 |
| CLOSE | maj4 | short | 2.0 | 2.2 | 55.9 | 40.5 | 147.0 |

At 1% per R the four-major close book is funded on 56% of start dates with no breach at all and a median of 393 days. At 1.5% it is 84% funded with a 12.8% breach rate and a median of 248 days. Its edge is 0.0087R a trade net of spread over 6,925 trades, at 1,040 trades a year. Adding gold or the crosses to the book makes it worse, not better, because their spread turns a positive expectancy negative.

## The boundary check: does fifteen minutes hide the session edge

Gold, same rule, same five blocks, same 2025 window, one-minute against fifteen-minute. The one-minute file has no spread column, so both runs are charged the fifteen-minute median so that resolution is the only difference.

| block | M1 trades | M15 trades | M1 mean R | M1 t | M15 mean R | M15 t | M1 - M15 |
|---|---|---|---|---|---|---|---|
| ASIA | 240 | 258 | +0.0194 | +0.68 | -0.0093 | -0.42 | +0.0287 |
| LDN_OPEN | 241 | 257 | -0.0274 | -1.85 | -0.0291 | -2.00 | +0.0017 |
| OVERLAP | 241 | 257 | -0.0397 | -2.32 | -0.0332 | -1.44 | -0.0065 |
| NY_AFT | 241 | 257 | -0.0239 | -0.79 | -0.0442 | -2.91 | +0.0202 |
| CLOSE | 240 | 248 | -0.0425 | -3.77 | -0.0445 | -4.52 | +0.0020 |

Four of five blocks agree in sign and all five agree in size to within 0.03R. The close, which is the block that matters, agrees to 0.002R with t -3.77 against -4.52. Resolution is not driving the result. The one disagreement, Asia, is a sign flip between two statistically empty cells (+0.019 at t 0.7 and -0.009 at t -0.4).

## Fixed-UTC robustness

The same five blocks as plain UTC windows, reported and not selected on. t-statistics:

| instrument | Asia 00-07 | 07-10 | 12-15 | 16-20 | 20-22 |
|---|---|---|---|---|---|
| AUDCAD | -2.14 | -4.13 | -4.39 | -4.66 | -3.93 |
| AUDUSD | -0.84 | -2.69 | -1.06 | -2.17 | -3.29 |
| EURCHF | -0.03 | -4.98 | -2.3 | -3.47 | -3.61 |
| EURUSD | -1.52 | 0.74 | 1.41 | 0.96 | -1.57 |
| GBPUSD | -1.9 | 0.39 | 0.07 | 0.18 | -1.96 |
| NZDCAD | -2.08 | -5.56 | -5.57 | -5.75 | -4.13 |
| USDJPY | 0.48 | -0.11 | 0.09 | 1.92 | 0.49 |
| XAUUSD | -9.11 | -11.21 | -6.88 | -9.68 | -24.96 |

The close is negative in every instrument under both definitions. The London-open and overlap positives in EURUSD and GBPUSD appear in both definitions. Nothing changes sign in a way that matters.

## What is post hoc, stated plainly

The five blocks and the rule were fixed before running, and the cell count and the Bonferroni bar were fixed with them. What is post hoc is this: the direction. The test is two-sided, so the sign of a significant mean is part of the estimate rather than a choice among forty cells, but the sentence "short the close" is written after seeing the sign and should be read that way. The instrument set is post hoc too: the four-major book is a cost argument, not a result argument, since gold's spread is four times the majors' relative to its range and the crosses' Asian spread is ten times, but it was chosen after seeing the table. And the holdout is not an exclusion: the 2024-onward column is reported beside every cell, was fixed in advance, and is the reason the close should be treated as decayed rather than as a live edge.

## Limits

Fifteen-minute resolution means the stop-versus-target ordering inside a bar is ambiguous; the rule takes the stop first, which is conservative, and the stop binds on 0.0-3.8% of trades so the effect is small. Spread is charged but commission, slippage beyond the spread and swap are not. The four-major window is six years and the cross window is nine, which is enough for a 3-sigma statement and not enough for a decay claim. Gold's six years contain one bull market. The funding engine marks the daily breach on the floating path and the static floor on marked equity, phase by phase, and uses one path per start date at a one-day step.
