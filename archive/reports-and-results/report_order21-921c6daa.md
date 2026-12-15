# Order 21: the inventory, and cross-sectional momentum

## 1. What we own

Every data file in /downloads and /downloads/systems_program. Bars are rows as
delivered. "Used" means it fed a stream that is in the ledger.

| file | series | freq | range | bars | in a ledger stream |
|---|---|---|---|---|---|
| fx_spot_daily_h10 | 10 currencies vs USD, spot | daily | 1971-01-04 to 2026-11-23 | 14,015 | yes: S13 trend, S14b carry, the cross-sectional carry books |
| carry_rates_3m | 9 currencies, 3m deposit plus 8 carry spreads | monthly | 1964-06 to 2026-10 | 748 | yes: every carry book, orders 13 and 19 |
| xsec_daily_yahoo | 35 markets: 18 equity indices, 9 commodities, 4 FX, 3 crypto, plus DXY | daily | 2001-12-07 to 2026-12-08 | 6,458 | yes: S15 cross-sectional momentum, and the equity panel in the clock tests |
| trend6m_daily_1x | precomputed 6-month trend book returns, 1x | daily | 2002-07-01 to 2026-12-08 | 6,315 | yes: as a stream in the three-way work |
| trend6m_daily_vol5 | the same book at 5% vol target | daily | 2002-07-15 to 2026-12-08 | 6,305 | yes, same |
| bundle1/AUDUSD_M15 | AUDUSD 15-minute OHLC, tick count, spread | 15-min | 2018-01-01 to 2026-04-27 | 206,885 | no ledger stream. The bundle's own harness mined it (about 5,700 trials) |
| bundle1/EURUSD_M15 | EURUSD, two spread conventions in the file | 15-min | 2020-01-01 to 2026-03-30 | 155,456 | same |
| bundle1/GBPUSD_M15 | GBPUSD | 15-min | 2020-01-01 to 2026-03-23 | 155,014 | same |
| bundle1/USDJPY_M15 | USDJPY | 15-min | 2020-01-01 to 2026-03-30 | 155,395 | same |
| bundle1/XAUUSD_M15 | gold | 15-min | 2020-01-01 to 2025-12-31 | 141,646 | same, and it stops five months before the others |
| macro_daily | DXY, SPX, VIX, TNX, FVX closes | daily | 2016-06-06 to 2026-06-05 | 2,518 | NEVER USED |
| cot_fx_tff | CFTC Traders in Financial Futures, 7 FX: asset manager, dealer, leveraged money, open interest | weekly | 2015-01-06 to 2026-12-01 | 3,984 | NEVER USED |
| cot_gold_disagg | CFTC gold, disaggregated: managed money, producer, swap | weekly | 2015-01-06 to 2026-12-01 | 622 | NEVER USED |

Three corrections to the premise.

There are no M1, H1 or H4 files in this filesystem. The bundle holds five
15-minute files and nothing finer or coarser. The project's own inventory in
01_preregistration.md names M1 sets that other agents used (W_m1_fx_1y, M1 from
2025-11-03 to 2026-11-06, and the damaged S_m1_gold), and the harness has scripts
that would query an M1 database (m1lib.py, dbctx.py, fetch_duka.py), but none of
that data is present here, so none of it can be opened. The 15-minute block is
also not untouched: the bundle's own harness ran about 5,700 trials over it, so
any new test there starts against that trial count, not a clean sheet.

There is no separate crypto daily file. Crypto is three columns inside the
35-market panel: BTC from 2014-09-17, ETH from 2017-11-09, SOL from 2020-04-13.

Nothing is outright unusable. Two files need a convention before use: EURUSD and
USDJPY carry both a live and a modelled spread column, and XAUUSD ends 2025-12-31
while the rest run to March or April 2026.

The untouched blocks are CFTC positioning (11 years, weekly, 7 FX plus gold) and
the macro panel (10 years, daily, DXY/SPX/VIX/TNX/FVX). Of those, only the
positioning data has the length to carry a stream; the macro panel is ten years
and the challenge universe holds no rates or volatility instrument, so it can
only ever be a filter.

## 2. Cross-sectional momentum was run in tranche 4, and it is dead

It has been run. Cells T071 to T078, `engine_xsmom.py`, `04_tranche4_xsmom.md`,
on exactly the construction in the order: the 35-market panel, signal
log(P[t-1]/P[t-13]), monthly rebalance, long the top third and short the bottom
third, equal weight inside each leg, dollar-neutral, DXY excluded from the sort
universe because it is an index of four of the FX codes. Results are in
`results_S15_xsmom.csv`, 286 months from 2003-01 to 2026-10.

Per unit of notional, all rules and the cost convention already applied:

| measure | value |
|---|---|
| gross | +0.99 bp/month |
| commission (2.5bp per unit traded) | 0.96 bp/month |
| net | +0.03 bp/month, t 0.00 |
| annualised | +0.00% |
| vol | 8.41% |
| Sharpe | 0.00 |

Halves and thirds, net of commission:

| window | months | mean bp/mo | t | Sharpe |
|---|---|---|---|---|
| 2003-2014 | 144 | +6.43 | 0.38 | 0.11 |
| 2015-2026 | 142 | -6.46 | -0.28 | -0.08 |
| 2003-2010 | 96 | -5.54 | -0.25 | -0.09 |
| 2011-2018 | 96 | +12.20 | 0.61 | 0.22 |
| 2019-2026 | 94 | -6.72 | -0.21 | -0.08 |

By asset class, which is the only place any of it shows a pulse:

| class | markets | annualised | vol | Sharpe |
|---|---|---|---|---|
| equity indices | 18 | +1.14% | 4.32% | 0.26 |
| commodities | 9 | -5.74% | 15.62% | -0.37 |
| FX | 4 | -0.47% | 7.01% | -0.07 |
| crypto | 3 | +10.95% | 41.12% | 0.27 |
| whole panel at 2x cost | 35 | -0.11% | 8.41% | -0.01 |

The matched null, built the same way as every other book: 300 random-ranking
draws, same construction, the ranking replaced by a random permutation each
month. Null mean -1.16bp/mo, sd 9.12, null t mean -0.14 with sd 1.03. The actual
t of 0.07 sits at the 55th percentile, one-sided p 0.45. The sort cannot be told
apart from random selection.

## 3. The two things the order adds, run now

Financing on the 364-day basis, charged on 100% gross notional held, which is
what the book carries:

| charge | bp/month | net mean | net Sharpe |
|---|---|---|---|
| none (commission only) | 0.00 | +0.03 | 0.00 |
| 0.85% nominal | 10.23 | -10.20 | -0.15 |
| 1.30% nominal | 15.65 | -15.62 | -0.22 |
| 1.50% nominal | 18.06 | -18.03 | -0.26 |

The book earns a twelfth of a basis point a month gross and pays ten to eighteen
basis points a month to hold itself. Financing is 150 to 250 times the gross edge.

Rolling 36-month refit with a one-month gap: at each month take the sign of the
realised spread over the previous 36 months, ending one month earlier, and hold
that sign. No mean is estimated, only the sign.

| variant | months | mean bp/mo | t | Sharpe |
|---|---|---|---|---|
| refit, commission only | 248 | -24.60 | -1.58 | -0.35 |
| refit plus financing 0.85% | 248 | -34.83 | -2.24 | -0.49 |
| refit plus financing 1.50% | 248 | -42.66 | -2.74 | -0.60 |
| refit with no gap, as a hindsight check | 249 | -25.90 | -1.67 | -0.37 |

The trailing sign is not merely useless, it is anti-predictive: it went short the
spread in 37.5% of months and lost on both sides of that choice. The no-gap
version is just as bad, so this is not a timing artefact.

## 4. Does it beat the pair's 0.45

No. Best measured Sharpe anywhere in the family is 0.27, in crypto, at 41% vol,
which the live book cannot use. The 35-market book is 0.00 before financing and
-0.26 after it. The pair inverse-vol stands at 0.44 on the corrected charge.

Dead. No combination test is run, because there is nothing to combine: a stream
at -0.26 cannot improve a 0.44 by inverse-vol weighting, and the order makes the
combination conditional on surviving standalone.

## 5. Ledger

Two new cells from this order: the financing-adjusted book and the 36-month sign
refit. They register as T079 and T080 in `trial_ledger.csv`, which stands at 78
rows. The bar stays at 4.30 either way, because the count that sets it is
dominated by the harness's 5,700 trials, not by this table.
