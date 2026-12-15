# 08. Portfolio research: what the surviving book is worth

13 December 2026. Ledger rows T1199 to T1206. This document uses only families that survive the stop-fill audit.

## 1. Scope, and what is excluded

| family | in the portfolio | reason |
|---|---|---|
| NSXUSD A3 trailed | yes | minute-data engine, high and low tested each bar |
| XAUUSD A2 trailed | yes | same |
| XAUUSD A3 trailed | yes | same |
| XAUUSD B1 trailed | yes | same |
| Options expiry week | yes | daily bars but high and low tested each bar; unchanged under the gap rule |
| Month-end, 5-session hold | yes | same; one bad print excluded, see section 6 |
| FX A1 London range | included, flagged | clean on the fill defect but its net of +0.0237R is the same order as its unquantified one-minute fill error |
| FX A2 Asian range | included, flagged | same, net +0.0172R |
| FX relative value, 28 pairs | excluded | net -0.0036R measured on minute data. Dead |
| Index relative value | excluded | net -0.0768R measured on minute data. Dead |
| Metals and energy relative value | excluded | same code path as the dead families, not re-measured |
| Nikkei A2 | excluded | removed from the book at the user's instruction |

## 2. Correlation of daily net R across the eight surviving families

| | A1 FX | A2 FX | NSXUSD | XAU A2 | XAU A3 | XAU B1 | expiry | month-end |
|---|---|---|---|---|---|---|---|---|
| A1 FX | 1.00 | 0.45 | 0.01 | 0.08 | 0.00 | 0.03 | -0.01 | -0.00 |
| A2 FX | 0.45 | 1.00 | 0.02 | 0.07 | -0.00 | 0.04 | 0.02 | -0.02 |
| NSXUSD | 0.01 | 0.02 | 1.00 | 0.01 | 0.00 | -0.01 | -0.01 | 0.02 |
| XAU A2 | 0.08 | 0.07 | 0.01 | 1.00 | 0.28 | 0.52 | -0.01 | 0.04 |
| XAU A3 | 0.00 | -0.00 | 0.00 | 0.28 | 1.00 | 0.29 | -0.01 | 0.00 |
| XAU B1 | 0.03 | 0.04 | -0.01 | 0.52 | 0.29 | 1.00 | -0.02 | 0.05 |
| expiry | -0.01 | 0.02 | -0.01 | -0.01 | -0.01 | -0.02 | 1.00 | -0.00 |
| month-end | -0.00 | -0.02 | 0.02 | 0.04 | 0.00 | 0.05 | -0.00 | 1.00 |

Two clusters and nothing else: the two FX range cells at 0.45, and the three gold cells at 0.28 to 0.52. The Nasdaq is independent of everything. The two calendar families are independent of everything, including each other.

Participation ratio 6.87 out of 8, eigenvalues 1.78, 1.43, 1.02, 1.00, 0.97, 0.77, 0.55, 0.48. The ratio is close to the count because the correlation structure is nearly block-diagonal, and it is not extrapolated here: the currency cross showed that this measure does not translate into a ratio gain.

### Correlation in each family's worst decile of days

| family | worst decile | its mean on those days | the other seven families, same days |
|---|---|---|---|
| A1 FX | 536 days | -6.53R | -0.358R |
| A2 FX | 543 days | -5.98R | -0.242R |
| NSXUSD | 238 days | -1.15R | +0.010R |
| XAU A2 | 316 days | -1.08R | -0.066R |
| XAU A3 | 296 days | -1.09R | -0.057R |
| XAU B1 | 302 days | -0.91R | +0.001R |
| expiry | 77 days | -8.75R | -0.049R |
| month-end | 22 days | -8.77R | +0.193R |

The FX cells co-fail with the rest of the book. The gold cluster co-fails mildly with itself. The Nasdaq and both calendar families fail alone, and on the month-end family's worst days the rest of the book is up. That is the diversification that matters, and it is confined to four of the eight families.

## 3. The combined book through the account simulator

Verified rules: phase 1 target +8 percent of 5,000, phase 2 a fresh 5,000 with its own floor and a +5 percent target, both floors at 4,500, both phases inside 60 calendar days, daily loss limit 3 or 5 percent of the phase's initial balance, minimum three trading days per phase on the 5 percent configuration and none on the 3 percent. Risk per trade as a percentage of the phase's initial balance, open risk capped at 2 percent of equity with proportional sizing.

| book | window | risk per trade | pass | breach | still open at day 60 |
|---|---|---|---|---|---|
| four cells, Nasdaq and three gold | full 2008-2025, 109 blocks | 0.25 pct | 5 of 109 | 1 of 109 | 83.5 pct |
| four cells | full | 0.50 pct | 2 of 109 | 36 of 109 | 54.1 pct |
| four cells | full | 1.00 pct | 1 of 109 | 77 of 109 | 17.4 pct |
| four cells | decade 2016-2025, 60 blocks | 0.25 pct | 5 of 60 | 1 of 60 | 90.0 pct |
| four cells | decade | 0.50 pct | 2 of 60 | 28 of 60 | 50.0 pct |
| four cells | recent 2021-2025, 30 blocks | 0.25 pct | 2 of 30 | 1 of 30 | 90.0 pct |
| four cells | recent | 0.50 pct | 0 of 30 | 13 of 30 | 56.7 pct |
| clean six, no FX | decade | 0.25 pct | 1 of 60 | 1 of 60 | 96.7 pct |
| clean six | decade | 0.50 pct | 1 of 60 | 25 of 60 | 56.7 pct |
| all eight | decade | 0.25 pct | 2 of 60 | 5 of 60 | 88.3 pct |
| all eight | decade | 0.50 pct | 5 of 60 | 9 of 60 | 76.7 pct |
| all eight | decade | 1.00 pct | 6 of 60 | 11 of 60 | 71.7 pct |

Two facts about that table. The 3 percent and 5 percent daily variants produce identical results in every row, because the daily limit never binds: every breach is the static floor. And the pass rate never gets near the bar: the best cell in the whole grid is 6 of 60 blocks, 10.0 percent, for the eight-family book at one percent per trade, and there the breach rate is 11 of 60. Raising risk buys pass rate and breach rate together, which is the conflict this programme found at the start and has now confirmed on a book that is clean on fills.

The best admissible row in the whole grid, meaning breach under 10 percent, is the four-cell book at a quarter of a percent per trade on the decade window: 5 passes in 60 blocks, 1 breach, and 90 percent of attempts still open at day 60.

## 4. The honest ceiling

| book | 2008-2025 | 2016-2025 | 2021-2025 |
|---|---|---|---|
| four cells, Nasdaq and three gold | +0.402 (CI +0.233 to +0.581) | +0.498 (CI +0.261 to +0.746) | +0.504 (CI +0.175 to +0.878) |
| clean six, no FX | +0.364 (CI +0.184 to +0.555) | +0.475 (CI +0.215 to +0.771) | +0.655 (CI +0.294 to +1.126) |
| all eight | +0.410 (CI +0.218 to +0.635) | +0.340 (CI +0.088 to +0.597) | +0.514 (CI +0.158 to +0.982) |
| calendar families only | +0.113 (CI -0.071 to +0.301) | +0.235 (CI -0.018 to +0.543) | +0.385 (CI +0.025 to +0.818) |

Intervals are circular block bootstraps on 60-day blocks, 6,000 resamples.

The ceiling of this programme is a 60-day ratio of about 0.50 on the decade anchor and about 0.65 on the recent one, for the six-family book that excludes the two FX cells. Against a target of 2.0 that is a factor of three to four.

What it would take to reach 2.0, measured rather than extrapolated: at a fixed per-trade edge the ratio scales with the square root of the number of effective independent trades, so a factor of three needs nine times the effective count. The eight families here carry about 6.9 effective bets and the environment contains no additional instrument family with a measured cost and a long history that would supply nine times that. The route is closed by the same dimensionality finding that closed it for the currency cross.

## 5. What the portfolio is actually good for

The four-cell book, full history 2008 to 2025, 243.3R over 18.0 years, 2.22R per 60 days:

| risk per trade | annual return | maximum drawdown | breach probability in a 60-day window |
|---|---|---|---|
| 0.25 pct | +3.38 pct | -5.04 pct | 1 of 60 blocks on the decade window |
| 0.50 pct | +6.74 pct | -9.89 pct | 28 of 60 blocks |

The six-family book, 205.1R over the same span: +2.85 percent a year at a quarter percent with a 6.73 percent drawdown.

So the honest statement is that this book is a low-return, low-drawdown stream that is not a challenge strategy and is not a business. At the only risk level where it respects the breach ceiling it returns about three percent a year with a five percent drawdown. It has a positive expectancy, it survives an honest execution convention, and it is roughly a third of a percent of the return a funded account needs inside 60 days.

## 6. The impossible-move scan

Every family's trades were scanned for an implied price move, the absolute gross R multiplied by the risk distance in basis points, above 2,000bp.

| family | trades | worst implied move | trades over 2,000bp | over 1,000bp |
|---|---|---|---|---|
| A1 FX | 35,362 | 1,086bp | 0 | 1 |
| A2 FX | 41,285 | 774bp | 0 | 0 |
| NSXUSD A3 | 2,374 | 882bp | 0 | 0 |
| XAU A2 | 3,153 | 882bp | 0 | 0 |
| XAU A3 | 2,951 | 826bp | 0 | 0 |
| XAU B1 | 3,012 | 802bp | 0 | 0 |
| expiry week | 10,171 | 756bp | 0 | 0 |
| month-end, bad print removed | 2,609 | 618bp | 0 | 0 |

One trade in the whole record exceeded the threshold and it was found and removed: GRXEUR on 2023-11-30, risk distance 82.6bp, booked at +331.09R, implying a 273 percent move in ten sessions. It is a bad print in the GRXEUR series, the same 2023 hole recorded in ledger row T601 and never patched for that instrument. Under the capped stop convention it was invisible because the loss was truncated at one R; the same truncation would have hidden any other outlier of the same kind, which is why the scan was run across every family rather than only the one where it was found. No other family contains one.

## 7. The two falsified mechanisms

| mechanism | prediction | measurement | verdict |
|---|---|---|---|
| Index flow: a dislocation is a liquidity or flow event, so reversion should be largest late in the session and in thin liquidity | larger reversion in the last hours of the US session, smaller at the open | open bucket -0.0926R (t -0.60), mid-session +0.1607 (t +1.44), last hours -0.2183 (t -1.40), outside US hours +0.1603 (t +1.43). No bucket distinguishable from zero, the late bucket the worst | falsified |
| Metals regime: gold, silver and platinum became more mean-reverting after 2020 through the pandemic dislocation and the 2022 rate shock | the convergence should be tied to a state variable observable before 2020 | the metals block was positive only in the test window and flat in eight years of training, and the whole relative value construction is dead under an honest fill, so there is nothing left to explain | superseded: the family did not survive the fill audit |

Both are recorded so that neither is rebuilt. The metals entry is superseded rather than falsified and should be read as such.

## 8. What this document does not claim

It does not claim the four-cell book is validated. The Nasdaq and gold cells have one implementation each, no third-hand audit, and their published nets carry an unquantified one-minute fill error of 1 to 3 percent of one R. The two FX cells carry an error of the same order as their entire edge and should not be quoted until engine5 is re-run with the open-gap fill. The simulator in section 3 is my own implementation of the verified rules, not the rebuilt simulator owned by the account-mechanics task.
