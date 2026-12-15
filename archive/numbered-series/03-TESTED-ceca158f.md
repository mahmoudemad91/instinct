# The record of what has been tested

Merged 13 December 2026 from `03-TESTED.md` (the 34 families tested before today) and `04-NULL-LIST.md` (today's round). One row per mechanism, no duplicated families. Where a figure has been corrected today, the corrected figure is the one printed and the correction is stated in the section that owns it.

## 0. Conventions

- R is the trade's own risk unit. Gross, cost and net are all in R; net is gross minus cost divided by the risk distance.
- ratio60 is the mean 60-day block sum divided by the standard deviation of the 60-day block sums, on a fixed calendar grid anchored 1 January 2016 (60 blocks) and 1 January 2021 (30 blocks). The anchor is stated because a grid that moves when membership changes manufactures phantom contributions.
- Pass and breach come from the account's own geometry: phase 1 requires +8 percent against a static -10 percent floor, phase 2 requires +5 percent on a fresh account with its own -10 percent floor, 60-day clock. Two simulators have been used and they are not interchangeable. The empirical bootstrap draws from a strategy's actual R distribution and preserves its tail. The mixture model rebuilds a distribution from its mean, standard deviation and win rate and therefore normalises the tail. Every pass and breach figure in this document now comes from the empirical bootstrap. The mixture figures quoted in earlier messages are withdrawn; they understated the Nasdaq cell by about 7 points of pass probability and they reversed the sign of one sizing result.
- The simulator is seeded. A single draw at 20,000 paths has a standard deviation of about 0.24 points on pass and 0.17 on breach, measured over twenty seeds, so single-draw figures are not quoted to two significant figures anywhere in this document.
- The pass figure for a rule also depends on the resolution of the risk grid searched, because each rule's best admissible risk has to be found. Every conversion in this document searches 0.05 percentage point steps between 0.30 and 0.85 percent and reports the best cell subject to breach at or under 10 percent. Two earlier tables in this session used 0.10 point steps over a narrower range and understated four rules by five to six points each; those figures are superseded and the coarse-grid versions appear nowhere.

  A coarse grid does not announce itself. It produces a clean table of plausible numbers in which every row is quietly handicapped by how far it sits from its own optimum, and the handicap differs by row, so the ranking is not merely noisy but biased toward whichever rules happen to land near a sampled point.
- Path counts are stated per table. The exit and sizing tables use 120,000 paths per cell, which carries about plus or minus 0.45 points on pass; headline and conversion figures use 400,000, which carries about 0.25. A difference of half a point between a table figure and a headline figure is expected and is not a finding.
- Statistical bar: 3.17 standard deviations for the record as a whole, 1,193 rows before today. 2.98 for the 36-cell entry grid, the 5 percent family-wise critical value for the maximum of 36 standard normals.

## 1. The objective, and the bar as a pair rather than a ratio

The objective is 70 percent pass of both phases inside 60 calendar days with maximum-loss breach under 10 percent.

The requirement is not a single ratio. It is a joint requirement on 60-day drift and 60-day volatility, and the two interact. From a two-barrier simulation on the real geometry, Gaussian paths, 40,000 per cell: the drift needed for 70 percent pass is roughly flat at 8.7 to 9.9 percent of the balance per 60 days at every volatility from 0.2 to 2.0 percent a day. What moves is the ratio required, from 5.6 at 1.55 percent of 60-day volatility down to 1.0 at 9.3 percent. The breach cap binds at about 10 percent of 60-day volatility.

Two identities follow and they are the useful part.

- The drift a book achieves when its volatility is set exactly at the cap equals 10 times its ratio. The feasibility test therefore collapses to ratio at or above about 0.95.
- The per-trade risk that puts a book at the cap is 10 divided by its 60-day volatility in R.

The 1.9 screen used earlier in the programme was about 70 percent too strict. Measured under each book's own trade shape the operative threshold is about 1.1. Nothing in the record exceeds 0.562, so no verdict changes, but the search was scored against a bar higher than the challenge imposes.

## 2. The 34 families tested before today

### 2.1 Edge real, but fat-tailed: 7 families, 6 still in scope

The mean is positive and survives cost. The distribution is the problem: the best 1 percent of trades is worth more than the whole total, so a 60-day result is a bet on whether the tail lands.

| cell | trades | gross | cost | net | median risk | win % | ex kurt | top 1% share | trades/60d | ratio 16-25 | ratio 21-25 | drift R/60d | vol R/60d | shortfall at cap | ledger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FX London opening range, trailed (A1) | 35,362 | +0.0667 | +0.0431 | +0.0237 | 24bp | 42.6 | +47.8 | 252% | 277 | +0.129 | +0.158 | 4.16 | 32.2 | 7.3x | T1159, T1184 |
| FX Asian range, trailed (A2) | 41,285 | +0.0479 | +0.0307 | +0.0172 | 33bp | 45.5 | +4.4 | 271% | 323 | +0.125 | +0.131 | 2.85 | 22.8 | 7.5x | T1159, T1184 |
| NSXUSD New York range, trailed (A3) | 2,374 | +0.2660 | +0.0520 | +0.2140 | 37bp | 27.0 | +18.4 | 78% | 26 | +0.444 | +0.628 | 6.89 | 15.5 | 2.1x | T1190 |
| XAUUSD Asian range, trailed (A2) | 3,153 | +0.1061 | +0.0266 | +0.0795 | 48bp | 34.1 | +47.5 | 139% | 33 | +0.198 | +0.201 | 1.99 | 10.1 | 4.8x | T1190 |
| XAUUSD New York range, trailed (A3) | 2,951 | +0.0606 | +0.0271 | +0.0334 | 49bp | 31.8 | +30.2 | 299% | 30 | +0.213 | +0.241 | 1.78 | 8.4 | 4.4x | T1190 |
| XAUUSD prior-session breakout, trailed (B1) | 3,012 | +0.0494 | +0.0110 | +0.0384 | 114bp | 38.7 | +11.1 | 115% | 31 | +0.132 | +0.169 | 0.61 | 4.6 | 7.1x | T1190 |
| JPXJPY Asian range, trailed | not carried | | | +0.043 | | | | | | | | | | | removed at the user's instruction |

Notes. A1 and A2 were restated on the measured FundingPips spreads (T1184): net improves to +0.0298 and +0.0222. The figures above are the audit-pack basis, the earlier and more conservative cost. Every one of the six fails a 55 percent win rate and a 20 percent top-1-percent share by a wide margin. Only the two FX cells produce more than 200 trades per 60 days. Drift is the mean 60-day block sum in R; volatility is that sum's standard deviation, derived as drift divided by the recorded ratio; shortfall is how far the drift the book achieves at the 10 percent volatility cap falls short of the 9.4 percent needed.

### 2.2 Edge real, but too few trades: 2 families

| family | instruments | horizon | construction | gross | cost | net | trades | win % | ex kurt | trades/60d | ratio | drift R/60d | vol R/60d | shortfall | ledger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month-end and quarter-end | 14 | 5 sessions | enter the month-end and quarter-end window, stop 1R and target 1R on a 20-day average range | +0.0389 | +0.0230 | +0.0158 | 2,610 | 52.3 | -1.91 | 27 | +0.103 | 0.43 | 4.2 | 9.1x | T1191 |
| Relative value, 4 co-moving FX pairs | EURUSD/GBPUSD, EURJPY/GBPJPY, USDCHF/EURUSD, AUDUSD/USDCAD | 10 days | spread in log prices, hedge ratio fixed at 1, 60-day z, entry at two sigma at the next open, stop at one standard deviation, target the rolling mean | +0.2651 | +0.0213 | +0.2438 | 644 | 52.0 | -0.11 | 6.6 | +0.620 | 1.88 | 3.3 | 1.7x | T1192, superseded |
| Relative value, all 28 FX combinations | 8 pairs, hedge ratio estimated | 10 days | same, with the hedge ratio from a rolling 60-day regression | +0.1946 | +0.0250 | +0.1697 | 5,393 | 44.0 | +1.17 | 55 pooled | +0.506 | 9.33 | 18.4 | 1.9x | T1193, superseded |

Month-end is the cleanest failure in the programme: the edge is real, bounded at -1.91 excess kurtosis, covers its cost, and there are 27 trades per 60 days, which is 0.61 percent a year at a quarter percent risk. Its worst drawdown over 15.8 years is 16.2 percent.

Both relative-value rows are superseded by section 7. Their figures are the daily-close measurements and the family is dead on minute fills.

### 2.3 Edge real, bounded, enough trades, and the ratio still too small: 1 family

| family | instruments | horizon | construction | gross | cost | net | trades | win % | ex kurt | trades/60d | ratio | drift R/60d | vol R/60d | shortfall | ledger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Options expiry week | 14 | 5 sessions | enter at the next open inside the week of an options expiry, stop 1R and target 1R on a 20-day average range | +0.0433 | +0.0220 | +0.0213 | 10,171 | 52.3 | -1.88 | 104 | +0.219 | 2.22 | 10.1 | 4.3x | T1192 |

This row is the most informative in the document because it removes cost, shape and trade count as explanations and leaves the size of the edge per trade as the only remaining one. Its two sibling windows died of a smaller edge: the post-quarter week (4,740 trades, gross -0.0022, cost +0.0218, net -0.0239) and the December rebalance window (361 trades, gross -0.0202, cost +0.0250, net -0.0452).

### 2.4 Edge smaller than cost: 10 families

| family | instruments | horizon | measured result | why it died | ledger |
|---|---|---|---|---|---|
| FX New York range (A3) | 8 FX pairs | intraday | net -0.014 / -0.003 / -0.015 by period | gross never covers the round turn | T1159 |
| FX session continuation (A4) | 8 FX pairs | intraday | net -0.029 / -0.057 / -0.036 | negative in every period | T1159 |
| FX prior-session breakout (B1) | 8 FX pairs | intraday | net +0.007 / -0.016 / -0.036 | positive in one period only, not the recent one | T1159 |
| FX range compression (C1, C2) | 8 FX pairs | intraday | median risk 27bp, net -0.24 to -0.40 | a 27bp risk distance against a 0.6bp round turn | T1159 |
| FX tight stops (D1, D2, D3) | 8 FX pairs | intraday | D2 median risk 1.7 to 4.1bp, net -2.8 to -4.2 | the risk unit is smaller than the cost | T1147, T1148 |
| Intraday mean reversion (M2) | FX and index CFDs | intraday | median risk 6 to 7bp, net -0.6 to -1.6 | same, at a slightly wider risk unit | T1190 |
| Intraday mean reversion, longer R | FX and gold | intraday | gross +0.0188, cost +0.0509, net -0.0320 at 21bp risk, 116,949 trades, win 61.0, kurtosis -1.00 | the right shape and a gross edge a quarter of the cost | T1190 |
| Tokyo opening range (S1) | FX and index CFDs | intraday | median risk 9 to 15bp | cost dominates | T1159 |
| Sydney opening range (S2) | 8 FX pairs | intraday | median risk 9 to 10bp | cost dominates | T1159 |
| Crude | WTI, Brent | intraday | measured spread 5.8 to 6.3bp against 75 to 107bp risk | the measured spread is the whole edge | T1159 |

### 2.5 No edge: 13 families

| family | instruments | horizon | measured result | ledger |
|---|---|---|---|---|
| FX failed breakout (B2) | 8 FX pairs | intraday | negative in all three periods | T1159 |
| Multi-timeframe alignment (M1) | 8 FX pairs | intraday | +0.017R but 0.62 correlation to A1, so no new information | T1159 |
| Volatility exhaustion (M3) | 8 FX pairs | intraday | gross -0.0158 | T1159 |
| Liquidity sweep (M4) | 8 FX pairs | intraday | gross -0.1058 | T1159 |
| Three-session reversal (M5) | 8 FX pairs | intraday | gross -0.0027 | T1159 |
| Asian close momentum (S3) | FX and index CFDs | intraday | -0.03 to +0.003 | T1159 |
| Overnight hold to the Tokyo open (S4) | FX and index CFDs | intraday | -0.003 / -0.011 / -0.008 | T1159 |
| Cross-sectional momentum | 6 index instruments | monthly | 60-day ratio -0.115 | T1191 |
| Overnight gap, unconditional | 6 index instruments | overnight | ratio +0.015 | T1191 |
| Fade of every range break | 6 index instruments | intraday | ratio -1.562 | T1191 |
| Daily mean reversion, 20 and 60 day | FX and index CFDs | daily | gross -0.009 to -0.072 | T1191 |
| Daily mean reversion, 200 day, FX | 8 FX pairs | daily | best gross +0.0076 against cost 0.0060, net +0.0016 | T1191 |
| Daily mean reversion, 200 day, index | 6 index CFDs | daily | gross -0.032 in every variant | T1191 |

### 2.6 Nothing surfaced: 1 family

A sweep of published literature produced no candidate that implied a 60-day ratio near 2 after costs. Recorded in `closed_families.md`.

## 3. What the 34 rows say

The other 24 families need no derived columns. Their net edge is zero or negative at the measured cost, so drift is zero or negative, the ratio is zero or negative, and they are dead in the drift dimension at every volatility. Sizing multiplies a negative, so they cannot be rescued by risk.

Nothing was killed by being too quiet. There are two distinct failure modes and no family has both. The two FX cells are drift-poor and volatility-rich: A1 already runs 8.1 percent of 60-day volatility at 0.25 percent risk, four fifths of the cap, on 1.04 percent of drift, and cannot be sized up at all, because reaching 9.4 percent of drift would need 2.2 percent per trade and would put its volatility at 71 percent. Gold, Nasdaq, month-end and expiry are volatility-poor and drift-poor: they can be sized up 2 to 8 times to reach the cap and still deliver 1.3 to 4.4 percent of drift against 9.4 needed.

The zero-edge benchmark is 20 to 25 percent, not 37. The 37 percent figure is the answer for a continuous random walk with no stop-outs, where only the 8-versus-10 barrier geometry matters. A real book with 26 to 277 discrete trades and a -1R stop does not behave like that walk. Zero-edge versions of each cell, same shape, same risk, mean set to zero: NSXUSD A3 at 0.50 percent gives 24.9 percent pass and 13.1 percent breach; relative value at 0.40 percent gives 24.8 and 14.5; FX London ORB at 0.20 percent gives 20.4 and 11.1. The free geometry is a curve, not a number: the zero-edge Nasdaq shape passes 1.6 percent at 0.2 percent risk, 16.8 at 0.4 and 31.4 at 0.6, with breach at 0, 5.7 and 21.8.

## 4. Exit rules on NSXUSD A3: 12 cells, none passes

Every row in the table below comes from one run: 120,000 paths per cell, the same risk grid of 0.05 point steps from 0.30 to 0.85 percent, the same trade set and the same stop-fill assumption. Baseline is the book as traded: 2,374 trades, mean +0.2140R, sd 2.75, win 27.0 percent, ratio60 0.397, pass 41.3 percent at 7.9 percent breach and 0.70 percent risk per trade. Stop fills are charged at the empirical -1.055R, measured from the 207 trades that never ran and were stopped out. 50.6 percent of all trades end at or below -1.02R.

| rule | mean R | sd R | win | ratio60 | dR | t | pass | breach | best risk |
|---|---|---|---|---|---|---|---|---|---|
| as traded | +0.2140 | 2.75 | 27.0% | 0.397 | 0 | - | 41.3% | 7.9% | 0.70% |
| target 2R, -1R stop | -0.0207 | 1.44 | 34.3% | -0.074 | -0.235 | -5.10 | 11.5% | 5.4% | 0.75% |
| target 3R, -1R stop | +0.0394 | 1.77 | 28.2% | 0.113 | -0.175 | -4.07 | 23.6% | 8.4% | 0.75% |
| target 5R, -1R stop | +0.1122 | 2.27 | 22.7% | 0.252 | -0.102 | -2.62 | 31.9% | 7.7% | 0.65% |
| target 8R, -1R stop | +0.1895 | 2.78 | 20.3% | 0.348 | -0.025 | -0.64 | 39.1% | 8.6% | 0.60% |
| -1R stop, hold 15m | +0.0320 | 0.78 | 50.4% | 0.208 | -0.182 | -3.46 | 1.7% | 0.0% | 0.75% |
| -1R stop, hold 1h | +0.0390 | 1.23 | 44.5% | 0.162 | -0.175 | -3.64 | 10.4% | 0.7% | 0.75% |
| -1R stop, hold 4h | +0.0757 | 1.67 | 38.5% | 0.231 | -0.138 | -3.25 | 23.0% | 3.6% | 0.75% |
| -1R stop, hold 1 session | +0.1159 | 1.95 | 34.2% | 0.303 | -0.098 | -2.52 | 31.3% | 5.7% | 0.75% |
| -1R stop, hold 2 sessions | +0.1739 | 2.54 | 27.8% | 0.349 | -0.040 | -1.09 | 38.2% | 8.2% | 0.70% |
| -1R stop, hold 5 sessions | +0.2024 | 3.33 | 19.3% | 0.310 | -0.012 | -0.28 | 37.3% | 8.4% | 0.55% |
| -0.75R stop, hold 5 sessions | +0.2154 | 3.05 | 15.9% | 0.360 | +0.001 | +0.03 | 40.3% | 8.0% | 0.65% |
| -1.5R stop, hold 5 sessions | +0.2223 | 3.87 | 25.5% | 0.293 | +0.008 | +0.14 | 36.5% | 8.9% | 0.45% |
| -0.5R stop, hold 5 sessions | +0.1523 | 2.58 | 11.1% | 0.301 | -0.062 | -1.41 | 35.7% | 5.9% | 0.75% |

Capping the upside destroys the cell: every fixed target from 2R to 8R is below the book, and 2R and 3R are decisively below. Cutting the hold destroys it monotonically. Tightening the stop destroys it and widening it buys nothing. The -1.5R stop is the highest-mean rule in the grid and one of the worst on the objective: it adds 0.008R of drift while raising volatility from 2.75 to 3.87, so ratio60 falls from 0.397 to 0.293 and pass falls from 41.3 to 36.5 percent, because the risk has to come down from 0.70 to 0.45 to stay inside the breach cap. Both figures are from the same run on the same risk grid.

Trailing variants could not be scored. The excursion file carries eight cumulative snapshots per trade, so a retracement between snapshots is invisible, and a trailing stop is defined entirely by retracements. Rebuilding the cell's own rule from the envelope gives +0.654R against the true +0.214R, a reconstruction error of +0.44R, larger than the +0.30R the grid was looking for. Recorded as not measured, not as failed.

Ceiling, by shifting the whole distribution and re-maximising on the same grid: +0.00R gives 41.3 percent pass, +0.03R, the most any measurable rule delivers, gives 45.3, and +0.30R gives 65.5. The exit lever is therefore worth about 4 points of pass probability against the 29 the cell needs. The 1.6 points quoted in an earlier message came from the coarse risk grid and is superseded.

## 5. Sizing and risk-schedule policies: 5 policies, none passes

The normalised model is retired. The five policies were first run on a reconstruction that rebuilds each distribution from its mean, standard deviation and win rate. That reconstruction normalises the tail, and on this cell it understated pass probability by about seven points and reversed the sign of the escalation result. A reader who finds two sets of sizing numbers in one document will believe neither, so only the empirical figures are printed here. The retired figures were 34.6, 36.6, 34.5, 34.3 and 28.9 percent pass in the order of the table below; they are recorded once, here, and appear nowhere else.

Each policy optimised over base risk with breach held at or under 10 percent.

| policy | pass | breach | base risk |
|---|---|---|---|
| constant risk | 41.2% | 7.9% | 0.70% |
| escalate when behind after day 40 | 38.5% | 5.1% | 0.50% |
| front-load the first 20 days | 36.7% | 6.3% | 0.50% |
| halve risk in phase 2 | 41.2% | 7.9% | 0.70% |
| de-risk inside 40 percent of the target | 37.7% | 7.9% | 0.70% |

No policy beats constant risk. Escalating when behind costs 2.7 points, because raising risk exactly when the account is behind forces the base risk down to stay inside the breach cap. De-risking near the target costs 3.5 points, because the 60-day clock does not stop while you protect a nearly finished account and you time out at 6 percent instead of finishing at 8. Halving risk in phase 2 is identical to constant risk, which is consistent with the documented passers: their high-in-evaluation, low-when-funded schedule is about protecting the funded account, not about passing faster.

## 6. Entry conditioning on NSXUSD A3: 44 cells across three families, none passes

Three conditioning families were declared on this cell, each with its own pre-registration, its own cell count and its own family-wise bar. The first, in this section, is six variables in 36 cells at a 2.98 bar. The second and third were declared later and are reported in 6.2 and 6.3: three close-position cells at a 2.73 bar and five displacement cells at a 2.32 bar. They are never pooled into one denominator, because cells declared at different moments do not share a count.

Family one, pre-registered before the run: 36 cells, in-sample bar 2.98, split-half sign and half-effect test, out-of-sample confirmation at t of 1.0 or better. Training is entries before 1 January 2021 (1,453 trades), untouched test is 2021 to 2025 (921 trades). Quintile cut points computed on training data only. Unconditional training mean +0.1604R; the test period runs +0.298R, so the cell is stronger out of sample than in.

| variable | bucket | n train | mean R | sd | t in | halfA | halfB | n test | t test | ratio 16-25 [5-95] | ratio 21-25 [5-95] | gate failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| day of week | Tue | 348 | +0.0623 | 2.80 | -0.65 | -0.16 | -0.06 | 232 | +0.47 | +0.245 [+0.04, +0.43] | +0.412 [+0.15, +0.70] | in-sample, out-of-sample |
| day of week | Wed | 358 | +0.1553 | 2.82 | -0.03 | -0.17 | +0.10 | 232 | +0.36 | +0.264 [+0.07, +0.43] | +0.411 [+0.13, +0.73] | in-sample, split-half, out-of-sample |
| day of week | Thu | 392 | +0.1067 | 2.38 | -0.45 | +0.16 | -0.21 | 230 | -2.07 | -0.025 [-0.26, +0.18] | +0.011 [-0.35, +0.29] | in-sample, split-half |
| day of week | Fri | 355 | +0.3210 | 2.73 | +1.11 | +0.14 | +0.17 | 224 | +0.39 | +0.369 [+0.20, +0.54] | +0.349 [+0.06, +0.62] | in-sample, out-of-sample |
| month | Jan | 112 | -0.0105 | 2.31 | -0.78 | -0.47 | +0.01 | 80 | -0.52 | +0.084 [-0.14, +0.26] | +0.106 [-0.25, +0.33] | all three |
| month | Feb | 97 | -0.2118 | 1.85 | -1.98 | -0.10 | -0.49 | 75 | -0.01 | +0.001 [-0.24, +0.21] | +0.150 [-0.26, +0.38] | all three |
| month | Mar | 117 | -0.0309 | 1.77 | -1.17 | -0.41 | -0.06 | 67 | +0.07 | +0.123 [-0.11, +0.28] | +0.204 [+0.06, +0.35] | all three |
| month | Apr | 114 | -0.1570 | 1.99 | -1.71 | -0.51 | -0.21 | 68 | +0.93 | +0.171 [-0.02, +0.32] | +0.297 [+0.08, +0.46] | in-sample, out-of-sample |
| month | May | 117 | -0.0166 | 2.57 | -0.75 | +0.12 | -0.35 | 69 | -0.20 | +0.012 [-0.24, +0.19] | +0.133 [-0.30, +0.29] | all three |
| month | Jun | 128 | +0.6123 | 3.43 | +1.49 | +0.27 | +0.57 | 67 | -1.84 | +0.200 [+0.02, +0.34] | -0.188 [-0.42, +0.12] | in-sample, out-of-sample |
| month | Jul | 130 | +0.5305 | 3.70 | +1.14 | +1.11 | -0.08 | 72 | +0.26 | +0.132 [-0.11, +0.30] | +0.167 [-0.18, +0.40] | all three |
| month | Aug | 126 | +0.1873 | 3.15 | +0.10 | -0.63 | +0.46 | 87 | +0.51 | +0.246 [+0.11, +0.36] | +0.215 [-0.18, +0.40] | all three |
| month | Sep | 133 | +0.1946 | 2.20 | +0.18 | -0.08 | +0.12 | 85 | +0.25 | +0.290 [+0.13, +0.43] | +0.381 [+0.25, +0.54] | all three |
| month | Oct | 144 | +0.4178 | 3.00 | +1.03 | +0.06 | +0.43 | 89 | -0.44 | +0.250 [+0.07, +0.40] | +0.169 [-0.14, +0.43] | all three |
| month | Nov | 131 | +0.1872 | 2.48 | +0.12 | +0.39 | -0.21 | 83 | -0.13 | +0.082 [-0.15, +0.28] | +0.144 [-0.21, +0.36] | all three |
| month | Dec | 104 | -0.0319 | 2.46 | -0.80 | -0.00 | -0.32 | 79 | +0.46 | +0.069 [-0.19, +0.24] | +0.193 [-0.20, +0.39] | all three |
| range vs 20-session avg | Q1 | 287 | +0.3383 | 3.88 | +0.78 | +0.37 | +0.07 | 197 | +0.16 | +0.219 [-0.01, +0.40] | +0.201 [-0.10, +0.44] | all three |
| range vs 20-session avg | Q2 | 286 | +0.2654 | 2.88 | +0.62 | +0.20 | +0.05 | 193 | +1.24 | +0.295 [+0.11, +0.48] | +0.426 [+0.15, +0.71] | in-sample, split-half |
| range vs 20-session avg | Q3 | 287 | +0.1139 | 2.52 | -0.31 | -0.01 | -0.07 | 176 | -0.46 | +0.119 [-0.10, +0.30] | +0.139 [-0.21, +0.39] | all three |
| range vs 20-session avg | Q4 | 286 | +0.1045 | 2.11 | -0.45 | -0.18 | +0.04 | 161 | +0.30 | +0.263 [+0.08, +0.43] | +0.435 [+0.18, +0.69] | all three |
| range vs 20-session avg | Q5 | 287 | -0.0016 | 1.46 | -1.88 | -0.29 | -0.09 | 194 | -3.10 | +0.026 [-0.19, +0.24] | -0.059 [-0.40, +0.23] | in-sample |
| range vs 5-session avg | Q1 | 290 | +0.2795 | 3.52 | +0.58 | +0.53 | -0.10 | 224 | +0.02 | +0.138 [-0.08, +0.30] | +0.184 [-0.12, +0.43] | all three |
| range vs 5-session avg | Q2 | 289 | +0.1308 | 3.03 | -0.17 | -0.24 | +0.11 | 185 | +0.50 | +0.279 [+0.10, +0.45] | +0.394 [+0.14, +0.64] | all three |
| range vs 5-session avg | Q3 | 290 | +0.2997 | 2.90 | +0.82 | +0.11 | +0.16 | 144 | +0.87 | +0.312 [+0.12, +0.49] | +0.324 [+0.05, +0.58] | in-sample, out-of-sample |
| range vs 5-session avg | Q4 | 289 | +0.0570 | 1.96 | -0.90 | -0.08 | -0.12 | 158 | +0.07 | +0.180 [-0.03, +0.35] | +0.284 [-0.00, +0.58] | in-sample, out-of-sample |
| range vs 5-session avg | Q5 | 290 | +0.0188 | 1.46 | -1.65 | -0.31 | -0.05 | 210 | -2.54 | +0.098 [-0.12, +0.30] | +0.037 [-0.30, +0.29] | in-sample, split-half |
| direction | short | 691 | +0.0634 | 2.33 | -1.09 | -0.15 | -0.06 | 436 | -0.32 | +0.220 [+0.03, +0.41] | +0.270 [+0.01, +0.53] | in-sample, out-of-sample |
| direction | long | 762 | +0.2483 | 2.96 | +0.82 | +0.15 | +0.05 | 485 | +0.32 | +0.428 [+0.24, +0.62] | +0.480 [+0.25, +0.72] | in-sample, out-of-sample |
| month-end | first 3 days | 130 | +0.1287 | 2.47 | -0.15 | -0.06 | -0.02 | 86 | +0.73 | +0.209 [+0.01, +0.38] | +0.277 [-0.00, +0.50] | in-sample, out-of-sample |
| month-end | last 3 days | 152 | +0.3254 | 3.06 | +0.67 | -0.25 | +0.44 | 90 | -0.06 | +0.257 [+0.06, +0.43] | +0.159 [-0.16, +0.40] | all three |
| month-end | mid-month | 1171 | +0.1425 | 2.65 | -0.23 | +0.04 | -0.05 | 745 | -0.21 | +0.346 [+0.16, +0.52] | +0.516 [+0.25, +0.81] | all three |
| expiry | third Friday | 260 | +0.1239 | 2.31 | -0.25 | +0.19 | -0.19 | 160 | +0.44 | +0.148 [-0.06, +0.33] | +0.285 [+0.00, +0.58] | all three |
| expiry | last Friday | 224 | -0.1230 | 2.03 | -2.09 | -0.35 | -0.25 | 155 | -0.50 | +0.071 [-0.14, +0.27] | +0.202 [-0.09, +0.46] | in-sample, out-of-sample |
| expiry | other days | 969 | +0.2357 | 2.89 | +0.81 | +0.02 | +0.11 | 606 | -0.03 | +0.423 [+0.22, +0.61] | +0.507 [+0.24, +0.79] | all three |
| range expansion | contraction | 736 | +0.2683 | 3.15 | +0.93 | +0.21 | +0.05 | 463 | +0.19 | +0.311 [+0.12, +0.50] | +0.339 [+0.07, +0.63] | all three |
| range expansion | expansion | 716 | +0.0500 | 2.09 | -1.41 | -0.21 | -0.05 | 458 | -0.27 | +0.364 [+0.18, +0.55] | +0.366 [+0.10, +0.63] | all three |

Gate accounting, 36 cells: 23 fail all three gates, 10 pass the split-half but fail out of sample, 2 pass out of sample but fail split-half, and 1 fails only the in-sample bar. The best in-sample t anywhere in the grid is 2.09 against the 2.98 bar, and it is negative.

The single-gate failure, recorded as a failure. Range against its 20-session average, top quintile: training mean -0.0016R against +0.1604 unconditional, t -1.88; both halves negative at -0.29 and -0.09; out of sample -0.325R, t -3.10, the largest out-of-sample t in the grid. It fails the pre-registered in-sample bar and is a null. It is not a filter.

The quintile ordering is monotone in training (+0.338, +0.265, +0.114, +0.105, -0.002) and non-monotone in the untouched period, where the test t values order Q2, Q4, Q1, Q3, Q5. The training pattern does not replicate, so no trend test was run: the confirmation period already answers it. Recorded as a non-replication rather than an untested hypothesis.

The conversion, which is the part that matters:

| variant | trades | per 60 days | mean R | sd | ratio60 | pass | breach | risk |
|---|---|---|---|---|---|---|---|---|
| full cell | 2374 | 26 | +0.2140 | 2.75 | 0.397 | 41.5% | 7.7% | 0.70% |
| exclude top range quintile | 1893 | 21 | +0.2714 | 2.98 | 0.417 | 39.9% | 5.6% | 0.70% |
| keep only the two smallest range quintiles | 963 | 11 | +0.3739 | 3.50 | 0.355 | 40.7% | 7.5% | 1.00% |

Keeping only the two quietest range quintiles raises the per-trade edge by 75 percent, from 0.214 to 0.374, and the pass rate does not move: 40.7 against 41.5. Conditioning buys edge and spends trade count at roughly the same rate, so the cell's binding constraint is the number of bets in sixty days rather than the quality of each one.

### 6.1 The overnight gap, rejected as a variable before any cell was run

The second pre-registration declared two variables on the daily file. The first was the overnight gap measured against the prior session's close and range. It was rejected before any cell was run, because the variable does not exist for this instrument.

The daily panel's day boundary is London midnight on a near-continuous index CFD: median 1,294 bars per session against 1,440 minutes in a day. The close at one midnight and the open at the next are adjacent minutes rather than a session break. Across 2,569 consecutive regular-session pairs the median absolute gap is 0.0011 of the prior session's range, the 75th percentile 0.0039, the 95th 0.0088, and 96.5 percent of gaps are under 1 percent of the prior range. The only genuine discontinuity is the weekend, Friday close to Sunday stub open, and the cell traded Monday three times in fifteen years, so the weekend gap is unobservable in this sample.

Recorded as rejected by construction, with no cells run. An instrument that trades 1,294 of 1,440 minutes does not have an overnight, so a gap measured across London midnight measures adjacency rather than displacement.

### 6.2 Prior session's close against the opening range: 3 cells, none passes

Declared separately at a 2.73 family-wise bar, three buckets, run on all 2,374 trades under both stub conventions. The three buckets are close to equal in size, which matters: the concern before the run was that the prior close might sit outside the range on almost every day, making the inside bucket a rare case. It does not. In training the prior close is above the range 432 times, inside it 434 times and below it 587 times.

| bucket | n train | mean R | sd | t in | half A | half B | n test | e test | t test | gate failed |
|---|---|---|---|---|---|---|---|---|---|---|
| prior close above the range | 432 | +0.1534 | 2.54 | -0.06 | -0.00 | -0.01 | 263 | +0.104 | +0.62 | all three |
| prior close inside the range | 434 | +0.1115 | 2.18 | -0.47 | -0.01 | -0.08 | 320 | -0.168 | -1.20 | in-sample, split-half |
| prior close below the range | 587 | +0.2017 | 3.09 | +0.32 | +0.01 | +0.06 | 338 | +0.078 | +0.44 | all three |

Stub convention, run both ways as instructed. Allowing a stub row to be the reference session moves 14 trades into the inside bucket and leaves the means almost unchanged: above +0.1646 against +0.1534, inside +0.0864 against +0.1115, below +0.2147 against +0.2017, with in-sample t of +0.03, -0.73 and +0.42. The cells do not move materially between the two conventions, so the result is not a calendar artefact. The 106 trades whose reference session changes under the convention are therefore not doing any work in this table.

### 6.3 Displacement from the prior close to the range midpoint: 5 cells, none passes

Declared separately at a 2.32 family-wise bar. Displacement is the range midpoint minus the prior close, divided by the range height, signed, known at 14:29. The prediction written into the pre-registration was that the middle quintiles would carry the edge if the mechanism were real, because a range that straddles where the market last settled is the case the rule was written for.

| bucket | n train | mean R | sd | t in | half A | half B | n test | e test | t test | gate failed |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1, range far below the prior close | 291 | +0.1441 | 2.47 | -0.11 | -0.21 | +0.11 | 170 | +0.072 | +0.36 | all three |
| Q2 | 290 | +0.1586 | 2.46 | -0.01 | +0.34 | -0.21 | 199 | +0.101 | +0.52 | all three |
| Q3 | 291 | +0.1484 | 2.27 | -0.09 | -0.07 | +0.04 | 226 | -0.294 | -1.82 | in-sample, split-half |
| Q4 | 290 | +0.0815 | 2.69 | -0.50 | -0.01 | -0.12 | 194 | +0.131 | +0.58 | all three |
| Q5, range far above the prior close | 291 | +0.2690 | 3.38 | +0.55 | -0.04 | +0.19 | 132 | +0.065 | +0.21 | all three |

The prediction failed. The middle quintiles carry +0.1586 and +0.1484 against an unconditional +0.1604, which is nothing, and the strongest cell in the family is the top quintile at +0.2690 with a t of +0.55. The best in-sample t across the whole family is 0.55 against a bar of 2.32.

### 6.4 What the opening range actually is, and one variable declined

The 13:00 to 14:29 window is not a quiet window for this instrument. Mean absolute one-minute return in basis points by half hour, measured by the loop agent on the whole panel:

| window | mean absolute 1-minute return |
|---|---|
| 10:00 to 12:30, the lull | 1.46 to 1.58 bp |
| 13:00 | 1.83 bp |
| 13:30 | 2.44 bp |
| 14:00 | 2.11 bp |
| 14:30, the open of the breakout window | 5.08 bp |
| 15:00 | 4.26 bp |
| 15:30 | 3.59 bp |
| 16:00 | 3.24 bp |
| rest of the afternoon | 2.7 to 2.9 bp |

The range window carries about 1.4 times the lull and is the second most active ninety minutes before the US cash open. The breakout window then carries 2.0 to 3.4 times the range window's own volatility. So the cell does not measure a lull and trade the move. It measures a window that is already accelerating and trades one that accelerates much harder. That is the mechanism's economic case and it is a real one, but the description has to be trading the volatility expansion into the US cash open, not a break of a quiet range.

Intra-range activity was available as a sixth conditioning variable and was declined. The reason is section 6's own finding: conditioning bought edge and spent trade count in every bucket, and the pass rate did not move. A sixth conditioning family on the same cell would be the third attempt at the same lever, and the honest description of that is not more research but the same research done again.

## 7. Relative value, 28 FX combinations: closed on minute data

7,101 trades, net -0.0832R, ratio60 -0.182 on the decade anchor and -0.327 on the recent one, 2 of 28 combinations positive. The paired test settles it: 4,439 trades measured in both runs give +0.1771R on daily closes and -0.0627R on minute closes, so the fill convention alone is worth 0.24R a trade on identical entries. The daily-bar edge was a fill artefact. The four-pair and 28-combination rows in section 2.2, and the 0.620 and 0.506 ratios recorded there, are superseded by this.

## 8. The Nasdaq cell: confirmed, with the alarm recorded

Status: confirmed. The cell is a genuine New York opening range breakout, the session description is correct, the four construction answers are correct, and there is no defect in the engine.

The figure: 41.5 percent pass and 7.7 percent breach at 0.70 percent risk per trade, pooled over 400,000 paths. That is what the cell reaches against a 70 percent bar.

The alarm, and its withdrawal. On the afternoon of 13 December an alarm was raised that the cell was running two different rules, on the evidence of the entry timestamps in the excursion file: in winter months 41.7 percent of entries fired on the first bar of the breakout window and 0.0 percent fired exactly an hour in, while in summer months 0.0 percent fired on the first bar and 42.8 percent fired exactly an hour in, with nothing in between in either regime. That is not a break distribution. The reading proposed at the time was that in summer the range was computed an hour late relative to the window, so the two overlapped by sixty minutes, no break was possible until the range finally closed, and a large share then entered on the next bar. The cell was described as unconfirmed pending a re-derivation.

The cause was in the file, not the rule. The entry timestamp column carried London wall clock labelled as UTC, because the UTC conversion was added to the generator after that file had been built and the file was never rebuilt. In winter London equals UTC, so those rows looked right; in summer they were an hour ahead. One column produced the seven-minute cluster, the hard zero across the first hour and the sixty-bar displacement. There was never a structural exclusion and the range was never computed late.

On the regenerated file the two regimes have the same shape: winter 41.7 percent enter on the first bar and summer 42.8 percent on the first bar, neither at bar sixty, both with a median of one bar in. The monthly mode of the timestamp runs 14:30Z from November to March and 13:30Z from April to October, both of which are 14:30 London.

The alarm is recorded here rather than deleted. It was raised and withdrawn within the hour, it never implicated the engine, and every figure in this document was computed from the excursion paths rather than from that column, so nothing outside this section moves.

The lesson, stated generally rather than as a bug report: a figure derived from a column the engine does not use is not evidence about the engine.

What remains true: the cell does not clear the 70 percent bar, and the three levers tested today, exit, sizing and entry conditioning, are closed.

The cell's constraint, in one sentence with the numbers behind it: it gets 26 trades in sixty days at +0.214R each, which reaches 41.5 percent pass at the 10 percent breach ceiling and 0.70 percent risk, and three conditioning families across 44 cells moved the per-trade edge by as much as 75 percent without moving the pass rate at all, because every bucket that raised the edge removed trades in the same proportion.

## 9. Every rejection, with the number it reached

| mechanism | number | gate it failed |
|---|---|---|
| fixed target 2R | -0.021R/trade, t -5.10 | below the book |
| fixed target 3R | +0.039R, t -4.07 | below the book |
| fixed target 5R | +0.112R, t -2.62 | below the book |
| fixed target 8R | +0.190R, t -0.64 | below the book |
| hold 15m / 1h / 4h / 1s / 2s | +0.032 / +0.039 / +0.076 / +0.116 / +0.174R | all below the book, pass 1.7 to 38.2 against 41.3 |
| stop -0.5R | +0.152R, t -1.41 | below the book |
| stop -0.75R | +0.215R, t +0.03 | pass 40.3 against 41.3 |
| stop -1.5R | +0.222R, t +0.14 | pass 36.5 against 41.3 |
| trailing variants | not measured | reconstruction error +0.44R |
| escalate when behind | 38.5% pass | loses 2.7 points |
| front-load first 20 days | 36.7% pass | loses 4.5 points |
| halve risk in phase 2 | 41.2% pass | identical to constant risk |
| de-risk near target | 37.7% pass | loses 3.5 points |
| 36 entry-conditioning cells, six variables | section 6 | 0 of 36 clear 2.98; best in-sample t 2.09, negative |
| 3 close-position cells | section 6.2 | 0 of 3 clear 2.73; best in-sample t 0.47 |
| 5 displacement cells | section 6.3 | 0 of 5 clear 2.32; best in-sample t 0.55 |
| intra-range activity, sixth conditioning variable | section 6.4 | available and declined; third attempt at a closed lever |
| relative value, 28 combos | -0.0832R, 7,101 trades | negative on minute fills |
| relative value, 4 pairs | +0.2438R on daily closes | superseded by the minute measurement |
| the 24 families with non-positive net edge | section 2.4 and 2.5 | zero or negative drift at any volatility |
| overnight gap, quintiles | median 0.0011 of prior range, 95th 0.0088 | variable does not exist for a 23-hour instrument; rejected with no cells run |

Rejections in this round: 12 exit rules, 5 sizing policies, 36 conditioning cells, 2 relative-value constructions, and the 24 pre-existing families confirmed dead. 79 entries, 0 survivors.
