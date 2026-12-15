# 09. Validation report: what survives, and what "validated" would have to mean

Version 1.1, 13 December 2026. Supersedes version 1.0 of the same date, retained unedited. Companion to `04-AUDIT-FINDINGS.md` v1.2, `05-ACCOUNT-RULES.md` v1.2.0, `06-COST-VALIDATION.md` v1.0, `07-RESEARCH-ROADMAP.md` v1.0, `08-PORTFOLIO-RESEARCH.md` **v1.1** and `10-FINAL-RESULT.md` v1.1. Overwrites nothing.

## What changed in 1.1

`08` was reissued as v1.1 after the portfolio simulator's open-risk cap was removed, and its grid moved. No per-family row in this report depended on that grid, so sections 0 to 4 are unchanged in substance. Section 2.6 and section 5 are updated to the v1.1 numbers, and section 6 records the cap as a defect in its own right.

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
| second implementation | **none.** `08` v1.1 section 8 states its simulator is its own, not the rebuilt one owned by the account-mechanics workstream, and that the two have never been run on the same stream. |
| reproducible | **not from what was circulated.** The engine and the trade file are named; neither is attached to the record. |
| audit | one author, `04`, which is itself one hand. `08` is a second author but has not reconciled its simulator against `05`. |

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

The +331.09R print was not a result, it was a data error, and the capped stop hid it by booking it at exactly +1R (`04` F1b). It is worth stating plainly that the family's published figure was close to the corrected one for the wrong reason: the same truncation that flattered the fills suppressed the bad print.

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

`08` v1.1 section 3a, uncapped, decade window, 60 blocks, pass / breach / still open:

| book | 0.25 pct | 0.50 pct | 1.00 pct |
|---|---|---|---|
| four cells, Nasdaq and three gold | 6 / 1 / 53 | 19 / 21 / 20 | 10 / 50 / 0 |
| clean six, no FX | 13 / 11 / 36 | 20 / 38 / 2 | 9 / 51 / 0 |
| all eight | 16 / 43 / 1 | 4 / 56 / 0 | 7 / 53 / 0 |

Every row reconciles against its block count. Three levels matter:

- the highest pass rate in the grid is **20 of 60, 33.3 percent**, clean six at 0.50 percent, with 38 breaches, 63.3 percent;
- the highest pass rate at the lowest risk tested is **13 of 60, 21.7 percent**, clean six at 0.25 percent, with 11 breaches, 18.3 percent;
- the highest pass rate that also holds the breach ceiling is **6 of 60, 10.0 percent**, four cells at 0.25 percent, with 1 breach, 1.7 percent, and 53 blocks still open at day 60.

Two limits on all of it. The grid runs on net R, which carries spread and commission as the programme defined them but **not slippage and not financing**, so every pass rate in it is an upper bound before honest costs. And three of the four cells in the four-cell book go negative on slippage at the per-family level, so the 10.0 percent row is the best admissible row in the grid and not the property of a book whose components survive.

`08` v1.1 section 4 reports the ratio ceiling as +0.402 full span, +0.498 decade and +0.504 recent for the four-cell book, and +0.475 and +0.655 for the six-family book. Those intervals are circular block bootstraps on 60-day blocks, 6,000 resamples, and they are the only intervals in the record computed as intervals rather than read off a t statistic.

The combined book is **measured once, by a second implementation that has not been reconciled with the first**. Its diversification claim is real and checkable: the participation ratio of 6.87 out of 8 recomputes exactly from the correlation matrix in `08` section 2, and the eigenvalues 1.773, 1.429, 1.022, 1.001, 0.977, 0.772, 0.550, 0.476 sum to 8.00 and give that ratio to three decimal places. That part of `08` is arithmetically sound. It does not make the book validated.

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

1. **Reconcile the two simulators.** `08` v1.1 section 8 now states exactly what this requires: the same trade file through both engines, the same four outcomes out, pass, breach, still open and no trades, block by block, with any difference traced rather than averaged. `05` has a second implementation agreeing 582 of 582 blocks against its own build; that check does not cover `08`. Until the two agree, the portfolio numbers have one implementation, and the open-risk cap episode is the reason to do it first.
2. **Publish the trade files and the engines.** Nothing in the surviving set is reproducible from what was circulated. `04` records that `trial_ledger.csv`, `rv_cross.csv`, `rv_cross_corr.csv` and `screen_log.csv` were never supplied to the auditor either.
3. **Hold data back.** A single out-of-sample split, declared before the test, would convert any of the six from measured-once to tested. The two anchors in the record are not that.
4. **Measure the swap rates**, one screenshot per symbol on a demo account the user already has, which is what stands between a financing range of 0.15 to 0.45 and a single number. It does not revive the relative value family, which is void on the fill, but it converts a modelled cost to a measured one for anything held overnight in future.
5. **Settle the Nasdaq cost basis**, one measurement, which either confirms the only candidate or weakens it.

None of these five makes a candidate pass. They make the record honest about what it has, which is a different and smaller thing.

---

## 6. Limitations of this report

- It is a second read of five documents, not a replication. No trade file, no engine and no ledger was available to me, so every number here is either quoted from the documents or recomputed from numbers printed in them. Where I recomputed, I say so; where I could not, I say that instead.
- Two of the documents were written against an earlier version of the audit. `06` is version 1.0 against `04` v1.1 and is superseded on the ranking question; `07` is version 1.0 against `04` v1.2 and is current.
- **The portfolio grid moved by a factor of thirteen in one cell when an unmodelled open-risk cap was removed.** `08` v1.0 carried a 2 percent cap on open risk that the verified engine does not model; it suppressed pass and breach together, and at 0.50 percent risk on the four-cell book it cut passes from 19 to 2. That is the fifth execution-model defect found in one day, alongside the capped stop, the entry-day omission, the stale gold conversion and the uncapped participation ratio. It is the reason no number in this record should be treated as final until the two engines have been run against each other.
- One row of `08` v1.1 still does not reconcile with its own header. The full-span table says 109 blocks of which 12 contain no trade in any family, and four of its five rows use 97 live blocks; the all-eight row counts 26 + 77 + 6 = 109, treating every block as live. Either the 12 is book-specific or that row is wrong. No conclusion turns on it.
- The interval figures marked "roughly" are derived by me from the block-level t statistics and the block counts, using a standard error of `sqrt((1 + ratio^2/2)/n)`. They are consistent with the published t statistics to two decimal places and they are not a substitute for the block bootstrap, which was run only for the portfolio ratios.
- This report says nothing about whether the user should fund a challenge. That is his decision, and `07` section 5 states the gate he set.
