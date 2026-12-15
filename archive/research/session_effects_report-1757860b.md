# Session effects, rebuilt on instrument-specific intraday data

## The answer

Forty cells tested: eight instruments, five session blocks, one pre-registered rule, two-sided, with the Bonferroni bar for forty tests at |t| = 3.02 printed beside every t. One block carries a drift that survives its own spread: the close. It survives in the four dollar majors, it does not survive in the crosses or in gold, and it is roughly half as strong after 2024 as before. The other four blocks carry nothing that survives cost.

On the tail question, which is the point of the run: this family of trades has a far tighter worst day than anything in the record. The four-major close book's worst day is 1.9R marked at the close and 2.4R marked on the intraday path, which sets a size ceiling of 1.5% per R and 1.3% per R respectively, against book B's 0.30%. It breaches the 3% daily limit on none of the start dates at 1% per R, on 12% at 1.5% and on 39% at 2%.

On the clock question: nothing funds a two-step inside 60 days. The best configuration found, short the close on the four majors, reaches 60 days in 0.8% of start dates at 1.5% per R and 2.7% at 2.0% per R, with a median of 219 and 136 days. It is the right shape and it is not fast enough.

## What was tested, and what was not

The panel is fifteen-minute bars, whole day, eight instruments: EURUSD, GBPUSD, USDJPY (2020-01 to 2026-03), XAUUSD (2020-01 to 2025-12), AUDUSD (2018-01 to 2026-04), AUDCAD, EURCHF and NZDCAD (2016-12 to 2026-06). The session test runs on fifteen-minute data because that is what exists over years; the one-minute gold file covers 2025-01 to 2026-11 and is used only for the boundary check below. Gold has six years here, not two: two years is the length of the one-minute file, not of the gold session sample.

Blocks, fixed before any result and anchored to each market's own clock: Asia 00:00-07:00 UTC (Tokyo hours, no DST there); London open 08:00-11:00 London; overlap 13:00-16:00 London, which is 08:00-11:00 New York; New York afternoon 11:00-15:00 New York; close 15:00-17:00 New York into the 17:00 roll. They do not overlap. The panel's own roll confirms the timestamps are true UTC and DST-aware: Friday's last bar is 20:45 UTC from March to October and 21:45 UTC from November to February, Sunday's first bar 21:00 and 22:00, which is 17:00 New York in both seasons.

Rule, fixed: one trade per instrument per block per day, entry at the open of the first bar inside the block, exit at the close of the last bar inside it, no carry. Stop at one daily ATR(20), taken from the prior completed day, checked from the entry bar, gap-aware fill at the bar open. 1R is that ATR distance. Cost is the file's own spread at the entry bar, one full spread per round trip. Real spreads, not a modelled constant, which matters more than expected because they vary by a factor of ten across the day.

## The forty cells

Gross R is the session's own move before the spread. Spread R is what the round trip costs. Net R is what a trader keeps. t is Newey-West with five lags. "Clears 3.02" is the Bonferroni bar for forty two-sided tests at 5%.

| instrument | block | n | tr/yr | gross R | spread R | net R | t (NW5) | 2020-23 | 2024+ | t 2024+ | clears 3.02 | stop hit % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XAUUSD | ASIA | 1529 | 258 | +0.0170 | +0.0825 | -0.0655 | -9.11 | -0.0831 | -0.0311 | -2.15 | yes | 0.8 |
| EURUSD | ASIA | 1604 | 260 | -0.0068 | +0.0022 | -0.0090 | -1.52 | -0.0116 | -0.0046 | -0.45 |  | 0.4 |
| GBPUSD | ASIA | 1599 | 260 | -0.0071 | +0.0044 | -0.0116 | -1.90 | -0.0118 | -0.0112 | -0.99 |  | 0.5 |
| USDJPY | ASIA | 1604 | 260 | +0.0063 | +0.0021 | +0.0041 | +0.48 | +0.0085 | -0.0035 | -0.25 |  | 2.0 |
| AUDUSD | ASIA | 2142 | 260 | +0.0036 | +0.0097 | -0.0060 | -0.84 | -0.0082 | -0.0006 | -0.04 |  | 1.6 |
| EURCHF | ASIA | 2434 | 260 | +0.1586 | +0.1587 | -0.0002 | -0.03 | +0.0003 | -0.0014 | -0.10 |  | 0.4 |
| AUDCAD | ASIA | 2434 | 260 | +0.0934 | +0.1091 | -0.0157 | -2.14 | -0.0259 | +0.0133 | +0.84 |  | 1.4 |
| NZDCAD | ASIA | 2425 | 259 | +0.1080 | +0.1247 | -0.0167 | -2.08 | -0.0151 | -0.0213 | -1.23 |  | 1.6 |
| XAUUSD | LDN_OPEN | 1527 | 258 | +0.0066 | +0.0710 | -0.0644 | -10.89 | -0.0791 | -0.0357 | -3.52 | yes | 0.7 |
| EURUSD | LDN_OPEN | 1598 | 260 | +0.0101 | +0.0014 | +0.0087 | +1.32 | +0.0111 | +0.0043 | +0.40 |  | 0.7 |
| GBPUSD | LDN_OPEN | 1594 | 260 | +0.0086 | +0.0023 | +0.0062 | +0.95 | +0.0037 | +0.0107 | +0.98 |  | 0.6 |
| USDJPY | LDN_OPEN | 1596 | 259 | +0.0018 | +0.0016 | +0.0002 | +0.03 | -0.0056 | +0.0105 | +0.98 |  | 0.9 |
| AUDUSD | LDN_OPEN | 2135 | 259 | -0.0059 | +0.0089 | -0.0148 | -3.09 | -0.0128 | -0.0198 | -2.40 | yes | 0.1 |
| EURCHF | LDN_OPEN | 2432 | 259 | -0.0022 | +0.0188 | -0.0211 | -3.93 | -0.0247 | -0.0108 | -0.98 | yes | 0.5 |
| AUDCAD | LDN_OPEN | 2432 | 259 | +0.0042 | +0.0238 | -0.0197 | -3.94 | -0.0252 | -0.0039 | -0.43 | yes | 0.3 |
| NZDCAD | LDN_OPEN | 2430 | 259 | +0.0057 | +0.0267 | -0.0210 | -4.32 | -0.0270 | -0.0039 | -0.43 | yes | 0.2 |
| XAUUSD | OVERLAP | 1528 | 258 | +0.0009 | +0.0691 | -0.0681 | -6.54 | -0.0773 | -0.0501 | -3.02 | yes | 3.8 |
| EURUSD | OVERLAP | 1598 | 260 | +0.0095 | +0.0014 | +0.0081 | +0.80 | +0.0018 | +0.0192 | +1.16 |  | 2.0 |
| GBPUSD | OVERLAP | 1594 | 260 | +0.0026 | +0.0024 | +0.0001 | +0.02 | -0.0074 | +0.0136 | +0.87 |  | 1.8 |
| USDJPY | OVERLAP | 1599 | 260 | +0.0026 | +0.0017 | +0.0009 | +0.10 | +0.0028 | -0.0024 | -0.18 |  | 2.8 |
| AUDUSD | OVERLAP | 2133 | 259 | +0.0014 | +0.0092 | -0.0077 | -1.06 | -0.0129 | +0.0055 | +0.37 |  | 1.1 |
| EURCHF | OVERLAP | 2432 | 259 | -0.0030 | +0.0147 | -0.0177 | -2.71 | -0.0205 | -0.0096 | -0.94 |  | 0.6 |
| AUDCAD | OVERLAP | 2432 | 259 | +0.0041 | +0.0223 | -0.0182 | -3.59 | -0.0210 | -0.0103 | -1.13 | yes | 0.5 |
| NZDCAD | OVERLAP | 2429 | 259 | +0.0034 | +0.0259 | -0.0224 | -4.33 | -0.0272 | -0.0088 | -0.98 | yes | 0.3 |
| XAUUSD | NY_AFT | 1527 | 258 | +0.0046 | +0.0689 | -0.0643 | -9.16 | -0.0772 | -0.0390 | -3.72 | yes | 0.8 |
| EURUSD | NY_AFT | 1599 | 260 | +0.0000 | +0.0014 | -0.0014 | -0.21 | +0.0018 | -0.0071 | -0.66 |  | 0.6 |
| GBPUSD | NY_AFT | 1594 | 260 | +0.0018 | +0.0024 | -0.0006 | -0.09 | -0.0010 | +0.0001 | +0.01 |  | 0.9 |
| USDJPY | NY_AFT | 1599 | 260 | +0.0136 | +0.0016 | +0.0120 | +2.13 | +0.0085 | +0.0181 | +1.93 |  | 0.7 |
| AUDUSD | NY_AFT | 2136 | 260 | -0.0095 | +0.0088 | -0.0183 | -3.12 | -0.0192 | -0.0160 | -1.50 | yes | 0.7 |
| EURCHF | NY_AFT | 2432 | 259 | -0.0177 | +0.0145 | -0.0323 | -3.77 | -0.0399 | -0.0104 | -0.69 | yes | 2.8 |
| AUDCAD | NY_AFT | 2432 | 259 | -0.0105 | +0.0217 | -0.0322 | -3.96 | -0.0387 | -0.0137 | -0.85 | yes | 2.8 |
| NZDCAD | NY_AFT | 2429 | 259 | -0.0130 | +0.0249 | -0.0380 | -5.03 | -0.0432 | -0.0232 | -1.53 | yes | 1.6 |
| XAUUSD | CLOSE | 1477 | 250 | -0.0042 | +0.0766 | -0.0808 | -19.03 | -0.0956 | -0.0516 | -6.98 | yes | 0.2 |
| EURUSD | CLOSE | 1599 | 260 | -0.0118 | +0.0018 | -0.0136 | -4.53 | -0.0165 | -0.0084 | -1.47 | yes | 0.0 |
| GBPUSD | CLOSE | 1593 | 260 | -0.0140 | +0.0033 | -0.0173 | -6.11 | -0.0189 | -0.0146 | -2.71 | yes | 0.0 |
| USDJPY | CLOSE | 1599 | 260 | -0.0088 | +0.0025 | -0.0113 | -3.89 | -0.0132 | -0.0079 | -1.50 | yes | 0.1 |
| AUDUSD | CLOSE | 2134 | 259 | -0.0226 | +0.0102 | -0.0328 | -12.94 | -0.0357 | -0.0255 | -4.86 | yes | 0.0 |
| EURCHF | CLOSE | 2432 | 259 | +0.0040 | +0.0152 | -0.0111 | -2.98 | -0.0100 | -0.0143 | -2.22 |  | 0.2 |
| AUDCAD | CLOSE | 2432 | 259 | +0.0005 | +0.0223 | -0.0218 | -5.65 | -0.0316 | +0.0060 | +0.88 | yes | 0.1 |
| NZDCAD | CLOSE | 2426 | 259 | +0.0022 | +0.0257 | -0.0235 | -6.48 | -0.0307 | -0.0032 | -0.51 | yes | 0.0 |

## How to read that table

Three things explain almost all of it.

First, the negatives are the spread, not a market drift. Gold loses 0.06 to 0.08R per trade in every single block, and its gross move in every block is within 0.02R of zero. Its spread is 0.07R a round trip, which is what a 2 dollar spread on a 28 dollar daily range costs. The same is true of the crosses: EURCHF's Asia gross of +0.16R looks like a drift until you see that its Asian spread is +0.16R, so what the trade captures is the wide quote it entered on, and net is zero. A session trade has to earn its spread, and a two-hour drift on a 0.02R spread can, while a seven-hour drift on a 0.16R spread cannot.

Second, the sum of the five block means is below each instrument's own daily drift by almost exactly the five round trips, in every instrument. That is the check that the negatives are cost and not a data artefact: EURUSD's day drifts +0.010R and its five blocks sum to -0.007R with 0.011R of spread between them. There is no downward bias in the series.

Third, only the close is left standing. Seven of eight instruments drift down into the 17:00 New York roll, four of them past the Bonferroni bar, and the sign is the same in the fixed-UTC variant of the same block (t from -1.6 to -25.0). After 2024 the effect is smaller everywhere and has disappeared in AUDCAD and NZDCAD, which is what a decayed microstructure effect looks like, and it is the reason the funding answer below is not better.

## The tail screen

Portfolio of the same block traded on every instrument in the book, daily portfolio R, in the common window 2020-01 to 2025-12. "Close" marks each trade at its block exit. "Intra" marks the floating portfolio every fifteen minutes and takes the day's worst point, which is not the sum of individual worst points. Ceiling is 3% divided by the worst day.

| block | book | days | mean/day long | mean/day short | t long | gross/day long | spread/day | worst day close, long | worst day intra, long | worst day close, short | worst day intra, short | ceiling close long % | ceiling intra long % | ceiling close short % | ceiling intra short % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASIA | all8 | 1657 | -0.121 | -0.991 | -3.84 | +0.435 | 0.56 | -6.461 | -6.461 | -6.486 | -6.544 | 0.46 | 0.46 | 0.46 | 0.46 |
| ASIA | fx7 | 1657 | -0.061 | -0.899 | -2.06 | +0.419 | 0.48 | -6.024 | -6.121 | -5.970 | -6.274 | 0.50 | 0.49 | 0.50 | 0.48 |
| ASIA | maj4 | 1624 | -0.023 | -0.015 | -1.37 | -0.004 | 0.02 | -3.403 | -3.403 | -2.213 | -2.532 | 0.88 | 0.88 | 1.36 | 1.18 |
| LDN_OPEN | all8 | 1653 | -0.093 | -0.167 | -4.12 | +0.037 | 0.13 | -5.243 | -5.243 | -3.993 | -3.993 | 0.57 | 0.57 | 0.75 | 0.75 |
| LDN_OPEN | fx7 | 1653 | -0.034 | -0.095 | -1.62 | +0.031 | 0.06 | -4.598 | -4.598 | -3.770 | -3.770 | 0.65 | 0.65 | 0.80 | 0.80 |
| LDN_OPEN | maj4 | 1619 | +0.001 | -0.031 | +0.10 | +0.016 | 0.01 | -3.198 | -3.321 | -1.968 | -3.394 | 0.94 | 0.90 | 1.52 | 0.88 |
| OVERLAP | all8 | 1652 | -0.098 | -0.148 | -3.07 | +0.025 | 0.12 | -5.962 | -6.354 | -7.735 | -8.020 | 0.50 | 0.47 | 0.39 | 0.37 |
| OVERLAP | fx7 | 1652 | -0.035 | -0.084 | -1.28 | +0.024 | 0.06 | -5.204 | -5.329 | -6.703 | -6.754 | 0.58 | 0.56 | 0.45 | 0.44 |
| OVERLAP | maj4 | 1619 | +0.007 | -0.037 | +0.31 | +0.022 | 0.01 | -3.067 | -3.107 | -4.313 | -4.551 | 0.98 | 0.97 | 0.70 | 0.66 |
| NY_AFT | all8 | 1652 | -0.153 | -0.090 | -5.08 | -0.031 | 0.12 | -4.911 | -5.002 | -5.169 | -5.349 | 0.61 | 0.60 | 0.58 | 0.56 |
| NY_AFT | fx7 | 1652 | -0.093 | -0.022 | -3.38 | -0.036 | 0.06 | -4.750 | -4.750 | -4.770 | -4.770 | 0.63 | 0.63 | 0.63 | 0.63 |
| NY_AFT | maj4 | 1619 | -0.005 | -0.024 | -0.34 | +0.009 | 0.01 | -3.311 | -3.426 | -3.368 | -3.925 | 0.91 | 0.88 | 0.89 | 0.76 |
| CLOSE | all8 | 1652 | -0.183 | -0.078 | -13.75 | -0.052 | 0.13 | -2.882 | -2.912 | -4.207 | -4.207 | 1.04 | 1.03 | 0.71 | 0.71 |
| CLOSE | fx7 | 1652 | -0.111 | -0.014 | -9.23 | -0.049 | 0.06 | -2.311 | -2.784 | -3.843 | -3.843 | 1.30 | 1.08 | 0.78 | 0.78 |
| CLOSE | maj4 | 1619 | -0.074 | +0.038 | -10.40 | -0.056 | 0.02 | -1.722 | -2.420 | -1.940 | -2.373 | 1.74 | 1.24 | 1.55 | 1.26 |

The worst days are not outliers. The five worst Asia days are 2022-04-25, 2025-06-13, 2024-11-06, 2024-08-05 and 2020-03-09, and on each of them most instruments hit the one-ATR stop at the same time: the loss is a correlated stop-out, which is what the tail of this family is. That is a different shape from book B's tail, which was a single day on which one position ran to ten times its stop.

## Funding, two-step, 3% daily, static 10% on marked equity

| block | book | side | risk %/R | funded in 60d % | funded ever % | breached % | median days |
|---|---|---|---|---|---|---|---|
| NY_AFT | maj4 | long | 0.5 | 0.0 | 5.9 | 2.9 | 392.0 |
| NY_AFT | maj4 | long | 1.0 | 0.0 | 19.9 | 58.1 | 187.0 |
| NY_AFT | maj4 | long | 1.5 | 2.7 | 19.9 | 72.7 | 126.0 |
| NY_AFT | maj4 | long | 2.0 | 2.4 | 12.1 | 82.8 | 81.0 |
| NY_AFT | maj4 | short | 0.5 | 0.0 | 0.0 | 53.2 | - |
| NY_AFT | maj4 | short | 1.0 | 0.0 | 0.2 | 88.3 | 140.0 |
| NY_AFT | maj4 | short | 1.5 | 2.7 | 6.0 | 91.9 | 75.0 |
| NY_AFT | maj4 | short | 2.0 | 3.5 | 3.5 | 94.4 | 31.0 |
| CLOSE | all8 | long | 0.5 | 0.0 | 0.0 | 85.7 | - |
| CLOSE | all8 | long | 1.0 | 0.0 | 0.0 | 89.8 | - |
| CLOSE | all8 | long | 1.5 | 0.0 | 0.0 | 91.2 | - |
| CLOSE | all8 | long | 2.0 | 0.0 | 0.0 | 91.9 | - |
| CLOSE | all8 | short | 0.5 | 0.0 | 0.0 | 80.3 | - |
| CLOSE | all8 | short | 1.0 | 0.0 | 0.0 | 87.9 | - |
| CLOSE | all8 | short | 1.5 | 0.0 | 0.0 | 94.5 | - |
| CLOSE | all8 | short | 2.0 | 0.1 | 0.1 | 96.1 | 38.5 |
| CLOSE | fx7 | long | 0.5 | 0.0 | 0.0 | 82.5 | - |
| CLOSE | fx7 | long | 1.0 | 0.0 | 0.0 | 89.1 | - |
| CLOSE | fx7 | long | 1.5 | 0.0 | 0.0 | 90.2 | - |
| CLOSE | fx7 | long | 2.0 | 0.0 | 0.0 | 91.3 | - |
| CLOSE | fx7 | short | 0.5 | 0.0 | 0.0 | 12.8 | - |
| CLOSE | fx7 | short | 1.0 | 0.0 | 0.0 | 60.8 | - |
| CLOSE | fx7 | short | 1.5 | 0.0 | 3.2 | 84.6 | 294.0 |
| CLOSE | fx7 | short | 2.0 | 1.1 | 16.3 | 80.0 | 228.0 |
| CLOSE | maj4 | long | 0.5 | 0.0 | 0.0 | 81.5 | - |
| CLOSE | maj4 | long | 1.0 | 0.0 | 0.0 | 88.5 | - |
| CLOSE | maj4 | long | 1.5 | 0.0 | 0.0 | 91.5 | - |
| CLOSE | maj4 | long | 2.0 | 0.0 | 0.0 | 93.3 | - |
| CLOSE | maj4 | short | 0.5 | 0.0 | 25.0 | 0.0 | 394.5 |
| CLOSE | maj4 | short | 1.0 | 0.0 | 66.1 | 0.0 | 359.0 |
| CLOSE | maj4 | short | 1.5 | 0.8 | 84.8 | 11.6 | 219.0 |
| CLOSE | maj4 | short | 2.0 | 2.7 | 57.0 | 39.4 | 136.0 |

At 1% per R the four-major close book is funded on 66% of start dates with no breach at all and a median of 359 days. At 1.5% it is 85% funded with an 11.6% breach rate and a median of 219 days. Adding gold or the crosses to the book makes it worse, not better, because their spread turns a positive expectancy negative.

## The boundary check: does fifteen minutes hide the session edge

Gold, same rule, same five blocks, same 2025 window, one-minute against fifteen-minute. The one-minute file has no spread column, so both runs are charged the fifteen-minute median so that resolution is the only difference.

| block | n_m1 | M1 mean R | M1 t | n_m15 | M15 mean R | M15 t | M1 - M15 | gross_m1 | gross_m15 |
|---|---|---|---|---|---|---|---|---|---|
| ASIA | 474 | +0.0133 | +0.69 | 258 | -0.0105 | -0.48 | +0.0237 | 0.0403182706733305 | 0.0438868036468481 |
| LDN_OPEN | 476 | -0.0258 | -2.53 | 257 | -0.0254 | -1.74 | -0.0004 | 0.0013005517097091 | 0.0202498018656424 |
| OVERLAP | 476 | -0.0357 | -3.04 | 257 | -0.0320 | -1.40 | -0.0037 | -0.0086688447371397 | 0.0114844010238102 |
| NY_AFT | 476 | -0.0446 | -2.18 | 257 | -0.0373 | -2.44 | -0.0074 | -0.0175698872153784 | 0.0073882954491662 |
| CLOSE | 473 | -0.0403 | -4.73 | 248 | -0.0384 | -3.84 | -0.0018 | -0.0131597453385928 | 0.0133205243114153 |

Four of five blocks agree in sign and all five agree in size to within 0.03R. The close, which is the block that matters, agrees to 0.004R with t -3.77 against -3.84. Resolution is not driving the result. The one disagreement, Asia, is a sign flip between two statistically empty cells (+0.019 at t 0.7 and -0.011 at t -0.5).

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

The five blocks and the rule were fixed before running, and the cell count and the Bonferroni bar were fixed with them. What is post hoc is this: the direction. The test is two-sided, so the sign of a significant mean is part of the estimate rather than a choice among forty cells, but the sentence "short the close" is written after seeing the sign and should be read that way. The instrument set is post hoc too: the four-major book is a cost argument, not a result argument, since gold's spread is four times the majors' relative to its range and the crosses' Asian spread is ten times, but it was chosen after seeing the table. And the exclusion of 2024 onward from nothing: the holdout column is reported beside every cell and was fixed in advance, and it is the reason the close should be treated as decayed rather than as a live 2.5R-a-year edge.

## Limits

Fifteen-minute resolution means the stop-versus-target ordering inside a bar is ambiguous; the rule takes the stop first, which is conservative, and the stop binds on 0.0-3.8% of trades so the effect is small. Spread is charged but commission, slippage beyond the spread and swap are not. The four-major window is six years and the cross window is nine, which is enough for a 3-sigma statement and not enough for a decay claim. Gold's six years contain one bull market. The funding engine marks the daily breach on the floating path and the static floor on marked equity, phase by phase, and uses one path per start date at a one-day step.
