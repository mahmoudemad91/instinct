# Tranche 3: carry on the eight-currency cross-section

Data added: `fx_spot_daily_h10.csv`, Fed H.10 noon buying rates via FRED, daily
1971-01-04 to 2026-11-23, 14,015 rows, ten currencies. EUR GBP AUD NZD are USD
per unit foreign; CAD CHF JPY MXN are units per USD and are inverted before use.

Engine: `engine_carry.py` (sort) and `analysis_carry10.py` (eras, contribution,
daily first passage). Results: `results_S14b_carry10*.csv`, `clock_S14b.csv`,
`daily_book_S14b.csv`. Four cells added, T067-T070. Project total 108.

Construction (Lustig-Roussanov-Verdelhan 2011 RFS; Menkhoff-Sarno-Schmeling-
Schrimpf 2012 JF): rank the foreign currencies on the 3m interbank differential
against USD each month end, long the top third, short the bottom third, equal
weight inside each leg, hold one month, rebalance. Primary k = floor(n/3) = 2 of
8. Cost 2.5bp per unit of notional traded. Accrual = differential/12 per month,
gross of any broker swap markup.

The sort universe is 8, not 10: NOK and SEK have no rate series in the carry
file. Carry coverage binds the sample: EUR from 1994-01, MXN 1997-01, CHF
1999-07, JPY 2002-04. So the modern era starts 1999-07 and JPY only joins in
2002-04.

## 1. Primary result by era, net of costs

| era | months | mean bp/mo | t | sd bp | Sharpe | worst month | max DD | % months + |
|---|---|---|---|---|---|---|---|---|
| 1973-12..1999-06 (4-6 ccy) | 307 | +41.75 | 4.07 | 179.7 | 0.80 | -10.25% | -12.4% | 68% |
| 1999-07..2014-12 (6-8 ccy) | 186 | +12.44 | 1.20 | 141.0 | 0.31 | -5.34% | -19.2% | 58% |
| 2015-01..2026-10 (8 ccy) | 141 | +17.90 | 1.86 | 114.3 | 0.54 | -5.55% | -6.6% | 63% |
| **1999-07..2026-10 pooled** | **327** | **+14.79** | **2.06** | **130.0** | **0.39** | **-5.55%** | **-19.2%** | **60%** |
| 2020-01..2026-10 | 81 | +25.10 | 1.92 | 117.4 | 0.74 | -5.55% | -5.6% | 65% |

At 1x the pooled book earns 1.8%/yr at 4.5%/yr vol. Bar is |t| 4.30.

## 2. Decomposition, bp per month

| era | accrual | spot (gross) | cost | net | accrual as share of net |
|---|---|---|---|---|---|
| 1973-12..1999-06 | +27.30 | +15.22 | 0.77 | +41.75 | 65% |
| 1999-07..2014-12 | +24.78 | -12.22 | 0.12 | +12.44 | 199% |
| 2015-01..2026-10 | +21.83 | -3.82 | 0.11 | +17.90 | 122% |
| 1999-07..2026-10 pooled | +23.50 | -8.60 | 0.11 | +14.79 | 159% |
| 2020-01..2026-10 | +23.23 | +1.96 | 0.09 | +25.10 | 93% |

The spot leg of carry lost money in every modern era. What is left is the
interest differential. Spread cost is 0.11bp/mo because the book is nearly
static; the real retail cost is the swap markup, priced in section 6.

## 3. Per-currency contribution, 1999-07..2026-10

| currency | months long | bp as long | months short | bp as short |
|---|---|---|---|---|
| EUR | 0 | 0.0 | 129 | +2,857.5 |
| GBP | 24 | +835.9 | 0 | 0.0 |
| JPY | 0 | 0.0 | 171 | -4,347.4 |
| AUD | 71 | -98.8 | 0 | 0.0 |
| CAD | 9 | -1,376.5 | 29 | -777.4 |
| CHF | 0 | 0.0 | 325 | -3,169.3 |
| NZD | 223 | -2,265.8 | 0 | 0.0 |
| MXN | 327 | -2,905.2 | 0 | 0.0 |

Book legs: long -8.9bp/mo, short -8.3bp/mo per unit of leg notional. Both legs
lose on spot. Unlike the four-currency version this is not one bilateral
position: MXN is top-third in all 327 months and CHF/JPY are bottom-third in
325/171, so the long leg is structurally MXN and the short leg structurally
CHF or JPY, and both of those lost money.

## 4. Crash

Worst six months, 1999-07..2026-10: 2020-02 -554.8bp, 2008-09 -533.7bp,
2008-11 -366.3bp, 2024-06 -298.9bp, 2007-07 -290.3bp, 2012-04 -276.7bp.
Best six: 2009-02 +456.5bp, 2012-05 +298.5bp, 2011-09 +277.6bp.

## 5. Parameter and cost sensitivity, pooled 1999-07..2026-10

| variant | mean bp/mo | t | Sharpe | max DD |
|---|---|---|---|---|
| k=2 (primary) | +14.79 | 2.06 | 0.39 | -19.2% |
| k=3 | +16.12 | 2.47 | 0.47 | -15.4% |
| k=1 | +16.27 | 1.50 | 0.29 | -29.9% |
| flat 5bp/mo cost | +9.91 | 1.38 | 0.26 | -19.9% |

No cell in the family reaches 4.30. The highest t anywhere is 4.19, in the
1973-1999 sample with four to six currencies and k=1, which is a dead universe
(no EUR, pre-float AUD, pegged CAD) and still under the bar.

## 6. What it would take to fit the 8%-in-30-days clock

Empirical first passage on the daily book (positions held monthly, daily marks,
30 and 60 calendar days, starting every day 1999-07..2026-10). Percent of starts:

| leverage | 30d +8% first | 30d -10% first | 30d neither | 60d +8% first | 60d -10% first |
|---|---|---|---|---|---|
| 1x | 0.0 | 0.0 | 100.0 | 0.1 | 0.6 |
| 3x | 8.2 | 5.7 | 86.1 | 23.8 | 12.8 |
| 5x | 30.0 | 15.6 | 54.4 | 50.1 | 23.0 |
| 7x | 44.2 | 23.7 | 32.1 | 60.5 | 29.6 |
| 10x | 55.7 | 30.7 | 13.6 | 64.1 | 33.6 |

Zero-edge baseline, same daily book with the drift removed: 60d at 5x gives
41.8% up against 26.3% down; at 7x, 52.6% against 34.1%. So carry does beat
the condition-4 baseline, and that is the only condition it clears.

A broker swap markup is charged on notional and so scales with leverage. At 6x:

| markup on notional | 30d +8% | 30d -10% | 60d +8% | 60d -10% |
|---|---|---|---|---|
| 0%/yr | 37.9 | 20.3 | 56.6 | 26.3 |
| 1%/yr | 22.5 | 28.5 | 31.6 | 44.1 |
| 2%/yr | 12.1 | 42.2 | 14.9 | 69.1 |

At a 1% markup the book is a losing bet at the leverage the clock requires.
A 1%/yr markup is at the low end of retail FX swap pricing.

Monte Carlo, 40,000 paths, 30 days, barriers +8%/-10%, per (Sharpe, annual vol):

| Sharpe | 30% vol pass | blow | 60% vol pass | blow |
|---|---|---|---|---|
| 0.4 | 42.6 | 23.3 | 56.4 | 41.7 |
| 0.8 | 47.4 | 19.6 | 60.2 | 38.1 |
| 1.2 | 52.1 | 16.6 | 63.9 | 34.3 |
| 1.6 | 57.4 | 13.6 | 66.9 | 31.3 |
| 2.0 | 62.2 | 11.3 | 70.0 | 28.5 |

Carry's measured Sharpe is 0.39. At that Sharpe no leverage produces a 30-day
pass probability above about 57%, and every level carries a 43% ruin
probability. Leverage scales drift and vol together, so it cannot move the
ratio; it only moves how fast the barriers are reached.

## 7. Verdict

Not a candidate. Condition 2 fails: t 2.06 against 4.30, and the best cell in
the family is 4.19 in a universe that no longer exists. Condition 3 passes
trivially, because at 2.5bp per unit traded the spread cost is 0.11bp/mo and
doubling it changes nothing; the cost that matters here is the swap markup,
which is not spread and is charged in section 6. Condition 4 passes on the
baseline comparison. Condition 1 is the weak one: the rule is published so
1999+ is not selection-biased, but the only era that resembles the traded
universe (2015-2026) gives t 1.86, and the era that clears the bar is
1973-1999 with four to six currencies.

The whole return is the interest differential. The spot leg of carry has been
negative for twenty-seven years in this cross-section, and the interest cannot
be collected at interbank rates by a retail account.
