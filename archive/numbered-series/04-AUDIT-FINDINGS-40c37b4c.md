# Audit findings: the trading research programme

Version 1.0, 13 December 2026. Auditor: workstream one of the research mandate.

This document audits `00-README.md`, `01-OBJECTIVES.md`, `02-COSTS.md` and `03-TESTED.md` as they stood on 13 December 2026. It overwrites nothing. Where a finding contradicts something an earlier document asserted, the earlier text is quoted and then corrected, and the earlier text is left in place.

## 0. Evidence basis, and what could not be checked

Supplied: the four documents above.

Not supplied, although all four are referenced by `00-README.md`: `data/trial_ledger.csv`, `data/closed_families.md`, `data/rv_cross.csv`, `data/rv_cross_corr.csv`, `data/rv_cross_lookahead.csv`, `data/screen_log.csv`.

That gap governs how to read this audit. Every finding below is reproducible from the four documents alone, using the figures they publish, arithmetic and simulation. Findings that would need the ledger or the trade files are marked **OPEN** and state exactly which file and which columns would settle them. No finding here is a guess dressed as a result.

One class of evidence is used that is not in the four documents: the second independent build of the relative value cross, which ran 5,395 actual trades through 97 non-overlapping 60-day blocks and the verified account rules. Where this audit quotes pass and breach rates as fact, they are that build's numbers, because they are actual trades through actual rules. My own simulation appears only in section 7, as the reconciliation that explains why a normal approximation is misleading here.

Two corrected facts about that build, supplied on 13 December and used throughout: the two independent implementations agree to a maximum of 2.4e-04R on matched trades, not 3e-08R; and the block count is 97 non-overlapping windows, not 60, because the trade history spans 5,772 calendar days.

### Severity key

| severity | meaning |
|---|---|
| Critical | changes a published conclusion, or withdraws a section of a published document |
| High | changes a headline number, or the stated reason for a conclusion |
| Medium | changes a table, a method or a classification |
| Low | documentation and internal consistency |

---

## 1. The objective arithmetic

### F1. Critical. The compounded target is wrong: 13.0 percent, not 13.4 percent.

`01-OBJECTIVES.md` section 2: "Phase 1 needs +8 percent, phase 2 needs +5 percent on the balance that phase 1 left. The compounded distance is 1.08 times 1.05, which is 1.134, so 13.4 percent of the starting balance."

The account-rules workstream confirmed from the firm's terms that phase 2 opens as a fresh account at the initial balance. Phase 1 profit is not carried into phase 2. The correct requirement is therefore additive:

```
1 + 0.08 + 0.05 = 1.13   ->  13.00 percent of the starting balance
```

Reproduction: `1.08*1.05 = 1.134`; `1.08+0.05 = 1.13`; difference `$20.00` on $5,000, which is `20/12.50 = 1.6R` at 0.25 percent risk per trade.

Direction: makes the objective very slightly easier. It changes no verdict.

Uncertainty: if the firm ever credits phase-1 profit into the phase-2 balance, the compounded figure returns. The fresh-account reading is the one supported by the terms and is adopted as the primary assumption. Where any arithmetic below depends on this, it is flagged.

### F2. High. The "1.9" is an identity, not a derived requirement.

`00-README.md`: "The bar needs a 60-day return-to-risk ratio of roughly 1.9." `01-OBJECTIVES.md` section 2: "This is where the working figure of 1.9 comes from: 13.4 divided by 7. It is a rule of thumb that holds the volatility at the level a book of this kind produces."

The 1.9 is 13.4 divided by an assumed 7 percent, and the 7 percent was itself chosen so that 13.4 divided by it would equal 1.9. `01` is candid that it is a rule of thumb. The problem is what follows from treating it as a requirement: it is quoted downstream as the threshold a strategy must beat, and a strategy's ratio is compared to it as though the two were on the same footing.

A ratio is invariant to the size of the risk unit. Scaling risk per trade by k scales the mean and the standard deviation of the 60-day return by k and leaves the ratio unchanged:

| risk per trade | mean 60-day | sd 60-day | ratio |
|---|---|---|---|
| 0.10 percent | 0.93 percent | 1.84 percent | 0.506 |
| 0.25 percent | 2.33 percent | 4.61 percent | 0.506 |
| 0.50 percent | 4.67 percent | 9.22 percent | 0.506 |
| 1.00 percent | 9.33 percent | 18.45 percent | 0.506 |

Reproduction: relative value book, mean 9.333R and sd 18.446R per 60 days, multiplied by risk per trade. Sources for those two inputs are given and challenged in section 7.

But the pass probability is **not** invariant to the size of the risk unit, so the ratio alone does not determine it. Two books with an identical 60-day ratio and different dispersion:

| 60-day ratio | sd 60-day | pass rate (no clock, 0.25 percent risk) |
|---|---|---|
| 1.00 | 2.0 percent | 0.3 percent |
| 1.00 | 4.6 percent | 34.0 percent |
| 1.00 | 10.0 percent | 74.9 percent |
| 1.00 | 20.0 percent | 78.3 percent |

Reproduction: two-absorbing-barrier simulation at +8 percent and -10 percent, 120,000 paths, no time limit, seed 31.

So "the requirement is a ratio of 1.9" is not a well-formed requirement. The requirement is a joint condition on the mean and the dispersion of the 60-day return, or equivalently on the mean 60-day return at the dispersion the book actually has. Section 2 of this document states it correctly.

Direction: the number 1.9 happens to survive as approximately right for the pass bar at the programme's own dispersion, where 70 percent pass needs a ratio near 2.0. It survives for a reason `01` does not give, and it should be relabelled as one point on a frontier rather than as a threshold.

### F3. Critical. The "no ratio up to 10 reaches 70 percent pass" claim is arithmetically impossible.

`00-README.md`: "the direct test of what ratio would be needed did not reach a 70 percent pass rate at any ratio up to 10, because the fixed 8 percent and 5 percent targets mean the requirement is not a pure ratio."

At the programme's own measured dispersion, 4.6 percent per 60 days:

| 60-day ratio | mean 60-day | pass | breach |
|---|---|---|---|
| 0.51 | 2.3 percent | 18.9 percent | 0.5 percent |
| 1.00 | 4.6 percent | 33.5 percent | 0.1 percent |
| 1.50 | 6.9 percent | 52.6 percent | 0.0 percent |
| 2.00 | 9.2 percent | 70.5 percent | 0.0 percent |
| 3.00 | 13.8 percent | 93.4 percent | 0.0 percent |
| 5.00 | 23.0 percent | 100.0 percent | 0.0 percent |
| 10.00 | 46.0 percent | 100.0 percent | 0.0 percent |

Reproduction: barrier simulation, 60-calendar-day clock, fresh phase 2 at $5,000, 120,000 paths, seed 101.

A ratio of 10 means a mean 60-day return of 46 percent against a 13 percent target. No book with that drift fails to pass. The claim cannot be a description of a sweep over the ratio; it must be a description of something else, most likely a sweep that varied the number of trades while holding the edge fixed, which is a different experiment.

Direction: the sentence is false as written and must be withdrawn. It is currently doing load-bearing work as a defence of the central negative conclusion. The conclusion survives on other grounds; this sentence does not.

### F4. Critical. The two bars do not conflict. At an adequate ratio the same book clears both.

This is the most consequential finding in the audit, because it converts a closed question into an open one.

`01-OBJECTIVES.md` section 3: "There is no risk setting in between. Raising risk raises the pass rate and the breach rate together; the two bars sit on opposite ends of the same dial. The 60-day clock is what forces the choice, because the only way to complete 13.4 percent in 60 days with an edge of this size is to size up until the floor is reachable."

That is true of a book whose ratio is near 0.4 to 0.5. It is not a property of the objective. At a 60-day ratio of 2.0 with the book's own dispersion, the same simulator returns **70.5 percent pass and 0.0 percent breach**: both bars cleared by the same portfolio on the same simulation. At a ratio of 1.5 it returns 52.6 percent pass and 0.0 percent breach, so the breach bar is not even close to binding at the point where the pass bar is nearly met.

The correct statement, which should replace section 3 of `01`:

> At the ratio the best measured book actually has, 0.506, no risk setting clears the pass bar, and the breach rate rises faster than the pass rate as risk is increased. The binding constraint is therefore the size of the edge, not an incompatibility between the two bars. The two bars are jointly satisfiable by a book with a 60-day ratio near 2.0 at this dispersion.

Evidence that no risk setting rescues a ratio of 0.506, from the real trade stream, 5,395 trades through 97 non-overlapping 60-day blocks, verified account rules, 5 percent daily loss limit:

| risk per trade | pass | breach |
|---|---|---|
| 0.75 percent | 29.9 percent | 41.2 percent |
| 1.00 percent | 29.9 percent | 56.7 percent |
| 1.25 percent (best pass found) | 35.0 percent | 57.7 percent |

Pass is flat at about 30 percent across the whole usable risk range while breach climbs from 41 to 58 percent. That is the shape `01` section 3 was reaching for, and it belongs to this book, not to the objective.

Direction: the conclusion "nothing in the programme qualifies" is unchanged. The reason changes, and the change matters: "the bars are incompatible" closes the question, whereas "the edge is too small by a factor of about four" leaves it open and points at the right repair.

---

## 2. The correct requirement

The objective is not a ratio. It is:

> the same portfolio must satisfy P(both phases complete within 60 calendar days) >= 0.70 and P(breach of either loss limit) < 0.10, on the same simulation.

Three things follow that the record gets wrong or omits.

**The clock is in calendar days and the simulations are in trading days.** 60 calendar days is `60 x 5/7 = 42.9` trading days. The record quotes a 128-trading-day median as though it were comparable to a 60-day budget; 128 trading days is about 179 calendar days. Reproduction: `128 x 7/5 = 179.2`. Any comparison of a trading-day median against a 60-calendar-day deadline overstates the available time by 43 percent.

**The minimum trading days requirement is zero on the 3 percent daily configuration**, confirmed from the terms by the account-rules workstream, and three only on the 5 percent configuration. The record's four-outcome simulator therefore cannot produce a minimum-trading-days disqualification on the 3 percent variant at all. On the 5 percent variant it can, but with 42.9 trading days available and a book trading most days, the constraint is nearly never binding.

**The daily loss limit is absent from the record's simulations.** At the risk levels needed to reach the pass bar it becomes a real constraint: at 1.25 percent risk per trade, a 5 percent daily loss is four consecutive losing trades. The real-stream build models it; the record's narrative does not.

---

## 3. Statistics

### F5. Critical. Twenty-eight combinations of eight pairs are at most six independent bets, and the record's own numbers imply fewer.

`03-TESTED.md`: "The measured participation ratio of 21.8 effective pairs out of 28 says the diversification channel is not exhausted in principle." And: "At a fixed edge per trade the ratio scales with the square root of the trade count, so that means about 14 times the trades, from 55 per 60 days to roughly 780."

Factor algebra. The eight quoted pairs use seven currencies: AUD, CAD, CHF, EUR, GBP, JPY, USD. Seven currencies span six independent degrees of freedom, not twenty-one bilateral rates. Each of the 28 spreads is a difference of two of the eight pair vectors, so the 28 sit in a space of rank at most 6.

```
independent bilateral rates among 7 currencies = C(7,2) = 21
spanning-tree degrees of freedom                = 7 - 1 = 6
28 pair-of-pairs spreads are differences of 8 vectors -> rank <= 7
those 8 vectors live in a 6-dimensional factor space   -> rank <= 6
HARD CEILING ON INDEPENDENT BETS = 6, not 28
```

The claimed participation ratio of 21.8 out of 28 implies an average pairwise correlation of 1.05 percent, since `21.8 = 28/(1 + 27 x 0.0105)`. A six-factor structure cannot produce that; equal loadings on six factors give a participation ratio of about 6. So the 21.8 and the currency algebra are irreconcilable, and the algebra is the harder constraint.

**A caution on the empirical derivation, which I got wrong on first pass and am correcting here.** I originally solved for the average trade correlation from the four-pair and 28-pair rows and got 0.25, implying 3.76 effective independent trades per 60 days. That derivation used a single per-trade standard deviation, 1.412R, for both rows. The two rows are not on the same basis:

- 4-pair: 6.6 trades per 60 days, mean 0.2438R, ratio 0.620, so block sd `1.609/0.620 = 2.595R`. Independence with sd 1.412R per trade would give `1.412 x sqrt(6.6) = 3.63R`, so this row's dispersion is *below* independence.
- 28-pair: 55 trades per 60 days, mean 0.1697R, ratio 0.506, so block sd `9.334/0.506 = 18.446R`. Independence would give `1.412 x sqrt(55) = 10.47R`, so this row's dispersion is *above* independence, and the implied independent count is `(18.446/1.412)^2 = 170`, which exceeds the 55 trades available.

Two rows pointing in opposite directions means one of the two per-trade dispersions, or one of the two ratios, is on a different basis than the other. So the empirical 0.25 and 3.76 are **suggestive, not established**. What is established is the algebra: the ceiling is 6, and a 21.8 participation ratio is impossible.

Consequence for the programme, which does not depend on the disputed derivation: the square-root scaling claim is contradicted by the record's own two rows. Trades multiplied by 8.33 while block dispersion multiplied by 7.11, where independence would give 2.89. Whatever the true correlation, the "14 times the trades, from 55 to 780" route is closed. The wider-universe remedy in `03` section "What would change the answer" is therefore not available, which is the opposite of what that section says.

**OPEN.** `data/rv_cross_corr.csv` would settle the true participation ratio and the true average trade correlation. It was not supplied. The specific check: the eigenvalues of the per-pair daily net R correlation matrix, and whether a six-factor structure fits it.

### F6. High. Multiple testing: the best result in the programme is not distinguishable from the maximum of the null.

`00-README.md`: "34 families across 1,193 ledger rows." The selection was made over those rows, and the best result is quoted without reference to how large a maximum would be under no edge at all.

Expected maximum of N standard normal draws, `sqrt(2 ln N) - (ln ln N + ln 4pi)/(2 sqrt(2 ln N))`:

| trials | E[max] in sd units | annualised over 10 years | annualised over 15.8 years |
|---|---|---|---|
| 34 | 1.94 | 0.614 | 0.489 |
| 1,193 | 3.17 | 1.002 | 0.797 |

The best measured result annualises to `0.506 x sqrt(6.08) = 1.248`. So the best result in 1,193 rows is barely above what the maximum of 1,193 null trials would be.

Block-level t statistics, `ratio x sqrt(blocks)`, 60 blocks for the decade grid and 30 for the recent one:

| family | 2016-2025 t | 2021-2025 t |
|---|---|---|
| NSXUSD New York range | 3.44 | 3.44 |
| Relative value, 4-pair | 4.80 | - |
| Relative value, 28-pair | 3.92 | - |
| XAUUSD New York range | 1.65 | 1.32 |
| XAUUSD Asian range | 1.53 | 1.10 |
| Options expiry week | 1.70 | - |
| XAUUSD prior-session B1 | 1.02 | 0.93 |
| FX London range A1 | 1.00 | 0.87 |
| FX Asian range A2 | 0.97 | 0.72 |
| Month-end | 0.80 | - |

Against a 3.17 noise threshold, three results clear it and two of those are the same family. Six of the seven "edge real, fat-tailed" families have t between 0.7 and 1.7, which is indistinguishable from noise. The record's fat-tail diagnosis for those families was most likely detecting selection rather than shape.

Direction: the two families the record already ranks highest are the two that survive; the other five should not be described as having a real edge at all.

### F7. Medium. The 60-day blocks are mildly dependent, and the ratio's sampling error is larger than the record implies.

`03-TESTED.md` relies on a ratio computed on non-overlapping blocks. Trades are held up to ten days, so a trade straddling a block boundary appears entirely in one block and creates dependence between neighbours.

Simulated lag-1 autocorrelation of 60-day block sums, entry daily, iid per-trade R:

| holding period | lag-1 autocorrelation |
|---|---|
| 1 day | +0.010 |
| 5 days | +0.029 |
| 10 days | +0.050 |
| 20 days | +0.084 |

Reproduction: 200 streams x 4,000 trading days, 43-trading-day blocks, seed 404. The dependence is small but real, and it grows with holding period, so the ten-day relative value trades carry the most of it.

The larger point is the noise. With 97 non-overlapping blocks the ratio's standard error is `sqrt((1 + 0.506^2/2)/97) = 0.108`, so a measured ratio of 0.506 carries a one-sigma band of roughly 0.40 to 0.61. With the record's 60 blocks it would be 0.15.

Two consequences:

- `03` states that the four selected pairs "sit at the top of the cross's distribution at 0.562" and that adding pairs "lowered the ratio from 0.562 on the four to 0.506 on all 28". That is a 0.37-sigma difference and is not evidence of anything.
- The gap from 0.506 to 2.0 is about 14 standard errors, so the central negative conclusion is safe from sampling error even though the precision claimed around it is not.

### F8. Medium. Thirty-seven of ninety-seven available blocks were discarded.

The ratio is defined in `03` on "a fixed calendar grid anchored 1 January 2016 (60 blocks) and 1 January 2021 (30 blocks)". The trade history spans 5,772 calendar days, which is 97 non-overlapping 60-day blocks. Anchoring at 2016 discards everything before 2016, which is roughly 37 blocks, or 38 percent of the sample.

`02-COSTS.md` also carries era multiples for 2005-2010 and 2011-2015, so pre-2016 data exists and was used to generate trades. Using it for trades but not for the ratio is not wrong in itself, but it is a choice that shrinks the sample by a third without saying so, and it means the "longer history" remedy in `03` is partly already available.

### F9. Medium. Parameter selection and in-sample choice are not accounted for.

The four-pair subset was selected as the top four of 28 by in-sample ratio, and its 0.620 ratio is then quoted as a property of a strategy. Its block-level t of 4.80 is measured on the selected set, so it is inflated by the selection. With 28 candidates the selection inflates the chosen ratio by roughly the expected maximum, about `2.58/sqrt(15.8) = 0.65` annualised, which is of the same order as the ratio itself.

The record is aware of the problem, since it notes the four pairs sit at the top of the distribution, but it still quotes the selected figure.

### F10. Medium. Overlapping trades inflate the apparent trade count.

`03` counts 5,393 trades and 55 per 60 days as the measure of how much evidence the family has. With a ten-day maximum hold and entries whenever a spread reaches two sigma, consecutive trades in the same pair overlap. The independent count is the number of non-overlapping holding periods, not the number of entries. On a ten-day hold and a 60-day block, the ceiling is six non-overlapping positions per pair, so 28 pairs give at most 168 independent positions per block, against 55 entries counted. This is the same issue as F5 and it is the reason the "enough trades" criterion in `03` is not measuring what it says.

### F11. Not tested in the record, and not testable from what I hold: look-ahead and execution timing.

`data/rv_cross_lookahead.csv` exists and is described as "the close-entry against next-open-entry check, per pair", so the programme did test entry timing for the relative value cross. It was not supplied, so this audit cannot confirm the result. `03` states the construction as "entry at two sigma at the next open", which is the correct treatment, and no other family's entry timing is documented in the four documents.

**OPEN.** `data/rv_cross_lookahead.csv` would confirm it. The specific check: per-pair mean net R at close entry versus next-open entry, and whether the difference is within the standard error of the difference.

### F12. Not addressed in the record: survivorship and regime dependence.

The 28 combinations are drawn from the eight most liquid pairs, chosen in 2026 for liquidity that existed throughout. No pair that was delisted, pegged or redenominated is in the universe. That is a mild survivorship effect and it is not acknowledged.

Regime dependence is untested. `03` reports ratios for two anchors, 2016-2025 and 2021-2025, which is a start-date sensitivity, not a regime test. Nothing in the record splits the sample by volatility regime, rate cycle or crisis period, and the fat-tailed families are exactly the ones whose edge would concentrate in stress.

---

## 4. The cost model

The full validation, with every figure marked measured, modelled or assumption, is in `06-COST-VALIDATION.md`. This section records the findings.

### F13. High. Slippage is charged nowhere, and on the slippage test four families change cause of death.

`02-COSTS.md`: "Slippage is not charged anywhere. No figure in this programme includes slippage, latency, rejection or partial fills. Every net number is therefore an upper bound."

Correct as a disclosure, and the consequence is larger than "an upper bound" suggests. Because cost in R is the all-in cost in basis points divided by the risk distance, the extra cost of one basis point of slippage in R is `cost_R / all_in_bp`. That gives each family a finite headroom, and several have less than a basis point of it.

| family | net R | cost R | edge/cost | headroom, bp of extra cost |
|---|---|---|---|---|
| FX London range A1 | 0.0237 | 0.0431 | 0.55 | 0.37 |
| FX Asian range A2 | 0.0172 | 0.0307 | 0.56 | 0.39 |
| Month-end | 0.0158 | 0.0230 | 0.69 | 1.37 |
| Options expiry week | 0.0213 | 0.0220 | 0.97 | 1.94 |
| XAUUSD New York range A3 | 0.0334 | 0.0271 | 1.23 | 0.99 |
| XAUUSD Asian range A2 | 0.0795 | 0.0266 | 2.99 | 2.41 |
| XAUUSD prior-session B1 | 0.0384 | 0.0110 | 3.49 | 2.81 |
| NSXUSD New York range A3 | 0.2140 | 0.0520 | 4.12 | 4.53 |
| Relative value, 28-pair | 0.1697 | 0.0250 | 6.79 | 8.82 |
| Relative value, 4-pair | 0.2438 | 0.0213 | 11.45 | 14.88 |

Reproduction: `headroom_bp = net_R x all_in_bp / cost_R`, with the all-in figures from `02-COSTS.md` section 3 and 5.

Charging a per-family slippage assumption (breakout entries with trailing stops 1.0 bp round turn on FX and index CFDs, 2.5 bp on gold; next-open market entries 1.5 bp; two-leg spreads 2.0 bp), extra cost in R is `slippage_bp x cost_R / all_in_bp`:

| family | slippage bp | extra R | net before | net after | edge/cost before | after |
|---|---|---|---|---|---|---|
| FX London range A1 | 1.0 | 0.0637 | +0.0237 | -0.0400 | 0.55 | -0.93 |
| FX Asian range A2 | 1.0 | 0.0439 | +0.0172 | -0.0267 | 0.56 | -0.87 |
| XAUUSD Asian range A2 | 2.5 | 0.0826 | +0.0795 | -0.0031 | 2.99 | -0.12 |
| XAUUSD New York range A3 | 2.5 | 0.0842 | +0.0334 | -0.0508 | 1.23 | -1.87 |
| Month-end | 1.5 | 0.0173 | +0.0158 | -0.0014 | 0.69 | -0.06 |
| XAUUSD prior-session B1 | 2.5 | 0.0342 | +0.0384 | +0.0042 | 3.49 | 0.39 |
| Options expiry week | 1.5 | 0.0165 | +0.0213 | +0.0048 | 0.97 | 0.22 |
| NSXUSD New York range A3 | 1.0 | 0.0473 | +0.2140 | +0.1667 | 4.12 | 3.21 |
| Relative value, 4-pair | 2.0 | 0.0328 | +0.2438 | +0.2110 | 11.45 | 9.91 |
| Relative value, 28-pair | 2.0 | 0.0385 | +0.1697 | +0.1312 | 6.79 | 5.25 |

Reclassification on the slippage test is in section 5. Direction: four families that `03` classifies as having a real edge are inside the cost error bar once a realistic slippage is charged.

### F14. Medium. The gold charge was converted at a stale price, and the discrepancy is real but smaller and price-dependent.

`02-COSTS.md`: "the firm's stated charge of $0.2883 an ounce | 1.44 to 1.60 basis points | 2.0 to 2.9 times the measured spread". And: "The gap between the measured 0.70 and the firm's own published charge of $0.2883 an ounce is the largest unresolved cost question in the programme."

The conversion is wrong. A range of 1.44 to 1.60 bp from $0.2883 an ounce implies a gold price of $1,802 to $2,002:

```
0.2883 / 0.000144 = $2,002      0.2883 / 0.000160 = $1,802
```

So the original comparison used gold at roughly $1,800 to $2,000, not at the price levels the trades were simulated at.

Corrected, as a function of price:

| gold $/oz | $0.2883 in bp |
|---|---|
| 1,200 (2010 average) | 2.40 |
| 1,500 | 1.92 |
| 2,150 (2021-2025 average) | 1.34 |
| 3,725 (today) | 0.77 |

**This contradicts the coordinating agent's reading of 13 December**, which was that the discrepancy "may not exist" because $0.2883 at today's price is 0.77 bp. That is right about today and wrong about the sample. A fixed dollar-per-ounce charge falls in basis points as gold rises, so the correct treatment is not an era multiple at all: it is to recompute `0.2883 / price` at each date. Done that way, the charge is 1.34 bp over 2021-2025 against the 0.805 bp the record applies, so gold costs are understated by about 0.5 bp in the recent window, and about 2.40 against 2.10 in 2010, roughly matched there.

Direction: gold cells get worse, by about 0.5 bp per round turn in the recent window. On a 48 bp risk distance that is 0.010R per trade, against net edges of 0.033 to 0.080R. It does not change a verdict on its own but it compounds with F13.

### F15. Medium. Commission is not a flat 0.502 basis points.

`02-COSTS.md` applies "0.502 basis points on a six-decimal pair" to every instrument. Five dollars per 100,000 unit lot is a fixed dollar amount, so its basis-point cost depends on the notional, which depends on the pair:

| pair | notional at the stated rate | $5 in bp |
|---|---|---|
| GBPUSD, GBPJPY | $127,000 | 0.394 |
| EURUSD, EURJPY | $110,000 | 0.455 |
| USDJPY, USDCAD, USDCHF | $100,000 | 0.500 |
| AUDUSD | $66,000 | 0.758 |

The flat 0.502 overstates GBP pairs by 28 percent and understates AUDUSD by 34 percent. On a two-leg spread that is a bias of 0.217 bp on a GBP leg to 0.511 bp on an AUD leg. Direction: small, and it moves the relative value cross slightly for the better on GBP pairs and slightly for the worse on AUDUSD. It changes no verdict. The $5 figure is retained as the primary assumption, as instructed.

### F16. Medium. The cost column and the risk-distance column are on different bases, and the record does not say so.

`03-TESTED.md` presents "median risk" in basis points beside a cost in R. Those two are not reconcilable by division, because cost in R averages one over each trade's risk distance, and the average of a reciprocal is governed by the harmonic mean, not the median:

| family | cost_R x median risk bp | all-in charged, bp |
|---|---|---|
| FX London range A1 | 0.0431 x 24 = 1.03 | 0.677 |
| NSXUSD New York range | 0.0520 x 37 = 1.92 | 1.100 |
| XAUUSD Asian range | 0.0266 x 48 = 1.28 | 0.805 |

Not an error in the cost, but a documentation error with a real consequence: the effective cost-bearing risk distance for A1 is about 16 bp, not the 24 bp shown, which is why its slippage headroom is 0.37 bp rather than the 0.63 bp the median implies. The record should state that the cost column is a mean of one over risk distance.

### F17. Low. Index and energy commission is zero, and this requires no correction.

The coordinating agent reported on 13 December that commission is $5 a lot on FX and metals and zero on indices and energies, and that the Nasdaq cell "has been carried at 1.1 basis points declared, which was described as spread plus an implied commission", so that it should be recomputed on spread only.

**That correction is not needed.** `02-COSTS.md` describes the Nasdaq figure as "declared, and deliberately conservative: the live reading was 0.38bp and the weekly average 1.15bp". It is a spread estimate, not spread plus commission. With zero index commission the 1.1 bp stands as a conservative spread charge and the cell does not move.

The real problem with that cell is F16: its recorded cost of 0.0520R at a 37 bp median risk distance implies an all-in of 1.92 bp, not 1.1. If 1.1 is right, the net should be 0.236R rather than 0.2140R. Direction: the cell is understated, which helps it and hurts nothing.

### F18. Low. The era multiple is a defensible direction applied with an unjustified instrument.

`02-COSTS.md` is candid: "The era multiple is a modelling choice, not a measurement." The direction is right: `0.0923 x 3.0 = 0.277 bp` on EURUSD is about $3.05 per 100k lot for 2005-2010, and `0.1535 x 3.0 = 0.461 bp` on GBPUSD is about $5.85, both plausible for that era.

The problem is that a single multiplier is applied to every pair and every era, when spreads are instrument-specific, and for gold the multiplier is the wrong functional form entirely (F14). Results weighted to 2005-2010 depend on a number that was never measured.

---

## 5. Family by family: causes of death revisited

`03-TESTED.md` classifies 34 families. This section re-examines the ten that carry full numbers, plus the reclassifications that follow from F13.

| family | old cause of death | new cause of death | why |
|---|---|---|---|
| FX London range A1 | edge real, fat-tailed | edge smaller than cost | 0.55x cost before slippage; dies at 1.0 bp; t = 1.00 |
| FX Asian range A2 | edge real, fat-tailed | edge smaller than cost | 0.56x cost before slippage; dies at 1.0 bp; t = 0.97 |
| XAUUSD Asian range A2 | edge real, fat-tailed | edge smaller than cost | dies at 2.5 bp slippage and at the price-corrected gold charge; t = 1.53 |
| XAUUSD New York range A3 | edge real, fat-tailed | edge smaller than cost | 1.23x cost before slippage; dies at 2.5 bp; t = 1.65 |
| XAUUSD prior-session B1 | edge real, fat-tailed | edge real, inside the cost error bar | survives at 0.39x cost but only 0.31 bp of headroom left; t = 1.02 |
| Month-end | edge real, too few trades | edge smaller than cost | 0.69x cost; dies at 1.5 bp; t = 0.80 |
| Options expiry week | edge real, bounded, ratio too small | edge real, inside the cost error bar | survives at 0.22x cost, 0.44 bp headroom; t = 1.70 |
| NSXUSD New York range A3 | edge real, fat-tailed | edge real, survives slippage | 3.21x cost after 1.0 bp; t = 3.44; but 26 trades per 60 days and cost implied at 1.92 bp, not 1.1 |
| Relative value, 4-pair | edge real, too few trades | edge real, survives slippage and financing | 9.91x cost after 2.0 bp; but 6.6 trades per 60 days and selected in-sample |
| Relative value, 28-pair | edge real, too few trades | edge real, survives slippage, financing cuts it by a third | 5.25x cost after 2.0 bp; ratio 0.506 falls to about 0.33 with financing |

The two families that survive both the slippage test and the multiple-testing threshold are NSXUSD New York range and the relative value cross. Those are the two the record already ranks highest, which is a point in the record's favour.

Four families that `03` presents as having a real, measurable edge are inside the cost error bar: A1, A2, XAUUSD Asian range and month-end. Two more are marginal. The "edge real, fat-tailed" category shrinks from seven families to one credible member.

For the rejected families in categories D, E and F of `03`, this audit found nothing to overturn. Their deaths are on cost-to-risk-distance grounds that the measured spreads support, and the additional slippage charge only makes them worse. That is worth saying plainly: the audit did not only find what it was looking for.

---

## 6. Withdrawn claims register

| claim | source | status |
|---|---|---|
| "the direct test of what ratio would be needed did not reach a 70 percent pass rate at any ratio up to 10" | `00-README.md` | **withdrawn**, false as written (F3) |
| "There is no risk setting in between ... the two bars sit on opposite ends of the same dial" | `01-OBJECTIVES.md` s3 | **withdrawn**, true only of a ratio near 0.5 (F4) |
| the four-cell and six-cell pass/breach figures in `01-OBJECTIVES.md` s3 | `01-OBJECTIVES.md` s3 | **withdrawn pending rebuild**, the row does not cohere (section 7) |
| "13.4 percent of the starting balance" | `01-OBJECTIVES.md` s2 | **corrected** to 13.0 percent (F1) |
| "the firm's stated charge of $0.2883 an ounce | 1.44 to 1.60 basis points" | `02-COSTS.md` s5 | **corrected**: a stale-price artefact; correct figure 0.77 bp today, 1.34 bp over 2021-2025 (F14) |
| "the gap ... is the largest unresolved cost question" | `02-COSTS.md` s5 | **corrected**: it is a mechanical price-dependent charge, not a mystery (F14) |
| "the ratio scales with the square root of the trade count ... about 14 times the trades" | `03-TESTED.md` | **withdrawn**, contradicted by the record's own two rows (F5) |
| "participation ratio of 21.8 effective pairs out of 28" | `03-TESTED.md` | **withdrawn**, exceeds the six-factor ceiling (F5) |
| "sits at the top of the cross's distribution at 0.562" as evidence | `03-TESTED.md` | **withdrawn**, a 0.37-sigma difference (F7) |
| "the audit's cost estimate was the outlier, not the build" | `02-COSTS.md` s3 | **stands**, the measured spreads are the better evidence |

---

## 7. Reconciliation: why my normal-approximation sweep disagreed with the real stream by a factor of two

I ran a barrier simulation using a mean of 9.333R and a standard deviation of 18.446R per 60 days on the relative value book, and it produced 67.8 percent pass and 23.5 percent breach at 0.75 percent risk. The real-stream build, 5,395 actual trades through 97 non-overlapping 60-day blocks and the verified rules, produced 29.9 percent pass and 41.2 percent breach at the same risk. The two disagree by a factor of 2.3 in pass and in the opposite direction in breach. Only one can be right, and it is the real stream. This section explains the gap so the sweep is on the record as a documented error rather than a buried one.

**Where the two inputs came from, and whether they are on the same basis.** They are not.

- Mean 9.333R = 55 trades per 60 days x 0.1697R published net edge. This is a direct restatement of two published numbers and is on the per-trade basis.
- Standard deviation 18.446R = 9.333 / 0.506, that is, the published mean divided by the published ratio. **It is not an independent measurement of dispersion.** It was back-solved from the ratio, so my sweep cannot serve as an independent check on that ratio. Any pass rate it produces is a restatement of the published ratio under a Gaussian path assumption, nothing more.

The internal warning sign is visible in the arithmetic: 18.446R against a per-trade standard deviation of 1.412R implies `(18.446/1.412)^2 = 170` independent trades, against 55 available. A 60-day block cannot be more dispersed than 55 independent trades unless the trades are positively correlated, so the number is either correct with substantial positive correlation or it is on a different basis from the per-trade figure. I could not resolve which from the four documents.

**Why a normal approximation should not be trusted here.** Three reasons, in order of size:

1. **Shape.** The real stream has skew +1.13 and excess kurtosis +1.17. A Gaussian path grinds toward a barrier in small steps; a fat-tailed stream reaches barriers in jumps. For a two-absorbing-barrier first-passage problem with a fixed horizon, a Gaussian approximation systematically lets paths exit upward that in reality exit downward, because the Gaussian has no large adverse jump to carry a path through the floor. That is the direction of the observed gap.
2. **The wrong object.** The pass condition is a first-passage problem, not an endpoint comparison. The record itself makes this point in `01` section 3, and my sweep then made the same mistake it criticises, by assuming the intra-block path was a diffusion with the block's own volatility.
3. **A missing constraint.** My sweep omitted the daily loss limit entirely. The real stream applies 5 percent. At 1.25 percent risk per trade that is four consecutive losses in a day, which is a live constraint at exactly the risk levels needed to reach the pass bar.

**The size of the effect.** At 0.75 percent risk: pass 67.8 percent against 29.9, a factor of 2.27, and breach 23.5 against 41.2, a factor of 1.75 in the opposite direction. At 1.00 percent: 68.9 against 29.9 and 29.7 against 56.7. The normal approximation overstates pass by roughly a factor of two and understates breach by roughly a factor of 1.8 across the usable risk range. The qualitative shape, a pass rate that flattens while breach climbs, is common to both, which is why the conclusion drawn in F4 does not depend on which is used.

**What this means for the record.** The number that belongs in `10-FINAL-RESULT` is the real-stream one, because it is actual trades through actual rules. My sweep belongs here, as the reconciliation. It also means that no pass or breach rate in this document should be read as independent confirmation of any other pass or breach rate in this document: the only pass and breach figures used as fact are the real stream's, and they appear in F4 and section 2.

The four-cell and six-cell figures in `01` section 3 remain unreproducible for the reasons in F4 and in this section, and that section stays withdrawn pending rebuild.

---

## 8. Open items and the data needed

| item | finding | what would settle it | who has it |
|---|---|---|---|
| True participation ratio and average trade correlation | F5 | `data/rv_cross_corr.csv`: eigenvalues of the per-pair daily net R correlation matrix | not supplied |
| Look-ahead and entry timing | F11 | `data/rv_cross_lookahead.csv`: per-pair close-entry against next-open-entry mean net R | not supplied |
| Carry-as-edge risk | F19 | `data/rv_cross.csv`: per trade, entry timestamp, both pairs, direction, net R, plus a policy-rate series for the seven currencies | not supplied |
| Swap rates, converting financing from modelled to measured | cost item quantified in `06-COST-VALIDATION.md` s6 | `06-COST-VALIDATION.md` section 8 lists the exact numbers | user has a demo account |
| Which of the anchor row's three numbers is wrong | F4 | the simulator source and the trade file behind `01` section 3 | not supplied |
| Rebuild of `01` section 3 | F4 | re-run of the four-cell and six-cell books on the verified rules | workstream two |

### F19. High, and OPEN. The edge may be carry exposure rather than mean reversion.

This follows from the financing charge in `06-COST-VALIDATION.md` section 6 and it is the most important thing in the audit that I could not test.

Financing is a spread, as the coordinating agent noted, so the expected directional carry nets between the two legs. But rate differentials are persistent, so the carry is not a symmetric cost: it is a persistent drift on the spread. If the spread a mean-reversion signal buys has a drift set by the rate differential, then a two-sigma stretch will more often occur in the direction that loses to carry, and part of what the strategy harvests as mean reversion may be the carry pulling the spread back. That would make the edge a carry exposure in disguise, with a risk profile the programme never tested and concentrated in a rate regime it never sampled.

The test, pre-registered so it cannot be chosen after the fact:

1. For each trade, compute the signed rate differential at entry, `d = (r_base - r_quote)_A - (r_base - r_quote)_B`, multiplied by the direction of the trade so that positive means the trade is long the higher-yielding side.
2. Report the correlation between `d` and net R. A materially positive correlation is the carry hypothesis.
3. Split trades into with-carry and against-carry buckets and report mean net R in each. If the against-carry bucket is flat or negative while the with-carry bucket carries the whole edge, the edge is carry.
4. Recompute the 60-day ratio on the against-carry bucket alone. That is the number that would matter.

I cannot run this. It needs trade-level data that was not supplied, and a policy-rate series for the seven currencies. It is therefore recorded as an untested risk, not as a dismissed one. Until it is run, the relative value cross should be described as a mean-reversion candidate with an unquantified carry exposure, not as a clean mean-reversion edge.

---

## 9. What this audit does not change

Worth stating explicitly, so that the audit is not read as finding only what it went looking for.

- **The central conclusion stands.** Nothing in the programme clears 70 percent pass with breach under 10 percent in 60 days. The best book's ratio is 0.506, and financing takes it to about 0.33. The bar is near 2.0. The gap is large and it is not a costing artefact.
- **The relative value cross is still the best family in the programme**, and the only one with real headroom over cost after slippage. F19 is a reason to test it further, not a reason to discard it.
- **The rejected families in categories D, E and F of `03` are correctly rejected.** The slippage charge makes them worse, not better, and the measured spreads support their deaths.
- **The measured FX spreads are the best evidence in the programme** and should be kept as the primary basis. `02-COSTS.md` is right that the earlier audit's 1.143 bp retail estimate was the outlier.
- **The $5 commission assumption is retained.** F15 changes how it is applied per pair, not the figure.
- **The two corrections from the account-rules workstream do not change a verdict.** The additive 13.0 percent is worth 1.6R, and the minimum-trading-days change removes an outcome the 3 percent configuration cannot produce.

The single sentence that best summarises this audit: the programme was right that nothing qualifies, and wrong about why, and the reason matters because "the bars are incompatible" ends the search while "the edge is a third of what financing and slippage leave of it" does not.
