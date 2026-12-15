# BO-only family test (InpUseBO on, InpUseAR off, BO-SELL only, TP/RF off)

Identical source logic, identical clock mapping (+8h before 2025-03-30, +7h after),
identical gating (one position, 3/day, 2-loss pause). Nothing re-tuned per symbol.

## Main table

| symbol | spread | n | per yr | sum R | exp R | exp R ex-6R | win% | avg win R | avg loss R | full-stop% | max DD R | gap med d | gap p90 d | gap max d | gaps>30d | zero yrs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDJPY | 0.6 pip | 84 | 9.7 | +30.6 | +0.364 | -0.069 | 39.3% | +2.15 | -0.79 | 40.5% | 8.16 | 17.9 | 85.1 | 217.1 | 31% | none |
| GBPJPY | 1.2 pip | 70 | 8.1 | +29.4 | +0.419 | -0.104 | 44.3% | +1.99 | -0.83 | 40.0% | 6.31 | 20.9 | 104.0 | 394.2 | 42% | 2024 |

## Rolling challenge: every start index, +8% before a 7% drawdown from peak

| symbol | risk/trade | starts | pass | fail | unresolved | months to pass (median) | (p90) |
|---|---|---|---|---|---|---|---|
| AUDJPY | 0.5% | 84 | 26% | 0% | 74% | 16.8 | 28.4 |
| AUDJPY | 0.7% | 84 | 38% | 0% | 62% | 14.1 | 32.4 |
| AUDJPY | 1.0% | 84 | 48% | 18% | 35% | 11.0 | 23.8 |
| GBPJPY | 0.5% | 70 | 21% | 0% | 79% | 33.1 | 55.5 |
| GBPJPY | 0.7% | 70 | 34% | 0% | 66% | 28.8 | 46.2 |
| GBPJPY | 1.0% | 70 | 47% | 0% | 53% | 10.5 | 31.3 |

## Trades by year

| symbol | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | total |
|---|---|---|---|---|---|---|---|---|---|---|
| AUDJPY | 11 | 14 | 9 | 9 | 10 | 9 | 6 | 9 | 7 | 84 |
| GBPJPY | 9 | 12 | 11 | 7 | 12 | 7 | 0 | 6 | 6 | 70 |

## Spread sensitivity (expectancy in R)

| symbol | spread applied | expectancy | sum R | max DD R | at 2x spread: expectancy | sum R | max DD R |
|---|---|---|---|---|---|---|---|
| AUDJPY | 0.6 pip | +0.364 | +30.6 | 8.16 | +0.324 | +27.6 | 8.18 |
| GBPJPY | 1.2 pip | +0.419 | +29.4 | 6.31 | +0.419 | +29.3 | 6.31 |

## Data coverage

| symbol | median M1 bars/month | thin months (<80% of median) | 0.15xATR4 at p05 | spread binds? |
|---|---|---|---|---|
| AUDJPY | 31463 | 2023-03 74%, 2023-04 63%, 2023-05 74%, 2023-06 71%, 2023-07 69%, 2026-11 46% | 3.1 pip | no |
| GBPJPY | 31434 | 2023-03 74%, 2023-04 62%, 2023-05 75%, 2023-06 71%, 2023-07 68%, 2026-11 46% | 5.0 pip | no |

## Notes and flags

* Spread: AUDJPY 0.6 pip is measured (the median MT5 fill minus the HistData open on the 173 matched AR entries). GBPJPY 1.2 pip is an assumption, twice the AUDJPY measurement, because no GBPJPY report exists to calibrate against. Every symbol also gets a 2x run.
* The spread filter (0.15 x ATR(14,H4)) needs 3-5 pips at the 5th percentile of ATR, so it never fires at any spread used here. The spread only reaches the results through the short-side stop and target triggers, which is why doubling it moves expectancy by 0.04R at most.
* Concentration: in every symbol so far the whole result is a handful of 6R target hits. See the ex-6R column. The module is a lottery profile and the sample is 70-85 trades, so treat the expectancy as unresolved rather than established.
* Challenge: pass = balance reaches +8% from the start of the run, fail = balance falls 7% from the peak reached inside that run, unresolved = the trade history ended first. "Months" is calendar time from the first entry of the run to the passing exit.
* Gaps are flat time between one exit and the next entry, not time in a position.

## Years with zero trades (full years 2018-2025; 2026 is partial, ends 2026-11-13)

| symbol | zero-trade years | count | why |
|---|---|---|---|
| AUDJPY | none | 0 |  |
| GBPJPY | 2024 | 1 | only 25% of H4 bars closed below the H4 EMA200 that year (lowest in the sample); the sell-only config plus trend filter produced no signal |

## The six: every cap hit (R >= 5.9) with its date, and whether it is shared

| symbol | entry date | R | held d | move (yen / %) | event (candidate) | within 10d of another symbol | open at the same time as another symbol |
|---|---|---|---|---|---|---|---|
| AUDJPY | 2019.06.12 | +6.00 | 6.0 | 1.28 / 1.70% | mid-June 2019 risk-off (no single event identified) | - | - |
| AUDJPY | 2019.07.23 | +6.00 | 9.1 | 2.49 / 3.30% | exits on the 2019-08-01 tariff escalation | - | - |
| AUDJPY | 2020.02.24 | +6.00 | 3.9 | 3.18 / 4.35% | coincides with the COVID risk-off week | GBPJPY 2020.02.24 (+0 d) | GBPJPY 2020.02.24 |
| AUDJPY | 2021.11.26 | +6.00 | 7.7 | 3.47 / 4.20% | coincides with the Omicron announcement (2021-11-26) | - | - |
| AUDJPY | 2024.07.31 | +6.00 | 2.5 | 3.90 / 3.90% | coincides with the BOJ hike and the 2024-08-02 carry unwind | - | - |
| AUDJPY | 2026.09.23 | +6.00 | 6.4 | 2.39 / 2.15% | unidentified (post-2024 event, no label available) | - | - |
| GBPJPY | 2018.05.23 | +6.00 | 6.2 | 4.62 / 3.12% | coincides with the late-May 2018 Italian political crisis | - | - |
| GBPJPY | 2019.01.02 | +6.00 | 0.7 | 3.62 / 2.60% | coincides with the 2019-01-03 JPY flash crash | - | - |
| GBPJPY | 2020.02.24 | +6.00 | 13.2 | 6.54 / 4.57% | coincides with the COVID risk-off week | AUDJPY 2020.02.24 (+0 d) | AUDJPY 2020.02.24 |
| GBPJPY | 2021.08.13 | +6.00 | 4.8 | 1.98 / 1.30% | mid-August 2021 risk-off (no single event identified) | - | - |
| GBPJPY | 2023.12.07 | +6.00 | 0.6 | 3.43 / 1.86% | coincides with the 2023-12-07 BOJ policy-shift comments | - | - |
| GBPJPY | 2026.09.02 | +6.00 | 4.8 | 5.52 / 2.57% | unidentified (post-2024 event, no label available) | - | - |

## Overlap matrix: cap hits of A within 10 calendar days of a cap hit of B

| | AUDJPY | GBPJPY |
|---|---|---|
| AUDJPY | 6/6 | 1/6 |
| GBPJPY | 1/6 | 6/6 |

Cell = number of A's cap hits that have a B cap hit within 10 days, out of A's total.

## Are the symbols one bet? (pairwise)

| pair | cap hits within 10d | position-days shared | trades with a concurrent trade in the other symbol |
|---|---|---|---|
| AUDJPY / GBPJPY | 1 of 6 | 88 of 330 (27% of AUDJPY position-days) | AUDJPY 31/84, GBPJPY 30/70 |
