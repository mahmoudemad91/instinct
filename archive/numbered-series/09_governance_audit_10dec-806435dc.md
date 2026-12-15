# Governance audit: the M = 122 verdict, the 116-read reconciliation, and one exact future procedure

Audit of the brief received 10 Dec 2026 at Telegram 88033815 and 88033817. Documentation and governance analysis only.

**No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.**

What was read: the 763-row trial ledger (`trial_ledger-3111c0ea.csv`), the ledger index, the corrected audit (`08_corrected_audit_10dec`), the three audit documents (`05`, `06`, `07`), the cell inventory, and the raw output of the holdout sweep together with the script that produced it. Nothing was computed on price data. Every number below comes from one of those files or is arithmetic on numbers in them.

---

## 0. The seven answers

1. **M = 122 validity verdict: NOT ESTABLISHED.** The arithmetic is correct. The count is not established, and the guarantee does not hold. Section 2.
2. **The 116 reads:** all 116 are identified by trial id, classified, and given an evidence reference in section 3. The set does not survive as a count of the testing family.
3. **The exact future procedure:** Alpha-Spending, the online FWER procedure of Tian and Ramdas (2021), specified in full in section 4, with its assumptions. No valid procedure is established for the current cycle, because no unread window exists on disk.
4. **The three claims are kept apart in section 1** and are not interchangeable.
5. **The historical register remains an aggregate documentation exception.** Section 5 confirms the five quantities and the partition, changes no verdict, and reduces no count.
6. **Blockers and decisions:** section 7 lists his fourteen unchanged and five new governance blockers.
7. **Established, uncertain, unclaimable:** section 8.

Two corrections to the corrected audit are made in section 6. One of them is in a number I gave him myself.

---

## 1. Three claims, kept apart

The brief names them and asks that they not be treated as one. They are separated here first, because every conclusion below is a statement about which of the three holds.

| Claim | What it requires | Does it hold here |
|---|---|---|
| **1. Correct arithmetic for a chosen M** | A formula, and a chosen M. Nothing else. | **Yes.** At M = 122 the one-sided 5 percent Bonferroni threshold is 3.3461. |
| **2. A defensible count of the testing family** | Every member identified; one consistent unit; a rule fixed independently of the results; no member missing and none counted twice. | **No.** Four defensible rules over the same file give 84, 101, 116 and 299. Two of them share only 85 rows. |
| **3. A statistically valid familywise guarantee** | Valid p-values (super-uniform under the null, conditional on the past), levels fixed before each p-value is seen, and a complete family. | **No.** The hypotheses were drawn from the window that would judge them, so the p-values are not valid conditional on the past, whatever M is. |

The sentence that follows from the table: M = 122 has the first property and neither of the other two, and it was presented to him as though it had all three. That is the defect this document corrects.

---

## 2. Verdict on M = 122: NOT ESTABLISHED

### 2.1 The arithmetic, checked

0.05 / 122 = 4.0984e-4. The one-sided normal quantile at 1 - 4.0984e-4 is **3.3461**. The same formula at M = 6,654 gives 4.3283, which is the bar the programme actually applied, so the formula is the programme's own and there is no dispute about it. 122 = 6 + 116, and the six are the retained set from the hypothesis audit.

Nothing in this section objects to the arithmetic. The objection is to what the number is taken to mean.

### 2.2 What the 116 actually is

The sweep is now reproducible, and its own author has described it:

| What | Detail |
|---|---|
| File | one file, the 764-row trial ledger. No decision record, no method notes, no reports, no cell files. |
| Fields | `family`, `variant`, `free_params`, `note`, `status`. Not `spec_id`, not `source`, not `instrument`, not `cost_model`. There is no `decision` column in the ledger at all. |
| Method | case-insensitive substring match. No regex, no stemming. |
| Phrases | `2016-2025` or `2016 to 2025`: 84 rows. `held out`, `held-out` or `holdout`: 61 rows. `validation 2016` or `val 2016`: 25 rows. Union: **116**. |

So the 116 is a keyword tally over five text fields of one file. It is a lower bound on how many rows refer to the window, because a row can report a 2016-2025 statistic without using any of those phrases. It is not a count of tests, and it is not a count of looks at the window.

The phrase rule also captures rows that cannot be reads of the window at all. **T754** is in the 116 because its note contains the word `holdout`. Its sample is 1985-10-01 to 2005-12-31: it ends a decade before the window opens, so it is not a read of 2016-2025 under any reading. Five of the 116 state date ranges that do not contain 2016-2025 (T623, T710, T713, T754, T761), though four of those could still report a held-out statistic without naming the years. One is certain, and one is enough to show that the rule counts words rather than looks.

The ledger parses to 763 data rows in my read of the attached file against the 764 in the brief and in the sweep. One row either failed to parse or is counted differently. It changes no conclusion, and it is one more reason the count is not exact.

### 2.3 Four counts of the same thing, from the same file, and they disagree

Every figure below is reproducible from the attached ledger by the rule beside it. None of them is a data dispute. All of them are rule disputes.

| Rule | Count |
|---|---|
| `2016-2025` or `2016 to 2025` across the five sweep fields (the sweep's first phrase) | 84 |
| Bare `2016` in `note` and `family` | 81 |
| `2016` anywhere in `note`, `family`, `variant`, `spec_id` or `source` | 101 |
| The sweep's three-phrase union | 116 |
| A stated date range anywhere in the row that overlaps 2016-2025 | **299** |
| Rows that state no date range at all | **451** |

Two independent enumerations matter most. The sweep's 116 and my 101 share **85 rows**: 31 rows are in the sweep's set and not mine, 16 are in mine and not the sweep's, and their union is **132 rows**. Two defensible rules applied to one file, disagreeing on 47 rows, settles by itself that neither set is the testing family.

The 299 and the 451 matter for a different reason. A row whose stated span runs from 2009 to 2025 reports a statistic that uses 2016-2025 observations without ever naming the phrase, so a keyword tally cannot bound the exposure from above. And 451 rows state no window at all, so their exposure cannot be established from the ledger in either direction.

### 2.4 The unit is wrong in both directions at once

The 116 rows classify as follows. The full row-by-row table is section 3.

| Class | Rows | Is it a test of a hypothesis |
|---|---|---|
| Confirmed distinct test | 39 | yes, one each |
| Specification or parameter variation | 13 | yes, but a grid row is many cells, not one test |
| Repeated look at an existing hypothesis | 11 | yes, and it consumes error budget without adding a hypothesis |
| Exploratory analysis that informed generation | 4 | yes, and it is the class that breaks p-value validity |
| Duplicate | 17 | no, it restates a test already counted |
| Descriptive record, no hypothesis tested | 32 | no |
| **Total** | **116** | |

**Too large:** 49 of the 116 (17 duplicates and 32 descriptive records) are not tests at all.

**Too small:** 14 of the 116 state a cell count in their own text, and those counts total **817 cells** (T543 126, T646 112, T548 108, T559 96, T566 74, T558 72, and the rest). Across the whole ledger, 31 rows state counts totalling 1,883. The programme's own documented total is 6,654 cells. So the same rows, opened to the cells they report, are many more tests than the row count.

A count of 122 therefore mixes rows, tests and looks in one number, and it cannot be repaired by adjusting it, because the row-to-cell mapping does not exist in the record: no cell-level file carries a trial id, which is what the register audit established at `06` section 5.2.

### 2.5 Are the six current hypotheses already among the 116

By identity, no. All six were written after the record was read, and no N-cell appears in the ledger.

By lineage, partly, and the lineage is the part that matters:

- **N501.** Its stated basis is T723 ("no row tests a higher timeframe setup"), and T723, T724 and T725 are all inside the 116. Its other nearest tested form, **T704, is not in the 116**: T704 names its window as 2005-2015 in the `status` field, not as 2016-2025, so the keyword rule missed it. The nearest tested form of a current hypothesis is absent from the count that is supposed to price its prior.
- **N102 and N103** are one mechanism, risk appetite, and the record had already tested it, which is why the hypothesis audit merged them.
- **Instrument exposure inside the 116:** GBPUSD 43 rows, EURUSD 39, USDJPY 35, USDCAD 11, AUDUSD 6. Every instrument the six cells trade is represented in the count, several of them dozens of times.

So the six are in the count by lineage and not by identity, and a count that includes their nearest tested forms while missing T704 is not pricing the right thing.

### 2.6 Adaptive generation and selection are not covered by any M

The corrected audit already says it: a correction prices the search, not the generation. The six cells were written after reading a record that is full of window outcomes on the same instruments. Where a hypothesis rests on the record disagreeing with the literature, the record's disagreement is itself a measurement on the evaluation window.

No value of M repairs that. A larger M makes the bar stricter, which is a different property from making the p-value valid. This is why section 3's classification matters and why section 4's procedure carries a condition the programme cannot currently meet.

### 2.7 The assumptions the p-values need, and which fail

For Bonferroni at any M to give a 5 percent familywise guarantee, five conditions must hold. Each is stated with its status in this record.

| Condition | Status |
|---|---|
| A1. Each null p-value is super-uniform conditional on the past | **Fails.** The hypotheses were selected using the window that tests them. |
| A2. M is fixed independently of the data | **Fails.** The count moved with results in five documented places (T549, T550, T645, T666, T708 and T711), and the enumeration is not unique today: 84, 101, 116, 299. |
| A3. The effect estimate is not biased by selection | **Fails.** The cells that look best are the cells that were kept. Winner's curse is the expected consequence, and it is not a correction problem. |
| A4. The statistic measures the hypothesis as stated | **Partly fails.** T409's V1 number has no reproducible specification, VWAP carries a hard-coded k of 3.0 and a 1-pip risk floor, N501's exit carries an unfixed look-ahead. |
| A5. The family is complete | **Fails.** 451 rows state no window, so completeness cannot be checked in either direction. |

Bonferroni at M = 122 needs all five. It has none of them. That is the whole of the verdict.

### 2.8 The withdrawal, and exactly what follows

**Withdrawn:** the claim that M = 122, with a threshold of 3.346, provides a 5 percent familywise guarantee for the six retained cells on 2016-2025.

**Retained, because it is true:** the arithmetic. If a defensible count of 122 were ever established, the threshold would be 3.3461. The number is a correct illustration of what a count of 122 costs. It is not a count.

**What can be concluded now:**

- The historical programme is not familywise controlled, and no sequence of verdicts from it inherits a 5 percent guarantee.
- The 4.3283 bar is a per-verdict threshold, not a programme guarantee.
- No cell in the retained set is runnable to an out-of-sample verdict on any window on disk, under any correction.
- The one documentary fact about the window that does not depend on a keyword search is the promotion gate quoted from `systems/backlog_prereg.md`: held-out mean above +0.0678R after cost on 2016-2025. That is a quoted document, and it stands on its own.

**What cannot be concluded:**

- That the number of looks at 2016-2025 is 116, or 122, or any specific number.
- That the six cells inherit a programme-level guarantee, or that they would inherit one at a larger M.
- That a keyword count bounds the exposure from above, or that an unregistered read did not occur.

---
## 3. The 116 reads, reconciled

### 3.1 Method, and what the table is

The 116 rows are taken from the sweep's own union list, not re-derived, so the set under audit is the set that produced M = 122. Each row was classified by reading its note. The evidence column gives the field and the phrase that put the row in the union, so any row can be checked against the ledger in one step.

The classes are the brief's six, with one addition that is explained in 3.3.

| Class | Definition used |
|---|---|
| Confirmed distinct test | The row reports the first evaluation of a stated hypothesis on a stated specification, on a window that includes 2016-2025. |
| Repeated look at an existing hypothesis | The row re-measures a specification already reported, on the same window, without changing the hypothesis. |
| Specification or parameter variation | The row varies a parameter, a grid, an instrument set or a cost basis around a hypothesis already in the record. A grid row is many cells. |
| Exploratory analysis that informed hypothesis generation | The row measures the record or the book in order to decide what to try next. It is a look at the window that shaped a later hypothesis. |
| Duplicate | The row restates, corrects, supersedes or retracts another row. Its numbers belong to that row. |
| Unclassifiable for missing documentation | The row's window or content cannot be established from the record. |
| Descriptive record, no hypothesis tested | Added here. The row reports a derived quantity (a drawdown table, a coverage table, a frequency count, a provenance trace) with no hypothesis and no test. |

### 3.2 Which classes enter the multiplicity calculation, and why

- **Distinct tests enter, one each.** This is the only class the classical correction is built for.
- **Specification and parameter variation enter, at cell count, not row count.** A row that states 126 cells is 126 tests. Counting the row as one is the understatement that makes a bar too lax.
- **Repeated looks enter, as looks.** Under a fixed family a repeated look does not add a hypothesis, but it does consume the error budget of the hypothesis it re-reads, so it must be priced inside that hypothesis's own alpha or by a spending function. It cannot be priced by adding one to M and pretending it is a new hypothesis.
- **Exploratory generative reads enter, and this is the class that cannot be handled by counting.** A generative read is not a test of the later hypothesis, but it is the reason the later hypothesis exists, which is what makes the later p-value invalid conditional on the past. Excluding them because they were never registered would reintroduce exactly the defect the audit is trying to price.
- **Duplicates do not enter.** They are already in the count through the row they restate. Seventeen duplicates inside 116 rows is the direct evidence that the row count overstates the family.
- **Descriptive records do not enter as tests.** They are reads of the window, but nothing was tested, and counting them would inflate M without any corresponding error risk.

The net effect: the class structure does not produce a number. It produces the finding that the same 116 rows are 67 test-bearing rows, at least 817 cells inside the 14 rows that state counts, and 49 non-tests, and that no single M can be built from a set whose unit changes class by class.

### 3.3 The one departure from the brief's six classes

Thirty-two rows report a statistic on the window and test nothing: drawdown tables, long-share and benchmark tables, instrument and panel coverage, spread samples, frequency counts, provenance traces, closure rows. Forcing them into "exploratory analysis" would overstate their role in generating the six hypotheses. Counting them as tests would overstate the family. Calling them unclassifiable would be false, because their content is perfectly clear. They are labelled separately, and the label is a finding rather than a convenience: 28 percent of the 116 is documentation, which is what a ledger of a research programme looks like, and not what a testing family looks like.

### 3.4 The limitation, stated rather than smoothed

The classification is mine, made by reading 116 notes. At the margins a different reader could move a row between "distinct test" and "specification variation", or between "repeated look" and "duplicate". The classes that carry the weight of the conclusion are the two that are documented in the notes themselves: 17 rows whose text says they correct, restate, supersede or retract another row, and 32 rows with no hypothesis in them. Those 49 are not a judgement call.

What the reconciliation establishes is that the set is not a testing family. It does not establish the number of tests on 2016-2025, and this document does not manufacture one.

### 3.5 The 116 rows

"Evidence" is the field and the phrase that put the row in the sweep's union. Class abbreviations are spelled out in the table above. The class describes what the row does; it is not a statement that the row is a read of the window. T754 is the clearest case of a row whose class is a real test and whose sample ends in 2005.

| # | Read | Class | Evidence (field: phrase) | Family | Instrument |
|---|---|---|---|---|---|
| 1 | T515 | distinct test | note: 2016-2025+validation 2016 | sweep and reclaim of a prior session extreme | GBPUSD, GBPJPY, EURUSD, US |
| 2 | T517 | distinct test | note: 2016-2025+validation 2016 | opening range breakout with a volatility sto | GBPUSD, GBPJPY, EURUSD, US |
| 3 | T525 | distinct test | note: 2016-2025+validation 2016 | opening range breakout | USDJPY, GBPJPY, EURUSD, US |
| 4 | T528 | exploratory (generative) | note: 2016-2025+validation 2016 | parameter screen on the live book | GBPUSD |
| 5 | T530 | distinct test | note: 2016-2025+validation 2016 | single preregistered gate-cut test | GBPUSD |
| 6 | T531 | distinct test | note: 2016-2025+validation 2016 | single preregistered second-session test | GBPUSD |
| 7 | T532 | repeated look | variant: 2016-2025 | engine disagreement on USDJPY | USDJPY, GBPJPY |
| 8 | T534 | repeated look | note: 2016-2025 | headline restatement | USDJPY, GBPJPY, GBPUSD |
| 9 | T535 | descriptive record | note: 2016-2025+validation 2016 | drawdown table for every survivor | GBPUSD, USDJPY, GBPJPY |
| 10 | T536 | duplicate | note: 2016-2025+validation 2016 | annual figure convention and sweep conclusio | GBPUSD, USDJPY, GBPJPY |
| 11 | T541 | descriptive record | note: 2016-2025+validation 2016 | long share and benchmark on every survivor | GBPUSD, USDJPY, GBPJPY |
| 12 | T543 | spec/param variation | note: 2016-2025+validation 2016 | opening range breakout, systematic family | GBPUSD, EURUSD, USDJPY, US |
| 13 | T547 | descriptive record | note: 2016-2025 | what each new panel actually spans | 21 FX crosses, WTIUSD, BCO |
| 14 | T548 | spec/param variation | note: 2016-2025 | intraday momentum and reversal | SPX500, NDX100, GER40, FTS |
| 15 | T551 | spec/param variation | variant: 2016-2025+validation 2016; note: 2016-2025+validation 2016 | portfolio construction against the challenge | GBPUSD gated prior_R>0.907 |
| 16 | T552 | spec/param variation | variant: 2016-2025+validation 2016; note: 2016-2025+validation 2016 | portfolio construction against the challenge | GBPUSD gated prior_R>0.907 |
| 17 | T553 | distinct test | variant: 2016-2025+validation 2016; note: 2016-2025+validation 2016 | portfolio construction against the challenge | GBPUSD gated prior_R>0.907 |
| 18 | T555 | descriptive record | note: 2016-2025+validation 2016 | standing flag on the cable gate and on every | GBPUSD |
| 19 | T556 | duplicate | note: 2016-2025+validation 2016 | standing flag corrected: the gate rule is kn | GBPUSD, USDJPY |
| 20 | T557 | distinct test | note: 2016-2025+validation 2016 | does the target survive the a priori cut of  | GBPUSD, USDJPY |
| 21 | T558 | spec/param variation | note: 2016-2025+validation 2016 | overnight reversal, fade an outsized intrada | 8 majors |
| 22 | T559 | spec/param variation | note: 2016-2025+validation 2016 | intraday mean reversion at a fixed clock, fa | 8 majors |
| 23 | T561 | distinct test | note: 2016-2025+validation 2016 | marginal test of the USDCAD lead against the | USDCAD, GBPUSD, USDJPY |
| 24 | T562 | distinct test | note: 2016-2025+validation 2016 | neighbour check on the USDCAD corner; family | USDCHF, CADCHF, CADJPY, AU |
| 25 | T563 | descriptive record | note: 2016-2025+validation 2016 | how much slippage the cable gate can absorb  | GBPUSD |
| 26 | T564 | distinct test | note: 2016-2025+validation 2016 | continuation mirror of the hourly-excess con | EURAUD, GBPAUD, AUDCHF, NZ |
| 27 | T566 | distinct test | note: 2016-2025+validation 2016 | mechanical proxy for the Elliott wave-3 clai | FX panel |
| 28 | T570 | distinct test | note: 2016-2025+validation 2016 | the same cells with no time limit, as a seco | GBPUSD, USDJPY |
| 29 | T573 | descriptive record | variant: 2016-2025 | the challenge process itself, run sequential | GBPUSD, USDJPY |
| 30 | T574 | descriptive record | note: 2016-2025 | the night closed: which configuration stands | GBPUSD, USDJPY, and the fa |
| 31 | T601 | repeated look | note: 2016-2025+held out | 2023 hole patch and the ungated baseline it  | GBPUSD, USDJPY |
| 32 | T603 | distinct test | variant: 2016-2025; note: 2016-2025+held out | control, not a strategy | GBPUSD |
| 33 | T604 | exploratory (generative) | note: 2016-2025+held out | diagnostic on the existing book, not a strat | GBPUSD |
| 34 | T606 | repeated look | note: 2016-2025+held out | diagnostic on the existing book | GBPUSD |
| 35 | T607 | repeated look | note: 2016-2025+held out | diagnostic on the existing book | GBPUSD |
| 36 | T610 | descriptive record | note: 2016-2025 | forecast, not a trial | GBPUSD |
| 37 | T612 | distinct test | note: held out | liquidity, prior-session sweep and reclaim | EURUSD, GBPUSD, USDJPY |
| 38 | T613 | distinct test | note: held out | liquidity, round-number sweep and reclaim | GBPUSD, EURUSD, USDJPY |
| 39 | T620 | distinct test | note: held out | flow, 16:00 London fix reversal | GBPUSD, EURUSD, USDJPY |
| 40 | T621 | distinct test | note: held out | mean reversion, daily fade of an L-day extre | GBPUSD, EURUSD, USDJPY |
| 41 | T622 | distinct test | note: held out | mean reversion, pooled EURUSD | EURUSD only |
| 42 | T623 | duplicate | note: held out | frequency clock audit, every per-60 number i | all cells previously repor |
| 43 | T624 | descriptive record | note: held out | deadline frontier, how far the pooled EURUSD | EURUSD pooled (fade L10 +  |
| 44 | T625 | exploratory (generative) | note: 2016-2025+held out | three-arm book: cable patched ungated + yen  | GBPUSD, USDJPY, EURUSD |
| 45 | T626 | descriptive record | note: 2016-2025+held out | three-arm book risk table and sequential cha | GBPUSD, USDJPY, EURUSD at  |
| 46 | T627 | distinct test | variant: 2016-2025+held out; note: held out | allocation test, delivered 1.0/0.5/1.0 again | GBPUSD, USDJPY, EURUSD |
| 47 | T628 | descriptive record | note: 2016-2025+held out | definition audit of the pooled EURUSD arm | EURUSD |
| 48 | T629 | spec/param variation | variant: 2016-2025+held out; note: held out | every two-of-three combination against the d | GBPUSD, USDJPY, EURUSD |
| 49 | T630 | duplicate | note: held out | corrections to the two-leg row and to a deli | GBPUSD, USDJPY, EURUSD |
| 50 | T631 | spec/param variation | variant: 2016-2025+held out; note: 2016-2025+held out | one grid over seven books and six risk level | GBPUSD, USDJPY, EURUSD |
| 51 | T632 | spec/param variation | variant: 2016-2025+held out; note: 2016-2025+held out | no-deadline ladder over seven books and six  | GBPUSD, USDJPY, EURUSD |
| 52 | T633 | descriptive record | variant: 2016-2025+held out; note: 2016-2025+held out | mean and median days to funded, attempt conv | GBPUSD, USDJPY, EURUSD |
| 53 | T634 | distinct test | variant: 2016-2025+validation 2016; note: 2016-2025+validation 2016 | mirror of the opening range breakout: fade t | AUDNZD, CHFJPY, EURCHF, US |
| 54 | T635 | distinct test | variant: 2016-2025+held out; note: 2016-2025+held out | fade of the London opening-range break on US | USDCAD |
| 55 | T636 | spec/param variation | note: 2016-2025+held out | entry hour of the frozen EURUSD daily fade | EURUSD |
| 56 | T638 | descriptive record | variant: 2016-2025; note: 2016-2025 | FundingPips EURUSD spread by London hour, gr | EURUSD (FundingPips MT5 se |
| 57 | T639 | duplicate | note: held out | the frozen fade enters at hour 23 of the Lon | EURUSD |
| 58 | T640 | duplicate | note: held out | the fourth leg was an artefact of a stop pla | AUDNZD, CHFJPY, EURCHF, US |
| 59 | T641 | spec/param variation | note: held out | the clock-blind cost was two defects, commis | GBPUSD, USDJPY, USDCAD |
| 60 | T642 | distinct test | variant: held out; note: held out | the EURUSD arms are not tail-dependent, the  | EURUSD, GBPUSD, USDJPY, US |
| 61 | T643 | duplicate | note: 2016-2025+held out | the three-arm book is +5.37R per 60 calendar | GBPUSD, USDJPY, EURUSD |
| 62 | T645 | descriptive record | family: held out; note: held out | the promotion bar is now: positive median, e | all |
| 63 | T646 | exploratory (generative) | variant: 2016-2025+held out; note: 2016-2025+held out | only the two EURUSD mean-reversion arms earn | all families in the invent |
| 64 | T647 | distinct test | note: 2016-2025+held out | the EURUSD reclaim is instrument specific: e | GBPUSD, USDJPY, AUDUSD, US |
| 65 | T649 | spec/param variation | note: 2016-2025+held out | no verdict disagreement with the primary; EU | EURGBP, EURJPY, GBPJPY, AU |
| 66 | T650 | distinct test | note: 2016-2025+held out | displacement reversal has a positive median  | EURUSD |
| 67 | T651 | repeated look | note: held out | no: the gross edge is flat in the size of th | EURUSD |
| 68 | T652 | repeated look | note: held out | no: the gross edge is a flat 1.5-2.8 percent | EURUSD |
| 69 | T653 | spec/param variation | note: 2016-2025 | with the clock free the book passes 65 to 88 | three-arm book at measured |
| 70 | T654 | descriptive record | note: 2016-2025 | the floor stops binding below 0.33 percent a | three-arm book at measured |
| 71 | T698 | descriptive record | variant: held out | THE EURUSD LEGS HAVE POSITIVE MEDIANS AND TH | three-arm book, held out 2 |
| 72 | T703 | descriptive record | variant: 2016-2025+held out | STANDING MEASURE FROM HERE: THE LARGEST RISK | method, applies to every c |
| 73 | T705 | distinct test | status: held out | FAMILY B IS DEAD ON ALL FOUR CELLS AND TWO O | held out 2016-2025, long t |
| 74 | T706 | distinct test | status: held out | FAMILY C FAILS ITS OWN PRE-REGISTERED PASS B | held out 2016-2025, poke o |
| 75 | T707 | duplicate | status: held out | FAMILY A WAS NOT A PORT OF THE FADE LEG AT A | source /downloads/systems/ |
| 76 | T709 | distinct test | status: held out | FAMILY D IS DEAD, POSITIVE IN ONE HALF AND N | held out 2016-2025 and tra |
| 77 | T710 | distinct test | status: held out | THE FADE DOES TRANSFER IN THE DECADE WE HOLD | close beyond the prior L-d |
| 78 | T712 | repeated look | status: held out | THE SIX-PAIR FADE IS THREE TIMES WORSE THAN  | held out 2016-2025, daily  |
| 79 | T713 | descriptive record | status: held out | THE PAIRS ARE ALMOST UNCORRELATED, MEAN PAIR | per-pair daily R series ov |
| 80 | T715 | descriptive record | variant: 2016-2025+held out | THE BOOK FUNDS AT A SIZE ITS WORST DRAWDOWN  | EURUSD-only book, 802 trad |
| 81 | T717 | descriptive record | variant: 2016-2025 | AT 0.65 PERCENT THE BOOK GOES 0.02 POINTS TH | EURUSD-only book, all 2,54 |
| 82 | T718 | distinct test | variant: 2016-2025+held out; status: held out | THE OVERNIGHT GAP CONSTRUCTION CLEARS THE GA | entry at the server-day op |
| 83 | T719 | distinct test | variant: 2016-2025 | G1 IS GENUINELY ADDITIVE ON RETURN BUT IT WI | fade plus reclaim plus G1  |
| 84 | T720 | descriptive record | variant: 2016-2025; status: held out | THE SIXTY-DAY TARGET REQUIRES A CALMAR OF 3. | r60 = return per 60 days d |
| 85 | T722 | distinct test | family: held out; status: 2016-2025+held out | THE RANK FORM IS POSITIVE AND BEATS THE RAND | signal = return over L ser |
| 86 | T723 | descriptive record | status: held out | NO ROW TESTS A HIGHER TIMEFRAME SETTING DIRE | the three nearest rows are |
| 87 | T724 | distinct test | status: held out | THE GROSS EDGE IS NEARLY FLAT ACROSS BAR SIZ | EURUSD, fade of a close be |
| 88 | T725 | distinct test | status: held out | FORM (b) IS DEAD IN BOTH HALVES ON BOTH EXIT | EURUSD, direction = daily  |
| 89 | T726 | descriptive record | variant: 2016-2025+held out; status: held out | THE TWO STATEMENTS ARE BOTH ROUGHLY TRUE BUT | per pair trade files from  |
| 90 | T730 | repeated look | note: held out | THE DAY BOUNDARY MOVES THE POOLED SIX PAIR R | same minutes, same fade, 2 |
| 91 | T733 | repeated look | family: 2016-2025; note: 2016-2025 | BOOK B IS DESCRIPTIVE ONLY; THE 2016-2025 MI | pooled six-pair fade mean  |
| 92 | T734 | duplicate | family: 2016-2025; note: 2016-2025 | THE CUSHION SENTENCE IN T733 WAS BACKWARDS A | correction of the item 3 r |
| 93 | T735 | distinct test | family: 2016-2025; note: 2016-2025 | THE HISTORY SIGNAL IS 2000-2004 ONLY AND THE | clustered pair-month means |
| 94 | T736 | repeated look | variant: 2016-2025 | THE RECORDED GRID IS CORRECT AND REPRODUCES  | per-start-date rebuild fro |
| 95 | T737 | duplicate | variant: 2016-2025 | THE DOUBLE DIVISION IS FIXED AND THE SCRIPT  | per-start-date routine rew |
| 96 | T738 | duplicate | note: held out | THE THREE-LEG ROW IS STRUCK: THE G1 SERIES E | search for the G1 generato |
| 97 | T740 | descriptive record | variant: 2016-2025 | THE 2.29 POINT CUSHION DOES NOT SURVIVE INTA | minute-level equity path o |
| 98 | T741 | duplicate | variant: 2016-2025 | THE CUSHION LINE NOW READS 1.54 POINTS AT 0. | record correction only, no |
| 99 | T742 | descriptive record | variant: 2016-2025 | THE 0.50 PERCENT ROW AND EVERY ROW BELOW IT  | per-start-date table, 2548 |
| 100 | T743 | descriptive record | variant: 2016-2025 | THE WORST FLOATING DAY IS 3.76R ON 2020-07-2 | worst single day loss meas |
| 101 | T744 | descriptive record | variant: 2016-2025 | HALVING EVERY LEG OPENED WHILE ANOTHER IS AL | rule: a leg opened while a |
| 102 | T745 | duplicate | variant: 2016-2025 | THE WORST FLOATING DAY IS 1.62 PERCENT OF TH | restatement of the worst-d |
| 103 | T746 | distinct test | family: 2016-2025; note: 2016-2025 | EURUSD ALONE IS NOT FALSIFIED IN ANY OF THE  | HistData 1-minute, naive N |
| 104 | T747 | descriptive record | variant: 2016-2025; note: 2016-2025 | THE PREMISE IS WRONG AND THE CORRECTION MATT | re-ran the EURUSD section  |
| 105 | T748 | duplicate | note: 2016-2025+held out | THE G1 STRIKE IS WITHDRAWN: THE SERIES EXIST | re-read eurusd_clock.py an |
| 106 | T749 | duplicate | family: 2016-2025; note: 2016-2025 | THE THREE-WINDOW VERDICTS ARE THE DAILY SIX- | checked the construction o |
| 107 | T750 | descriptive record | variant: 2016-2025 | THE TWO-LEG EURUSD BOOK TRADES 13.2 TIMES PE | measured: 802 legs from fi |
| 108 | T751 | distinct test | variant: 2016-2025 | THE THREE-LEG BOOK RAISES THE PASS RATE AT E | G1 rebuilt from eurusd_clo |
| 109 | T752 | descriptive record | variant: 2016-2025 | AT THE SIZE THAT RESTORES 1.54 POINTS THE TH | start-date table at 0.35,  |
| 110 | T754 | distinct test | note: held out | RSI(2) INDEX MEAN REVERSION IS REJECTED ON I | holdout 1985-10-01 to 2005 |
| 111 | T756 | duplicate | note: held out | T754 IS RESTATED AS 546 NON-OVERLAPPING TRAD | his corrections on the RSI |
| 112 | T758 | duplicate | note: 2016-2025 | T543 IS RESTATED WITH A ONE-SIDED t AT LEAST | read T543, T544 and T525 f |
| 113 | T760 | distinct test | family: held out; note: 2016-2025+held out | THE CABLE GATE DOES NOT SURVIVE A POINT-IN-T | his instruction 9 Dec (Tel |
| 114 | T761 | descriptive record | note: held out | THE STORED QUINTILE LADDER IS EXPLAINED AND  | quintile edges fitted 2005 |
| 115 | T762 | distinct test | note: held out | THE CABLE prior_R GATE IS CLOSED ON THE POIN | his instruction 9 Dec 8727 |
| 116 | T763 | descriptive record | note: 2016-2025+held out | THE 4.3 BAR IS DERIVED FROM THE TRIAL COUNT  | searched the decision reco |

---

## 4. One exact future procedure

### 4.1 The procedure and its reference

**Alpha-Spending**, also called online Bonferroni. Formal reference: Tian, J. and Ramdas, A. (2021), "Online control of the familywise error rate", *Statistical Methods in Medical Research* 30(4), 976-993, doi:10.1177/0962280220983381; preprint arXiv:1910.04900, section 2, equation (2).

It is one procedure, not a family of references, and it is the class the corrected audit gestured at without naming.

### 4.2 The error criterion it controls

**FWER, in the strong sense, uniformly over time.** Formally, for the set of rejected nulls R(T) by time T and the true nulls H0, it controls P(V(T) >= 1) <= alpha for every T, which because the quantity is non-decreasing in T is the same as controlling the limit. Strong means for any configuration of true and false nulls, not only the global null. It does not control FDR, and it is not an FDR procedure wearing an FWER label.

### 4.3 The allocation and update rule

Fix the target level alpha. Choose a non-negative sequence gamma_1, gamma_2, ... with sum over i of gamma_i <= 1. Test hypothesis H_i at level

    alpha_i = alpha * gamma_i

and reject H_i if p_i <= alpha_i. There is no reward and no recycling in the base procedure: the budget spent is alpha * gamma_i whether the test rejects or not, which is why the guarantee holds under arbitrary dependence. The paper's alpha-recycling variants (Online Fallback) redistribute the wealth of a rejected hypothesis; they remain valid under arbitrary dependence and can be used once the base procedure is in place. The more powerful variants (Online Sidak, ADDIS-Spending) are not available here, for the reason in 4.5.

### 4.4 The assumptions the guarantee needs

1. **Validity conditional on the past.** For each true null, P(p_i <= x | F_{i-1}) <= x for all x, where F_{i-1} is everything observed before hypothesis i was tested. This is conditional super-uniformity, and it is required, not optional.
2. **Predictable levels.** gamma_i, and therefore alpha_i, is fixed before p_i is observed.
3. **Predictable hypotheses.** H_i and its specification are fixed before the data that produce p_i are examined.
4. **A correct test statistic.** The p-value must correspond to the stated hypothesis. A look-ahead, a hard-coded parameter or an unknown specification breaks this independently of any multiplicity question.

No assumption is made about dependence, and that is the reason this procedure is the right one for this programme.

### 4.5 Dependent tests

The guarantee survives arbitrary dependence, including dependence the analyst does not know about, because the proof is the union bound over true nulls: the sum of alpha_i over true nulls is at most alpha times the sum of gamma_i, which is at most alpha. Nothing about the joint distribution enters.

What dependence costs is power. The procedures in the same paper that recover power under dependence (Online Sidak, ADDIS-Spending) require independence or local dependence in time, and cross-sectional FX tests on overlapping dollar exposure are neither, so they cannot be used. The choice is the base procedure with a correct guarantee and lower power, and that is the trade the register should record.

### 4.6 Hypotheses generated adaptively from previous results

The procedure permits the *sequence* to be adaptive: H_i may be chosen after seeing the results of H_1 to H_{i-1}. That is the setting the paper is built for, and it is why it fits a research programme that generates hypotheses as it goes.

It does not permit the *p-value* to be adaptive. If H_i is chosen because the same data showed something, then p_i is not super-uniform conditional on F_{i-1}, and no choice of gamma_i repairs it. This is the condition the six retained cells cannot meet on any window already read, and it is the reason the procedure is specified for future work rather than applied to the current cycle.

The practical rule that follows: a hypothesis generated from a window may be tested on data that window did not touch, or it may not be tested at all. There is no third option, and no correction supplies one.

### 4.7 Conditional super-uniformity and predictability

Both are required, explicitly, and neither can be dropped:

- **Conditional super-uniformity** is what makes the union bound apply step by step. It fails whenever the hypothesis, the specification or the window was chosen using the data that produce the p-value.
- **Predictable hypothesis generation** is what makes "the hypothesis" a fixed object before its test. A specification amended after a result is a new hypothesis, not the same one.

### 4.8 Repeated looks at an existing hypothesis

Alpha-Spending does not handle them, and it should not be asked to. A second look at H is not a new hypothesis, so entering it as a new one with fresh wealth inflates the error on H. The handling is inside the hypothesis:

1. Declare the number of looks k and the spending function before the first look.
2. Spend alpha_i across the k looks with a group-sequential boundary (Lan and DeMets, 1983, with an O'Brien-Fleming-like shape, which spends little early).
3. Report the maximum statistic across looks, not the best one.
4. Enter the second look in the register as a look on the same cell, never as a new cell.

### 4.9 How it is recorded in the register before testing

The register already carries `eval_window_prior_reads` on every cell. Five fields are added for this procedure, all written before the run:

| Field | Content |
|---|---|
| `gamma_i` | The declared share of the budget for this cell. |
| `alpha_i` | alpha * gamma_i, written as a number, not a formula. |
| `wealth_ledger` | Cumulative sum of gamma spent before this cell, and the remainder. |
| `looks_declared` | k, the spending function, and the boundary if k > 1. |
| `prereg_hash` | Hash of the specification and a timestamp, before the data are touched. |

Plus one rule the register enforces rather than records: a cell whose specification changes is a new cell with a new gamma, and a cell that is withdrawn stays in the wealth ledger.

### 4.10 Why not the other candidates

| Candidate | Why it is not the answer |
|---|---|
| LORD, SAFFRON | Online **FDR** procedures. They control FDR, not FWER. Presenting either as an FWER solution would be a category error. |
| Alpha-investing (Foster and Stine, 2008) | Controls mFDR, the expected proportion of false discoveries, not FWER. |
| Generalised alpha-investing (Aharoni and Rosset, 2014) | Also mFDR. The corrected audit's phrase "familywise-type control" is wrong and is corrected in 6.3. |
| Dynamic Bonferroni | Controls nothing when the count is a function of the results. |
| Fixed Bonferroni at a declared M_max | Valid and exact, but only for a closed family. It is the special case of Alpha-Spending with gamma uniform over the declared cells. |
| Group-sequential alpha spending alone | Handles looks at one hypothesis, not multiplicity across hypotheses. Used inside a cell (4.8), not instead of the procedure. |

### 4.11 The relationship between this procedure and the closed family

Alpha-Spending with gamma_i = 1/M_max for the first M_max cells and zero after is exactly Bonferroni at M_max. So the closed family of six (threshold 2.394) and the online future are one procedure with two gamma sequences. That is the reason to adopt it: the register needs one rule and one wealth ledger, not two conventions that can drift apart.

### 4.12 Does it give a guarantee for this programme today

No, and the reason is not the procedure.

- The procedure is valid and specified, and it can govern every future cell whose p-value is valid conditional on the past.
- No such cell exists on the data on disk. Every window has been read: 2016-2025 as the programme's validation set, 2013-2015 inside the fit windows of the later families (section 6.2), 2005-2012 as training throughout, and 451 rows state no window at all.
- So the honest statement is the one the brief allows: **one exact procedure is established for future work, and no valid procedure is established for any test the programme could run today.** The obstacle is a data dependency, not a statistical one.

---

## 5. The historical register remains an aggregate exception

The five quantities are preserved exactly as stated in the brief, with their basis:

| Quantity | Value | Basis |
|---|---|---|
| File-backed, no stated count | **1,047** | 2,127 file cells less the 1,080 that also carry a stated count |
| File and stated count | **1,080** | The overlap between the file evidence and the ledger prose |
| Stated count, no file | **646** | 1,726 prose cells less the 1,080 overlap |
| Neither file nor stated count | **3,881** | 6,654 less the 2,773 recoverable union |
| **Documented historical lower bound** | **6,654** | The record's own last running total on 9 December |
| **Recoverable evidence union** | **2,773** | 2,127 + 1,726 - 1,080 |

The four parts are disjoint and sum to 6,654. The register remains an explicit documentation exception: it is three record classes and a printed total, not a 6,654-row cell-level census. Nothing in this audit changes that, and nothing here claims otherwise.

The 2,773 and the 6,654 stay distinct. 2,773 is what can be evidenced. 6,654 is what the record says was run. The recoverable subset must never be used as the count, because a smaller M produces a laxer bar, and it would be laxer because evidence was lost.

**No historical verdict is changed. No count is reduced.** The duplicate audit in section 3 is a row-level audit of the 116 reads. A row that restates another row is a duplicate read; it is not a demonstration that a cell inside the 6,654 was counted twice. Under the brief's own rule, the count falls only where a specific cell-level duplicate is demonstrated and documented, and none is demonstrated here.

The inherited-block blocker stands unchanged: 4,540 cannot be a subset of 3,881, and it also exceeds 4,527, so at least 659 of it must have a file or a stated count, or the two running totals are not on the same basis. It needs the four running totals (1,231; 5,771; 6,214; 6,654) re-read against the rows that produced them.

---

## 6. Corrections to the corrected audit

Five statements in the documents I sent him do not hold. Two are mine and three are in the audit documents.

### 6.1 The 116 was my figure, and it does not hold

*This subsection is in the first person because it concerns a number I gave him.*

The 116 was my number. I produced it with a keyword sweep over five text fields of one ledger, and I reported it to him as the count of prior reads of the 2016-2025 window. It is not that. It is a keyword tally with a rule I did not state, over a field set I did not state, on a file that is one of several sources. A second defensible rule over the same file gives 101 rows and shares only 85 with mine. A span-based rule gives 299. It cannot carry the weight I put on it, and M = 122 inherited the defect.

The honest form of the sentence I should have written: 84 rows name 2016-2025 somewhere in `family`, `variant`, `free_params`, `note` or `status`, of which 25 state a 2016 validation window explicitly, and that is a lower bound on usage rather than a count of it.

### 6.2 Section 7 of the corrected audit treats 2013-2015 as a window that is available

The corrected audit says the record shows no unread window, and then writes "that leaves 2013-2015, which is not reserved but is not clean". The second clause is right and the first word is wrong: nothing is left.

The sweep's own answer to the question: **85 rows** state a fit or selection window running to 2013 or later, of which **61 state their own fit window rather than restating another row's**: 52 on 2005-2014, 32 on 2005-2015, 4 on 2005-2013, 1 on 2010-2015, with rows naming more than one. By family, 15 of the 23 ORB regime conditioning rows and 8 of the 24 ORB exit logic rows sit on such a window. My own span check on the ledger finds **245 rows** whose stated date range contains 2013-2015 in any form, and 207 rows whose spans contain all three of 2005-2012, 2013-2015 and 2016-2025.

Two consequences.

- **The Design A bar is understated.** The audit used the 61 rows that state their own fit window, M = 67, threshold 3.176. On the sweep's 85 rows naming any such window, M = 91 and **3.2639**; on the ledger's 245 rows whose stated span contains 2013-2015, M = 251 and **3.5411**. On 750 observations the required edge ratio moves from 0.116 to 0.119 and then to 0.129, against a plausible 0.09 to 0.14. The five borderline cells stay borderline, which is the point: a design whose bar moves by 11 percent depending on the enumeration cannot settle a verdict.
- **The framing has to change.** 2013-2015 is not a fallback. It is a third spent window, and the correct sentence is: there is no unread window on disk, so route C is the only route to an out-of-sample result.

### 6.3 "The generalised alpha-investing family gives familywise-type control"

Document `05` section 5 says this. It is wrong. Generalised alpha-investing controls mFDR. The only class in that table that controls FWER online is the online FWER class, and within it the procedure in section 4 of this document. "Familywise-type" is not a property and should not appear in the register.

### 6.4 "The guarantee is real" for six cells plus 116 prior reads

Document `05` section 3.5 offers three statements and calls the middle one defensible: six cells plus 116 prior reads at 3.346, with "the guarantee is real and it is a guarantee about these six tests given that this window has already been searched 116 times".

The second half is right and the guarantee claim is wrong. Two conditions fail independently: the 116 is not a count of looks, so M is not established; and the p-values are not valid conditional on the past, so no M gives a guarantee. What is true is narrower: if a defensible count of prior looks were established, and if each of the six p-values were valid conditional on the past, then a threshold of alpha over that count would carry the guarantee. Neither condition holds, so the sentence must be withdrawn rather than qualified.

### 6.5 "A claim the programme can defend in front of anyone"

Document `08` section 1.9 says a declared family of six at 2.394 is a claim the programme can defend in front of anyone, and section 7.4 offers route A at M = 122 and 3.346.

The 2.394 bar is defensible for six tests on data not used to choose them. On 2016-2025 it is not, because the hypotheses were chosen from that window. Route A therefore survives only as a counted re-read with an honest label, and its threshold cannot be quoted as 3.346 without the count that would justify it.

---

## 7. Blockers and decisions requiring authorization

His fourteen are unchanged and still open. They are listed first, compressed, because nothing in this audit resolves any of them.

| # | Blocker | Type | What clears it |
|---|---|---|---|
| 1 | What RESERVED means | His decision | One sentence: closed, or a counted re-read permitted |
| 2 | The 4,540 block cannot be a subset of 3,881 | Documentary evidence | The four running totals re-read against their rows |
| 3 | Whether the historical block may be an exception | His decision | Acceptance of the exception, or an instruction to attempt reconstruction |
| 4 | T409's V1 number has no specification | Documentary evidence | T409's run file and inputs, or withdrawal |
| 5 | DEM in the session-block pair set | His decision | Substitute, drop the leg, or drop the family |
| 6 | Carry is off mission | His decision | Close by record, or lift the instruction |
| 7 | Turtle registered 8 instruments, ran 5 | His decision | Close on the five |
| 8 | N102's restatement, and the ASX 200 option | His decision | Ratify, or authorise the data dependency |
| 9 | N501's mechanism and whether it enters M_max | His decision | Confirm M5, include or exclude N501 |
| 10 | N601 has no event calendar | Data dependency | A dated calendar with consensus and actual |
| 11 | The bar to declare for the next cycle | His decision | Recorded choice with its basis |
| 12 | N104's WTI panel starts 2012 | Recorded limit | A longer history, or acceptance |
| 13 | N101's four surviving limits | Recorded limits | A euro-area total-return index on a synchronised close |
| 14 | Whether R901 to R903 are authorised as corrections | His decision | Authorisation, labelled corrections |

Five new blockers come from this audit.

| # | Blocker | Type | What clears it |
|---|---|---|---|
| 15 | No defensible count of the 2016-2025 testing family exists: 84, 101, 116 and 299 are all defensible readings, and 451 rows state no window | Documentary and his decision | Either the row-to-cell mapping the record cannot supply, or his acceptance that any bar in this cycle is a stated convention and not a guarantee |
| 16 | Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure | His decision | Approval of section 4, with the wealth ledger and the per-cell fields |
| 17 | No unread window exists on disk, so no cell is testable out of sample | His decision and a data dependency | New data: a new instrument, a longer history, or a window neither programme has computed on |
| 18 | The Design A bar is understated and must be restated if Design A is used at all | Documentary | A decision on which prior-look count is authoritative, or dropping Design A |
| 19 | The promotion gate is defined on the window in `systems/backlog_prereg.md`, so the gate itself must be redefined before any future promotion | His decision | A gate defined on data not yet read |

---

## 8. Established, uncertain, and not claimable

**Established, and not dependent on any keyword count:**

- The historical programme is not familywise controlled, and no verdict from it inherits a 5 percent guarantee.
- The 4.3283 bar is a per-verdict threshold derived from a count of at least 6,654, not a programme guarantee.
- The arithmetic of Bonferroni at any M is correct, including 3.3461 at 122.
- The record partitions into 1,047, 1,080, 646 and 3,881, summing to 6,654, with a recoverable union of 2,773.
- The 116 reads classify as 39 distinct tests, 13 specification variations, 11 repeated looks, 4 generative reads, 17 duplicates and 32 descriptive records.
- No window on disk is unread.
- Alpha-Spending, as specified in section 4, is a valid FWER procedure for future hypotheses tested on unread data.

**Uncertain:**

- How many times the 2016-2025 window has been read. It is at least 84 by the most conservative phrase rule, at least 116 by the sweep's union, 299 by stated span, and unbounded above because 451 rows state no window.
- How many tests sit behind the 116 rows. It is at least 817 cells in the 14 rows that state counts, 1,883 across the ledger, and the programme's own total is 6,654.
- Whether the 4,540 inherited block is a subset of the documented total or an artefact of two different bases.
- Whether any individual cell inside the 6,654 was double-counted. None is demonstrated.

**Not claimable:**

- That M = 122 provides a 5 percent familywise guarantee.
- That the six retained cells inherit any programme-level guarantee.
- That a result on 2016-2025 is out of sample, at any threshold.
- That the register is a 6,654-row census.
- That a keyword count bounds the exposure from above, or that an unread source proves an undocumented read did not happen.

---

## Conclusion

**GOVERNANCE NOT CLEARED.**

Three material issues remain, and each is sufficient on its own: the count of the testing family is not established; the p-values for the retained cells are not valid conditional on the past, so no correction gives a guarantee on any window on disk; and the documentation exception on the historical block is unresolved at the 4,540 block.

Governance clearance would require all three to close: a defensible enumeration, valid p-values from data not used to generate the hypotheses, and a resolved historical count. None of the three is a matter of effort. The first needs a mapping the record does not contain, the second needs data that has not been read, and the third needs rows that were never written.

Clearing governance would not authorise backtesting in any case. Any future execution requires a separate explicit authorization from him, and every unresolved decision in section 7 remains his.

**No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.**
