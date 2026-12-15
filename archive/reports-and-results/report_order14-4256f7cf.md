# Order 14: carry as a standalone strategy, and IBS beside it

8 Dec 2026. Everything per unit of gross notional, financing 1.5%/yr charged on
gross notional, mark to market.

## Answer

Carry is not a standalone strategy on its full record. Over 27 years it earns
1.80%/yr per unit of notional against a 1.5% financing charge, a net 0.30%, and at
the only leverage that keeps the 10% static floor intact it earns 0.09%/yr. It is
a real edge in two windows: 1999-2007 and 2022-2026. The fifteen years between
them earned nothing.

IBS does not earn a place. Its edge over a zero-edge baseline on the challenge
measure is 3.3 to 4.0 percentage points at every leverage tested, against 14 to 48
for carry, and at the leverage that keeps the floor intact it earns 0.90%/yr.

The book is one leg.

## 1. Full window

| book | start | end | days | years |
| carry | 1999-07-01 | 2026-10-30 | 6854 | 27.2 |
| IBS | 2018-01-01 | 2026-04-27 | 2171 | 8.6 |

The carry start is set by CHF three-month rate coverage, which begins 1999-07.
Spot goes back to 1971 and the other rate series start earlier (EUR 1994-01, MXN
1997-01), but the book needs CHF to run its eight-currency cross-section, so
1999-07 is the first date on which the book as specified exists. JPY joins in
2002-04.

| book | gross %/yr | financing | net %/yr | vol | Sharpe gross | Sharpe net | worst day | max DD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| carry full | 1.80 | 1.50 | 0.30 | 5.25 | 0.34 | 0.06 | -3.62 | -32.81 |
| IBS full | 4.14 | 1.50 | 2.64 | 11.11 | 0.37 | 0.24 | -6.80 | -29.29 |

## 2. Halves, thirds, regimes

| segment | gross %/yr | net %/yr | vol | Sharpe gross | worst day |
| --- | --- | --- | --- | --- | --- |
| carry half 1, 1999-07..2013-02 | 1.83 | 0.33 | 5.79 | 0.32 | -3.62 |
| carry half 2, 2013-02..2026-10 | 1.77 | 0.27 | 4.66 | 0.38 | -2.69 |
| carry third 1, 1999-07..2008-07 | 3.22 | 1.72 | 4.88 | 0.66 | -2.38 |
| carry third 2, 2008-07..2017-09 | -0.56 | -2.06 | 6.38 | -0.09 | -3.62 |
| carry third 3, 2017-09..2026-10 | 2.76 | 1.26 | 4.27 | 0.65 | -1.70 |

| rate regime | gross %/yr | net %/yr | vol | Sharpe gross | Sharpe net |
| --- | --- | --- | --- | --- | --- |
| 1999-07..2007-12 pre-GFC | 3.64 | 2.14 | 4.75 | 0.77 | 0.45 |
| 2008-01..2014-12 GFC and ZIRP | -0.72 | -2.22 | 6.52 | -0.11 | -0.34 |
| 2015-01..2019-12 | 0.56 | -0.94 | 5.03 | 0.11 | -0.19 |
| 2020-01..2021-12 ZIRP | 0.09 | -1.41 | 5.13 | 0.02 | -0.27 |
| 2022-01..2023-06 hiking | 7.01 | 5.51 | 3.98 | 1.76 | 1.38 |
| 2023-07..2024-12 plateau | 1.28 | -0.22 | 4.87 | 0.26 | -0.05 |
| 2025-01..2026-10 | 4.29 | 2.79 | 3.79 | 1.13 | 0.74 |

The 1.111 Sharpe of 2022-2026 comes from the hiking cycle and the 2025-26 period.
It does not exist in the thirteen years before 2022: 2008-2021 averages -0.15%/yr
gross, and every one of those sub-periods is below the 1.5% financing charge. The halves look stable only because each half contains one good era and one
dead one.

IBS by period:

| period | gross %/yr | net %/yr | Sharpe gross | worst day |
| --- | --- | --- | --- | --- |
| 2018-2019 | -0.17 | -1.67 | -0.04 | -1.29 |
| 2020-2021 | 6.26 | 4.76 | 0.54 | -6.80 |
| 2022-01..2023-06 | -2.46 | -3.96 | -0.15 | -5.16 |
| 2023-07..2024-12 | 0.66 | -0.84 | 0.07 | -2.57 |
| 2025-01..2026-04 | 18.89 | 17.39 | 1.65 | -2.40 |

IBS thirds are -0.19, 2.27, 10.35 gross. All of its return is in the last third.

## 3. Drawdowns against the challenge limits

| book | max DD at 1x | worst day at 1x | k to keep 10% floor | k to keep 3% daily | binding k | net return at that k |
| --- | --- | --- | --- | --- | --- | --- |
| carry full | -32.81 | -3.62 | 0.30x | 0.83x | 0.30x | 0.09%/yr |
| carry 2018+ | -9.76 | -1.70 | 1.02x | 1.76x | 1.02x | 1.58%/yr |
| carry 2022+ | -8.71 | -1.49 | 1.15x | 2.02x | 1.15x | 3.10%/yr |
| IBS full | -29.29 | -6.80 | 0.34x | 0.44x | 0.34x | 0.90%/yr |

On the full record carry breaches both limits at 1x notional. The scaling that
keeps the floor intact is 0.30x, at which the book earns nine basis points a year.

On the 2018+ record it fits under the floor at 1.02x by 0.24 percentage points.
That is not margin, it is a coincidence of the sample.

## 4. First passage on the challenge measure, and the matched null

Unbounded first passage on the real daily path, cap ten years, net of financing.
The zero-edge baseline is the same series demeaned, so identical risk and no drift.

| book | lev | P(+8% first) | P(-10% first) | P(daily breach) | P(joint 8 then 5) | zero-edge joint | edge |
| --- | --- | --- | --- | --- | --- | --- | --- |
| carry full | 1.0x | 57.7 | 24.7 | 8.3 | 37.3 | 17.4 | +19.9 |
| carry full | 1.5x | 54.3 | 22.6 | 18.9 | 41.7 | 35.7 | +6.1 |
| carry full | 2.0x | 50.2 | 20.8 | 26.1 | 36.4 | 35.3 | +1.1 |
| carry 2018+ | 1.0x | 72.1 | 0.0 | 0.0 | 48.2 | 0.0 | +48.2 |
| carry 2018+ | 1.5x | 71.1 | 15.8 | 0.0 | 50.9 | 20.2 | +30.7 |
| carry 2018+ | 2.0x | 62.1 | 6.2 | 22.7 | 48.5 | 34.1 | +14.4 |
| carry 2022+ | 1.5x | 72.0 | 4.1 | 0.0 | 35.1 | 0.0 | +35.1 |
| carry 2022+ | 2.0x | 74.1 | 9.4 | 0.0 | 54.3 | 5.5 | +48.7 |
| IBS full | 1.0x | 40.0 | 22.5 | 30.4 | 30.7 | 27.5 | +3.3 |
| IBS full | 1.5x | 38.2 | 21.2 | 36.1 | 21.3 | 17.4 | +4.0 |
| IBS full | 2.0x | 36.7 | 20.6 | 41.2 | 18.6 | 15.1 | +3.5 |

Matched demeaned block-21 bootstrap of the daily series:

| book | observed %/yr | null se | edge | z |
| --- | --- | --- | --- | --- |
| carry full | 1.80 | 0.93 | +1.80 | 1.93 |
| carry 2018+ | 3.05 | 1.45 | +3.05 | 2.10 |
| carry 2022+ | 4.20 | 1.77 | +3.96 | 2.24 |
| IBS full | 4.14 | 3.91 | +4.20 | 1.07 |

## 5. Pair against carry alone

Common window 2018-01-02 to 2026-04-27, fixed inverse-vol weights (carry 0.722,
IBS 0.278), after financing.

| book | net Sharpe | net %/yr | vol | max DD |
| --- | --- | --- | --- | --- |
| carry alone | 0.408 | 1.77 | 4.35 | -9.76 |
| IBS alone | 0.220 | 2.48 | 11.29 | -31.25 |
| inverse-vol pair | 0.417 | 1.97 | 4.73 | -12.55 |

IBS adds 0.009 of Sharpe and 2.8 points of drawdown. It does not add.

## 6. What a single-leg carry book can defend

Leverage cannot improve return per unit of notional, because both the return and
the financing charge scale with notional. The ratio is fixed at 1.80 against 1.50
over the full record, 3.05 against 1.50 since 2018. Leverage only changes the
return on capital and the probability of breaching the floor.

- Full record: net Sharpe 0.06. Not a strategy.
- 2018-2026: net Sharpe 0.36 (1.55% at 4.30% vol), with the 10% floor intact at
  1.0x by 0.24 points and 48% joint pass against a zero-edge 0%.
- 2022-2026: net Sharpe 0.64 (2.70% at 4.21% vol), which is the hiking cycle.

The maximum defensible net Sharpe for a single-leg carry book is 0.36, and the
honest caveat is that it exists in eight years out of twenty-seven, with the floor
cleared by a quarter of a point.

Plainly: carry alone does not produce a return that survives a 10% static floor
with any margin. On the full record the leverage that keeps the floor intact
returns nine basis points a year. On the eight-year record it returns 1.6% a year
with the floor cleared by 0.24 points in sample, which is not a margin, and on the
four-year record it returns 3.1% a year, which is one rate regime.
