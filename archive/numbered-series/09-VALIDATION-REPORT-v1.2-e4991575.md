# 09. Validation report: what survives, and what "validated" would have to mean

Version 1.2, 13 December 2026. Supersedes versions 1.1 and 1.0 of the same date, both retained unedited. Companion to `04-AUDIT-FINDINGS.md` v1.2, `05-ACCOUNT-RULES.md` v1.2.0, `06-COST-VALIDATION.md` v1.0, `07-RESEARCH-ROADMAP.md` v1.0, `08-PORTFOLIO-RESEARCH.md` **v1.2** and `10-FINAL-RESULT.md` v1.2. Overwrites nothing.

## What changed in 1.2

The two account simulators have now been run against each other: the verified engine and an independent re-implementation agree on all 720 block-configuration pairs with zero disagreements, and every difference in the `08` engine traces to three declared conventions rather than to a defect. Section 2.6 carries the verified engine's four-cell numbers in place of the older engine's, section 5 item 1 records what the reconciliation settled and what it did not, and section 6 records the floating-drawdown gap it exposed.

One thing the reconciliation did not change: the count of validated families is still zero. A reconciled simulator is a better instrument, not a second implementation of any family's edge.

No trade was placed. No account was opened. No money was spent. Every figure below is simulation on historical prices.

---

## 0. The verdict in one table

| family | quotable on the fill | second implementation | out of sample | interval excludes zero | audited by a second hand | validated |
|---|---|---|---|---|---|---|
| NSXUSD New York range A3 | yes | no | no | yes | no | **no** |
| XAUUSD Asian range A2 | yes | no | no | no | no | **no** |
| XAUUSD New York range A3 | yes | no | no | no | no | **no** |
| XAUUSD prior-session B1 | yes | no | no | no | no | **no** |
| Options expiry week | yes | no | no | no | no | **no** |
| Month-end, 5-session hold | yes | no | no | no | no | **no** |

Six families survive the fill audit. None of the six is validated, and the reason is not a close call: none has been tested out of sample, and none has a second implementation. Those are two of the five conditions, and they are the two that no amount of further work on the same data can supply.

The two relative value families are not in this table because they are not unproven. They are **void**, on the fill, before any cost question is reached:

| family | published | honest, minute data | status |
|---|---|---|---|
| FX relative value, 28 pairs | +0.1697R | **-0.0036R** | VOID |
| Index relative value, NSXUSD/SPXUSD | +0.2140R | **-0.0768R** | VOID |

`06-COST-VALIDATION.md` section 5.2 still describes the 28-pair cross as the family that "survives" with 8.82 bp of headroom. That document is version 1.0, written against `04` version 1.1, before the minute-data measurement arrived. Its cost arithmetic is sound and its conclusion about that family is superseded. Read it for the cost method, not for the ranking.

---

## 1. What "validated" means here, and why the word is withheld

The mandate sets nine conditions for a candidate in `07` section 5. Five of them are about evidence rather than about the edge, and they are the five that decide whether a number can be called validated:

1. an **out-of-sample test** on data that was not used to select the family;
2. **two independent implementations** agreeing on the same trades, which is the user's own rule and the gate in `07` 5(7);
3. a **confidence interval** that excludes the value being claimed, not merely a positive point estimate;
4. **reproducibility from source data** the reader holds, so the number can be recomputed rather than trusted;
5. an **audit by hands other than the author's**, and `07` 5(9) asks for more than one.

A family is called **validated** in this report only if all five hold. A family that has been measured once, on one implementation, by one author, is called **measured once**. A family that fails the execution test is called **void**. Those are the only three words used, and the distinctions are not rhetorical: each one tells the reader exactly what they would have to redo.

By that standard the count of validated families in the programme is zero. What follows states, family by family, which of the five conditions each one fails and how badly.

---

## 2. The six surviving families

### 2.1 NSXUSD New York range A3

The strongest single cell in the programme and the only one that survives every test the record actually ran.

| test | result |
|---|---|
| fill | minute-data engine, high and low tested on every bar; 54.9 percent of trades booked at exactly -1.0R, one-minute error 2.9 percent of one R, under 5 percent of its net. **Quotable.** |
| net | +0.2140R published, +0.1667R after 1.0 bp of slippage, 3.53 bp of headroom left |
| ratio | 0.444 decade, 0.628 recent five years |
| confidence | block-level t = 3.44 on both anchors. On the decade ratio, standard error about 0.13 on 60 blocks, so a 95 percent interval of roughly **0.19 to 0.70**. Excludes zero; excludes the 2.0 requirement by a wide margin. |
| multiple testing | the only family clearing the 3.17 expected-maximum threshold of 1,193 trials on both anchors |
| out of sample | **none.** The decade and recent anchors are start-date sensitivities, not an out-of-sample split (`04` F15). The family was found by searching, and no part of its history was held back. |
| second implementation | **none for the edge.** The portfolio simulator is now reconciled with the verified engine, which settles how the rules are coded. It does not give this cell a second measurement of its own trades, which is what the condition asks. |
| reproducible | **not from what was circulated.** The engine and the trade file are named; neither is attached to the record. |
| audit | one author, `04`, which is itself one hand. `08` is a second author and its engine is now reconciled, but the reconciliation was of rule coding, not of this cell's result. |

Two further weaknesses that are not evidence failures but bound what the cell is worth. It rests on about 26 trades per 60 days, so its 60-day result is a thin sample. And its recorded cost of 0.0520R at a 37 bp median risk distance implies an all-in of 1.92 bp against the 1.1 bp `02-COSTS.md` states, so the net of +0.2140R may be conservative by about 0.022R or the risk distance may be recorded on a different basis than the cost. That question is cheap to settle and has not been settled.

**Status: measured once, quotable, not validated.**

### 2.2 The three gold cells

All three come from the same minute-data engine as the Nasdaq cell, so the fill defect does not reach them. All three are quotable on the fill. All three are weak for different reasons.

| cell | net published | after 1.0-2.5 bp slippage | after the price-corrected gold charge | t, decade | headroom |
|---|---|---|---|---|---|
| XAUUSD Asian range A2 | +0.0795R | -0.0031R | about -0.014R | 1.53 | 2.41 bp, charged 2.5 |
| XAUUSD New York range A3 | +0.0334R | -0.0508R | about -0.062R | 1.65 | 0.99 bp, charged 2.5 |
| XAUUSD prior-session B1 | +0.0384R | +0.0042R | about -0.0005R | 1.02 | 2.81 bp, charged 2.5 |

The corrected gold charge is the fixed $0.2883 per ounce converted at each date's price: 1.34 bp over 2021-2025 against the 0.805 bp applied, a 0.54 bp difference, which on a 48 bp risk distance is 0.011R and on B1's 114 bp distance is 0.005R.

Two of the three die on slippage alone and the third, B1, ends marginally negative once both charges are applied. None has a block-level t above 1.65, so none is distinguishable from zero at any conventional level, and all three fail the multiple-testing threshold. **Status: measured once, quotable, not validated, and in two cases not positive after honest costs.**

### 2.3 Options expiry week

This is the best *ratio* among the surviving families and the weakest *evidence* per unit of that ratio.

| test | result |
|---|---|
| fill | daily bars, high and low tested each bar, filled at the level, entry at the next bar's open with the exit loop starting on that bar. The daily-bar defect does not apply. **Quotable.** |
| net | +0.0215R measured; +0.0050R after 1.5 bp of slippage, 0.44 bp of headroom left |
| ratio | 0.221 decade, 0.371 recent |
| confidence | t = 1.70 decade. Standard error about 0.13 on the ratio, so a 95 percent interval of roughly **-0.03 to 0.48**. It includes zero. |
| replication | **partial.** Eight of fourteen instruments positive, and more than half the mean comes from two of them, NSXUSD and JPXJPY. `07` 3.3 is right that the honest question is narrower than the record's: not "is there an expiry-week effect" but "is there a US and Japanese index effect, and is it one mechanism or two". |
| out of sample | none. |
| second implementation | none. |
| audit | one author. |

**Status: measured once, quotable, not validated, and its decade interval includes zero.**

### 2.4 Month-end, 5-session hold

| test | result |
|---|---|
| fill | daily bars, high and low tested, filled at the level. The defect does not apply. **Quotable**, after one bad print is removed. |
| net | +0.0158R published, **+0.0150R** with the GRXEUR 30 November 2023 print excluded, **-0.0022R** after 1.5 bp of slippage |
| distribution | median +0.2620R per 60 days against a mean of +0.0150R, so the distribution is strongly left-skewed: a few large losses carry the family. A 5 percent trimmed mean of +0.0720R says the same thing from the other side. |
| trade count | 27 per 60 days, which at 0.25 percent risk is about 0.61 percent a year. Twelve month-ends a year and no construction changes that. |
| confidence | t = 0.80 decade. The weakest of the six. Indistinguishable from noise. |
| out of sample | none. |
| second implementation | none. |
| audit | one author. |

The +331.09R print was not a result, it was a data error, and the capped stop hid it by booking it at exactly +1R (`04` F1b). The family's published figure was close to the corrected one for the wrong reason: the same truncation that flattered the fills suppressed the bad print.

**Status: measured once, quotable, not validated, and indistinguishable from zero.**

### 2.5 The two FX book cells, which are not on the surviving list

`08` includes A1 London range and A2 Asian range in the book with a flag, and the mandate's list of surviving families omits them. The omission is right.

| cell | net | one-minute fill error as share of net | after 1.0 bp slippage | verdict |
|---|---|---|---|---|
| FX London range A1 | +0.0237R | 15 to 20 percent | -0.0400R | not quotable, dies on slippage |
| FX Asian range A2 | +0.0172R | 10 to 15 percent | -0.0267R | not quotable, dies on slippage |

A published edge that is the same order as its own unquantified measurement error is not a measurement. Both also die on a single basis point of extra cost, against 0.37 and 0.39 bp of total headroom. **Status: not quotable, not validated, dead on cost.**

### 2.6 The combined book

The portfolio question is the one the mandate actually asks, and its answer is different in kind from the family answers.

Decade window, 60 blocks, pass / breach / still open, with the engine that produced each row:

| book | risk per trade | pass | breach | open | engine |
|---|---|---|---|---|---|
| four cells, Nasdaq and three gold | 0.25 percent | 7 | 1 | 52 | verified, reconciled |
| four cells | 0.50 percent | 21 | 18 | 21 | verified, reconciled |
| four cells | 1.00 percent | 20 | 40 | 0 | verified, reconciled |
| clean six, no FX | 0.25 percent | 13 | 11 | 36 | `08` engine, older conventions |
| clean six, no FX | 0.50 percent | 20 | 38 | 2 | `08` engine, older conventions |
| all eight | 0.25 percent | 16 | 43 | 1 | `08` engine, older conventions |

Every row reconciles against 60 blocks. Two levels matter:

- the highest pass rate anywhere on a surviving book is **33.3 percent**, reached by two rows: the four-cell book at 1.00 percent on the verified engine with 40 breaches, 66.7 percent, and the clean-six book at 0.50 percent on the older engine with 38 breaches, 63.3 percent;
- the highest pass rate that also holds the breach ceiling is **7 of 60, 11.7 percent**, the four-cell book at 0.25 percent, with 1 breach, 1.7 percent, and 52 blocks still open at day 60.

Three limits on all of it. The grid runs on net R, which carries spread and commission as the programme defined them but **not slippage and not financing**, so every pass rate in it is an upper bound before honest costs. Three of the four cells in the four-cell book go negative on slippage at the per-family level, so the 11.7 percent row is the best admissible row in the grid and not the property of a book whose components survive; the Nasdaq is the only cell in it that clears both tests. And the two highest rows come from different engines, so they are not strictly comparable.

`08` section 4 reports the ratio ceiling as +0.402 full span, +0.498 decade and +0.504 recent for the four-cell book, and +0.475 and +0.655 for the six-family book. Those intervals are circular block bootstraps on 60-day blocks, 6,000 resamples, and they are the only intervals in the record computed as intervals rather than read off a t statistic.

The combined book is **measured once**. The rule coding behind it is now reconciled, which is a real advance and which removes the largest single doubt about it. It does not make the book validated: the reconciliation was of how the rules are implemented, not of the edge, and it did not give any family a second measurement of its own trades. Its diversification claim is separately checkable and checks out: the participation ratio of 6.87 out of 8 recomputes exactly from the correlation matrix in `08` section 2, and the eigenvalues 1.773, 1.429, 1.022, 1.001, 0.977, 0.772, 0.550, 0.476 sum to 8.00 and give that ratio to three decimal places.

---

## 3. The two void families

Recorded as void, not as unproven, because the distinction matters for what a reader would do next.

| family | why it is void | what would revive it |
|---|---|---|
| FX relative value, 28 pairs | stops were filled at exactly -1R on daily closes while targets filled at the bar close. Re-measured on minute data with an open-gap fill and the entry day included, the family nets **-0.0036R**. The fill, not the edge, was doing the work. | Nothing on this data. Three successive execution models gave +0.1697, +0.0455 and -0.0036; the honest one is the last. |
| Index relative value | same construction, same cap. NSXUSD/SPXUSD nets **-0.0768R** on minute data. The other four pairs are worse or unavailable: ES/NQ +0.1238R with no minute archive, ES/RTY +0.0028R, NQ/RTY -0.0947R. | Intrabar futures data would give ES and NQ a fair test, and the one index pair that could be measured properly came out negative, so the prior is poor. |
| Metals and energy relative value, nine pairs | not re-measured. Test-period ratio +0.715, marked SUSPECT. Same code path as the two dead families. | A re-measurement under the honest fill. This is the only family in the record that is neither void nor resolved. |

No financing assumption is needed to kill either relative value family, and the carry question in `04` F22 is therefore moot rather than dismissed.

---

## 4. What the fill audit changed, family by family

Two distinct defects, kept separate because their scopes differ.

| family | daily-bar stop defect | slippage charged | gold charge corrected | outcome |
|---|---|---|---|---|
| FX relative value, 28 pairs | yes, voided | not needed | not applicable | VOID |
| Index relative value | yes, voided | not needed | not applicable | VOID |
| NSXUSD New York range A3 | no | survives, 3.53 bp left | not applicable | stands |
| XAUUSD Asian range A2 | no | dies | dies | fails |
| XAUUSD New York range A3 | no | dies | dies | fails |
| XAUUSD prior-session B1 | no | 0.31 bp left | marginal negative | fails, marginally |
| Options expiry week | no | survives, 0.44 bp left | not applicable | stands |
| Month-end | no | dies | not applicable | fails on cost |
| FX London range A1 | no | dies | not applicable | fails, and not quotable |
| FX Asian range A2 | no | dies | not applicable | fails, and not quotable |

Five of the ten families carrying full numbers go negative on a modelled slippage charge alone, before any stop-fill correction. That is the single most consequential cost finding in the programme, and the charge is modelled, not measured, which is itself a limit on how firmly the five deaths can be stated.

---

## 5. What would move any of these to validated

In the order that costs least and buys most.

1. **Run the clean-six and all-eight rows through the reconciled engine.** The reconciliation itself is done: the verified engine and an independent re-implementation agree on all 720 block-configuration pairs, and every difference in the `08` engine traces to three declared conventions, profit booked at exit date rather than entry date, the daily limit measured from the phase's initial balance rather than the day's opening balance, and phase 2 restarted on the same day rather than the next. What remains is that only the four-cell book has been re-run on the reconciled engine. Until the other two are, the grid mixes two engines and its rows are not strictly comparable.
2. **Measure the adverse excursion.** The audit pack stores none, so every comparison between the engines ran with an excursion of zero and the floating-drawdown check never bound. The reconciliation therefore covers the closing-balance rules and not the floating rule. Sized at a declared 1R on stopped trades the outcome does not move at a quarter or a half percent and moves substantially at 1.00 percent. That is the largest remaining unmeasured input in the account model.
3. **Publish the trade files and the engines.** Nothing in the surviving set is reproducible from what was circulated. `04` records that `trial_ledger.csv`, `rv_cross.csv`, `rv_cross_corr.csv` and `screen_log.csv` were never supplied to the auditor either.
4. **Hold data back.** A single out-of-sample split, declared before the test, would convert any of the six from measured-once to tested. The two anchors in the record are not that, and no amount of engine reconciliation substitutes for it.
5. **Measure the swap rates**, one screenshot per symbol on a demo account the user already has, which is what stands between a financing range of 0.15 to 0.45 and a single number. It does not revive the relative value family, which is void on the fill, but it converts a modelled cost to a measured one for anything held overnight in future.
6. **Settle the Nasdaq cost basis**, one measurement, which either confirms the only candidate or weakens it.

None of these makes a candidate pass. They make the record honest about what it has, which is a different and smaller thing.

---

## 6. Limitations of this report

- It is a second read of five documents, not a replication. No trade file, no engine and no ledger was available to me, so every number here is either quoted from the documents or recomputed from numbers printed in them. Where I recomputed, I say so; where I could not, I say that instead.
- Two of the documents were written against an earlier version of the audit. `06` is version 1.0 against `04` v1.1 and is superseded on the ranking question; `07` is version 1.0 against `04` v1.2 and is current.
- **The reconciliation covers the closing-balance rules, not the floating rule.** Every comparison ran with an adverse excursion of zero, so the floating-drawdown check never bound. At a declared 1R excursion on stopped trades the outcome does not move at a quarter or a half percent and moves substantially at 1.00 percent, where the 3 percent daily variant goes from 20 passes and 40 breaches to 8 and 52. The excursion figure is an assumption, not a measurement. Every pass rate in this record is a closing-balance pass rate and should be described as one.
- **The portfolio grid moved twice in one day, by a factor of thirteen in one cell and by one block in the headline.** `08` v1.0 carried a 2 percent open-risk cap the verified engine does not model, which truncated positions in file order and cut passes from 19 to 2 at 0.50 percent risk on the four-cell book. That was the fifth execution-model defect found in one day, alongside the capped stop, the omitted entry-day stop check, the stale gold conversion and the uncapped participation ratio. The reconciliation then moved the headline row from 6 passes to 7. Neither is a reason to distrust the current numbers; both are a reason to keep naming the engine and the conventions beside every figure.
- **The clean-six and all-eight rows have not been re-run on the reconciled engine.** They carry the three older conventions. I have labelled them rather than silently mixing them with the four-cell rows, and the two highest pass rates in the grid come from one engine each.
- **One row of the older engine's grid does not reconcile with its own header.** In `08` v1.1 the full-span table reported 109 blocks of which 12 contain no trade in any family, and four of its five rows used 97 live blocks while the all-eight row counted 109. I cannot confirm from what I hold whether v1.2 corrected it. No conclusion turns on it.
- The interval figures marked "roughly" are derived by me from the block-level t statistics and the block counts, using a standard error of `sqrt((1 + ratio^2/2)/n)`. They are consistent with the published t statistics to two decimal places and they are not a substitute for the block bootstrap, which was run only for the portfolio ratios.
- This report says nothing about whether the user should fund a challenge. That is his decision, and `07` section 5 states the gate he set.
