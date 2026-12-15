# Candidate 1, London-extreme sweep and reclaim: pre-registered test, result and close-out

**Correction, 8 December 2026.** Strategy A's baseline row was computed on an earlier build
(daily sd 1.690R, Sharpe 2.29). Corrected to the current build: mean 0.270R, daily sd 1.7366R,
Sharpe 2.47. The candidate's own statistics and the daily correlations are unchanged, and the G7
verdict is unchanged. The pass-probability deltas in this report were computed under the earlier
sizing; the gate fails on every measure it was given, so the conclusion does not depend on it.

Specification frozen and sent at 16:09 on 8 Dec 2026, before any run. The 18 cells, the
selection rule, the seven gates, the cost cap and the intrabar handling are exactly as frozen.
Two things changed after the freeze and both are declared here rather than buried:

1. **Prep only.** The cached minute file was trimmed to 06:00-17:59 UTC, which does not reach
   21:00 London in summer. It was rebuilt with a 05:00-22:00 UTC trim, as the frozen spec said
   it would be. No rule, threshold or cell changed.
2. **G4, the null test, turned out not to be usable** and I am reporting that rather than using
   it in either direction. The reason is in section 6. The matched-R placebo (G5) replaces it as
   the binding control, and it was already in the frozen gate list.

## Verdict

**FAILED. Closed.** The candidate fails G1 (development t 0.18 against a pre-registered 3.0),
G2 (validation negative), G3 (frozen negative) and G7 (no change to the combined 60-day pass
probability). It passes G6 (independence: daily correlation with A is -0.005) and it passes G5
(the entry carries information: it beats all 500 placebo books), and neither is sufficient,
exactly as the brief said. The mechanism has no gross edge worth the name and the spread takes
the rest: pooled over the 18 cells, gross expectancy is -0.012R in development, +0.006R in
validation, -0.037R in the frozen block and -0.225R in 2025, against a cost of 0.054-0.059R.

## 1. Gate by gate

| gate | requirement | result | pass |
|---|---|---|---|
| G1 development | net > 0 and t >= 3.0 | +0.015R, t 0.175 (n 400) | **no** |
| G2 validation | net > 0 | -0.072R (n 218) | **no** |
| G3 frozen 2020-2024 | net > 0 | -0.051R (n 174) | **no** |
| G4 null | observed > 97.5th pct of the chained-shuffle null | null unusable, see section 6 | n/a |
| G5 placebo | observed > placebo 95% interval | +0.017R against a placebo interval of [-0.288,-0.093] | yes |
| G6 independence | daily correlation <= 0.30 | -0.005 full, -0.019 on 2015-2024, +0.047 on A's losing days | yes |
| G7 portfolio | +3.0 points on the combined pass probability | 11.6% -> 11.6% (optimal weights), 10.0% equal weight | **no** |

The selected cell was GBPUSD, sweep depth 0.10 ATR, time exit, chosen by the pre-declared rule
(highest development mean among the 18). It is also the best cell in the family, which makes it
the most favourable case the rule has, and it still fails.

## 2. The 18 cells

Net R per trade, all cells reported.

| cell | dev 2005-2014 | val 2015-2019 | frozen 2020-2024 | 2025 |
|---|---|---|---|---|
| GBPUSD k0.10 mid | +0.013 (399) | -0.083 (218) | -0.049 (174) | -0.423 (29) |
| GBPUSD k0.10 time | +0.015 (400) | -0.072 (218) | -0.051 (174) | -0.423 (29) |
| GBPUSD k0.10 opp | -0.011 (400) | -0.084 (218) | -0.056 (174) | -0.423 (29) |
| GBPUSD k0.25 mid | -0.054 (437) | -0.028 (236) | -0.103 (176) | -0.422 (29) |
| GBPUSD k0.25 time | -0.063 (438) | -0.049 (236) | -0.089 (176) | -0.422 (29) |
| GBPUSD k0.25 opp | -0.082 (438) | -0.058 (236) | -0.078 (176) | -0.422 (29) |
| GBPUSD k0.50 mid | +0.004 (357) | -0.103 (201) | -0.125 (133) | -0.436 (32) |
| GBPUSD k0.50 time | -0.009 (358) | -0.177 (201) | -0.072 (133) | -0.568 (32) |
| GBPUSD k0.50 opp | -0.025 (358) | -0.119 (201) | -0.106 (133) | -0.568 (32) |
| GBPJPY k0.10 mid | -0.080 (298) | +0.071 (122) | -0.207 (71) | -0.247 (15) |
| GBPJPY k0.10 time | -0.065 (298) | +0.052 (122) | -0.216 (71) | -0.137 (15) |
| GBPJPY k0.10 opp | -0.071 (298) | +0.046 (122) | -0.211 (71) | -0.189 (15) |
| GBPJPY k0.25 mid | -0.182 (318) | -0.001 (150) | -0.101 (83) | +0.186 (15) |
| GBPJPY k0.25 time | -0.186 (318) | +0.022 (150) | -0.067 (83) | +0.203 (15) |
| GBPJPY k0.25 opp | -0.182 (318) | +0.034 (150) | -0.062 (83) | +0.156 (15) |
| GBPJPY k0.50 mid | -0.125 (278) | -0.047 (136) | -0.111 (75) | +0.387 (14) |
| GBPJPY k0.50 time | -0.078 (278) | -0.072 (136) | -0.056 (75) | +0.172 (14) |
| GBPJPY k0.50 opp | -0.079 (278) | -0.073 (136) | -0.052 (75) | +0.172 (14) |

One thing in that table has to be said out loud: six GBPJPY cells (the 0.25 and 0.50 depths) are
positive in 2025, between +0.156R and +0.387R, on 14 or 15 trades each. The selection rule was
fixed on development before the run and does not permit substituting them, and 15 trades is not
evidence; but if I had been free to re-cut after seeing 2025 I could have produced a survivor
here, which is exactly why the rule was frozen.

Pooled over all 18 cells, with the gross and the cost separated:

| period | n | gross R | cost R | net R | win | t |
|---|---|---|---|---|---|---|
| dev 2005-2014 | 6,267 | -0.012 | 0.054 | -0.065 | 36.2% | -3.61 |
| val 2015-2019 | 3,189 | +0.006 | 0.056 | -0.051 | 36.7% | -2.01 |
| frozen 2020-2024 | 2,136 | -0.037 | 0.055 | -0.092 | 33.9% | -2.84 |
| 2025 | 402 | -0.225 | 0.059 | -0.284 | 32.1% | -4.49 |

The pooled family is negative in every period and significantly negative in three of four. The
cost is between 5.4% and 5.9% of R in every period, which is the structural problem: a
sweep-reclaim stop sits about 17 pips out on cable and 25 pips on the cross, so the round turn
is a large fraction of R, and there is no gross edge big enough to carry it.

## 3. Selected cell, year by year

| year | n | mean R | year | n | mean R |
|---|---|---|---|---|---|
| 2005 | 32 | +0.465 | 2016 | 66 | +0.047 |
| 2006 | 29 | +0.678 | 2017 | 42 | -0.149 |
| 2007 | 17 | -0.196 | 2018 | 36 | +0.155 |
| 2008 | 64 | +0.108 | 2019 | 42 | -0.589 |
| 2009 | 79 | -0.155 | 2020 | 57 | -0.106 |
| 2010 | 67 | -0.463 | 2021 | 20 | -0.275 |
| 2011 | 51 | +0.096 | 2022 | 58 | +0.338 |
| 2012 | 22 | +0.041 | 2023 | 21 | -0.636 |
| 2013 | 25 | +0.127 | 2024 | 18 | -0.201 |
| 2014 | 14 | +0.136 | 2025 | 29 | -0.423 |

2025 in full: 29 trades, 2025-01-02 to 2025-12-05, 15 short and 14 long, mean -0.423R. There is
no 2026: the source does not issue it.

The development mean rests on 2005 and 2006 (+0.465 and +0.678 on 61 trades); strip those two
years and the development mean is -0.085R. That is the small-sample shape the gates exist to
catch, and G2 caught it independently.

## 4. Direction split, high-sweep versus low-sweep

Pooled over the 18 cells, net R per trade.

| side | dev | val | frozen | 2025 |
|---|---|---|---|---|
| low-sweep, long | -0.049 (gross +0.004) | +0.012 (gross +0.069) | -0.133 (gross -0.078) | -0.164 (gross -0.105) |
| high-sweep, short | -0.081 (gross -0.027) | -0.113 (gross -0.058) | -0.047 (gross +0.008) | -0.451 (gross -0.391) |

By pair over all years: GBPUSD long -0.028 (gross +0.026), GBPUSD short -0.105 (gross -0.050);
GBPJPY long -0.086 (gross -0.032), GBPJPY short -0.076 (gross -0.021). No side and no pair is
positive net in any period, and the one place a gross edge appears (cable longs, GBPJPY longs in
validation) does not survive the spread.

## 5. Funnel and cost discipline

GBPUSD, the selected cell's pair: 5,290 sessions with usable coverage; 2,077 sweep-and-reclaim
events; 0 skipped for an entry that gapped too far; 1,254 skipped because the cost exceeded 8%
of R; 820 traded. Across the 18 cells the engine produced 11,994 trades and 5,307 cost-cap
skips. Median R: 17.1 pips on cable, 25.4 pips on the cross. Median sweep depth: 0.617 ATR
beyond the level.

The two implementations agree: an independent single-cell re-implementation reproduces the
engine's selected cell at n 399 against 400 and mean +0.0173 against +0.015, which is the check
I would want on a negative result before believing it.

## 6. The null test, and why it is not usable here

Pre-registered G4: re-chain the bars (each open set to the previous close), shuffle their order
within the session, 200 paths, and require the observed mean to beat the 97.5th percentile.

100 paths ran (the second 100 were not needed once the construction was shown to be invalid).
The null mean is **+1.336R** with sd 0.335 and a 97.5th percentile of +1.952, against an observed
development mean of +0.017R. A null that is 80 times the size of the effect is not a null, it is
a broken measuring stick, and the reason is identifiable: chaining preserves the day's total
move, so the exit price is the real close, while the shuffle collapses the sweep-to-entry
distance so R shrinks to a fraction of an ATR. The payoff is measured in R, so the two sides are
not comparable. The gold rule in round 47 did not have this problem because its R was the prior
day's range, an exogenous quantity; here R is endogenous to the path being randomised.

I am not using G4 to kill the candidate and I would not have used it to save one. The matched-R
placebo (G5) is the control that holds R fixed, and it is decisive in the opposite direction.

## 7. Placebo (G5)

500 books. For every real development trade, an entry at a random minute in the same session
window, the same direction, the same R in price, the same exit rules and the same time cutoff.

| | mean net R | sd | 95% interval |
|---|---|---|---|
| placebo, 500 books | -0.190 | 0.051 | [-0.288, -0.093] |
| real rule, development | +0.017 | | 100th percentile |

So the sweep-and-reclaim entry is worth about +0.21R per trade against entering at a random
minute with the same risk and exit. The information is real and it is not enough: +0.21R of
timing value, less 0.056R of cost, still leaves a development mean of +0.017R that dies in every
later period.

## 8. Multiple testing, applied

Development t-statistics for all 18 cells: best 0.175 (GBPUSD k0.10 time), second 0.174
(GBPUSD k0.10 mid), third 0.057. Bonferroni two-sided 5% threshold for 18 cells: t 2.99. Sidak
equivalent 2.99. Max-|t| bootstrap over 2,000 year-resamples of the 18 statistics: 95th
percentile of the maximum 4.31. The best cell is a factor of 17 below the Bonferroni bar and a
factor of 25 below the bootstrap bar.

Sign count: 3 of 18 cells have a positive development mean, against 9 expected under the null.
The family is worse than chance, which is what a mechanism with no gross edge looks like once
costs are charged.

## 9. Portfolio, the decisive gate (G7)

| book | daily mean | daily sd | daily Sharpe |
|---|---|---|---|
| A, filtered ORB | 0.270R | 1.7366R | 2.47 |
| candidate, selected cell | -0.006R | 0.653R | -0.14 |

821 trades over 21 years, 39.1 a year, on 275 of 5,478 business days. Daily correlation with A:
-0.005 over the full sample, -0.019 over 2015-2024, +0.047 on A's losing days and -0.025 on A's
winning days. The independence was achieved exactly as designed, and it buys nothing.

| combination | weights | P(pass both phases, 60 calendar days, 0.75%/sd) |
|---|---|---|
| A alone | 1.000 / 0 | 11.6% |
| A + candidate, Sharpe-proportional | 1.064 / -0.064 | 11.6% |
| A + candidate, equal weight | 0.500 / 0.500 | 10.0% |
| candidate alone | 0 / 1.000 | 2.4% |

Year-block bootstrap, 500 resamples of all 251 start months: A [7.4, 15.9], combined
[7.6, 16.3]. The optimal weight on the candidate is negative, which is the arithmetic saying
what the table says: a book with a negative Sharpe subtracts, and an uncorrelated book with no
edge does not help a portfolio that is short of return.

## 10. What this closes

The intraday reversal family is now closed with evidence rather than assertion. Fading a level
is dead at daily scale (S3, S4), dead at the first touch (cable, -0.03 to -0.10R), dead when the
break is faded (-0.11 to -0.13R) and now dead as a two-stage sweep-and-reclaim book on the two
pairs where the data is best (-0.065R pooled in development, negative in every later period).
The one version that has information, the reclaim timing, is worth about 0.21R against a random
entry and about 0.06R less than the spread.

The four zero months are untouched. This book does not trade them differently from any other
month: 2025's 29 trades include January and the November-December window and lost in both.

## 11. Limits

Costs are the constant per-pair all-in figures used everywhere in this project (0.62bp cable,
0.89bp cross). Without bid/ask history the spread cannot be conditioned on, and the 8% cost cap
is the only cost discipline available; it removed 1,254 of 2,077 GBPUSD signals, so the traded
subset is the cheap half of the population and even that half loses. 2023 is 55% complete and
its share of the frozen block is reported in every table as a smaller n, not as a correction.
2025 is one calendar year, 29 trades for the selected cell and 402 for the pooled family, so it
is the only blind evidence and it is thin. The intrabar ordering is conservative throughout
(stop first when both are inside a minute, gap-through fills at the bar open), which if anything
flatters a book whose loss rate is 64%.

Ledger rows T420-T427 record the 18 cells, the selected cell, the funnel, the direction split,
the placebo, the null, the multiple-testing correction and the portfolio test. 427 rows total.

---

# Addendum, 8 Dec 16:20: the nine reporting items

The run was already complete when the nine items arrived. Nothing in the specification changed:
18 cells, the 8% cost exclusion, the development selection rule and the validation tie-break all
stand, and the headline result is still the cost-filtered one. This addendum supplies the
comparisons he asked for.

## 12. Unfiltered and cost-filtered, side by side (item 1)

Net R per trade, pooled over the 18 cells.

| period | filtered n | filtered net | gross | cost | t | unfiltered n | unfiltered net | gross | cost | t |
|---|---|---|---|---|---|---|---|---|---|---|
| dev 2005-2014 | 6,267 | -0.065 | -0.012 | 0.054 | -3.61 | 13,812 | -0.100 | -0.003 | 0.098 | -7.03 |
| val 2015-2019 | 3,189 | -0.051 | +0.006 | 0.056 | -2.01 | 6,924 | -0.046 | +0.048 | 0.095 | -2.16 |
| frozen 2020-2024 | 2,136 | -0.092 | -0.037 | 0.055 | -2.84 | 5,826 | -0.124 | -0.019 | 0.105 | -5.45 |
| 2025 | 402 | -0.284 | -0.225 | 0.059 | -4.49 | 1,353 | -0.123 | -0.005 | 0.118 | -2.61 |

The exclusion helps: without it the book pays 9.8-11.8% of R per trade and loses about twice as
much. It does not rescue anything. Note what it does to the selected cell: +0.015R filtered
against -0.063R unfiltered in development, on 400 trades against 985. The one positive number in
this family exists only because the cost rule removed the expensive half of its trades.

## 13. Trades excluded by the 8% rule, cell by cell (item 2)

The rule is applied before the exit loop, so one count serves all three exit variants of a
pair-depth cell.

| pair, depth | events | excluded | % excluded | traded |
|---|---|---|---|---|
| GBPUSD k0.10 | 2,077 | 1,256 | 60.5% | 821 |
| GBPUSD k0.25 | 1,599 | 720 | 45.0% | 879 |
| GBPUSD k0.50 | 931 | 207 | 22.2% | 724 |
| GBPJPY k0.10 | 2,181 | 1,675 | 76.8% | 506 |
| GBPJPY k0.25 | 1,617 | 1,051 | 65.0% | 566 |
| GBPJPY k0.50 | 901 | 398 | 44.2% | 503 |
| total | 9,306 | 5,307 | 57.0% | 3,999 |

Fifty-seven per cent of the setups produce a stop so tight that the round turn exceeds 8% of R,
and on GBPJPY at the shallowest depth it is 77%. The deeper sweeps give wider stops and fewer
exclusions, and they still lose in every period, so the problem is not stop width.

## 14. Direction split per cell, net R (item 3)

| pair, depth, side | dev | val | frozen | 2025 | n dev |
|---|---|---|---|---|---|
| GBPUSD 0.10 long | -0.014 | +0.031 | -0.004 | -0.423 | 552 |
| GBPUSD 0.10 short | +0.022 | -0.196 | -0.103 | -0.424 | 647 |
| GBPUSD 0.25 long | -0.034 | +0.041 | +0.081 | -0.421 | 615 |
| GBPUSD 0.25 short | -0.095 | -0.126 | -0.257 | -0.423 | 698 |
| GBPUSD 0.50 long | -0.027 | -0.058 | -0.117 | -0.514 | 509 |
| GBPUSD 0.50 short | +0.005 | -0.203 | -0.086 | -0.535 | 564 |
| GBPJPY 0.10 long | -0.030 | +0.084 | -0.396 | -0.162 | 459 |
| GBPJPY 0.10 short | -0.116 | +0.032 | +0.027 | -0.272 | 435 |
| GBPJPY 0.25 long | -0.150 | +0.045 | -0.402 | +0.385 | 504 |
| GBPJPY 0.25 short | -0.221 | -0.009 | +0.392 | -0.629 | 450 |
| GBPJPY 0.50 long | -0.040 | -0.058 | -0.307 | +0.495 | 444 |
| GBPJPY 0.50 short | -0.155 | -0.071 | +0.225 | -0.385 | 390 |

Not one of the twelve pair-depth-sides is positive in development. Six are positive in
validation, five in the frozen block, five in 2025, and no cell is positive in more than three of
the four periods. That pattern is what a zero-edge mechanism looks like when it is cut twelve
ways.

## 15. Period labelling, and what 2025 actually is (item 6)

| period | role | n (selected cell) | n (pooled 18 cells) |
|---|---|---|---|
| development 2005-2014 | the selection period: the cell was chosen on this block | 400 | 6,267 |
| validation 2015-2019 | **selection-informed**: the tie-break rule uses it | 218 | 3,189 |
| frozen 2020-2024 | untouched holdout, used by no selection rule | 174 | 2,136 |
| 2025 | the only independent evaluation | 29 | 402 |

The validation block is not independent evidence and is labelled that way wherever it appears.
In this run the tie-break never fired, because the top two development cells differ by 0.002R
against a 0.01R tie window, so the selection used development only; the label still applies
because the rule that could have used it was fixed in advance.

2025 in full, for the selected cell: 29 trades, 2025-01-02 to 2025-12-05, 15 short and 14 long,
mean -0.423R, 24.1% win rate. Pooled across the 18 cells: 402 trades, mean -0.284R, gross
-0.225R. There is no 2026 in the source, so no second independent year exists.

## 16. Portfolio detail (items 7, 8, 9)

**Against filtered Strategy A alone.** Candidate daily mean -0.006R, sd 0.653R, Sharpe -0.14 on
275 traded days of 5,478. A: mean 0.270R, sd 1.7366R, Sharpe 2.47.

**Change in the 60-calendar-day probability of passing both phases, with confidence intervals.**
Paired year-block bootstrap, 500 resamples of the 21 years, both books evaluated on the same
resampled years, 0.75%/sd.

| combination | weights | P(pass) | change | 95% CI on the change | P(change > 0) |
|---|---|---|---|---|---|
| A alone | 1.000 / 0 | 11.6% | - | - | - |
| A + candidate, Sharpe-proportional (the frozen rule) | 1.064 / -0.064 | 11.6% | +0.0 | [0.0, 0.0] | 0.00 |
| A + candidate, equal weight | 0.500 / 0.500 | 10.0% | -1.6 | [-5.6, +2.0] | 0.15 |
| candidate alone | 0 / 1.000 | 2.4% | -9.2 | - | - |

The degenerate interval on the frozen rule is not a rounding artefact: the Sharpe-proportional
weight on the candidate is negative and small (-0.064), so the "combination" is A with a 6% hedge
and it produces the same pass outcome in every start month and every resample. Under equal
weights the change is -1.6 points with a CI that straddles zero.

**Daily risk, at 0.75%/sd.**

| book | worst day | worst five days | days at or below -2% | days at or below -3% |
|---|---|---|---|---|
| A alone | -1.79% | -1.79, -1.34, -1.34, -1.27, -1.18 | 0 (0.00%) | 0 (0.00%) |
| combined | -1.81% | -1.81, -1.34, -1.34, -1.27, -1.19 | 0 (0.00%) | 0 (0.00%) |

No daily-limit breach in 5,478 days for either book, and the combined worst day is 0.02 points
worse than A's. The 3% daily rule is not the constraint here; the 60-day clock is.

**Correlation on losing days specifically.** Full-sample -0.005. On A's losing days +0.047. On
A's worst decile of days +0.020. Both books lose on 3.4% of days where independence would give
2.5%. The candidate's mean on A's worst-decile days is -0.0855R against -0.0057R unconditional,
so it does slightly worse when A does badly. Small, in the wrong direction, and worth stating:
the one property the candidate was built to have, independence, it has; the property that would
have helped, earning when A loses, it does not.
