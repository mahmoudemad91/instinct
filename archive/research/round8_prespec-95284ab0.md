ROUND 8 PRESPEC (written before any strategy result was computed)
Data: FRED daily spot FX (G10 vs USD: EUR GBP JPY CHF CAD AUD NZD SEK NOK), FRED 3M interbank rates, FRED/OECD CPI, Yahoo daily futures/index closes (28 markets).
Window: 2001-01 to 2025-03 (CPI ends 2025-03 for most countries). Discovery 2001-2019, holdout 2020-01 to 2025-03. Extra forward check 2025-04 to 2026-11 for non-value strategies. All windows already opened by the world/past rounds, so holdout is not clean; it is only a check on rules that have no fitted parameters.
Attempts (8, fixed, no tuning, monthly rebalance, signal lag 1 day, target 10% vol via trailing 63d vol):
 1 FX carry: long top3/short bottom3 by 3M rate differential (rate lagged 1 month)
 2 FX cross-sectional momentum: 12-1 month return, top3/bottom3
 3 FX value: real exchange rate vs its own 5y mean (CPI lagged 2m monthly, 4m quarterly), long cheapest 3 / short richest 3
 4 FX time-series trend: sign of 12m return, equal risk, 9 pairs
 5 Futures time-series trend: sign of 12m (skip 1m) return, inverse-vol, 28 markets
 6 Futures trend 50/200d MA sign, inverse-vol, 28 markets
 7 FX combo: equal-risk average of 1,2,3
 8 Diversified: equal-risk average of 7 and 5
Costs: FX 2 bps per unit of turnover, futures/indices 4 bps. Carry earned via rate differential. Futures price changes beyond +-12% in a day set to 0 (roll/data break filter).
Bar to call something an edge: net Sharpe >= 0.77 in BOTH discovery and holdout AND Bonferroni (8 trials) one-sided p < 0.05 on full sample AND beats zero-drift baseline in the challenge sim. Round 7 found ~70% pass needs ~0.77 net Sharpe.
Challenge sim: 8% then 5% targets, 10% static max loss, 5% daily loss, 3 day min, daily closes, rolling starts, 250 trading day cap (unfinished = not passed), vol grid 4-20%. Baseline: zero-drift gaussian at same vol.
