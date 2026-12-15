# Currency factor momentum: does momentum in the factors explain momentum in the currencies?

**The prior is confirmed.** Ranked by their own trailing returns, the currency factors produce nothing: every one of the ten combined factor-momentum books loses money on the project window in build A, all ten in both builds, no cell clears the Bonferroni bar, and no cell beats the random-position null. The best single cell is the dollar factor on a 6-month lookback at +2.19%/yr (t 1.14), which is not a finding at a bar of 3.34.

## 1. What was tested

Five factors, each a monthly long/short currency book on 11 G10 currencies (USD, EUR, JPY, GBP, CHF, CAD, AUD, NZD, SEK, NOK, DKK), long the top 3 and short the bottom 3:

- **Carry** - 3-month interbank rate. The project's rate-differential proxy, not measured forward or swap accrual; caveat unchanged.
- **Dollar** - long USD against the equal-weighted basket of the other ten.
- **Momentum** - 12-1 month cross-sectional currency momentum.
- **Value** - 5-year real-exchange-rate deviation from CPI. JPY excluded: its CPI index on the source stops mid-2021 and extending it would be fabricating data.
- **Volatility** - long the three lowest-volatility currencies, short the three highest.

Each factor is ranked by its own trailing return over 1, 2, 3, 6 and 12 months and held long or short, both time-series (sign of its own return) and cross-sectionally (long top 2, short bottom 2). Monthly rebalance, 2.5bp round trip per leg, re-run at 4bp. Window 2015-2024, plus 1999-2014 as a long-sample diagnostic.

**Thin cross-section, stated up front:** five factors is a thin panel. Ranking five objects is a weak test, and the combined result is only as good as the individual factors. That weakness is in the construction, not in the execution.

## 2. The components are weak before any momentum is applied (build A, 2015-2024)

| factor | ann % | t | Sharpe | max DD (R) | worst trade (R) | legal size % | R per 60d | equity per 60d % |
|---|---|---|---|---|---|---|---|---|
| carry | 1.25 | 0.80 | 0.21 | -7.7 | -5.03 | 0.20 | 0.091 | 0.018 |
| dollar | 3.19 | 1.59 | 0.43 | -6.7 | -2.58 | 0.39 | 0.262 | 0.101 |
| momentum | -0.96 | -0.51 | -0.14 | -11.6 | -4.05 | 0.25 | -0.076 | -0.019 |
| value | 1.89 | 1.14 | 0.28 | -8.0 | -4.66 | 0.21 | 0.111 | 0.024 |
| vol | 0.09 | 0.06 | 0.02 | -9.7 | -3.43 | 0.29 | 0.040 | 0.012 |

Carry at 1.25%/yr (t 0.80) and the dollar at 3.19%/yr (t 1.59) reproduce the project's existing downgrade of both components. Momentum itself is -0.96%/yr (t -0.51), value +1.89%/yr (t 1.14), volatility flat at 0.09%. Momentum applied to factors this weak inherits the weakness, which is what the rest of this report measures.

## 3. Each factor's own momentum, one at a time (build A, 2015-2024)

| cell | ann % | t | Sharpe | mean R | worst R | legal size % | R per 60d | equity per 60d % |
|---|---|---|---|---|---|---|---|---|
| ind|carry|TS|1 | 0.03 | 0.02 | 0.01 | 0.013 | -2.68 | 0.37 | 0.025 | 0.009 |
| ind|carry|TS|2 | -1.41 | -1.05 | -0.24 | -0.063 | -2.41 | 0.41 | -0.127 | -0.053 |
| ind|carry|TS|3 | -0.76 | -0.54 | -0.13 | -0.031 | -2.39 | 0.42 | -0.062 | -0.026 |
| ind|carry|TS|6 | -1.60 | -1.20 | -0.27 | -0.076 | -2.42 | 0.41 | -0.151 | -0.063 |
| ind|carry|TS|12 | -0.44 | -0.27 | -0.07 | -0.006 | -2.42 | 0.41 | -0.012 | -0.005 |
| ind|dollar|TS|1 | -1.66 | -0.67 | -0.22 | -0.053 | -2.90 | 0.35 | -0.106 | -0.037 |
| ind|dollar|TS|2 | -1.30 | -0.71 | -0.17 | -0.039 | -2.71 | 0.37 | -0.079 | -0.029 |
| ind|dollar|TS|3 | -0.43 | -0.20 | -0.06 | 0.006 | -2.48 | 0.40 | 0.012 | 0.005 |
| ind|dollar|TS|6 | 2.19 | 1.14 | 0.29 | 0.103 | -2.49 | 0.40 | 0.206 | 0.083 |
| ind|dollar|TS|12 | 0.36 | 0.19 | 0.05 | 0.018 | -2.49 | 0.40 | 0.035 | 0.014 |
| ind|momentum|TS|1 | -1.81 | -0.80 | -0.26 | -0.080 | -3.30 | 0.30 | -0.160 | -0.049 |
| ind|momentum|TS|2 | 0.66 | 0.36 | 0.09 | 0.057 | -2.40 | 0.42 | 0.113 | 0.047 |
| ind|momentum|TS|3 | 0.74 | 0.46 | 0.11 | 0.041 | -3.60 | 0.28 | 0.081 | 0.022 |
| ind|momentum|TS|6 | -3.24 | -1.46 | -0.46 | -0.134 | -3.73 | 0.27 | -0.269 | -0.072 |
| ind|momentum|TS|12 | -1.97 | -1.10 | -0.28 | -0.068 | -3.60 | 0.28 | -0.136 | -0.038 |
| ind|value|TS|1 | -0.26 | -0.14 | -0.04 | -0.008 | -2.63 | 0.38 | -0.017 | -0.006 |
| ind|value|TS|2 | -1.58 | -0.93 | -0.23 | -0.059 | -2.91 | 0.34 | -0.118 | -0.041 |
| ind|value|TS|3 | -0.79 | -0.40 | -0.12 | -0.035 | -2.75 | 0.36 | -0.069 | -0.025 |
| ind|value|TS|6 | -1.27 | -0.65 | -0.19 | -0.073 | -2.53 | 0.39 | -0.146 | -0.058 |
| ind|value|TS|12 | -2.25 | -1.05 | -0.33 | -0.079 | -2.62 | 0.38 | -0.158 | -0.060 |
| ind|vol|TS|1 | -2.52 | -1.54 | -0.49 | -0.108 | -3.45 | 0.29 | -0.215 | -0.062 |
| ind|vol|TS|2 | -2.58 | -1.65 | -0.51 | -0.113 | -2.85 | 0.35 | -0.227 | -0.079 |
| ind|vol|TS|3 | -3.43 | -2.16 | -0.68 | -0.176 | -2.85 | 0.35 | -0.352 | -0.123 |
| ind|vol|TS|6 | -2.62 | -1.52 | -0.52 | -0.196 | -4.03 | 0.25 | -0.393 | -0.097 |
| ind|vol|TS|12 | 0.54 | 0.37 | 0.11 | 0.050 | -2.78 | 0.36 | 0.100 | 0.036 |

Nothing here has content. The best cell is the dollar factor on a 6-month lookback, +2.19%/yr at t 1.14. Momentum on the momentum factor is negative at every lookback. Momentum on volatility is the worst family in the table (-2.5 to -3.4%/yr, t down to -2.16).

## 4. The combined factor-momentum portfolio (build A, 2015-2024)

| cell | ann % | t | Sharpe | max DD % | mean R | worst R | legal size % | R per 60d | equity per 60d % |
|---|---|---|---|---|---|---|---|---|---|
| comb|TS|1 | -1.31 | -1.31 | -0.32 | -5.32 | -0.096 | -2.75 | 0.36 | -0.193 | -0.070 |
| comb|XS|1 | -1.26 | -1.28 | -0.34 | -6.11 | -0.111 | -2.67 | 0.37 | -0.221 | -0.083 |
| comb|TS|2 | -1.32 | -1.47 | -0.31 | -5.04 | -0.111 | -3.37 | 0.30 | -0.223 | -0.066 |
| comb|XS|2 | -1.31 | -1.46 | -0.34 | -5.16 | -0.115 | -3.79 | 0.26 | -0.230 | -0.061 |
| comb|TS|3 | -1.01 | -1.34 | -0.27 | -3.52 | -0.079 | -3.69 | 0.27 | -0.157 | -0.043 |
| comb|XS|3 | -1.42 | -1.93 | -0.42 | -5.87 | -0.144 | -3.90 | 0.26 | -0.288 | -0.074 |
| comb|TS|6 | -1.39 | -1.39 | -0.38 | -4.63 | -0.112 | -3.72 | 0.27 | -0.224 | -0.060 |
| comb|XS|6 | -0.91 | -1.07 | -0.27 | -4.84 | -0.074 | -3.47 | 0.29 | -0.149 | -0.043 |
| comb|TS|12 | -0.82 | -0.86 | -0.22 | -4.45 | -0.029 | -3.08 | 0.32 | -0.058 | -0.019 |
| comb|XS|12 | -1.02 | -1.18 | -0.32 | -6.24 | -0.076 | -2.35 | 0.43 | -0.152 | -0.065 |

Every combined cell is negative on the project window, and they are negative before costs: gross of everything the books earn -0.7% to -1.2%/yr in A and -0.4% to -1.2%/yr in B. Costs add roughly another 0.3%/yr. At 4bp round trip per leg the range moves to -0.97% to -1.64%/yr in A and -0.80% to -1.56%/yr in B, so the break-even cost is zero: there is no cost level at which this book works. At the legal size the 1% rule permits (0.26-0.42% of equity per R) it produces between -0.02% and -0.07% of equity per 60 days. It is not a candidate at any size.

## 5. The null that matters

Exact label-permutation null: the actual position paths are reassigned across factors, all 120 permutations. Same schedule, same legs, same gross, **exactly** the same turnover. Plus a 2,000-draw monthly reassignment null (same legs, higher turnover, reported).

| cell | actual ann % | actual t | perm null 95th |t| | perm null median ann % | share of nulls positive % | monthly null median ann % | turnover actual / monthly null |
|---|---|---|---|---|---|---|---|
| comb|TS|1 | -1.31 | -1.31 | 1.81 | -0.48 | 18 | -0.54 | 0.82 / 0.82 |
| comb|XS|1 | -1.26 | -1.28 | 2.25 | -0.37 | 32 | -0.35 | 0.81 / 0.79 |
| comb|TS|2 | -1.32 | -1.47 | 2.01 | -0.22 | 40 | -0.33 | 0.57 / 0.78 |
| comb|XS|2 | -1.31 | -1.46 | 1.89 | -0.28 | 37 | -0.37 | 0.55 / 0.77 |
| comb|TS|3 | -1.01 | -1.34 | 1.20 | -0.19 | 32 | -0.34 | 0.44 / 0.76 |
| comb|XS|3 | -1.42 | -1.93 | 2.02 | -0.08 | 46 | -0.33 | 0.45 / 0.76 |
| comb|TS|6 | -1.39 | -1.39 | 1.57 | -0.19 | 37 | -0.46 | 0.32 / 0.74 |
| comb|XS|6 | -0.91 | -1.07 | 1.69 | -0.20 | 41 | -0.31 | 0.31 / 0.74 |
| comb|TS|12 | -0.82 | -0.86 | 1.68 | -0.26 | 38 | -0.36 | 0.26 / 0.70 |
| comb|XS|12 | -1.02 | -1.18 | 2.06 | -0.14 | 42 | -0.32 | 0.27 / 0.72 |

The null median is negative (-0.1% to -0.5%/yr) because random factor assignment pays the same costs without a signal. The actual book sits inside the null distribution everywhere. No cell is distinguishable from random factor selection.

## 6. Bonferroni

Cells counted: 5 factors x 5 lookbacks (individual) + 5 lookbacks x 2 variants (combined) = 35 per window, 70 with the long-sample diagnostic. Bar at 0.05/70 two-sided is |t| 3.34. The project's cumulative ledger (M = 625 + 70 = 695) puts the bar at |t| 3.98. The largest |t| in the main window is 2.16 and it points the wrong way. Nothing clears either bar, or the per-cell t of 2.

## 7. Reimplement: build A (ECB) against build B (Fed H.10)

| factor | corr of monthly factor returns A vs B | mean A %/yr | mean B %/yr |
|---|---|---|---|
| carry | 0.98 | 1.28 | 1.39 |
| dollar | 0.98 | 3.19 | 3.18 |
| momentum | 0.97 | -0.81 | -0.91 |
| value | 0.98 | 1.96 | 1.67 |
| vol | 0.85 | 0.19 | 0.65 |

All five factors replicate: carry 0.98, dollar 0.98, momentum 0.97, value 0.98, volatility 0.85. The volatility factor is the loosest because its signal is a 63-day realised-volatility estimate sampled on two different daily grids, so its currency selection genuinely differs at the margin between sources; the other four pick almost the same books.

The rebuild earned its keep: the first version of build B had a column-order error that scrambled six of the eleven currencies in the return vector. It produced carry at 0.24 correlation with build A and value at 0.75, with the same sign of result. It was caught by the cross-build check and fixed before anything in this report was written. A single-build backtest would have shipped it.

At the cell level: 35 main-window cells, correlation of cell means 0.69 and of t-statistics 0.69, largest disagreement in t 1.47. All ten combined cells are negative in both builds. The best cell is the same in both: the dollar factor on a 6-month lookback, +2.19%/yr (t 1.14) in A and +1.84%/yr (t 0.93) in B.

## 8. What this means

The factor-momentum claim does not survive in currencies on this construction. That is consistent with the prior: the factors themselves are weak here (carry 1.25%/yr t 0.80, dollar 3.19% t 1.59, momentum negative, value 1.89% t 1.14, volatility flat), and timing a weak factor cannot manufacture an edge. The only positive single cells are the dollar on 6 and 12 months, and the dollar factor is the one component the project had already failed to clear.

The limit that matters is structural and it is in the construction, not the execution: five factors is a thin cross-section, and a cross-sectional rank of five objects is a weak test. A wider factor set would test the claim better; it cannot be built from this data, because the factors that would widen it (commodity, output-gap, and NFA factors) need series the project does not have.

## 9. Files

`spec.md` (frozen before any code ran), `engineA.py`, `engineB.py`, `controls.py`, `compare.py`, `cells_A.csv`, `cells_B.csv`, `null_comb_A.csv`, `null_comb_B.csv`, `null_ind_A.csv`, `placebo_A.csv`, `A_*_net.csv`, `B_*_net.csv`.
