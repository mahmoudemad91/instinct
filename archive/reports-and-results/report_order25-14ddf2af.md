# Order 25: every registered construction on the 27 equity and commodity markets

Universe: 18 equity indices and 9 commodities from xsec_daily_yahoo. Crypto, the
4 FX and DXY dropped. Full sample 2004-01 to 2026-11 (RSI(2) from 2005-02, when
its 200-day filter has history), test window 2013-01 to 2026-11.

Everything is reported at a 10% vol scale, so the notional charge is comparable
across cells. Notional required is the gross notional that produces 10% realised
vol. Net is after 2.167%/yr on that notional, which is the 364-day accrual of the
1.5% nominal markup, and after 1bp of commission per unit traded. Break-even Sharpe is the gross Sharpe the cell would need for
the charge to consume exactly its return: notional x 2.167% / 10%.

## Which registered constructions could run

| construction | status |
|---|---|
| TSMOM, lookbacks 1, 3, 6, 9, 12 months | run, five cells |
| cross-sectional momentum 12-1 (S15) | run |
| RSI(2) with a 200-day filter and 5-day MA exit (S11) | run, was FX-only |
| IBS 0.2/0.8 with a 5-day cap (S12) | cannot run: needs OHLC, the panel carries closes only |
| COT commercial index (S7) | cannot run: needs positioning by market, the store has 7 FX and gold only |
| pre-FOMC (S8) | cannot run: no FOMC calendar in the store |
| month-end flow (S9) | not re-run: the project killed it on its own evidence, best |t| 1.45 over 36 windows |

So three constructions ran, seven cells. IBS on the 27 markets is the one the
order asked for that the data cannot support.

## Full sample, 2004-01 to 2026-11

| cell | periods | gross Sharpe | vol | notional at 10% vol | gross per unit of notional | net return | net Sharpe | break-even Sharpe |
|---|---|---|---|---|---|---|---|---|
| TSMOM 1m | 275 | 0.180 | 12.4% | 1.364x | 1.30% | -1.4% | -0.136 | 0.296 |
| TSMOM 3m | 275 | 0.081 | 12.2% | 1.288x | 0.60% | -2.1% | -0.210 | 0.279 |
| TSMOM 6m | 275 | 0.279 | 12.1% | 1.235x | 2.30% | +0.0% | 0.002 | 0.268 |
| TSMOM 9m | 275 | 0.177 | 11.6% | 1.235x | 1.40% | -1.0% | -0.098 | 0.268 |
| TSMOM 12m | 275 | 0.283 | 11.5% | 1.216x | 2.30% | +0.1% | 0.013 | 0.264 |
| XS momentum 12-1 | 286 | -0.072 | 7.5% | 1.341x | -0.50% | -3.7% | -0.369 | 0.290 |
| RSI(2) S11 | 5,033 days | 0.565 | 11.3% | 0.802x | 7.00% | +2.5% | 0.251 | 0.174 |

Only two cells are net positive over the full sample, TSMOM 6m and 12m at 0.00
and 0.01 Sharpe, which is nothing, and RSI(2) at 0.25.

## Test window, 2013-01 to 2026-11

| cell | periods | gross Sharpe | vol | notional at 10% vol | gross per unit of notional | net return | net Sharpe | break-even Sharpe |
|---|---|---|---|---|---|---|---|---|
| TSMOM 1m | 166 | -0.124 | 11.7% | 1.588x | -0.80% | -4.9% | -0.491 | 0.344 |
| TSMOM 3m | 166 | -0.317 | 11.6% | 1.512x | -2.10% | -6.6% | -0.655 | 0.328 |
| TSMOM 6m | 166 | 0.034 | 11.3% | 1.447x | 0.20% | -2.9% | -0.290 | 0.314 |
| TSMOM 9m | 166 | -0.151 | 10.8% | 1.499x | -1.00% | -4.9% | -0.483 | 0.325 |
| TSMOM 12m | 166 | 0.090 | 10.6% | 1.551x | 0.60% | -2.5% | -0.255 | 0.336 |
| XS momentum 12-1 | 166 | -0.024 | 7.1% | 1.399x | -0.20% | -3.3% | -0.334 | 0.303 |
| RSI(2) S11 | 3,068 days | 0.092 | 11.2% | 0.876x | 1.00% | -2.5% | -0.248 | 0.190 |

Every cell needs a gross Sharpe of 0.19 to 0.34 to pay its own financing. Every
cell delivers between -0.32 and +0.09.

## Halves inside the test window

Net Sharpe:

| cell | 2013-2019 | 2020-2026 |
|---|---|---|
| TSMOM 1m | -1.16 | 0.06 |
| TSMOM 3m | -0.97 | -0.42 |
| TSMOM 6m | -0.61 | -0.00 |
| TSMOM 9m | -0.35 | -0.60 |
| TSMOM 12m | -0.19 | -0.31 |
| XS momentum 12-1 | -0.28 | -0.38 |
| RSI(2) S11 | -0.31 | -0.19 |

Gross Sharpe:

| cell | 2013-2019 | 2020-2026 |
|---|---|---|
| TSMOM 1m | -0.68 | 0.35 |
| TSMOM 3m | -0.53 | -0.16 |
| TSMOM 6m | -0.22 | 0.26 |
| TSMOM 9m | 0.06 | -0.34 |
| TSMOM 12m | 0.24 | -0.04 |
| XS momentum 12-1 | 0.09 | -0.11 |
| RSI(2) S11 | 0.06 | 0.12 |

Gross return per unit of notional:

| cell | 2013-2019 | 2020-2026 |
|---|---|---|
| TSMOM 1m | -3.33% | +2.81% |
| TSMOM 3m | -2.68% | -1.35% |
| TSMOM 6m | -1.24% | +2.21% |
| TSMOM 9m | +0.32% | -2.93% |
| TSMOM 12m | +1.23% | -0.31% |
| XS momentum 12-1 | +0.52% | -0.87% |
| RSI(2) S11 | +0.63% | +1.56% |

RSI(2) is the only cell positive on gross return per unit of notional in both
halves, and it is still net negative because its gross is 0.6 to 1.6% per unit of
notional against a 2.167% charge.

## (a) Anything above 0.6 net after 2013

No. Best net Sharpe after 2013 on the 27-market universe is -0.248, RSI(2). Best
gross Sharpe is 0.092, also RSI(2). Nothing is positive net, so nothing is near
0.6.

## (b) Carry-like information outside FX

No. I checked every file rather than assuming:

| file | what it holds |
|---|---|
| xsec_daily_yahoo | one close series per market, 35 of them, nothing else |
| macro_daily | five index closes: DXY, SPX, VIX, TNX, FVX |
| bundle1 M15 | OHLC bars with spreads, five FX and gold |
| fx_spot_daily_h10 | spot exchange rates, 10 currencies |
| carry_rates_3m | 3-month deposit rates, 9 currencies, and the implied carry spreads |
| cot_fx_tff, cot_gold_disagg | CFTC positioning, 7 FX and gold |

There is no second expiry for any market anywhere in the store, so there is no
futures curve and no roll yield to compute. There is no dividend field, no total
return index, and no index futures basis. The only carry data in the file is the
deposit rate series, and it is FX only. For the 27 equity and commodity markets
the store holds a single continuous price series per market and nothing that
describes its financing.

So the answer is no, and the search for non-FX carry here has nothing to search.

## Caveats

RSI(2) is a daily-signal book turning over 158x its notional a year, which is
1.58% a year of commission at the 10% vol scale and 1.97% per unit of notional.
That is inside the net return and net Sharpe columns. Its 200-day filter means the
book starts in 2005-02. The XS momentum book is fixed at 100% gross in its
registered form and I scaled it to 10% vol like the rest, which is a reporting
transform, not a re-specification. TSMOM uses the Order 23 construction unchanged,
including the trailing 36-month covariance scaling.
