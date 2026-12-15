# BO-only family test (InpUseBO on, InpUseAR off, BO-SELL only, TP/RF off)

Identical source logic, identical clock mapping (+8h before 2025-03-30, +7h after),
identical gating (one position, 3/day, 2-loss pause). Nothing re-tuned per symbol.


## HEADLINE: running ex-cap aggregate (5 symbols)

**371 trades, +44.8R total. The 18 cap hits (R >= 5.9, 4.9% of trades) produce +108.0R; the other 353 trades produce -63.2R.**

| | trades | sum R | per trade |
|---|---|---|---|
| cap hits (R >= 5.9) | 18 | +108.0 | +6.00 |
| everything else | 353 | -63.2 | -0.179 |
| all | 371 | +44.8 | +0.121 |

## Cap hits by calendar year

| symbol | 2018 | 2019 | 2020 | 2021 | 2023 | 2024 | 2026 | total |
|---|---|---|---|---|---|---|---|---|
| AUDJPY | 0 | 2 | 1 | 1 | 0 | 1 | 1 | 6 |
| EURJPY | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 3 |
| GBPJPY | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 6 |
| NZDJPY | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| USDJPY | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| **all** | **3** | **3** | **5** | **2** | **2** | **1** | **2** | **18** |

7 of 18 cap hits are from 2021 onward; 11 are in 2018-2020.

## The same question in R terms: 2018-2020 versus 2021 onward

| symbol | 2018-2020 sum R (n) | 2021+ sum R (n) |
|---|---|---|
| AUDJPY | +20.6 (34) | +10.0 (50) |
| EURJPY | +13.4 (33) | -4.2 (41) |
| GBPJPY | +19.7 (32) | +9.6 (38) |
| NZDJPY | +0.6 (32) | -14.8 (43) |
| USDJPY | -1.9 (32) | -8.3 (36) |
| **all** | **+52.5** (163) | **-7.7** (208) |

* 2018-2020: 11 cap hits worth +66.0R, other 152 trades -13.5R (-0.089 each).
* 2021 onward: 7 cap hits worth +42.0R, other 201 trades -49.7R (-0.247 each).
* Cap-hit rate: 3.7 per year in 2018-2020, 1.2 per year from 2021.
## Main table

| symbol | spread | n | per yr | sum R | exp R | exp R ex-6R | win% | avg win R | avg loss R | full-stop% | max DD R | gap med d | gap p90 d | gap max d | gaps>30d | zero BO yrs (engine) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDJPY | 0.60 pip | 84 | 9.7 | +30.6 | +0.364 | -0.069 | 39.3% | +2.15 | -0.79 | 40.5% | 8.16 | 17.9 | 85.1 | 217.1 | 31% | none |
| EURJPY | 0.75 pip | 74 | 8.5 | +9.2 | +0.125 | -0.124 | 37.8% | +1.65 | -0.81 | 41.9% | 11.47 | 18.2 | 86.2 | 281.1 | 34% | none |
| GBPJPY | 1.20 pip | 70 | 8.1 | +29.4 | +0.419 | -0.104 | 44.3% | +1.99 | -0.83 | 40.0% | 6.31 | 20.9 | 104.0 | 394.2 | 42% | 2024 |
| NZDJPY | 0.90 pip | 75 | 8.7 | -14.1 | -0.188 | -0.272 | 28.0% | +1.43 | -0.82 | 48.0% | 21.93 | 22.6 | 111.5 | 195.4 | 41% | none |
| USDJPY | 0.60 pip | 68 | 7.9 | -10.2 | -0.150 | -0.337 | 32.4% | +1.30 | -0.84 | 47.1% | 12.54 | 25.8 | 134.9 | 221.7 | 43% | none |

## Rolling challenge: every start index, +8% before a 7% drawdown from peak

| symbol | risk/trade | starts | pass | fail | unresolved | months to pass (median) | (p90) |
|---|---|---|---|---|---|---|---|
| AUDJPY | 0.5% | 84 | 26% | 0% | 74% | 16.8 | 28.4 |
| AUDJPY | 0.7% | 84 | 38% | 0% | 62% | 14.1 | 32.4 |
| AUDJPY | 1.0% | 84 | 48% | 18% | 35% | 11.0 | 23.8 |
| EURJPY | 0.5% | 74 | 30% | 0% | 70% | 60.4 | 67.1 |
| EURJPY | 0.7% | 74 | 41% | 41% | 19% | 37.6 | 51.4 |
| EURJPY | 1.0% | 74 | 46% | 42% | 12% | 22.2 | 38.9 |
| GBPJPY | 0.5% | 70 | 21% | 0% | 79% | 33.1 | 55.5 |
| GBPJPY | 0.7% | 70 | 34% | 0% | 66% | 28.8 | 46.2 |
| GBPJPY | 1.0% | 70 | 47% | 0% | 53% | 10.5 | 31.3 |
| NZDJPY | 0.5% | 75 | 0% | 67% | 33% | - | - |
| NZDJPY | 0.7% | 75 | 0% | 73% | 27% | - | - |
| NZDJPY | 1.0% | 75 | 1% | 76% | 23% | 10.2 | 10.2 |
| USDJPY | 0.5% | 68 | 0% | 0% | 100% | - | - |
| USDJPY | 0.7% | 68 | 0% | 43% | 57% | - | - |
| USDJPY | 1.0% | 68 | 0% | 71% | 29% | - | - |

## Trades by year

| symbol | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | total |
|---|---|---|---|---|---|---|---|---|---|---|
| AUDJPY | 11 | 14 | 9 | 9 | 10 | 9 | 6 | 9 | 7 | 84 |
| EURJPY | 11 | 11 | 11 | 10 | 7 | 7 | 4 | 6 | 7 | 74 |
| GBPJPY | 9 | 12 | 11 | 7 | 12 | 7 | 0 | 6 | 6 | 70 |
| NZDJPY | 10 | 11 | 11 | 10 | 5 | 10 | 7 | 6 | 5 | 75 |
| USDJPY | 9 | 7 | 16 | 7 | 6 | 8 | 2 | 10 | 3 | 68 |

## Spread sensitivity (expectancy in R)

| symbol | spread applied | expectancy | sum R | max DD R | at 2x spread: expectancy | sum R | max DD R |
|---|---|---|---|---|---|---|---|
| AUDJPY | 0.6 pip | +0.364 | +30.6 | 8.16 | +0.324 | +27.6 | 8.18 |
| EURJPY | 0.8 pip | +0.125 | +9.2 | 11.47 | +0.125 | +9.2 | 11.47 |
| GBPJPY | 1.2 pip | +0.419 | +29.4 | 6.31 | +0.419 | +29.3 | 6.31 |
| NZDJPY | 0.9 pip | -0.188 | -14.1 | 21.93 | -0.280 | -21.3 | 23.12 |
| USDJPY | 0.6 pip | -0.150 | -10.2 | 12.54 | -0.151 | -10.2 | 12.54 |

## Data coverage

| symbol | median M1 bars/month | thin months (<80% of median) | 0.15xATR4 at p05 | spread binds? |
|---|---|---|---|---|
| AUDJPY | 31463 | 2023-03 74%, 2023-04 63%, 2023-05 74%, 2023-06 71%, 2023-07 69%, 2026-11 46% | 3.1 pip | no |
| EURJPY | 31378 | 2023-03 75%, 2023-04 63%, 2023-05 75%, 2023-06 72%, 2023-07 69%, 2026-11 46% | 3.4 pip | no |
| GBPJPY | 31434 | 2023-03 74%, 2023-04 62%, 2023-05 75%, 2023-06 71%, 2023-07 68%, 2026-11 46% | 5.0 pip | no |
| NZDJPY | 31436 | 2023-03 74%, 2023-04 62%, 2023-05 75%, 2023-06 71%, 2023-07 68%, 2026-11 46% | 3.0 pip | no |
| USDJPY | 31401 | 2023-03 74%, 2023-04 63%, 2023-05 74%, 2023-06 71%, 2023-07 69%, 2026-11 46% | 2.5 pip | no |

## Notes and flags

* Spread: AUDJPY 0.6 pip is measured (the median MT5 fill minus the HistData open on the 173 matched AR entries). GBPJPY 1.2 pip is an assumption, twice the AUDJPY measurement, because no GBPJPY report exists to calibrate against. Every symbol also gets a 2x run.
* The spread filter (0.15 x ATR(14,H4)) needs 3-5 pips at the 5th percentile of ATR, so it never fires at any spread used here. The spread only reaches the results through the short-side stop and target triggers, which is why doubling it moves expectancy by 0.04R at most.
* Concentration: in every symbol so far the whole result is a handful of 6R target hits. See the ex-6R column. The module is a lottery profile and the sample is 70-85 trades, so treat the expectancy as unresolved rather than established.
* Challenge: pass = balance reaches +8% from the start of the run, fail = balance falls 7% from the peak reached inside that run, unresolved = the trade history ended first. "Months" is calendar time from the first entry of the run to the passing exit.
* Gaps are flat time between one exit and the next entry, not time in a position.

## Years where the ENGINE produced no BO trades (full years 2018-2025; 2026 is partial, ends 2026-11-13)

These are engine counts only. A year is a regime silence only where an MT5 run also shows zero.

| symbol | engine zero-BO years | engine n in that year | MT5 BO n in 2024 | reading |
|---|---|---|---|---|
| AUDJPY | none | - | 6 | MT5 report available: 6 BO trades in 2024, engine 6 |
| EURJPY | none | - | n/a | no MT5 report for this symbol; engine count only |
| GBPJPY | 2024 | 0 | 1 | engine 0, MT5 1 (2024.11.26 20:00 sell). An engine MISS, not a regime silence. That bar is complete in HistData and 4 of the 5 gates pass; the 20-bar Donchian test misses by 0.9 pip (c1 192.527 vs low 192.518). Across 2024 there were 52 Donchian sell breakouts and all were filtered: squeeze 43, closepos 10, trend 20, bar range 1 (overlapping). |
| NZDJPY | none | - | n/a | no zero-trade year; thinnest year 2022 and 2026 with 5 each |
| USDJPY | none | - | n/a | no zero-trade year, but 2024 has only 2 trades and 2026 3 (partial). H4 bars closing below the H4 EMA200 by year: 2018 37%, 2019 50%, 2020 69%, 2021 27%, 2022 26%, 2023 34%, 2024 32%, 2025 43%, 2026 32% - in line with the other symbols, so the sell side was not starved. It simply lost money. |

## The six: every cap hit (R >= 5.9) with its date, and whether it is shared

| symbol | entry date | R | held d | move (yen / %) | event (candidate) | within 10d of another symbol | open at the same time as another symbol |
|---|---|---|---|---|---|---|---|
| AUDJPY | 2019.06.12 | +6.00 | 6.0 | 1.28 / 1.70% | mid-June 2019 risk-off (no single event identified) | - | - |
| AUDJPY | 2019.07.23 | +6.00 | 9.1 | 2.49 / 3.30% | exits on the 2019-08-01 tariff escalation | - | - |
| AUDJPY | 2020.02.24 | +6.00 | 3.9 | 3.18 / 4.35% | coincides with the COVID risk-off week | GBPJPY 2020.02.24 (+0 d), NZDJPY 2020.02.24 (+0 d) | GBPJPY 2020.02.24, NZDJPY 2020.02.24 |
| AUDJPY | 2021.11.26 | +6.00 | 7.7 | 3.47 / 4.20% | coincides with the Omicron announcement (2021-11-26) | - | - |
| AUDJPY | 2024.07.31 | +6.00 | 2.5 | 3.90 / 3.90% | coincides with the BOJ hike and the 2024-08-02 carry unwind | - | - |
| AUDJPY | 2026.09.23 | +6.00 | 6.4 | 2.39 / 2.15% | unidentified (post-2024 event, no label available) | - | - |
| EURJPY | 2018.05.23 | +6.00 | 6.2 | 4.34 / 3.34% | coincides with the late-May 2018 Italian political crisis (same day as GBPJPY) | GBPJPY 2018.05.23 (+0 d) | GBPJPY 2018.05.23 |
| EURJPY | 2020.01.23 | +6.00 | 5.2 | 1.69 / 1.39% | coincides with the first COVID risk-off day (2020-01-23 Wuhan lockdown) | - | - |
| EURJPY | 2023.12.07 | +6.00 | 0.5 | 3.74 / 2.37% | coincides with the 2023-12-07 BOJ policy-shift comments (same day as GBPJPY) | GBPJPY 2023.12.07 (+0 d) | GBPJPY 2023.12.07 |
| GBPJPY | 2018.05.23 | +6.00 | 6.2 | 4.62 / 3.12% | coincides with the late-May 2018 Italian political crisis | EURJPY 2018.05.23 (+0 d) | EURJPY 2018.05.23 |
| GBPJPY | 2019.01.02 | +6.00 | 0.7 | 3.62 / 2.60% | coincides with the 2019-01-03 JPY flash crash | - | - |
| GBPJPY | 2020.02.24 | +6.00 | 13.2 | 6.54 / 4.57% | coincides with the COVID risk-off week | AUDJPY 2020.02.24 (+0 d), NZDJPY 2020.02.24 (+0 d) | AUDJPY 2020.02.24, NZDJPY 2020.02.24 |
| GBPJPY | 2021.08.13 | +6.00 | 4.8 | 1.98 / 1.30% | mid-August 2021 risk-off (no single event identified) | - | - |
| GBPJPY | 2023.12.07 | +6.00 | 0.6 | 3.43 / 1.86% | coincides with the 2023-12-07 BOJ policy-shift comments | EURJPY 2023.12.07 (+0 d) | EURJPY 2023.12.07 |
| GBPJPY | 2026.09.02 | +6.00 | 4.8 | 5.52 / 2.57% | unidentified (post-2024 event, no label available) | - | - |
| NZDJPY | 2020.02.24 | +6.00 | 3.7 | 2.33 / 3.32% | coincides with the COVID risk-off week (shared with AUDJPY and GBPJPY) | AUDJPY 2020.02.24 (+0 d), GBPJPY 2020.02.24 (+0 d) | AUDJPY 2020.02.24, GBPJPY 2020.02.24 |
| USDJPY | 2018.12.17 | +6.00 | 3.1 | 2.06 / 1.82% | coincides with the mid-December 2018 equity selloff into the FOMC hike | - | - |
| USDJPY | 2020.09.08 | +6.00 | 12.7 | 1.97 / 1.86% | coincides with the early-September 2020 equity pullback | - | - |

## Overlap matrix: cap hits of A within 10 calendar days of a cap hit of B

| | AUDJPY | EURJPY | GBPJPY | NZDJPY | USDJPY |
|---|---|---|---|---|---|
| AUDJPY | 6/6 | 0/6 | 1/6 | 1/6 | 0/6 |
| EURJPY | 0/3 | 3/3 | 2/3 | 0/3 | 0/3 |
| GBPJPY | 1/6 | 2/6 | 6/6 | 1/6 | 0/6 |
| NZDJPY | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 |
| USDJPY | 0/2 | 0/2 | 0/2 | 0/2 | 2/2 |

Cell = number of A's cap hits that have a B cap hit within 10 days, out of A's total.

## Are the symbols one bet? (pairwise)

| pair | cap hits within 10d | position-days shared | trades with a concurrent trade in the other symbol |
|---|---|---|---|
| AUDJPY / EURJPY | 0 of 6 | 98 of 330 (30% of AUDJPY position-days) | AUDJPY 34/84, EURJPY 34/74 |
| AUDJPY / GBPJPY | 1 of 6 | 88 of 330 (27% of AUDJPY position-days) | AUDJPY 31/84, GBPJPY 30/70 |
| AUDJPY / NZDJPY | 1 of 6 | 114 of 330 (35% of AUDJPY position-days) | AUDJPY 40/84, NZDJPY 39/75 |
| AUDJPY / USDJPY | 0 of 6 | 66 of 330 (20% of AUDJPY position-days) | AUDJPY 26/84, USDJPY 25/68 |
| EURJPY / GBPJPY | 2 of 3 | 98 of 290 (34% of EURJPY position-days) | EURJPY 29/74, GBPJPY 32/70 |
| EURJPY / NZDJPY | 0 of 3 | 67 of 290 (23% of EURJPY position-days) | EURJPY 25/74, NZDJPY 24/75 |
| EURJPY / USDJPY | 0 of 3 | 61 of 290 (21% of EURJPY position-days) | EURJPY 26/74, USDJPY 23/68 |
| GBPJPY / NZDJPY | 1 of 6 | 77 of 266 (29% of GBPJPY position-days) | GBPJPY 24/70, NZDJPY 24/75 |
| GBPJPY / USDJPY | 0 of 6 | 47 of 266 (18% of GBPJPY position-days) | GBPJPY 21/70, USDJPY 21/68 |
| NZDJPY / USDJPY | 0 of 1 | 38 of 268 (14% of NZDJPY position-days) | NZDJPY 21/75, USDJPY 20/68 |
