# Statistical governance: the audit record

Prepared 10 December 2026. This file collects the messages as delivered and the two audit documents they refer to, so the whole chain travels together.

**Contents**

1. The messages as delivered
2. Governance audit (document 09) — the M = 122 verdict, the 116-read reconciliation, and one exact future procedure
3. Corrected audit (document 08) — the eight-section correction he ordered

Both documents are reproduced in full and unedited. Where document 09 corrects document 08, the correction stands; document 08 is included because it is the record of what was ordered and what was delivered.

---

## Part 1. The messages as delivered

### On the 116-read basis

> The 116 does not survive, and it is my number that fails rather than your arithmetic.
>
> It was a keyword tally, not a count of window looks: a case-insensitive substring match over five ledger fields of one file, with the pattern and the field set never stated when I gave you the figure. Reproduced properly, 84 rows name 2016-2025 somewhere in family, variant, free_params, note or status, and 25 state a 2016 validation window explicitly. The 19 you would get for held-out is the hyphen spelling alone; all three spellings give 61. There is no decision column in the ledger at all, which is probably where the independent 81 came from.
>
> So M of 122 rests on a number that cannot carry it, and it will be withdrawn rather than defended.
>
> The second finding is worse for the fallback I offered you. 2013-2015 is not clean either. 85 rows name a window running to 2013 or later, and 61 of those state their own fit or selection window rather than restating another row: 52 on 2005-2014, 32 on 2005-2015, four on 2005-2013. Within the ORB families it is 15 of 23 regime-conditioning rows and 8 of 24 exit-logic rows. So the one route in the power section, that 2013-2015 is the only evaluable window, is wrong and the corrected audit has to say so.
>
> What survives all of this is the quoted document rather than any count. The backlog preregistration defines the reporting gate on 2016-2025 in its own words, and that does not depend on a keyword search.

### The verdict and the defect

> One consolidated document, eight sections. No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.
>
> Verdict on M of 122: NOT ESTABLISHED. The arithmetic is correct and the count is not, and the guarantee does not hold for a third reason again.
>
> The defect is mine and the document says so in my first person so you can send it on as written. The 116 was a substring scan of five text fields of one ledger, reported to you as the count of prior reads of the window. It is a keyword tally. Four defensible rules over the same 764 rows give 84, 101, 116 and 299. The two enumerations that both look like counts, my 116 and the independent 101, share only 85 rows and their union is 132. And 451 rows state no window at all, so completeness cannot be checked in either direction.
>
> The unit is wrong even before the count. Of the 116, 49 are not tests: 17 rows that correct or restate another row and 32 descriptive records with no hypothesis. Meanwhile 14 of the 116 state cell counts totalling 817 cells, and 31 rows ledger-wide state 1,883. So 122 counts rows, which is neither tests nor looks.
>
> Two rows make the point better than the totals. T754 sits in the 116 because its note contains the word holdout, and its sample is 1985 to 2005, so it cannot be a read of 2016-2025 under any reading. T704, the nearest tested form of N501, is missing from the 116 because its window is named in the status field, so the count includes the hypothesis's cousins and omits its nearest tested form.
>
> All five conditions a Bonferroni guarantee needs fail, which is why the verdict is NOT ESTABLISHED rather than merely unproven.

### The procedure

> The procedure is one exact thing rather than a class of references. Alpha-Spending, Tian and Ramdas, Statistical Methods in Medical Research 30(4), 2021, pages 976 to 993, doi 10.1177/0962280220983381.
>
> It controls FWER in the strong sense uniformly over time, with level alpha_i equal to alpha times a spending sequence, and it holds under arbitrary dependence. The assumptions are conditional super-uniformity and predictable hypothesis generation, and both are stated rather than assumed. It degenerates to the closed-family Bonferroni at the maximum family size, so the register needs one rule and one wealth ledger rather than two systems.
>
> The others are excluded for stated reasons. LORD and SAFFRON control FDR. Alpha-investing and generalised alpha-investing control marginal FDR, not FWER. Online Sidak and ADDIS-Spending need independence, so they are unavailable here. None of those is offered as an FWER solution.
>
> No valid procedure is established for the current cycle, because a procedure governs what happens next and there is no unread data for it to govern.

### The fallback window, and the blockers

> The 2013-2015 fallback is gone, and it is worse than I told you an hour ago.
>
> The corrected audit's section 7 said that leaves 2013-2015. Nothing is left. The span check finds 245 ledger rows whose stated range contains 2013-2015, and 207 whose spans contain all three candidate blocks. The Design A bar moves with the enumeration: 3.176 at M of 67 as written, 3.264 at 91, 3.541 at 251, and the required edge ratio with it, 0.116 to 0.129. The five borderline cells stay borderline, which is the finding rather than a nuisance. A bar that moves with the count cannot settle a verdict.
>
> Five statements you currently hold are corrected in section 6, and three of them are mine. Doc 05's claim that the guarantee is real for six cells plus 116 reads is withdrawn rather than qualified. Doc 05's description of generalised alpha-investing as familywise-type control is wrong, it is marginal FDR. Doc 08's claim that this is a claim the programme can defend in front of anyone holds only on unread data. Doc 08's route A at 3.346 cannot be quoted without the count.
>
> Your fourteen blockers stand unchanged and five are added. The count has no defensible basis. The procedure has to be adopted. No unread window exists, so nothing is testable out of sample. The Design A bar must be restated or Design A dropped. And the promotion gate in the backlog preregistration is itself defined on the reserved window, so it has to be redefined before any future promotion can mean anything.
>
> The conclusion is GOVERNANCE NOT CLEARED, on three issues each sufficient alone: the count is not established, the p-values are not valid conditional on the past so no correction gives a guarantee on any window on disk, and the 4,540 block is unresolved. None of the three is a matter of effort. The first needs a mapping the record does not contain, the second needs data that has not been read, and the third needs rows that were never written.
>
> Clearing governance would not authorise backtesting. Every decision in section 7 remains yours.

---


---

## Part 2. Governance audit (document 09)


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


---

## Part 3. Corrected audit (document 08)


Correction and completion of the audit delivered at 02:42 on 10 December 2026, answering Telegram 88018254 and 88018258. Prepared 10 December 2026, Cairo.

**This document is documentary work only.** No backtest was run, no parameter was optimised, no new statistic was computed on the 2016-2025 window, no holdout data was inspected, no trade was placed, no new cell or experiment was registered, and no historical verdict was changed. Nothing below is authorisation to run anything.

**Restrictions carried into the document, and stated where they bind:**

- No backtests.
- No parameter optimisation.
- No new statistical calculation using the reserved window.
- No holdout inspection.
- No trading.
- No new cells or experiments.
- No changes to historical verdicts.
- No completion claim without documentary evidence.
- The 2016-2025 window stays RESERVED. The earlier provenance sweep is not authorisation to inspect it. It establishes only what has already been read.

**Sources.** The ledger of 764 rows (T001 to T764), `systems/backlog_prereg.md`, `prereg_vwap.md`, the housekeeping report delivered 10 Dec 02:41, and the two companion audits delivered 10 Dec 02:42 (`05_adaptive_multiplicity_audit`, `06_cell_register_schema` in its revised form, `07_hypothesis_audit`). Every figure below is either quoted from those sources or is arithmetic on figures quoted from them, and the arithmetic is shown.

---

## 0. What this revision corrects

Eight corrections. The first is the one he caught.

| # | What the earlier version said | What is correct | Where |
|---|---|---|---|
| 1 | The distance from the union of evidence to the documented count is 4,527. | It is 3,881. 4,527 is 6,654 less the file-only basis of 2,127. Both numbers are stated with their own basis from here on. | Section 2 |
| 2 | The ~4,540 inherited block from 7 to 8 December is the largest component of both distances. | It cannot be a component of both. At most 3,881 cells have neither a file nor a stated count, so at least 659 of the inherited block must have one or the other. The line is withdrawn and the arithmetic is shown. | Section 2.4 |
| 3 | The historical cells are entered as one imported block of 6,654 cells under family F0000. | The historical block is an explicit exception to the cell-level schema, held in three aggregate record types, and the register contains at most 2,127 individually identified historical rows. | Section 3 |
| 4 | Six retained cells, four mechanisms, at most two findings. | Six cells, five mechanisms, two economically distinct blocks. The "four mechanisms" count left N501 unassigned, and the "two findings" figure was not derived from the mapping. Both are replaced by the derivation. | Section 4 |
| 5 | The optional-stopping comparison. | The comparison was complete in the document; the Telegram message carrying it was truncated. It is now stated in full, in one table, with the three distinct practices separated. | Section 1.5 |
| 6 | The housekeeping was a recommendation with a power table. | Rebuilt as per-family status: what remains unresolved, the evidence needed for closure, and whether closure needs a new test or only documentary work. | Section 5 |
| 7 | For N201, "at closed-family threshold 2.394 an edge ratio of 0.37 would be needed". | 2.394 on 75 observations needs 0.276. 0.37 is the Design A bar, 3.176 on 75. The removed verdict is unaffected because the gap is a factor of five to seven on every bar; the label was wrong. | Section 7.3 |
| 8 | The provenance figures were carried as a single set. | Two counts with different bases: 116 rows report a 2016-2025 statistic in the sweep, and an independent grep of the note, family and decision fields finds 81 rows naming 2016, of which 25 say "validation 2016". Neither is used as the other, and the family correction uses 116. | Section 1.2 |

One further correction is not mine to make and is stated as an open item: whether the historical block exception in section 3 is acceptable is his decision, not the audit's. Section 8 carries it as blocker 3.

---

## 1. Corrected multiplicity and adaptive-testing audit

### 1.1 The answer in six lines

1. Dynamic Bonferroni is not a valid familywise procedure when the family size is a function of the results. The arithmetic is fine; the randomness of the count is what breaks it.
2. The family size in this programme was a function of the results, and the record shows it directly rather than by inference.
3. Optional stopping is not the defect. Under a fixed family with a fixed threshold, stopping early costs nothing in familywise error. It is fatal only in combination with a running threshold, which is the case here.
4. None of the four procedures can be applied backwards. Three of them need a commitment made before the results were seen, and the commitment was not made.
5. The honest statement is that the historical verdicts are selection-biased, that the 4.3283 bar is a per-verdict threshold and not a 5 percent programme guarantee, and that the documented count of at least 6,654 is a floor on a correction that cannot now be completed.
6. One procedure can govern the next cycle, and only if the family is closed at registration and never extended.

### 1.2 The record shows the family was not fixed

| Practice | Where it appears | Why it breaks a fixed-family correction |
|---|---|---|
| Hypothesis generation from results already seen | The 13 cells were written after reading all 764 rows. T704 to T713 were written after the direction document was read. T566 was a proxy instrument chosen because the named one was unavailable. | The hypotheses that exist are the ones the record suggested. The count is a dependent variable. |
| Adaptive expansion mid-run | T543 stated 126 cells across 14 instruments. T549 then ran 333 cells across 37 instruments because a lead had appeared. T550 then ran a 189-cell mirror arm to test that lead. T525's nine yen cells were found inside the grid and restated later at T758. | The number of tests grew because of what earlier tests showed. |
| Screening on the evaluation window | T528 is a parameter screen on the live book run on validation 2016-2025 across 12 width and exit combinations. T537 pre-screened three candidate mechanisms on the same data. | A screen that reads the evaluation window turns the later verdict on that window into a selection from a larger set. |
| Criterion changed after a result | T645 replaced the promotion bar. T666 states in its own first line that the pass bar was amended after seeing a result. T708 and T711 found the median gate defective in both directions and replaced it. T728 added a geometry test after T726. | Changing the statistic after seeing the number is the clearest form of adaptive testing. Verdicts on either side of the change are not one family. |
| Data-dependent continuation and closure | Families closed the night they were run (T515, T574, T575 to T599); extended when a lead appeared (T549); abandoned when it did not. | Continuing or stopping on the result is what a sequential or online procedure exists to price. Here it was unpriced. |
| Withdrawal of examined results | T575 withdrew 24 rows after a look-ahead defect in the stored gate series. | A withdrawn test was still run and read. Removing it shrinks the family by finding defects in it. |
| Repeated inspection of one window | 2016-2025 was read at T483 onward for the book, at T528 for the screen, at T557 for the cut comparison, at T646 for the ordinary-day audit, at T722 for the rank form, at T733, T746 and T749 for the three-window verdicts, and at T754 to T759 for RSI(2). | Each read is an opportunity to learn from that window. It is not a holdout for any family tested on it. |

The 764-row ledger is itself 764 opportunities to notice a pattern. A hypothesis written after reading it is a hypothesis generated from the data. That does not make it wrong. It makes its p-value wrong, and it makes the number of tests larger than the number of cells that will be run.

### 1.3 Dynamic Bonferroni: the arithmetic

Recompute the threshold from the current count and reject test t if its p-value is at most alpha divided by M_t.

If M is fixed before the first test, the union bound gives total error at most alpha whatever the dependence between tests. If M_t grows, the permitted error is the sum of the running thresholds, alpha times the harmonic number:

| Tests run | Total permitted false-positive probability |
|---|---|
| 5 | 0.114 |
| 13 | 0.159 |
| 14 | 0.163 |
| 26 | 0.193 |
| 50 | 0.225 |
| 100 | 0.259 |

The nominal 5 percent becomes 15.9 percent over 13 tests and 25.9 percent over 100. The first test under this rule has M = 1 and therefore a threshold of alpha itself, so the earliest tests get the laxest levels, and those are the tests that decide what is tested next.

The failure condition is precise: **a threshold recomputed from a count that the results can change.** Two neighbouring cases are fine and are often confused with it. If you commit to 13 cells before the first test and set 0.05/13 from the start, that is fixed Bonferroni and it is valid. If you commit to 13, run them at 0.05/13, and add a 14th at 0.05/14, the 14th is not covered and the family guarantee covers the 13 and only the 13.

### 1.4 The four procedures against the conditions that actually hold

The conditions a valid procedure needs:

- **C1.** The set of hypotheses is fixed before any of their data is examined, or the procedure prices the cost of adding hypotheses.
- **C2.** Each hypothesis's error budget is committed before its result is known.
- **C3.** The number and timing of looks at each hypothesis is fixed in advance, or the procedure prices additional looks.
- **C4.** The dependence between tests is arbitrary, with a procedure valid under arbitrary dependence, or known.

| Procedure | What it controls | Needs | Valid under an adaptively growing family? | Available for this history? |
|---|---|---|---|---|
| Fixed maximum family size (Bonferroni at a declared M_max) | Familywise error at alpha for a closed family of at most M_max tests, under any dependence | C1, C2. M_max declared before the first test. | No. A test added beyond M_max voids the guarantee for the family. | No. The final size is unknown and is at least 6,654. A cap cannot be declared retrospectively. |
| Alpha spending, group sequential | Type I error for **one** hypothesis across a fixed set of looks, via a pre-specified spending function | C2, C3. Spending function and look schedule fixed in advance. It is not a multiplicity procedure on its own and must be combined with a family correction. | The question does not apply cleanly: it handles looks, not tests. | No. Looks were nightly and data-dependent, and no spending function exists to recover. |
| Online familywise control (alpha-investing and generalisations) | Error over an arbitrary, possibly infinite, adaptively ordered sequence of hypotheses. Alpha-investing controls the expected proportion of false discoveries; the generalised family gives familywise-type control. | C2 only. Each level is set and its wealth spent before its p-value is seen. Wealth is finite. | **Yes. This is the only class built for it.** | No for the past: levels were never committed. **Yes for the future**, which is the only place it can be used. |
| Dynamic Bonferroni | Nothing when the count is a function of the results; equal to fixed Bonferroni when the count is fixed in advance | C1 with a count that cannot move | No. Section 1.3 gives the arithmetic. | No. |

Two consequences follow. The class that matches the problem, online control, is also the class that cannot be applied backwards, because its validity comes from spending a budget before seeing each result, and no budget was ever recorded. The class that is easy to apply backwards, fixed Bonferroni at a large M, needs an M that was never declared and cannot now be recovered; section 2 shows the count is known only as a floor.

### 1.5 Optional stopping, adaptive generation and repeated inspection are three different things

The comparison he asked to have completed, with the three practices separated, because they carry different consequences and only one of them is fatal here.

| Practice | Definition | Effect on familywise error under a **fixed** threshold | Effect under a **running** threshold | What the record shows | Consequence for the repair |
|---|---|---|---|---|---|
| Optional stopping | Stopping the family when a result appears, rather than running a pre-set number of tests | None on familywise error. Each test is conducted at alpha/M and the union bound holds whatever the stopping rule. It does bias the **reported effect size** upward for the test stopped on. | Fatal. The stopping rule selects the tests run while M was small, which carry the laxest thresholds, so the harmonic sum becomes an achievable error rather than a bound. | Families closed the night they were run (T515, T574, T575 to T599) and extended when a lead appeared (T549). | A closed family may stop early. No spending function is needed. A running count cannot be saved by any stopping rule. |
| Adaptive hypothesis generation | The next hypothesis is written after reading earlier results, so the set of hypotheses depends on the data | Not controlled by any of the four procedures. The count is random, and the hypotheses are drawn from the same data that will test them. | Same, and worse: the laxest-threshold tests are also the ones that steer generation. | All 13 cells were written after reading the 764 rows. T704 to T713 after the direction document. T566 after the named instrument was found unavailable. | Cannot be corrected away. It is priced by a correction that counts the prior reads (section 7.4), and it must be stated as a property of the set. |
| Repeated inspection of the same data | Looking at the same window again, for a different family or a different question | Not controlled by Bonferroni at all, which prices tests, not looks at a common sample. | Same. | 2016-2025 read at T483 onward, T528, T557, T646, T722, T733, T746, T749, T754 to T759; 116 rows report a statistic on it. | A result on a repeatedly read window is a re-read. It is not a confirmation, whatever threshold it clears. |

The single sentence that follows: the defect is not that the programme stopped when it had an answer. It is that the threshold moved while it was stopping, and that the hypotheses were drawn from the window that would judge them.

### 1.6 The six historical events, one line each

| Event | What happened | Which defect it is |
|---|---|---|
| T549 | Extended T543's 126-cell, 14-instrument grid to 333 cells across 37 instruments because a lead had appeared | Adaptive expansion. The count changed because of a result. |
| T550 | Ran a 189-cell mirror arm to test the lead T549 produced | Adaptive expansion, second stage. Both sets of cells are real tests and both stay in the count. |
| T645 | Replaced the promotion bar | Criterion change after a result. Verdicts before and after are not one family. |
| T666 | Amended the pass bar, stated in its own first line | Criterion change after a result, disclosed in the row. |
| T708 | Found the median gate defective in one direction and replaced it | Procedure change after a result. |
| T711 | Found the same gate defective in the other direction and replaced it | Procedure change after a result. |

### 1.7 Which historical results can and cannot retain a 5 percent interpretation

| Class of result | Can it retain a 5 percent familywise interpretation? | Why |
|---|---|---|
| Any programme-level claim covering all 6,654 or more trials | No | The count moved with the results in five documented places, so no Bonferroni-style threshold computed from it is a valid familywise procedure. |
| A verdict inside a family whose count was fixed at registration and never extended, where the verdict was read once at that threshold | **Yes, for that family only**, as a Bonferroni test of that family at that threshold | This is the 78 preregistered rows, provided the family they belong to was not later extended and the row was not re-read at a different bar. It is a per-family statement and cannot be pooled with anything else. |
| A verdict in a family later extended or re-barred (T543 to T549, T550; anything before and after T645, T666, T708, T711) | No | The threshold under which it was read is not the threshold of the family it ended up in. |
| A verdict on 2016-2025 in any family | No, as a confirmation | 116 rows report a statistic on that window. Even a valid correction would make it a re-read with a price, not an out-of-sample result. |
| A withdrawn result (T575's 24 rows) | No as a finding; **yes as a test in the count** | It was run and read. It belongs in M, which makes the bar stricter, not laxer. |
| A result whose specification was found defective (T489's V1 reading, T614's hard-coded threshold, T615's degenerate stop) | No | The statistic does not correspond to the stated hypothesis. |

What the programme may say: it examined at least 6,654 distinct trials under a 4.3283 bar derived from that count; the count is a floor; the correction was not a valid familywise procedure for the programme as a whole, so the bar is a per-verdict threshold and not a guarantee; verdicts on either side of a criterion change are not one family; and any verdict on an already-read window is a selection.

What it may not say: that the programme is significant at 5 percent after correcting for 6,654 trials; that the family is familywise controlled; that the 13 new cells inherit a programme-level guarantee from the 4.3 bar.

### 1.8 The limit of any correction, stated plainly

A correction prices the search, not the generation. Counting 6,654 cells, or 122 cells and 116 window reads, prices how many times a statistic was computed. It does not price the fact that the hypotheses were written by someone who had read the answers on the same instruments. That is why the honest ceiling on any result from this programme is "survives a correction for having been looked for", not "confirmed".

### 1.9 What a real guarantee would cost the next cycle

Five commitments, all made before the first cell runs:

1. Declare the family by cell ID before any of them is run. M_max is that number, and it is small: 5 or 6 on the current mapping.
2. Set the threshold once at alpha divided by M_max and hold it. No recomputation.
3. One look per cell. Any interim look is an alpha-spending design declared with its spending function before the first look.
4. Any hypothesis generated after the declaration is not in this family. It goes into an online procedure with its recorded wealth spend and is never pooled with the closed family.
5. A withdrawn cell stays in the count. A replacement is a new cell, which grows the family and voids the guarantee, and that must be recorded as such.

Cost: M_max of 6 gives a bar of 2.394 in edge-ratio terms (2.35 standard errors), laxer than the historical 4.3283 because the family is smaller. M_max of 5 gives 2.576. That is the whole benefit of closing the family, and it is a claim the programme can defend in front of anyone, which the 6,654 is not.

---

## 2. Corrected historical count reconciliation

### 2.1 The five quantities, each with its basis

| Quantity | Value | Basis, and how it was produced |
|---|---|---|
| Documented running total | **6,654** | The record's own last count on 9 December evening. This is the number the programme used to set its bar. |
| File-only evidence, deduplicated | **2,127** | Distinct parameterisations across 44 families, counted from the cell-level result files on disk, with the same cell appearing in a train file and a validation file counted once. |
| Prose evidence | **1,726** | Cells stated as counts in ledger prose: 28 rows state a usable count. Restatements and false positives removed. Of these, 1,080 also appear in the files. |
| Overlapping evidence | **1,080** | Cells evidenced both by a file and by a stated count in the ledger prose. |
| Combined recoverable evidence | **2,773** | 2,127 + 1,726 - 1,080. |

Two distances follow, and they are different questions:

| Quantity | Value | Basis |
|---|---|---|
| Documented cells with no file behind them | **4,527** | 6,654 - 2,127 |
| Documented cells with neither a file nor a stated count behind them | **3,881** | 6,654 - 2,773 |

Neither number is "the gap". 4,527 is how much of the record has no file behind it, which is what matters for audit, because a cell with no file cannot be re-run. 3,881 is how much has neither a file nor a stated count, which is what matters for reconstruction, because a cell with a stated count is at least identifiable.

### 2.2 The correction, and the identity check that shows it holds

The error was this: 4,527 was presented as the distance from the union to the documented total. It is not. It is 6,654 less the file-only basis. The union is 2,773, so the distance from the union is 3,881.

The two distances are not independent of each other, and the identity is the check:

- Prose-only cells: 1,726 - 1,080 = **646**.
- File-only cells: 2,127 - 1,080 = **1,047**.
- Union: 1,047 + 1,080 + 646 = **2,773**. Holds.
- No-file cells: 646 prose-only + 3,881 with neither = **4,527**. Holds.
- No-prose cells: 1,047 file-only + 3,881 with neither = **4,928** = 6,654 - 1,726. Holds.

So the record partitions into four disjoint parts, and every one of the five named quantities is a sum of them:

| Part | Cells | File? | Stated count? |
|---|---|---|---|
| A | 1,047 | yes | no |
| B | 1,080 | yes | yes |
| C | 646 | no | yes |
| D | 3,881 | no | no |
| Total | 6,654 | | |

The width of the evidence interval, 2,127 to 2,773, is itself a finding: it is the part of the record that cannot be checked even against itself. The recoverable subset must never be used as the count, because a smaller M produces a laxer bar (4.0700 at 2,127 against 4.3283 at 6,654), and it would be laxer because the evidence was lost. A correction must never move in that direction.

**6,654 is preserved as the documented historical lower bound.** Nothing in this reconciliation changes it, and nothing found so far justifies changing it.

### 2.3 Why the count cannot be closed

Four structural facts, each independent, each sufficient:

1. **No cell-level file carries a trial id.** Every match between a file and a ledger row was made by arithmetic on the parameter shape: this file has 126 rows, that row states 126 cells, and the widths and exits agree. That is inference, not attribution. A cell therefore cannot be tied to the row that authorised it, nor to its run date, its pre-registration or its family.
2. **No file carries a usable run date.** 2,125 of the 2,127 cells sit in files last written on 9 December, two in a file from 7 December. The timestamps record when a directory was rebuilt, not when a test ran.
3. **The largest component has no files at all.** Between the last count on 7 December (~1,231) and the first on 8 December (5,771), about 4,540 cells appear. The only explanation in the record is inheritance from a predecessor register. No document itemises them and for most of them no family name survives.
4. **Most rows never stated a count.** 764 rows, 28 with a usable stated count. A row that says "run, dead" with no count cannot be expanded into cells.

### 2.4 The inherited block: the arithmetic does not hold as stated, and here is why

The revised schema says the ~4,540 inherited block is "the largest component of both" distances, meaning the no-file set and the no-count set. It cannot be. The block is 5,771 - 1,231 = 4,540 cells. The no-count set is 3,881 cells. A set of 4,540 cannot be a subset of a set of 3,881.

Two readings are possible and they have different consequences.

- **Reading one, the block is a subset of the documented total.** Then at least 4,540 - 3,881 = **659** of its cells must have a file or a stated count behind them, because only 3,881 cells in the whole record lack both. The block is then still the largest single component of the documented total, but it is not a component of the no-count set, and the register must not label it as one.
- **Reading two, the two running totals are not on the same basis.** If the 5,771 figure counted restatements, or if the 1,231 was a partial count, then the increment is not a count of new cells and the 4,540 is an artefact of subtracting two numbers that measure different things. On that reading the block has no defensible size at all and must be carried as "unquantified" rather than as a number.

The document does not have the evidence to choose between them. What it can say is that the "largest component of both" line is wrong under either reading, that 4,540 also exceeds the no-file figure of 4,527, and that resolving it needs the four running totals (1,231 on 7 December, 5,771 on 8 December 04:32, 6,214 on 9 December 00:05, 6,654 on 9 December evening) re-read against the rows that produced them. That is blocker 2 in section 8. Until it is resolved the register carries the block with a stated basis and no claim about which distance it belongs to.

---

## 3. Honest cell-register design, including the unrecoverable historical records

### 3.1 What the schema does, and the one place it overreached

The revised schema does what was asked: one immutable row per cell, with parent family and experiment, the hash and timestamp of the specification frozen before the run, the full structured specification, the data window, the status, the count and threshold in force, the result, and an append-only correction history. The total becomes a query rather than a memory, and the counting rule is executable.

The overreach was section 6: a single imported block, family F0000, status `withdrawn`, `cells 6654`. A block that asserts 6,654 cells while containing none of them is a count with a record's clothing. It does not satisfy one immutable record per cell and it must not pretend to.

### 3.2 Three classes of historical record, held separately

| Class | What it is | How many | How the register holds it |
|---|---|---|---|
| **Individually identified** | A cell whose parameterisation is in a file on disk: instrument, signal parameters, entry, exit and cost are all readable. Identity is the parameterisation. Attribution to a ledger row, a run date and a pre-registration is **inferred or absent**, and the row says so. | 2,127 deduplicated | One row each, `provenance = reconstructed_file`, with `attribution = arithmetic_match`, `run_at = null`, `prereg_sha256 = null`, and a `confidence` field recording that the family link is inferred from a parameter-shape match. The cell_id is assigned now, in the C-series, and is explicitly not a historical identifier. |
| **Family-level stated count** | A number stated in ledger prose for a family: "126 cells", "333 cells". The count is evidence that cells existed. The individual cells cannot be recovered, and inventing parameterisations to fill the gap would be fabrication. | 1,726 stated, of which 1,080 overlap class 1, leaving 646 that exist only as prose | One row per statement, `record_type = historical_family_statement`, carrying the ledger row, the family name as written, the stated count, the basis text, and `cells_identified` = how many of that count have been matched to class 1 or later identified. Not expanded into cells. |
| **Documented residual** | Cells counted in a running total with neither a file nor a stated count. The 7 to 8 December block is the largest part of this as the record stands, subject to the arithmetic in section 2.4. | 3,881 in total, including that block | One row per period, `record_type = historical_residual`, carrying the period, the count, the basis (which two running totals it was derived from), and `cells_identified`. Not expanded into cells. |

### 3.3 The exception, stated in the register's own words

The historical block is an explicit exception to the cell-level schema. The register contains at most 2,127 individually identified historical rows and cannot contain 6,654. It records the remaining 4,527 as aggregate statements with their basis attached, and it records 3,881 of those as having neither a file nor a stated count.

The register must say this in the schema document and in the register's own header, in these terms: the historical block is not cell-level, the aggregate records are statements about the record rather than records of tests, and the total M is a floor computed as the sum of identified cells plus the remaining aggregate counts.

No cell ID, specification, timestamp, family assignment or result is invented anywhere in this design. Where a field cannot be filled from evidence it is null and the null is labelled, not defaulted.

### 3.4 How the total is computed with the exception in it

    M = N1 + N2 + sum(statement.remaining) + sum(residual.remaining)

- N1 is the number of prospective cell rows whose status is in the count.
- N2 is the number of identified historical rows whose status is in the count (2,127 at import).
- statement.remaining is the stated count less the cells attributed out of that statement.
- residual.remaining is the residual count less the cells attributed out of that residual.

The script prints M beside its four components and beside the two `remaining` totals, so a floor can never be read as a census. It also prints the documented total of 6,654 as a separate line with the label "documented, floor, not a census", and it refuses to print a bar unless both numbers are shown.

### 3.5 Preventing double counting when an individual historical cell is later identified

Every identified historical cell carries `import_source`, which is exactly one of a class-1 file match, a family statement id, or a residual id, plus `deduction_applied`, a boolean. The script enforces:

1. **One source per cell.** A cell with no `import_source`, or with a source that does not exist, is refused. This stops a cell being added without deducting from the aggregate it came from, which is the double count that would inflate M.
2. **Deduction is automatic and atomic.** Adding a cell with `import_source = S` decrements S.remaining by one in the same transaction. A negative remaining is refused, which is the check that catches attributing more cells to a statement than it ever claimed.
3. **Two identification cases, two different effects on M.**
   - The cell was inside the aggregate: add the row, deduct one from the aggregate, and M does not change. This is the ordinary case, and it is why identification alone never moves the bar.
   - The cell turns out to duplicate a cell already in the register: the row is stored with status `record`, the aggregate is still deducted by one, and M falls by one. This is the only legitimate way M can fall, it is recorded in `result_history` with the duplicate it matched, and the script prints the running total of such deductions.
4. **No cross-class duplicates.** The script refuses a new cell whose (instrument, parameters hash, data window) matches an existing row in any class. This stops the same cell entering once as a reconstruction and once as a new registration.
5. **Monotone invariant, printed at every run.** M after a change must equal M before, plus rows added with a source of "new", minus duplicates found. Any other movement is an error and the script stops.
6. **Withdrawal never returns a cell to an aggregate.** A historical cell that is later withdrawn stays in the count and stays deducted, because a withdrawal is a statement about validity, not about whether a test happened.

### 3.6 What the register cannot do

It does not recover the 4,527 cells with no file, nor the 3,881 with neither a file nor a stated count. It does not make the historical verdicts valid. It does not choose the bar. It does not judge whether a specification is coherent: a coherent hash of an incoherent specification is still incoherent. And it does not prevent a future adaptive test; it makes one visible, through an amendment whose `result_seen_at_the_time` is true, or a family that grows past its declared maximum.

### 3.7 What would close the count

One thing: an external copy of the predecessor register, or the memory of whoever ran it, covering the 7 to 8 December block. If it can be obtained, the import step is to load it and re-derive the total, and nothing else in the schema changes. Without it the shortfall is permanent and the honest entry is the label, not a guess.

---

## 4. Complete mechanism and hypothesis mapping

### 4.1 The six retained cells

"Instrument" is the traded pair. "Independently establishes a finding" means: if this cell alone passed and nothing else did, would the mechanism be established? The mechanism IDs are the register's, assigned here for the first time and stable from now on.

| Cell | Hypothesis in one line | Instrument | Mechanism | Shares its mechanism with | Independently establishes a finding? |
|---|---|---|---|---|---|
| N101 | A US-minus-German equity return differential predicts EURUSD up the next session (uncovered equity parity sign) | EURUSD | **M1** uncovered equity parity | Nothing. It is the only UEP cell after N102 moved out. | **Yes**, for M1, within four stated limits (section 4.4) that cap what a pass can mean |
| N102 | US equity strength predicts a high-beta currency up (risk appetite) | AUDUSD | **M2** risk appetite | N103. Also shares its instrument with N105 | **No.** It is one of two instruments of M2, so a pass on it alone cannot establish M2. And because it shares AUDUSD with N105, a pass cannot be separated from commodity transmission |
| N103 | US equity strength predicts the funding currency down, so USDJPY up (risk appetite, opposite dollar leg) | USDJPY | **M2** risk appetite | N102 | **No.** Second instrument of M2, and the two legs are positively correlated because both are risk-on expressions |
| N104 | The oil price predicts the Canadian dollar up (terms of trade) | USDCAD | **M3** terms of trade | Nothing by mechanism. Shares a short-dollar exposure with M1, M2 and M4 | **Yes**, for M3, with the short WTI panel (training 2012 to 2015) recorded on the row |
| N105 | The gold price predicts the Australian dollar up (commodity currency) | AUDUSD | **M4** commodity currency | Nothing by mechanism. Shares its instrument with N102 | **Yes**, for M4, provided N102's result is read first, because on a shared instrument the two signals cannot be separated otherwise |
| N501 | The daily direction sets the side, a pullback to the 60-minute mean times the entry (multi-timeframe direction with entry timing) | EURUSD, GBPUSD, USDJPY, AUDUSD | **M5** multi-timeframe direction with entry timing | Nothing by mechanism. Shares instruments with N101 (EURUSD), N102 and N105 (AUDUSD), N103 (USDJPY) | **No.** It is a technical mechanism whose nearest tested forms are in the record (T725, T704, T724), its power is marginal at best (section 4.3), and its exit carries an unfixed look-ahead |

### 4.2 Six cells, five mechanisms, two economically distinct blocks

The earlier statement was "six cells, four mechanisms, at most two findings, because five of the six cells are two mechanisms". Two things were wrong with it. The four-mechanism count covered only the N1 family and left N501 with no mechanism, which is why the arithmetic did not close. And "at most two findings" was a number with no derivation attached.

The correct count: **six cells, five mechanisms (M1 to M5), and two economically distinct blocks.**

The reason the block count is lower than the mechanism count is visible in the dollar legs, and it is the most important single fact in this section. Four of the five mechanisms are the same directional bet on a correlated set of signals:

| Cell | Signal | Position in dollar terms |
|---|---|---|
| N101 | US minus German equity return | short USD against EUR |
| N102 | US equity return | short USD against AUD |
| N104 | Oil return | short USD against CAD |
| N105 | Gold return | short USD against AUD |
| N103 | US equity return | long USD against JPY, that is long USDJPY |

So a clean sweep of N101 to N105 is closer to **one finding with four instruments** than to four findings. The signals differ, and that is worth something, but the equity differential, the equity return, oil and gold all load on the same global risk-on factor. Four of the five cells trade against the dollar, and the fifth trades against the yen, which is the same risk-on expression taken from the funding side. If all five pass together the most likely explanation is one factor, not five mechanisms.

N501 is the only retained cell outside that block. It is a technical, two-sided, price-based mechanism on four pairs, and it is the only cell whose pass would say something the risk-on block does not already say.

That is the derivation behind the number two: **at most two economically distinct findings, the risk-on block as one and M5 as the other, from five mechanism-level results across six cells.** The earlier "two" was the right number for the wrong reason, and the difference matters, because the wrong reason would have let a reader think the risk-appetite pair was the only duplication.

One consequence for the pass criteria, which is not a change to any verdict: a result should be reported by mechanism and not by cell. Reporting "five of six cells passed" for the risk-on block would describe one finding five times.

### 4.3 Where N501 belongs, economically and statistically

**Economically** it is family N5, multi-timeframe direction with entry timing: the higher timeframe sets the side, the lower one times the entry. The signal is the daily close against its 50-day mean; the entry is the first 60-minute close back to the 20-period 60-minute mean; the exit is the daily close on the day the direction flips, or a stop at 1.5 ATR60, with no target.

That is trend continuation with an execution rule attached, not cross-market transmission. It has no economic transmission channel in the way M1 to M4 do; its claim is that entering a trend on a pullback rather than on the break improves the price enough to matter. So it is a mechanism of its own, M5, and it is the weakest of the five on prior evidence: the nearest tested form, T725, dies as a stop-out machine with a median trade of -1R, T704 shows a two-session 2 ATR move continuing on all six instruments (so continuation itself has been found, in a different form), and T724 shows the gross edge is flat across bar sizes, which is the finding that makes an entry-timing rule unlikely to carry the difference. Its stated rationale in the universe document is that it is the form T723 records as untested, and that is the whole of its case: it is untested, not unpromising.

**Statistically** it is the marginal cell, and the two window designs split it:

| | Design A, 2013-2015 | Design B, 2016-2025 |
|---|---|---|
| Observations | 360 | 1,200 |
| Edge ratio needed | 0.167 | 0.097 |
| Plausible edge ratio | 0.09 to 0.14 | 0.09 to 0.14 |
| Verdict | **Fails** | **Marginal** |

Three further points on its statistics. Its four instruments overlap four of the other five cells, so its errors are correlated with theirs and it adds less independent information than a sixth cell usually would. It needs an exit-timestamp fix before registration: the exit at the daily close on the day the direction flips is the same close that produced the flip, which is the contemporaneous-timestamp defect, and the fix is to exit at the first 1-minute bar of the next London session, matching the entry rule. And its declared instrument set of four pairs, with about 100 to 120 entries a year pooled, is the only reason it is close to viable at all; on a single pair it would not be.

So N501 is a fifth mechanism, not a sixth independent test. It cannot independently establish a finding under either design, and it is runnable only under Design B, which the current reservation removes.

### 4.4 What caps N101, and therefore M1

Four limits survive the repairs and cannot be fixed with the data on disk, so they belong on the cell rather than in a caveat:

1. **Country coverage.** DAX is a German index, not a euro-area index. The domestic leg excludes France, Italy, Spain and the Netherlands.
2. **Constituent bias, running against the test.** DAX constituents earn most of their revenue outside Germany, so a weak euro raises their reported earnings and the index responds to the variable being predicted. A positive result is consistent with the hedging-flow story and also with a mechanical index-versus-currency relationship, and the cell cannot separate them.
3. **Price index against total return.** The dividend differential is absent, and it is part of the expected-return differential the theory is about.
4. **Numeraire.** Both legs are in local currency, so the test is of the local-currency differential. That is defensible and must be stated.

The two severe defects were fixed before registration and are not limits: the 4.5-hour timing mismatch between the German close and the US close, and the 11-hour gap between signal and entry. Both are corrected by taking both legs at 21:00 London and entering at the signal close.

### 4.5 The family size this implies

If the cycle closes at six cells, M_max is 6 and the threshold is 2.394. If N501 is dropped because Design B is unavailable, M_max is 5 and the threshold is 2.576. Either is a valid declared family and both are small. The family must be declared at registration with the cell IDs listed, and the declaration is what makes the guarantee real. The declaration is blocker 11 in section 8, because it depends on the window ruling.

---

## 5. Status of the five unclosed families

Rebuilt as status, not as a recommendation. The register's `family_id` is assigned at registration and is not invented here, so each family is identified by its ledger rows. Every power figure is the edge ratio a cell must reach to clear the bar in force, 4.3283 divided by the square root of the observations per cell, against the 0.08 to 0.14 this programme has actually measured. Nothing below has been run.

### 5.1 The five, one table

| Family | Ledger rows and spec | Current status | What remains unresolved | Evidence needed for closure | Closure needs |
|---|---|---|---|---|---|
| **Turtle** | T001 to T016, 16 rows. S1: 20-day entry, 10-day exit, 2N stop, skip after a winner, 8 instruments. S2: 55-day entry, 20-day exit, 2N stop, 8 instruments. No free parameters. | 16 rows `preregistered`, never closed. Tranche 1 on 8 Dec ran 5 cells of each spec: S1 -0.228R, t -3.88; S2 +0.032R, t 0.29. Predecessor found System 2 out of sample dead: 1,315 trades, -0.148R, t -5.03. | The registration is 8 instruments a family and the tranche ran 5, so 10 of the 16 registered cells were run and 6 were not. Whether the closure cites the tranche, the predecessor, or both. | A closure row citing the tranche result and the predecessor result, plus a decision on the 5 against 8 gap. | **Documentary only.** Power rules out a run: S1 needs 0.456 and S2 needs 0.668 on 90 and 42 observations a cell. |
| **Session blocks** | T041 to T052, 12 rows. S5: published GMT 4-hour blocks, long USD 08-12 against EUR, CHF and DEM, short USD 12-16 against CHF, DEM and JPY, and 16-20 against EUR, with long-only, short-only and combined legs. S6: the combined leg restricted to Monday and Thursday. | 12 rows `preregistered`, never run. | DEM has not traded since 2002 and is in the published pair set. Substituting EUR is a specification change to document and count, not a silent fix. | His decision on DEM: substitute EUR, drop the leg, or drop the family. Then a pre-registration of the amended specification and the run. | **A new test**, 12 cells. The only unclosed family that can clear the bar: 0.062 needed on an estimated 4,852 observations a cell. |
| **Month-end** | T061 to T064, 4 rows. S9: position into the 16:00 London fix on the last business day, exit after the fix. Equity-direction variant recorded as blocked for want of equity history. | 4 rows `preregistered`, never run. Equity variant `blocked`. Predecessor found month-end dollar flows dead. | Whether the four FX cells are run or the family is closed by record. The equity variant stays blocked either way. | A closure row citing the predecessor finding, and his instruction if he wants the four cells run. | **Documentary**, or a new test of 4 cells if he prefers. Power rules out a run: 0.273 needed on 252 observations a cell. |
| **Volatility scaling** | T065 and T066, 2 rows. S10: scale exposure by c divided by previous-month realised variance, with c set so unconditional volatility matches the unscaled book. | 2 rows `preregistered`, never run. | No pre-registration exists for the paired overlay test: the pairing rule (same trade days as the unscaled book), the R series definition, and the estimator of realised variance are all unstated. | A pre-registration of the paired overlay, then the run. | **A new test**, 2 cells. Cheapest real test in the programme: 0.061 needed on 5,046 trade days. |
| **Carry** | T067 to T070, 4 rows. S14b: rank on the 3-month rate differential, long the top third and short the bottom third, monthly, equal weight within leg, k = n/3, k = 3, k = 1, and a flat-cost sensitivity. 327 months, July 1999 to October 2026. | 4 rows `preregistered`, never run. | Conflicts with his standing instruction that carry is off mission and is not to be built. The predecessor also found cable carry real gross and worthless net. | His decision: close by record, or lift the standing instruction. If closed by record, the closure row cites the instruction and the predecessor finding. | **Documentary**, or a new test of 4 cells if the instruction is lifted. Power rules out a run: 0.239 needed at monthly frequency. |

### 5.2 Two facts that change how the five read

Turtle and month-end were already found dead by the predecessor on overlapping specifications. Closing them is bookkeeping, not research, and their closure rows should say so, so that a later reader does not think a fresh family was killed on one tranche.

Session blocks and volatility scaling are the only two of the five where a test could still change the answer, and both need something before they can run: a DEM decision for one, a pre-registration for the other.

None of the five can be closed today without a decision from him. Three decisions are outstanding: DEM, carry, and the Turtle 5 against 8 instrument gap. Each is a decision and not a piece of research, and all three are blockers 5, 6 and 7 in section 8.

---

## 6. The two defective constructions

The hypotheses are preserved in both. The defects are separated into implementation defects, which are the builder failing to do what the pre-registration said, and specification changes, which are a different experiment and must be counted as such. Neither construction is run here.

### 6.1 Opening-range V1 execution engine

**Hypothesis, preserved:** a 50 percent partial exit at 2R on the frozen opening-range rule, with the corrected clock. That is spec S40 V1, recorded at T489 and T506.

**Two different defects, and they need different work.**

| Defect | Type | Evidence |
|---|---|---|
| The T506 engine was withdrawn for look-ahead and retired, not repaired | Implementation defect | T506 `blocked`: the engine is withdrawn for look-ahead and retired |
| The T409 V1 number cannot be reproduced from the specification that is supposed to have produced it | **Record defect**, not an implementation defect | T409 reports +0.117R paired, t 5.37, on 1,866 development trades. Neither stated reading reproduces it: -0.0063R at t -0.88 with the stop unchanged, and -0.0092R at t -1.09 with the stop moved to breakeven (T489). |

The second one is the sharp blocker, and its consequence is simple: the row carries a detail it does not state, so an engine built now would be fitted to a number whose specification is unknown. That is why no engine is built yet.

**Repair plan, documentary, in this order:**

1. Read T409's own inputs: the run file, the instrument set, the trade count, the code as it stood, and the row's note.
2. Enumerate the candidate missing details, each testable against the arithmetic rather than guessed: how the partial is accounted in R (marked at 2R on the favourable excursion, at the bar close, or at the exit price); whether R is measured from entry or from the initial stop; whether the paired difference is per trade, per day or per cell; whether the 1,866 development trades are the nine USDJPY cells or a different set; the cost treatment; whether the remainder runs to the time exit or trails; and which clock correction was applied.
3. If one reading reproduces +0.117R at t 5.37 on 1,866 trades, restate the specification in the register's structured fields, hash it, and register the engine as a new experiment with its cells.
4. If no reading reproduces it, declare the T409 number unreproducible and withdraw it in the register (status `withdrawn`, which stays in the count), and register the construction as a new experiment with a specification written from scratch and a pass criterion declared before the run.
5. No engine is built before step 3 or step 4 is complete.

**Specification changes required:** none to the hypothesis. The clock correction is already part of V1.

**Cells and power:** 9 cells (the nine USDJPY cells) or 126 (the full grid). 4,000 observations a cell needs an edge ratio of 0.068, so it can clear the bar. It is viable, and it is blocked on record work, not on power.

### 6.2 VWAP deviation at its registered specification

**Hypothesis, preserved:** price deviates from the session's time-weighted average and returns to it. Entry on the first bar closing beyond k z-units, exits at the average, at 1R, or at 16:00.

**Implementation defects, both in T614:**

| Defect | Type | Consequence |
|---|---|---|
| The builder hard-coded k at 3.0 | Implementation defect | The four registered threshold cells (1.5, 2.0, 2.5, 3.0) were one cell. Three of the four registered cells were never run, and T614's result is a result for k = 3.0 only |
| A 1-pip minimum risk floor | Implementation defect | It inflated the R denominator on the tightest trades and broke the R series, so the reported R means are not comparable across trades |

**Specification change, kept separate:** the v2 stop at the session extreme is a change to the hypothesis's exit, not a repair of it. It is also degenerate on its own numbers: T615 reports 13 cells above a 95 percent win rate, which is what a stop placed at the session extreme produces. It stays a separate experiment and must not be merged into the registered specification.

**Repair plan, documentary, in this order:**

1. Implement `prereg_vwap.md` as written: 5-minute bars inside 08:00 to 16:00 London, time-weighted average from 08:00, z on a 12-bar scale, first bar above k for k in 1.5, 2.0, 2.5 and 3.0, stop at the entry bar's extreme on the deviation side, exits at the average, at 1R and at 16:00, three pairs by three exits by four thresholds by two arms, 72 cells.
2. Register the four k values as four cells. This is the whole of defect one.
3. Define the risk unit without a floor: R from the entry-bar extreme distance, with a stated rule for the case where that distance is smaller than the spread (the trade is excluded and recorded as an excluded observation, not silently kept at a one-pip floor).
4. Keep the v2 session-extreme arm out of the registered specification and register it, if at all, as its own experiment with its own cells.

**Cells and power:** 72 cells. 510 observations a cell needs an edge ratio of 0.192 against a measured 0.08 to 0.14, so it cannot clear the bar this cycle, and 72 cells would move the threshold from 4.3283 to 4.3314 for a verdict that is predetermined by power.

**Verdict:** VWAP at its registered specification is the first actual test of the hypothesis, not a rebuild. It should be registered as `registered`, not run, and left until a window with adequate power exists. Spending 72 cells to return "not enough evidence" is a cost with no information attached.

---

## 7. Final power assessment and execution order, without running anything

### 7.1 The rule behind every number below

A cell clears a one-sided 5 percent bar corrected for M tests when its t-statistic reaches t = norm_ppf(1 - 0.05/M), and in edge-ratio terms (mean over standard deviation per observation) when it reaches t divided by the square root of n.

| M | Threshold t |
|---|---|
| 5 | 2.576 |
| 6 | 2.394 |
| 13 | 2.665 |
| 67 | 3.176 |
| 122 | 3.346 |
| 1,726 | 4.021 |
| 2,127 | 4.070 |
| 2,785 | 4.132 |
| 6,654 | 4.3283 |

The last four rows are the count bases: the prose basis, the file-only basis, the undeduplicated file basis, and the documented total. The bar the programme actually applied is the last one.

### 7.2 Power for the five families and the two constructions

Two bar columns, because the bar is an open decision: the historical bar of 4.3283, and the bar a closed family of six would carry, 2.394. Nothing changes a "cannot" into a "can" except session blocks, volatility scaling and the ORB rebuild, and those are "can" on either bar.

| Item | Observations a cell | Source of n | Edge ratio needed at 4.3283 | At 2.394 | Verdict |
|---|---|---|---|---|---|
| Turtle S1 | 90 | measured, tranche 1: 449 trades over 5 cells | 0.456 | 0.252 | Cannot. Would need 1,873 to 2,927 trades a cell |
| Turtle S2 | 42 | measured, tranche 1: 211 over 5 | 0.668 | 0.369 | Cannot |
| Month-end | 252 | estimated from the spec: 12 a year over 21 years | 0.273 | 0.151 | Cannot |
| Carry | 327 | documented in T067: 327 months | 0.239 | 0.132 | Cannot at monthly frequency |
| VWAP | 510 | measured: T614 reports 4,593 trades across 9 pair-exit cells | 0.192 | 0.106 | Cannot |
| Session blocks | ~4,852 | estimated from the spec: one trade per block per day | 0.062 | 0.034 | **Can** |
| Volatility scaling | 5,046 | the book's trade days, paired overlay | 0.061 | 0.034 | **Can** |
| ORB V1 rebuild | 4,000 | measured: 35,994 trades over the nine USDJPY cells | 0.068 | 0.038 | **Can** |

Two caveats stated rather than buried. The session-block figure is an estimate from the specification, not a measurement, because the family has never been run. And "cannot" means cannot clear a 4.33 bar in this cycle at the edge ratios this project has actually produced; it is not a statement that the mechanism is false.

### 7.3 Power for the six retained new cells

Both designs, with the bars each one implies. The closed-family column is what the same cells would need if the window question disappeared and the family were simply declared.

| Cell | n, Design A (2013-2015) | Needed, A (3.176) | n, Design B (2016-2025) | Needed, B (3.346) | Needed at 2.394 on A n / B n | Plausible edge ratio | Verdict |
|---|---|---|---|---|---|---|---|
| N101 EURUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N102 AUDUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N103 USDJPY | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N104 USDCAD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N105 AUDUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N501 four pairs | 360 | 0.167 | 1,200 | 0.097 | 0.126 / 0.069 | 0.09 to 0.14 | Fails on A, marginal on B |

The seven removed cells are not in this table. They fail on both designs by a factor of four to seven, so their removal does not depend on the window decision, and that is the part of the audit that needs no authorisation.

For completeness, and because one figure in the earlier audit was mislabelled: N201 to N203 need an edge ratio of 0.276 at the closed-family bar on 75 observations (0.151 on the 250 of Design B), 0.367 at Design A and 0.212 at Design B, against a best measured breakout edge ratio of about 0.05. N301 and N302 need 0.309 at the closed-family bar on 60 (0.169 on 200), 0.410 at Design A and 0.237 at Design B. N401 needs 0.258 on 86 (0.141 on 288), 0.342 at Design A and 0.197 at Design B. N402 needs 0.192 on 156 (0.105 on 520), 0.254 at Design A and 0.147 at Design B. The verdicts stand on every bar.

### 7.4 What the reservation means for whether anything is runnable

This is the consequence he asked to have put in front of him rather than decided for him.

The record shows no unread window on disk. 2005 to 2012 was training for the early families, 2013 to 2015 was training for the later ones and contains the fitted 0.9074 cut and the gate, and 2016 to 2025 was the validation set read at least 116 times. Under the reservation, 2016-2025 is out. That leaves 2013-2015, which is not reserved but is not clean: 61 ledger rows used a training window of 2005-2014 or 2005-2015, which contains it.

So the position is:

- **On 2013-2015 (Design A):** five cells are borderline at 0.116 against a plausible 0.09 to 0.14, and N501 fails. A pass would be a re-read of a window that was training data for the families that came after it.
- **On 2016-2025 (Design B):** five cells are viable at 0.067 and N501 is marginal at 0.097, but the window is reserved and using it needs his permission, and even then a pass is a re-read, not a confirmation.
- **Under the reservation as it stands:** no retained cell is runnable to a decisive verdict. The honest output of this cycle is the register, the closures and the two repair plans, not a finding.

Three routes, and the choice is his:

| Route | What it costs | What it buys | What it cannot be called |
|---|---|---|---|
| A. Permit a counted re-read of 2016-2025 | M = 6 + 116 = 122, threshold 3.346, and the correction carries the 116 prior reads | Five viable cells and one marginal. The only route to a testable claim this cycle | Out of sample. It is a re-read with a price |
| B. Keep the reservation | Nothing runs | A complete, honest record and no finding | A completed programme |
| C. Supply a genuinely unread window: a new instrument, a longer history, or data neither programme has computed on | A data dependency he has not authorised | The only route to an out-of-sample claim | Nothing: this one can be called a test |

Route A is the only one that produces a claim this cycle, and it is defensible provided the correction carries the 116 reads and the result is never described as out of sample. Route C is the only one that produces a confirmation. B is what the current instruction implies. The audit does not choose between them; it records that the instruction, as written, rules out the only design with adequate power for the cells that exist.

### 7.5 Execution order, with nothing run

Documentary work first, and every step listed with its prerequisite. The count and bar columns show what each step would do to the threshold if it were later run.

| Step | Action | Prerequisite | Cells added | Count after | Bar after |
|---|---|---|---|---|---|
| 1 | Freeze the register schema, including the historical exception, and import the historical block in its three classes | Blockers 2 and 3 | 0 | 6,654 | 4.3283 |
| 2 | Resolve T409: reproduce the V1 number from a stated specification, or withdraw it | Blocker 4 | 0 | 6,654 | 4.3283 |
| 3 | Close Turtle, month-end and carry by record, with closure rows citing existing evidence | Blockers 6 and 7 | 0 | 6,654 | 4.3283 |
| 4 | Pre-register the volatility scaling paired overlay, then run it if authorised | A pre-registration, and authorisation | 2 | 6,656 | 4.3283 |
| 5 | Decide DEM, pre-register the amended session-block specification, then run it if authorised | Blocker 5, and authorisation | 12 | 6,668 | 4.3287 |
| 6 | Register VWAP at its registered specification as `registered`, not run | Nothing further | 0 now, 72 if ever run | 6,668 | 4.3287 |
| 7 | Declare the closed family for the new cells, by cell ID | Blocker 1, the window ruling | 0 | 6,668 | 4.3287 |
| 8 | Run the three re-tests R901 to R903 as corrections before any new cell | Authorisation; they are corrections, not confirmations | 3 | 6,671 | 4.3288 |

Order is by information per cell. Steps 1 to 3 cost nothing and settle the record. Step 4 is two cells with the best sample in the programme. Step 5 is the only unclosed family that can clear the bar. Steps 6 and 7 are registration, not spending. Step 8 comes before the new cells because a corrected ORB engine changes the benchmark the compression cells would be judged against.

If he instead means run everything to its registration, the addition is 24 more cells (Turtle 16, month-end 4, carry 4), which takes the count to 6,695 and the bar to 4.3296, and none of those 24 cells can return anything but "not enough evidence".

---

## 8. Every remaining blocker, and what would clear it

| # | Blocker | Type | What it blocks | What clears it |
|---|---|---|---|---|
| 1 | What RESERVED means: no further inspection at all, or no inspection that is not counted | His decision | Every retained cell. It decides between M = 6 with threshold 2.394, M = 122 with 3.346, and no run at all | One sentence from him: the window is closed, or a counted re-read is permitted |
| 2 | The inherited block: 4,540 cannot be a subset of 3,881, and 4,540 also exceeds 4,527 | Documentary evidence | The register's residual record and any claim about what the block contains | The four running totals (1,231; 5,771; 6,214; 6,654) re-read against the rows that produced them, or the block restated as unquantified |
| 3 | Whether the historical block may be an exception to the cell-level schema | His decision | Freezing the register | His acceptance of section 3, or an instruction to attempt item-by-item reconstruction, which the record says will fail |
| 4 | T409's V1 number has no reproducible specification | Documentary evidence | The ORB V1 engine, and any compression cell that uses the ORB edge ratio as its benchmark | T409's run file and inputs, or withdrawal of the number (section 6.1, steps 1 to 4) |
| 5 | DEM in the session-block pair set | His decision | The only unclosed family that can clear the bar | Substitute EUR, drop the leg, or drop the family, and count the change |
| 6 | Carry is off mission by his standing instruction | His decision | Carry's closure or its run | Close by record, or lift the instruction |
| 7 | Turtle's registration is 8 instruments a family and the tranche ran 5 | His decision | Turtle's closure row | Close on the 5, or run the remaining 3 a family, which cannot clear the bar either way |
| 8 | N102's restatement as a risk-appetite cell on AUDUSD, and the ASX 200 option that would restore the UEP differential | His decision | M1's cell count and M2's instrument count | Ratify the restatement, or authorise the ASX 200 series as a new data dependency |
| 9 | N501's mechanism assignment (M5) and whether it enters M_max | His decision, with a stated default | The family size: 5 or 6 | Confirm M5 as a fifth mechanism and include or exclude N501 from the declared family |
| 10 | N601 is blocked: no event calendar and no consensus forecast series on disk | Data dependency | Family N6 entirely | A dated high-impact calendar with consensus and actual, from a citable source, for the window under test |
| 11 | The bar to declare for the next cycle: closed family 2.394 at M_max 6, counted re-read 3.346 at M = 122, or the historical 4.3283 | His decision | The declared family and every threshold in it | His choice, recorded in the register with its basis |
| 12 | N104's WTI panel starts in 2012, so its training window is 2012 to 2015 | Recorded limit, not a blocker | Nothing, if the short panel is stated on the row | A longer WTI history, which is a data dependency, or acceptance of the short training window |
| 13 | N101's four surviving limits (German rather than euro-area coverage, constituent bias, price against total return, local-currency numeraire) | Recorded limits | What a pass on M1 can be said to mean | A euro-area total-return index on a synchronised close, which is a data dependency |
| 14 | Whether the three re-tests R901 to R903 are authorised as corrections | His decision | Step 8 of the execution order | Authorisation, with the record stating they are corrections and not out-of-sample confirmations |

### What this document establishes, and what it does not

It establishes the corrected arithmetic, the corrected mechanism mapping, the register design that does not pretend to hold 6,654 records, a per-family status for the five unclosed families, two repair plans that separate implementation from specification, and a power assessment on both window designs.

It does not establish a single result, because nothing was run. It does not close any family, because three of the five need his decisions. It does not recover the missing cells, and it does not make the historical verdicts valid. It does not choose the window, the bar, or the family size, because those are his.

The one sentence: the programme examined at least 6,654 trials under a bar that was not a valid familywise correction, the count cannot be reconstructed beyond 2,773 cells, and no cell in the retained set is runnable to a decisive verdict under the current reservation.

