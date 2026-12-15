# Tranche 4: cross-sectional momentum on the 35-market panel

Panel: `xsec_daily_yahoo.csv`, 35 codes, daily closes 2001-12-07..2026-12-08,
6,458 rows. No non-positive closes; the largest single-day moves are ETH -55%
and BTC -46% on 2020-03-12 and NG -64% on 2026-01-29.

Construction: monthly, signal = log(P[t-1]/P[t-13]) (12-month formation
skipping the most recent month), long the top third, short the bottom third,
equal weight inside each leg, 2.5bp per unit notional traded. DXY excluded from
the primary universe because it is a derived index of four of the FX codes; a
variant including it is cell T072.

Engine `engine_xsmom.py`, results `results_S15_*.csv`, correlation matrix
`corr_xsec35.csv`. Eight cells, T071-T078. Project total 116, bar 4.30.

## 1. Primary, net of costs

| era | months | mean bp/mo | t | sd bp | Sharpe | worst month | max DD | % + |
|---|---|---|---|---|---|---|---|---|
| 2003-01..2014-12 | 144 | +6.43 | 0.38 | 204.9 | 0.11 | -6.07% | -17.2% | 53% |
| 2015-01..2026-11 | 142 | -6.46 | -0.28 | 276.5 | -0.08 | -10.56% | -24.9% | 45% |
| 2003-01..2026-11 pooled | 286 | +0.03 | 0.00 | 242.8 | 0.00 | -10.56% | -24.9% | 49% |
| 2020-01..2026-11 | 82 | +0.27 | 0.01 | 313.4 | 0.00 | -10.56% | -20.5% | 44% |

Gross +0.99bp/mo, cost 0.96bp/mo, net +0.03bp/mo.

## 2. Within asset class, pooled

| class | markets | months | mean bp/mo | t | Sharpe | max DD |
|---|---|---|---|---|---|---|
| equity indices | 18 | 286 | +9.50 | 1.29 | 0.26 | -9.9% |
| commodities | 9 | 286 | -47.81 | -1.79 | -0.37 | -82.9% |
| crypto | 3 | 95 | +91.26 | 0.75 | 0.27 | -57.0% |
| FX | 4 | 262 | -3.95 | -0.32 | -0.07 | -26.6% |

Equity-only by era: 2003-2014 +17.34bp/mo t 1.75; 2015-2026 +1.55bp/mo t 0.14.

## 3. The long-side drift test

| series | mean bp/mo | t |
|---|---|---|
| long leg (top third, full notional) | +59.70 | +1.99 |
| short leg (bottom third, held short) | +57.73 | +2.33 |
| long minus short, gross | +0.99 | +0.07 |

Both legs make money and the spread is zero. The equal-weight panel drifts
+51.1bp/mo over the sample, and each leg is collecting that drift, not a
signal. This is the trap you flagged: the long leg alone prints t 1.99.

Random-ranking null, 300 draws, same construction with the ranking replaced by
a random permutation each month: null mean -1.16bp/mo, sd 9.12, null t mean
-0.14 sd 1.03. The actual t 0.07 sits at the 55th percentile, one-sided p 0.45.
Momentum here cannot be told apart from random selection.

## 4. Per-market contribution, full panel, bp over the sample

| best | | | worst | | |
|---|---|---|---|---|---|
| NDX | +16,059 | | WTI | -22,427 | |
| COPPER | +12,607 | | CORN | -11,127 | |
| SILVER | +12,499 | | WHEAT | -11,127 | |
| KOSPI | +9,621 | | CAC | -11,094 | |
| BTC | +9,532 | | FTSE | -8,222 | |

Not one market: the top five are three asset classes and the bottom five are two.
The dispersion is symmetric, which is what a zero-edge book looks like.

## 5. Correlation

Average pairwise monthly correlation across the 35: 0.345 (median 0.311, range
-0.36 to 0.97). Within class: equity 0.660, crypto 0.656, commodity 0.267, FX
0.208. First principal component 46.6% of variance, PC2 11.0%, PC3 6.2%.

So the panel is not one factor. There is real cross-sectional dispersion to
sort on. The sort simply does not find it.

## 6. Variants

| variant | mean bp/mo | t | Sharpe |
|---|---|---|---|
| with DXY | -0.11 | -0.01 | -0.00 |
| k = n/2 | +1.81 | 0.18 | 0.04 |
| flat 5bp/mo cost | -4.01 | -0.28 | -0.06 |
| 2x cost | -0.93 | -0.06 | -0.01 |

## 7. Verdict

Dead. No configuration is above t 2, so the barrier arithmetic is not run;
nothing here can fund an 8%-in-30-days clock.

The one number worth keeping is commodities: momentum on the nine commodity
markets loses 47.8bp/mo at t -1.79 over 24 years, so the reverse sign would be
+47.8 at t 1.79. That is under the bar, it is a sign chosen after seeing the
result, and it would be a new cell. It is a lead, not a candidate, and I am not
proposing to trade it.
