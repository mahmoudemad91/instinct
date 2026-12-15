# 08. Portfolio research: what the surviving book is worth

Version 1.3, 13 December 2026. Ledger rows T1199 to T1213. This document uses only families that survive the stop-fill audit.

Changes in 1.3: the relative value row in section 1 is corrected. It described the -0.0036R as 28 pairs measured on minute data; it was four pairs, and the 28-combination cross had never been minute-resolved. It has been now, and section 1a records the result: the cell is negative on minute fills across all 28 combinations.

Changes in 1.2: section 3a now carries the verified engine's four-cell rows, labelled by engine in the table header, and prints a live-block column so every full-span row reconciles against its own denominator. Section 8 is rewritten to separate what the reconciliation established from what it did not, and adds the adverse-excursion gap that leaves the floating rule untested.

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
| FX relative value, 28 combinations | excluded | net -0.0832R on 1-minute fills over 7,101 trades. Dead. See 1a |
| Index relative value | excluded | net -0.0768R measured on minute data. Dead |
| Metals and energy relative value | excluded | same code path as the dead families, not re-measured |
| Nikkei A2 | excluded | removed from the book at the user's instruction |

### 1a. The relative value family, minute-resolved

This family was excluded in version 1.0 on a figure that was mislabelled. The measurement was -0.0036R, it was real, and it was made on **four** combinations of the 28, not on 28. The remaining 24 had only ever been measured on daily closes, where the family looked healthy. This version closes that gap.

Signals are unchanged: 60-day rolling beta, entry at the next day's open of the spread, stop at 1R, target the fitted mean, ten-day cap. Only the fill convention differs. One run resolves the stop and the target on daily closes, the other on one-minute closes with an open-gap check on each bar's open. Because a faster exit frees the signal generator sooner, the minute run takes more signals than the daily run: 7,101 trades against 5,393.

| book | fill | trades | net R | win pct | sd | excess kurtosis | ratio 2016-2025 | ratio 2021-2025 |
|---|---|---|---|---|---|---|---|---|
| 28 combinations | daily closes | 5,393 | +0.1697 | 44.1 | 1.412 | +1.17 | +0.506 [+0.228, +0.826] | +0.306 [+0.070, +0.627] |
| 28 combinations | 1-minute closes | 7,101 | -0.0832 | 35.9 | 1.301 | +0.48 | -0.182 [-0.507, +0.196] | -0.327 [-0.572, -0.050] |
| four combinations | daily closes | 786 | +0.2853 | 48.9 | 1.434 | -0.23 | +0.554 [+0.397, +0.780] | +0.466 [+0.262, +0.658] |
| four combinations | 1-minute closes | 1,044 | -0.0077 | 38.7 | 1.352 | -0.38 | +0.045 [-0.113, +0.223] | -0.020 [-0.367, +0.234] |

Intervals are circular block bootstraps on 60-day blocks, 6,000 resamples. The four combinations are EURUSD/GBPUSD, EURJPY/GBPJPY, EURUSD/USDCHF and USDCAD/AUDUSD.

Two things this settles.

The four that failed first were not the worst of the set. On minute fills they come out at -0.0077R while the remaining 24 average about -0.095R. If anything the four were the better half. Only 2 of the 28 combinations are positive on minute fills, and the best of them, EURJPY/GBPJPY, is +0.0918R.

And the loss is a fill effect, not a selection effect. Pairing the same signal days in both runs, 4,439 trades appear in both, and the daily run gives them +0.1771R where the minute run gives -0.0627R. That is a mean change of -0.2398R per trade from the fill convention alone, on identical entries. A family whose entire apparent edge is worth less than the difference between two honest fill conventions has no edge to measure.

The conclusion is that the relative value cell is dead on all 28 combinations, not only on the four that happened to be checked first. Any pass rate computed from it, including the 40.2 percent at 5.5 percent breach in the required-drift audit, rests on the daily-close convention and does not survive the minute one.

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

Verified rules: phase 1 target +8 percent of 5,000, phase 2 a fresh 5,000 with its own floor and a +5 percent target, both floors at 4,500, both phases inside 60 calendar days, daily loss limit 3 or 5 percent of the higher of the opening balance and the opening equity at midnight platform time, reset every day, minimum three trading days per phase on the 5 percent configuration and none on the 3 percent. Risk per trade as a percentage of the phase's initial balance. No open-risk cap in either engine, because the verified engine does not model one. Section 3b reports what a 2 percent cap would have done, because an earlier version of this document carried one.

Blocks are 60 calendar days, started every 60 days from the window's first date. A block with no trade in any family is neither a pass nor a breach, so pass plus breach plus still open equals the live column, not the block count. On the decade and recent windows the two are the same number because every block there contains a trade; on the full span they differ and the live column is printed so each row reconciles on its own terms.

### 3a. The four-cell book through the verified engine, the wider books through mine

The engine column is not decoration. The four-cell rows are the verified engine supplied by the account-mechanics workstream, run on the real trade files. The clean-six and all-eight rows are my own engine, which books profit at the exit date rather than the entry day and has not been through the verified engine. Do not compare across the engine column.

Decade window, 2016 to 2025, 60 blocks, every one containing a trade:

| book | engine | risk | daily | pass | breach | still open |
|---|---|---|---|---|---|---|
| four cells | verified | 0.25 pct | 3 pct | 7 | 1 | 52 |
| four cells | verified | 0.25 pct | 5 pct | 7 | 1 | 52 |
| four cells | verified | 0.50 pct | 3 pct | 21 | 18 | 21 |
| four cells | verified | 0.50 pct | 5 pct | 21 | 18 | 21 |
| four cells | verified | 1.00 pct | 3 pct | 20 | 40 | 0 |
| four cells | verified | 1.00 pct | 5 pct | 22 | 38 | 0 |
| clean six | mine | 0.25 pct | 3 pct | 13 | 11 | 36 |
| clean six | mine | 0.50 pct | 3 pct | 20 | 38 | 2 |
| clean six | mine | 1.00 pct | 3 pct | 9 | 51 | 0 |
| all eight | mine | 0.25 pct | 3 pct | 16 | 43 | 1 |
| all eight | mine | 0.50 pct | 3 pct | 4 | 56 | 0 |
| all eight | mine | 1.00 pct | 3 pct | 7 | 53 | 0 |

Recent window, 2021 to 2025, 30 blocks, every one containing a trade:

| book | engine | risk | daily | pass | breach | still open |
|---|---|---|---|---|---|---|
| four cells | verified | 0.25 pct | 3 pct | 2 | 0 | 28 |
| four cells | verified | 0.25 pct | 5 pct | 2 | 0 | 28 |
| four cells | verified | 0.50 pct | 3 pct | 12 | 10 | 8 |
| four cells | verified | 0.50 pct | 5 pct | 12 | 10 | 8 |
| four cells | verified | 1.00 pct | 3 pct | 10 | 20 | 0 |
| four cells | verified | 1.00 pct | 5 pct | 13 | 17 | 0 |
| clean six | mine | 0.25 pct | 3 pct | 8 | 6 | 16 |
| clean six | mine | 0.50 pct | 3 pct | 15 | 15 | 0 |
| clean six | mine | 1.00 pct | 3 pct | 3 | 27 | 0 |
| all eight | mine | 0.25 pct | 3 pct | 6 | 22 | 2 |
| all eight | mine | 0.50 pct | 3 pct | 5 | 25 | 0 |
| all eight | mine | 1.00 pct | 3 pct | 6 | 24 | 0 |

Full span, 2008 to 2025. The four-cell and clean-six books start trading in 2010 when the gold and Nasdaq cells begin, so 12 of the 109 blocks contain no trade in any of their families. Those blocks are neither passes nor breaches, and the live column is the denominator that matters. The all-eight book has no dead blocks because its two FX cells trade on almost every day of the sample, which is why the live column differs between its rows and the rest.

| book | engine | blocks | live | risk | daily | pass | breach | still open |
|---|---|---|---|---|---|---|---|---|
| four cells | verified | 109 | 97 | 0.25 pct | 3 pct | 3 | 1 | 93 |
| four cells | verified | 109 | 97 | 0.25 pct | 5 pct | 3 | 1 | 93 |
| four cells | verified | 109 | 97 | 0.50 pct | 3 pct | 25 | 26 | 46 |
| four cells | verified | 109 | 97 | 0.50 pct | 5 pct | 25 | 26 | 46 |
| four cells | verified | 109 | 97 | 1.00 pct | 3 pct | 32 | 62 | 3 |
| four cells | verified | 109 | 97 | 1.00 pct | 5 pct | 33 | 60 | 4 |
| clean six | mine | 109 | 97 | 0.25 pct | 3 pct | 18 | 23 | 56 |
| clean six | mine | 109 | 97 | 0.50 pct | 3 pct | 27 | 65 | 5 |
| clean six | mine | 109 | 97 | 1.00 pct | 3 pct | 16 | 80 | 1 |
| all eight | mine | 109 | 109 | 0.25 pct | 3 pct | 26 | 77 | 6 |
| all eight | mine | 109 | 109 | 0.50 pct | 3 pct | 17 | 92 | 0 |
| all eight | mine | 109 | 109 | 1.00 pct | 3 pct | 19 | 90 | 0 |

### 3b. With a 2 percent open-risk cap, for comparison

An earlier version of this document carried a 2 percent open-risk cap that the verified engine does not model. It suppressed both pass and breach, because it truncates positions in file order. Both columns here come from my engine, so the comparison is like for like; the uncapped column is therefore not the verified four-cell figure in 3a and does not match it. Decade window, 60 blocks, every one containing a trade:

| book | risk per trade | pass uncapped | pass capped | breach uncapped | breach capped |
|---|---|---|---|---|---|
| four cells | 0.25 pct | 6 | 5 | 1 | 1 |
| four cells | 0.50 pct | 19 | 2 | 21 | 28 |
| four cells | 1.00 pct | 10 | 0 | 50 | 46 |
| clean six | 0.25 pct | 13 | 1 | 11 | 0 |
| clean six | 0.50 pct | 20 | 1 | 38 | 25 |
| all eight | 0.25 pct | 16 | 2 | 43 | 5 |

The cap changes the pass rate by a factor of thirteen at 0.50 percent for the four-cell book. Every number in 3a is uncapped and matches the verified engine's behaviour. The capped figures are recorded only so that the earlier version of this document cannot be mistaken for the current one.

### 3c. What the grid says

Four facts. The daily variant is irrelevant below one percent per trade: 3 and 5 percent agree on every pass, breach and open count at a quarter and at a half percent, on all three windows, because the daily limit never binds there. Every breach in this programme is the static floor. At one percent the variants separate, and only on the verified four-cell book, which is the one book run under both variants: the 5 percent daily gains two passes and gives up two breaches on the decade window, and gains three passes and gives up three breaches on the recent one. No row with a breach rate under 10 percent reaches a pass rate above 7 of 60, and that row is the four-cell book at a quarter of a percent per trade on the decade window: 7 passes, 1 breach, 52 still open at day 60. And adding the two FX cells raises the pass rate while destroying the breach rate, which is the fat tail arriving exactly where the correlation work said it would.

## 4. The honest ceiling

| book | 2008-2025 | 2016-2025 | 2021-2025 |
|---|---|---|---|
| four cells, Nasdaq and three gold | +0.402 (CI +0.233 to +0.581) | +0.498 (CI +0.261 to +0.746) | +0.504 (CI +0.175 to +0.878) |
| clean six, no FX | +0.364 (CI +0.184 to +0.555) | +0.475 (CI +0.215 to +0.771) | +0.655 (CI +0.294 to +1.126) |
| all eight | +0.410 (CI +0.218 to +0.635) | +0.340 (CI +0.088 to +0.597) | +0.514 (CI +0.158 to +0.982) |
| calendar families only | +0.113 (CI -0.071 to +0.301) | +0.235 (CI -0.018 to +0.543) | +0.385 (CI +0.025 to +0.818) |

Intervals are circular block bootstraps on 60-day blocks, 6,000 resamples.

Two ratios appear in this programme's record and they are not in conflict. The best single family is options expiry week at 0.221 on the decade anchor. The portfolio figure is about 0.50 on the same anchor. One is a family, the other is a book of eight; the book is what the account trades, so 0.50 is the number to quote as the programme's ceiling and 0.221 is the best ingredient.

The ceiling of this programme is a 60-day ratio of about 0.50 on the decade anchor and about 0.65 on the recent one, for the six-family book that excludes the two FX cells. Against a target of 2.0 that is a factor of three to four.

What it would take to reach 2.0, measured rather than extrapolated: at a fixed per-trade edge the ratio scales with the square root of the number of effective independent trades, so a factor of three needs nine times the effective count. The eight families here carry about 6.9 effective bets and the environment contains no additional instrument family with a measured cost and a long history that would supply nine times that. The route is closed by the same dimensionality finding that closed it for the currency cross.

## 5. What the portfolio is actually good for

The four-cell book, full history 2008 to 2025, 243.3R over 18.0 years, 2.22R per 60 days:

| risk per trade | annual return | maximum drawdown | breach probability in a 60-day window |
|---|---|---|---|
| 0.25 pct | +3.38 pct | -5.04 pct | 1 of 60 blocks on the decade window |
| 0.50 pct | +6.74 pct | -9.89 pct | 18 of 60 blocks |

The six-family book, 205.1R over the same span: +2.85 percent a year at a quarter percent with a 6.73 percent drawdown.

So the honest statement is that this book is a low-return, low-drawdown stream that is not a challenge strategy and is not a business. At the only risk level where it respects the breach ceiling it returns 0.555 percent per 60 days, which is 4.3 percent of the 13.0 percent a funded account needs inside the same window, and 3.38 percent a year with a 5.04 percent maximum drawdown. It has a positive expectancy, it survives an honest execution convention, and it is a factor of twenty-three short of the mission in per-window terms.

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

It does not claim the four-cell book is validated. The Nasdaq and gold cells have one implementation each, no third-hand audit, and their published nets carry an unquantified one-minute fill error of 1 to 3 percent of one R. The two FX cells carry an error of the same order as their entire edge and should not be quoted until engine5 is re-run with the open-gap fill. The simulator in section 3 is my own implementation of the verified rules for the clean-six and all-eight rows; the four-cell rows come from the verified engine itself.

### 8a. What the reconciliation established, and what it did not

The two simulators have now been run against each other on the same trade file, which is the test that had never been made. On the four-cell book, sixty blocks from 2016, the verified engine and mine disagreed on the outcome of 3, 5, 4, 11 and 5 blocks out of 60 in five of the six risk and daily settings, one setting agreeing exactly. That is enough to double a headline pass rate: at one percent per trade on the decade window my engine passed 10 blocks of 60 and the verified engine passes 20.

None of that was a defect. It traced to three conventions, each a choice rather than an error: whether profit is booked on the exit date or the entry day, whether the daily loss baseline is the phase-initial balance or the balance at the day's open, and whether phase two restarts on the same day as the phase-one pass or the next day. Aligning the three, the two engines agree on the outcome of all 720 block and configuration pairs. Every pass rate in this document is therefore a statement about the rule set rather than about one implementation of it. That is the useful result, and it is worth more than the counts.

The one honest caveat: what has been reconciled is the closing-balance arithmetic. It is not the floating rule. See below.

### 8b. The floating rule was never tested

The audit pack stores no adverse excursion. Not an estimate, not a proxy: the field is absent, so every comparison above, and every number in section 3, was produced with an excursion of zero. The consequence is specific and worth stating plainly. The floating-drawdown check in the verified engine never fires, because an excursion of zero can never cross a floor. What section 3 measures is a static-floor programme, even where the rule set says floating.

To see how much that could matter I re-ran both engines with a declared excursion: one full R on trades that hit their stop, and the smaller of 0.6R or the realised loss on trades that did not. The two engines still agree on all 720 pairs, so the convention alignment survives the change. The outcomes do not survive it uniformly. At a quarter and at a half percent per trade the pass, breach and open counts do not move at all. At one percent on the three percent daily variant they move hard: 20 passes and 40 breaches become 8 and 52. The floating rule, when it binds, converts passes into breaches, which is the direction that matters.

The excursion figure is an assumption, chosen to be plausible rather than measured, and it is labelled as an assumption wherever it appears. It is not a finding and it should not be quoted as one. Converting it to a measurement requires re-running the trade engines so they store the adverse excursion for every trade, then repeating this comparison against that field. Until that is done, every pass rate in this document is a static-floor pass rate, and the floating-floor pass rate is unknown, bounded between the zero-excursion number and something worse.
