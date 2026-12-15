# Strategy inventory, rounds 1-21 (as of 2026-12-06)
Everything below is net of measured bid/ask plus commission, with discovery/holdout and a null that
matches the search. Verdicts are against the bar used throughout: a net edge above its null, positive
in both halves, from a fixed pre-registered rule.

## Verified cost-net positive (1)
| # | Rule | Evidence | File |
|---|------|----------|------|
| 1 | FOMC pre-announcement drift: long a 7-instrument basket (US500, US30, NAS100, DAX, gold, silver, WTI) for the 48h ending at the 14:00 ET print, equal-risk weights | 85 events 2015-2026. Case A 32.10 bp/event, t 2.98, Sharpe 1.02, disc 34.49 / hold 28.69, n=68 with trailing history. Positive on 7 of 7 instruments. Present in 14 of 14 equity indices across four continents, largest in US indices. Weekday-matched null p=0.003 | fx45_fomc.csv, fx45_fomc_wide_old.csv, fx45_fomc_wide_new.csv |

## Real, published, and dead by 2021 (1)
| 2 | Month-end dollar rebalancing flow into the London 16:00 fix | 2015-2020 net +7.20 bp/event t 2.14 (window A) ; 2021-2026 net -0.91 bp t -0.23. Even alive it was 0.86%/yr at 0.88% vol | fx45_monthend_fx.csv |

## Mechanism-consistent but below the null (1)
| 3 | Quad-witching close: short the last 3 hours of the third Friday in Mar/Jun/Sep/Dec | +17.07 bp net, t 1.88, all three US indices agree; max-Sharpe null 95th 0.89 vs actual 0.54 (77th percentile) | fx45_quadwitching.csv |

## Positive but not established (1)
| 4 | Pre-holiday long (day before a US market holiday) | +9.35 bp net, t 1.32, weekday-matched p 0.15-0.32, holdout beats discovery (regime-artifact pattern) | fx45_calendar.csv |

## Failed (17)
| 5 | Time-series momentum, Seykota proxy | best 0.336 net Sharpe of 183 specs, weekday-matched null median 0.58 | fx45_grid.csv |
| 6 | Stock momentum, J Law proxy | best 0.234, null 37th percentile, 0/16 specs above 0.3 in both halves | fx45_stockmom.csv |
| 7 | 5:1 reward/risk breakout, PTJ proxy | best 0.265, null 69th percentile, 7,065 trades | fx45_stock_rmulti.csv |
| 8 | Support/resistance levels, price-action proxy | 0 of 36 specs positive net; gross 0.012 bp/hour against 0.05 cost | fx45_sr.csv |
| 9 | CPI pre-announcement drift | 1.49 bp, weekday-matched p 0.043, withdrawn | fx45_event_drift.csv |
| 10 | NFP pre-announcement drift | -0.08 bp, uninformative | fx45_event_drift.csv |
| 11 | ECB pre-announcement drift | 0.56 bp against a pre-registered 1.5 requirement, DAX 0.14 | - |
| 12 | FOMC minutes pre-release drift | +5.86 bp t 0.50, holdout negative; combined calendar dilutes to holdout -5.06 | - |
| 13 | Turn of the month | +5.50 bp gross = the unconditional +4.73 bp day; null p 0.50; net +0.73 t 0.16 | fx45_calendar.csv |
| 14 | Week after monthly options expiry | no weakness; post-OPEX days ran +8.7 bp against a +4.7 unconditional | fx45_calendar.csv |
| 15 | Quarter-end last-day long | +12.89 bp t 0.96, discovery +23.61 / holdout -2.12 | - |
| 16 | Intraday momentum (Gao et al.) | gross -0.03 bp/day t -0.05 | fx45_calendar.csv |
| 17 | Intraday reversal of the overnight gap (Lou et al.) | gross -0.49 bp/day t -0.38 | - |
| 18 | Betting against beta, crude | best 0.107, null 41st percentile, all holdouts negative | fx45_stock_bab.csv |
| 19 | 52-week-high momentum (George & Hwang) | best 0.207, null 54th percentile, worse than plain momentum | fx45_stock_pth.csv |
| 20 | PEAD, largest-quarterly-move proxy | 0 of 4 specs positive | fx45_stock_pead.csv |
| 21 | PEAD, real SEC 8-K 2.02 dates | best 0.278, null 58th percentile, holdout 0.179; raw 20-day +0.54% t 1.36 | fx45_stock_pead_real.csv |
| 22 | MAX effect (Bali et al.) | long-only 0.126, long-short -0.102 (the short leg does not work here) | fx45_stock_max_seas.csv |
| 23 | Same-month seasonality (Heston & Sadka) | -0.251 long-only, -0.316 long-short | fx45_stock_max_seas.csv |

## The arithmetic that does not move
Eight dated events a year at 32 bp is about 2.6%/yr at native size. The challenge wants +8% in 45
days, which is roughly +8% from one and a half events. No arrangement of the verified edges reaches
that without leverage, and leverage is excluded. The binding constraint is the number of dated events
with a verified premium, not the supply of untested anomalies.
