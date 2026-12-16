# Nine-document research package, round seven

**GATE STATUS: GATE A NOT APPROVED. GATE B NOT APPROVED. GATE C NOT APPROVED. SECTION 8 NOT CLEARED. RESEARCH FREEZE MAINTAINED.** Nothing in this revision approves a gate, implies that a proposal has been implemented or validated, or suggests that research can resume.

**NO RESEARCH COMPUTATION WAS PERFORMED IN PRODUCING THIS REVISION.** No backtest, no strategy simulation, no performance calculation or recalculation, no signal census, no frequency estimate, no parameter search, no matched-null or date-shift randomisation, no bootstrap, no max-statistic calibration, no coverage verification, no null simulation, no new price-data inspection, and no recalculation of any historical verdict or threshold.

The arithmetic that was performed, stated exactly: counting configurations from declared grids; reconstructing the published thresholds from the formula already recorded; and one documentary approximation, the first-order Cornish-Fisher comparison used to show that a Student-t quantile exceeds a normal one by roughly (z^3 + z)/(4v). That last is an analytic approximation applied to a critical value already in the record, not a computed quantile, and it is labelled as an approximation wherever it appears. Nothing else was calculated.

**Historical results are preserved.** Every figure from the seven families, the 56 shapes, the Donchian baseline and the runs described at the time as out-of-sample stands as published. Where an old label is retained it is marked as a historical label, and 7.3 governs what such a label may be taken to mean. Where a claim is withdrawn, the withdrawal is stated and the original is named; nothing is deleted.

## Evidence labels

V, verified from a surviving artefact. R, repeated from existing records and not independently verified. A, assumption made by this programme. M, missing evidence. P, proposed procedure, not implemented. O, owner decision.

## What round seven changes

Round seven is targeted. It does not rewrite the package. It corrects five contradictions that round six left in operative text, and it rebuilds the consistency matrix from the sentences themselves rather than from the change log.

First, section 7.5 still asserted that H4 declares positive effects for shallow and short pullbacks and negative effects for deep and long ones, after section 5 had narrowed the register to the positive half and recorded the deep-and-long reversal as untested and unregistered. Section 7.5 is corrected, and the justification it gave for the uniform two-sided allocation, which rested on that withdrawn claim, is withdrawn and replaced with reasons that do not depend on any hypothesis's direction.

Second, the nominal Bonferroni reference of 3.052 was still presented as the threshold applying to every hypothesis run, in 7.8 as well as in 7.5, while 7.6 proposes a calibrated threshold that does not exist. The nominal reference and the operative calibrated threshold are now separated at every location, and nothing asserts that they are equal.

Third, the ledger at 9.3 recorded one endpoint of a two-sided decision. It now records both endpoints, and states that one endpoint is not a complete record of a two-sided test.

Fourth, the additional instruments were still called unseen in places where the word could be read as independent confirmation. Every occurrence is now qualified against 7.3, without deleting the historical description.

Fifth, the consistency matrix is rebuilt from operative sentences. Every location is named, the operative rule is reproduced, and agreement is marked only after the sentence is checked.

Round six's corrections are unchanged and remain in the record, retained in full as the round-six change log below. They were: section 2 item 24's held-out claim removed and the document swept for held-out, untouched, unseen, independent confirmation and out-of-sample with a four-way distinction stated once in 7.3; the obsolete trade-level procedure removed from 7.4 and the steps renumbered; the unsatisfiable candidate-day condition documented with three replacement rules and the choice recorded as O1; the rejection region changed from upper-tail to the central 95 percent interval; and H4's register narrowed to what its definition tests, with the deep-and-long reversal recorded as untested rather than deleted.

---

# Next-stage research programme

Nine documents in the order he specified, complete and merged. Sections 1 to 7 and 9 were written by the agent that holds the research engine, the result files and the preregistration record; section 8 was written by the agent that holds the verified FundingPips terms and is merged in at its place. No experiment was run in producing this file.

Status of the evidence behind it: every number quoted comes from the result files and the preregistration record (CLEAN_SWEEP_PREREG.md, sections 1 to 36), the family table (FAMILY_TABLE_v2.md), the strategy register (STRATEGY_REGISTER.md) and the raw result files under results/ and sr/. Where something is our own assertion rather than a checked artefact, this document says so in the same sentence.

---

## 0. Approval gates and dependencies between the nine documents

This section exists because the nine documents are not independent. Three of them are decision points, and nothing downstream of a gate is binding until that gate is passed. Approval means his explicit word on that gate; a document being written, sent or read is not approval.

### Gate A, the audit set: documents 1, 2 and 3

Document 1 is the audit of the existing programme, document 2 the missing-evidence and reproducibility checklist, document 3 the coverage and duplicate matrix.

**Gate A must be approved before any hypothesis is written into a specification.** The reason is that document 3 defines what counts as already tested, and a hypothesis specified before the coverage matrix is agreed can silently repeat an experiment that is already in the record. Document 2 lists what cannot currently be reproduced, and a next programme that inherits an unreproducible engine inherits the defect.

If Gate A is not approved, the programme does not proceed to specification. It returns to the audit with the reviewer's objections.

### Gate B, the specification set: documents 4, 5 and 6

Document 4 is the research specification, document 5 the prioritised hypothesis register, document 6 the exact mechanical definitions.

**Gate B must be approved before the statistical protocol is fixed**, because the protocol's threshold is a function of each hypothesis's declared frequency and parameter grid, and those live in documents 5 and 6. Fixing a protocol against an unfixed grid is how a threshold becomes a moving target.

Document 5 depends on document 3: a hypothesis enters the register only after its duplicate-screen result is recorded against the matrix. Document 6 depends on document 5: no hypothesis is given a mechanical definition until it is in the register, ranked, with a declared direction.

### Gate C, the protocol: document 7

**Gate C must be approved before any experiment is run.** It is the only gate that authorises computation. It fixes the discovery, validation and holdout split, the nulls, the multiple-testing correction, the dependence treatment, the bar, and the stopping rules.

Document 7 depends on documents 4 and 6. Document 4 supplies the governing constraint, which is 13R divided by executable trades in 60 calendar days, and equals 0.325R only at exactly 40, and document 6 supplies the grids the multiple-testing count is computed from.

**No backtesting of any kind begins until Gates A, B and C are all approved.** That is his instruction and it is recorded here as a condition of the programme rather than a preference.

### Documents 8 and 9, which do not gate the research but bind its output

Document 8 is the FundingPips challenge simulation specification. It can be reviewed at any time because it is a specification of the firm's rules and of an engine, not a research design. It becomes binding at the point any pass probability is quoted: a pass probability computed under different assumptions from document 8 is not a result of this programme.

Document 9 is the experiment ledger. **It must exist before the first experiment is recorded**, not after. A run with no ledger row is not evidence, and the ledger is the only defence against the failure this programme has already suffered twice, which is a rule quietly changing after a result was seen.

### The dependency chain, in one line each

- 3 depends on the register and the preregistration record.
- 5 depends on 3.
- 6 depends on 5.
- 4 depends on 1 and 2, and governs 7.
- 7 depends on 4 and 6, and gates all computation.
- 8 depends on the verified firm terms, and on 7 for the trade stream it will simulate.
- 9 depends on 6 and 7, and gates the recording of every result.

### What happens at each gate

At each gate the reviewer either approves, approves with named conditions, or rejects with reasons. An approval with conditions is recorded in the ledger against the affected document. A rejection returns the document to its author with the reason attached; it does not reopen an approved upstream document without a stated reason, because re-opening the coverage matrix after a hypothesis has been specified is how a duplicate gets through.

---

## 1. Existing programme audit

### 1.1 What was actually built

Seven strategy families and 56 of his own mechanical definitions, on H4 and M30 bars, run through one engine with two independent implementations per rule.

| item | what it was |
|---|---|
| families | F1 candlesticks, F2 levels, F3 structure (BOS/CHoCH), F4 order blocks, F5 geometry, F6 opening range, F7 failed breakout |
| his shapes | 33 to 46 support and resistance, 47 to 62 breakout and consolidation, 63 to 101 liquidity, FVG, SMC and session |
| baseline | Donchian k=10, 1.5 ATR stop, 2.0 ATR target, published parameters, never tuned |
| cells | 2,103 family cells in the sparse grid, 343 dense cells on five survivors, 60 baseline configurations, 31 of his shapes in the third block |
| instruments | five discovery instruments (EURUSD, GBPUSD, USDJPY, XAUUSD, NSXUSD); eight additional instruments historically designated unseen (SPXUSD, GRXEUR, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY), of which seven are usable because GRXEUR is excluded. The word unseen here is historical; 7.3 defines what it does and does not mean |
| timeframes | H4 for levels, structure, geometry, order blocks, failed breakout and every one of his shapes; M30 for the opening-range family |

### 1.2 Exact definitions

Every family rule is written as code in f1_a.py to f7_b.py with a parallel second implementation in the same file pair. Every one of his shapes is in sr/spec.py, sr/sr_a.py, sr/sr_b.py, sr/sr_a2.py, sr/sr_b2.py, sr/sr_a3.py and sr/sr_b3.py. The prose definition of each family is in CLEAN_SWEEP_PREREG.md at the section named in the family table, and of each shape in STRATEGY_REGISTER.md.

A definition is only as good as its weakest parameter. Every parameter grid was declared in the prereg before the run: zone tolerance 0.1, 0.25, 0.5 ATR; retest window 3, 6, 12 bars; consecutive count 2, 3, 4; impulse 1.5, 2.0, 3.0 ATR; regression window 20, 50, 100 bars; N-bar 10, 20, 40. The cell is the median configuration, not the best.

### 1.3 Data vendors and quality checks

Source: HistData.com, one-minute bar quotes, downloaded as annual zips, converted to London time, resampled to H4 and M30 with the open taken from the first minute and the close from the last.

Checks performed: duplicate timestamps removed, empty bars dropped, index sorted, per-instrument first and last bar recorded. Effective starts: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010, so 208 H4 bars exist in 2010 rather than a full year; gold before March 2009 is not available at this vendor at all, which is why the gold level cell could not be tested on the pre-2010 period.

A vendor defect was found and is recorded: the GRXEUR file contains a scale break on 15 June 2020, moving from 3065 to 16429 in one bar, a 1.37 log jump. Every GRXEUR figure in the third block and in the Donchian run on the additional instruments is that break. GRXEUR is excluded from every pooled figure in this programme. It is named here because the same defect could exist undetected in another instrument, and one check that would catch it is a maximum single-bar log return per instrument, which we did not run on the other twelve.

### 1.3a Instrument-level data integrity, both known defects

Two instrument-level defects are known, and both are stated here with what they do and do not invalidate.

**GRXEUR scale break.** The GRXEUR file moves from 3065 to 16429 between consecutive H4 bars on 15 June 2020, a single-bar log return of 1.37. The cause is a contract or index-level change in the vendor series, not a market move. What it invalidates: every GRXEUR figure produced before the defect was found, including the Donchian long artefact at +1.05R on 519 trades and the range-breakout and channel figures in the third block. All are withdrawn. What it does not invalidate: any pooled figure from which GRXEUR is excluded, because every pooled number in this document already excludes it. What remains open: the same defect could exist undetected in another instrument. The check that would catch it is the maximum single-bar log return per instrument, which has been run on GRXEUR only, and only after the artefact appeared.

**2023 session-specific thinning.** Evidence label: R. What exists is a report repeated from another agent and nothing more: no saved integrity report, no vendor file identifier or hash, no recorded build, and no per-count source. Three different things are distinguished here and only the first exists. A report repeated from another agent is what this document holds. A saved integrity report would be a file with a hash and a date in the programme's record, and there is none. A reproducible analysis would be one based on identified source files and a recorded build, and there is none of those either. The agent holding the minute panel reported the figures below, from freshly fetched vendor files rather than from an older artefact, but the artefacts that would let a reader check them are not in this document's record: there is no vendor file identifier or hash, no build version, no saved integrity report, and no statement of the exact date and instrument coverage behind each quoted count. The counts are therefore carried as reported and labelled R. What would upgrade them to V is listed in the blocker register: the vendor file identifiers or hashes, the build version, the saved integrity report, and the source of each count. The checks are not re-run under the freeze. Bar counts by year: NSXUSD 342,771 in 2022, 299,349 in 2023, 340,986 in 2024; XAUUSD 354,628, 308,812 and 355,652. London days with at least one bar: NSXUSD 310, 302, 311; XAUUSD 310, 294, 313. The hole runs from February to July 2023, deepest in April and July at about a third of each month's bars missing, and gone by August. It is not a contiguous gap: the longest 2023 gaps are ordinary holidays, so this is thinning inside those six months rather than a clean block. It is session-specific: bars by London hour for February to July 2023 against the 2022 and 2024 average run at 0.98 to 0.99 of normal for hours 00 to 10, and at 0.51 to 0.63 for hours 11 to 23. Asian and European morning are intact; the US session and the evening are gutted.

What the thinning invalidates: it removes trades rather than degrading them, because every cell in the book enters in the US session. That is why the 2023 trade counts are 113 and 115 against roughly 195 to 200 in neighbouring years. The surviving days are not worse: daily R over the clean months of 2023, January plus August to December, is +0.0561 over 155 days, between 2022's -0.0693 and 2024's +0.0823, so nothing in the panel's surviving behaviour changed in 2023. What it does not invalidate: any conclusion drawn from 2015 to 2022 or from 2024 to 2025, and any H4 family result that does not depend on session timing. What it does weaken: the 2023 contribution to every session-based shape, 91 to 101, and to the opening-range family F6, which are the rules whose signal depends on the affected hours.

### 1.4 Execution and fill rules

Signal evaluated on a bar's close; entry at the open of the next bar. No rule may test a bar's close and fill on that same bar. This is enforced by construction in every implementation: the entry index is always the signal index plus one.

Exception, introduced for his shapes 77, 78, 82 and 99 because their definitions are a price rather than a moment: the fill is at a level inside a later bar. That is a predefined-price entry, allowed by his standard, and it is the only place in the programme where a fill is not at an open.

### 1.5 Exits

Fixed class throughout: stop at 1.5 ATR(14) Wilder from entry, target at 2.0 ATR from entry, maximum hold 200 bars, exit at the close if neither is touched. Two exceptions were run as declared variants: a structural stop with an ATR-scaled target (the X2 arm) and an ATR multiple of 2.5 in the harshness audit. Costs are deducted inside every R.

### 1.6 Cost assumptions

1.06 basis points round turn on every trade, converted to R by dividing by the stop distance in price. This is a vendor-grade figure for a retail spread plus commission on these instruments, not a measured round turn on his FundingPips account. It has never been reconciled against his actual fills, his account's spread at the hours these rules trade, or his commission schedule. Halving it to 0.53bp raises t by at most 0.20 and does not change any verdict; doubling it does not either.

### 1.7 Gap and same-bar handling

If a bar opens beyond the stop, the fill is at the open, not at the stop. If a bar touches both stop and target, the stop is taken. That second rule is a choice and it is conservative: it is the reason the intrabar measurement in section 1.12 exists. Gaps through the target fill at the open as well.

### 1.8 Overlap rules

One position per signal, and signals may overlap: a new trade can open while an earlier one is still live. There is no portfolio-level position limit, no correlation cap and no capital constraint in any family run. The FundingPips simulation is the only place those exist, and it was run separately on the surviving cells rather than inside the sweep.

### 1.9 Timezone and session definitions

All bars are built in Europe/London time. Sessions: Asian 00:00 to 07:00, London opening range 08:00 to 10:00, London session 08:00 to 16:00, New York opening range 13:30 to 14:30. The London-time convention is a choice: a Tokyo-anchored or UTC-anchored definition would move every session boundary and every session result in the third block. It has not been tested.

### 1.10 Trade counts

Every reported figure carries its trade count. Examples: the gold level cell 572 trades, the Tokyo cell 3,958, the Donchian Nasdaq long 974, the eight-instrument pooled level cell 2,755, the pooled Tokyo cell 21,540. No number appears in this programme without its count, and no count is below 30 for a reported statistic; below 30 the row is reported as thin with no number.

### 1.11 The mean-R and t calculations, exactly

R for one trade = (exit price - entry price) x direction / (1.5 x ATR at the signal bar) minus the cost in R. The mean is the arithmetic mean of those per-trade R values. The standard deviation is the sample standard deviation with n-1. t = mean / (sd / sqrt(n)). No annualisation, no weighting, no trimming, no winsorising.

This is a plain one-sample t against zero. It assumes trades are independent. They are not, and section 1.13 says what was and was not done about it.

### 1.12 Dependence and clustering

Trades overlap in time and cluster by regime. Nothing in the reported t accounts for that. What was done instead: a date-shift null (the same rule shifted by a random number of days, 200 replicates), a drift null (the same trade with a random entry inside the same session and the same holding period), a session null for the opening-range family, and a delay-decay test for the Tokyo cell. Those are all in the prereg with their results. What was not done: a block bootstrap, a HAC or Newey-West standard error, or a cluster-robust t by month or by year. Any of the four would be a legitimate correction and could only widen the interval. This is a real gap and it is the single biggest statistical weakness in the programme.

### 1.13 The multiple-testing derivation, threshold by threshold

This is a documentary reconstruction of what was preregistered and applied, not a new calculation. Every number below comes from the preregistration record.

**The test and the null.** For a cell or a rule, the statistic is the one-sample t of per-trade R against zero: H0 is that the true mean R is zero, H1 is that it is not zero. The convention is two-sided. The significance level is 5 percent. The statistic was referred to the normal distribution rather than to a t distribution with n-1 degrees of freedom. The normal approximation is what was used historically. Its adequacy at the smallest sample sizes has not been established, and the former claim that the two agree to three decimal places is withdrawn: a first-order Cornish-Fisher comparison puts the Student-t quantile above the normal by roughly (z^3 + z)/(4v), of order 0.03 at 261 degrees of freedom and 0.008 at 1,000, so the equivalence claim does not hold at the small end. No new threshold calculation was performed to establish this; the statement is about the size of the correction, not a recomputation of any bar. Where a cell has fewer than 30 trades no statistic is reported at all.

**The correction.** Bonferroni over the number of configurations in the family being corrected: bar(N) = Phi^-1(1 - 0.05/(2N)). Family-level and programme-wide are different corrections over different N, and both were published rather than one being presented as the other.

**The configuration counts, and how each was derived.** The sparse family grid is 140 cells per family configuration set, each run over 27 combinations, giving 3,780. The dense grid is 140 cells over 343 combinations, giving 48,020. The programme-wide figure is the sum: 3,780 plus 48,020 equals 51,800, which is the N behind the 4.899 bar. The per-cell figures use the cell count of the family being corrected: 20 cells gives 3.023, 40 cells gives 3.227, 280 cells gives 3.748, 540 cells gives 3.909, 1,643 cells gives 4.170 and 1,923 cells gives 4.206.

**Worked derivation for each published threshold.** For N=20: 0.05/(2x20) = 0.00125, Phi^-1(0.99875) = 3.023. For N=40: 0.05/80 = 0.000625, Phi^-1(0.999375) = 3.227. For N=280: 0.05/560 = 8.929e-5, Phi^-1(1-8.929e-5) = 3.748. For N=540: 0.05/1080 = 4.630e-5, Phi^-1 = 3.909. For N=1,643: 0.05/3286 = 1.522e-5, Phi^-1 = 4.170. For N=1,923: 0.05/3846 = 1.300e-5, Phi^-1 = 4.206. For N=51,800: 0.05/103600 = 4.826e-7, Phi^-1 = 4.899.

**Treatment of failed, abandoned, mirrored and duplicate configurations.** Failed and abandoned configurations count in N: a configuration that was run and produced nothing still consumed a test, and excluding it would lower the bar. Mirrored pairs count once in the multiplicity family even though both are reported, because a rule and its mirror are one hypothesis: this applies to 63 and 64, 65 and 66, 91 and 92, 96 and 97 and 41 to 44. Duplicates count once: 55 and 59, 77 and 82, and the 50/51/52 group are each one configuration. The counts above are the counts as they were fixed before the runs, and the reconciliation against the actual number of rows executed is a requirement recorded in section 2, item 20, and in the ledger rules in section 9.

**Evidence status of the inputs to this derivation.** The formula, the alpha, the sidedness, the distribution and the arithmetic are verified: each reproduces its published bar to four decimal places from the formula alone, and the preregistration record states the family and programme counts. The 51,800 figure is verified from the preregistration record, which states it as 140 sparse cells x 27 plus 140 dense cells x 343. What is not verified from any surviving artefact, and is labelled missing rather than reconstructed. First, the configuration-set assignment behind each of the intermediate counts: 280, 540, 1,643 and 1,923 each appear in the preregistration record as a count with a bar, and no surviving artefact maps any of them to a named set of configurations. Second, the number of configurations that were abandoned or failed without producing a row. Third, the reconciliation between the number of configurations declared and the number of execution records that exist.

One claim in the earlier text is withdrawn rather than qualified. It said that normal and Student-t critical values agree to three decimal places at the sample sizes involved. No derivation for that was recorded, and a first-order Cornish-Fisher comparison does not support it: at a two-sided critical value near 3.05 the Student-t quantile exceeds the normal by roughly (z^3 + z)/(4v), which is of order 0.03 at 261 degrees of freedom and of order 0.008 at 1,000. The claim is therefore unverified and withdrawn, and the normal approximation used throughout is labelled an approximation whose adequacy at the smallest sample sizes has not been demonstrated. This is a documentary statement about the size of the correction, not a recomputation of any threshold.

**Why the earlier statement was insufficient.** The preregistration described the bar as the t at which the expected number of false discoveries across the search falls below one. That description is consistent with the formula but does not determine it: expected false discoveries below one is satisfied by any Bonferroni-style correction at any nominal level, and it does not say which level, which tail convention or which distribution. The formula, the level, the tail and the distribution above are the operative ones, and they reproduce every published threshold to four decimal places.

### 1.14 The two-implementation gate and its acceptance conditions

Every rule is implemented twice by different code paths: an array-construction version and a sequential loop version, sharing no signal logic. The gate passes only if, trade by trade, the two implementations agree on (a) the number of trades, (b) the entry price of every trade in order, and (c) the exit type of every trade. Agreement on the average is not agreement and is not accepted. A count difference with identical entry prices is treated as a filter difference and fails the gate.

Acceptance conditions, stated plainly: the gate compares count, entry price and exit type. It does not compare the intrabar ordering that produced the exit, so two implementations could agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare position sizing, because there is none. It does not detect a shared misreading of the written definition: both implementations were written by the same person from the same spec, so a spec error survives the gate. Two such spec errors did survive a clean gate. The E1 pivot wording was caught when the two implementations disagreed on a related rule, the specification was amended with exact wording and both implementations were re-derived. The F6 00:00 versus 08:00 London range was caught by a session null that produced a result the declared rule could not produce; the specification was corrected and both implementations were re-derived. In neither case was one implementation adjusted to match the other.

The gate's limits, stated as limits. It compares trade count, entry price per trade and exit type. It does not compare intrabar ordering, so two implementations can agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare sizing, because there is none. It cannot detect a shared misreading of the written definition, because both implementations were written by the same person from the same specification. It does not check that the specification matches the published or declared rule, which is the failure mode the two spec errors above belong to.

### 1.15 Discovery, validation and the additional instruments

Discovery: the five original instruments, 2010-2025, all 2,103 family cells and all his shapes. Everything in FAMILY_TABLE_v2.md and STRATEGY_REGISTER.md was found there.

Historically designated unseen, cross-sectional: the eight additional instruments, 2015-2025, run once, rules frozen, no re-parameterisation. The label is the programme's historical designation; 7.3 records that these instruments are exposed to the earlier families and shapes and that the run supports persistence, not independent confirmation.

Historically designated unseen, temporal: 2005-2009 for USDJPY, EURUSD and XAUUSD, of which gold has no usable data. Three cells were run on this window, so it is partly exposed rather than clean (7.3).

There was no separate validation slice between discovery and the additional instruments for the family work. His standard asks for one and it was added only in the third block: 2015-2018 validation, 2019-2025 labelled untouched out-of-sample at the time and now recorded as exposed, because those years were inside the 2010-2025 sweep (7.3). Every result before that block used a single sample, labelled unseen at the time.

### 1.16 What is not recorded, and must not be presented as if it were

The fill rule was never quantified. The difference between filling at the trigger price and at the next open was identified in the harshness audit and recorded as not quantified rather than as zero. It remains unquantified.

The gate does not test intrabar ordering, as above.

The pooled bar was our choice and could have been set differently, as above.

The cost model is a vendor figure, not a measured round turn on his account.

The overlap rule means every trade count is inflated relative to what an account could actually hold; no family figure is net of position limits.

Dependence is unaddressed by any standard-error correction; only resampling nulls were used.

The 200-bar expiry is a choice with no sensitivity run.

The London-time session definitions have no alternative tested.

The instruments are five then eight, chosen by data availability and by being the ones his broker offers, not by any rule; a different instrument set would give a different answer and the eight-instrument control showed exactly that.

### 1.17 Confirmed facts

Every family is negative or zero at its pooled median. The best cell anywhere was the Donchian Nasdaq long at +0.1883R, t 5.00, and it failed on the additional instruments, where the run was labelled out of sample, at -0.0137R. His 56 shapes run between -0.21 and +0.0066 pooled on the additional instruments.

The additional-instrument comparison needs four separate statements, and the word unseen appears in it only as the programme's historical designation, because the eight instruments are not all usable and a claim made across all eight would not be supported by the evidence. First, the set as originally selected: eight instruments, SPXUSD, GRXEUR, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY and GBPJPY, chosen for availability and because his broker offers them. Second, the usable set: seven of those eight, because GRXEUR carries the scale break recorded in section 1.3a and is excluded from every pool. Third, results including GRXEUR: those exist in the raw record and are artefacts of the break, including a Donchian long figure of +1.05R on 519 trades and range and channel figures in the third block, and they are withdrawn rather than reported. Fourth, results excluding GRXEUR: these are the only figures this document quotes, and the comparison they support is that the seven usable additional instruments are worse than the five originals on every cell tested. The claim is therefore about seven instruments, not eight, and the version of this sentence that said eight was wrong and is withdrawn. No rule in the programme produces the 0.325R per trade needed to reach 13R inside 60 days at the contractual 1 percent cap.

### 1.18 Unresolved questions

Whether the effect in the five originals is real and specific to them, or an artefact of the 2010-2015 period in those five. The evidence leans to artefact: the level cell is +0.10R over 2010-2025 and +0.0001R over 2015-2025 on the same five instruments.

Whether a dependency-aware standard error would leave any cell positive. Unknown; not computed.

Whether the cost model is close to his actual fills. Unknown; not measured.

Whether the Tokyo cell's pre-2010 result (+0.0659R, t 2.81, 1,247 trades, both sides positive) is a genuine instrument effect or a period effect. Unknown; one instrument, one period.

### 1.19 Methodological weaknesses, ranked

1. No dependence-aware inference. Every t in the programme is a plain one-sample t on overlapping trades.
2. A single discovery sample that was used repeatedly, with the cross-sectional additional-instrument set introduced only after the discovery was complete.
3. Two spec errors survived the two-implementation gate, so the gate proves code agreement, not spec correctness.
4. The cost model is unmeasured.
5. Position limits and correlation caps are absent from every family figure.
6. Session definitions are single-valued and untested against alternatives.
7. Instrument selection is by availability, not by design.

### 1.20 Reproduction requirements

Reproducibility dependency record, in rebuild order. Each line names what it depends on and what it is for.

1. Vendor archives. HistData one-minute bar quotes, annual zips, public. Depends on nothing. Needed for every figure.
2. Bar builder, build_bars.py and build_oos.py. Depends on 1. Produces H4 and M30 pickles in Europe/London time.
3. Instrument inventory. Depends on 2. Records the first and last bar per instrument and the effective start: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010; the eight additional instruments, historically designated unseen, from 1 January 2015; USDJPY and EURUSD from 3 January 2005; gold from 15 March 2009.
4. Data integrity record. Depends on 2. The maximum single-bar log return, longest gap and outlier count per instrument. Present for GRXEUR only, recorded after the artefact appeared. The 2023 thinning figures are a report repeated from another agent with no saved integrity report behind them, so they are not a data integrity record in this chain, and for the other twelve instruments nothing has been run.
5. Rule definitions. Depends on nothing. CLEAN_SWEEP_PREREG.md for the seven families, STRATEGY_REGISTER.md and sr/spec.py for the 56 shapes, this document for H1 to H5.
6. Implementation A per rule. Depends on 3 and 5. f1_a.py to f7_b.py, sr/sr_a.py, sr_a2.py, sr_a3.py.
7. Implementation B per rule. Depends on 3 and 5, and not on 6. f1_b.py to f7_b.py, sr/sr_b.py, sr_b2.py, sr_b3.py.
8. Gate record. Depends on 6 and 7. Count, entry price per trade and exit type per rule, in results/*_gate.csv and sr/out*.jsonl.
9. Constants. Depends on nothing. ATR Wilder 14, stop 1.5 ATR, target 2.0 ATR, expiry 200 bars, cost 1.06 basis points round turn, one trade per signal, overlaps permitted.
10. Result tables. Depends on 6, 8 and 9. results/f*.csv, results/donch_*.json, sr/out*.jsonl, sr/table*.json.
11. Aggregates. Depends on 10. FAMILY_TABLE_v2.md, STRATEGY_REGISTER.md and the pooled figures in this document.
12. External dependencies. Python 3, numpy, pandas, zoneinfo. No proprietary data, no licensed feed, no broker API and no compiled binary. The whole chain is reproducible from public archives.

To reproduce the gate: run both implementations and compare count, entry price per trade and exit type. Any disagreement fails the rule.

### 1.21 Corrective actions for the next programme

Add a block bootstrap or cluster-robust standard error to every reported t, and report it beside the plain t. Measure the actual round turn on his account before any further cost-based conclusion. Hold back a validation slice inside the discovery set rather than adding it later. Freeze the instrument set before looking at any result. Add an instrument-level data check (maximum single-bar log return, longest gap) to the build. Treat every session boundary as a declared parameter with a sensitivity run.

---

## 2. Missing evidence and reproducibility checklist

Each line is one thing that would have to exist for a claim to be independently reproducible. Status is what is true today.

| # | item | status |
|---|---|---|
| 1 | Raw vendor files, public and versioned | present, HistData annual zips, retrievable by anyone |
| 2 | Build script from raw to bars | present, build_bars.py and build_oos.py |
| 3 | Instrument inventory with effective start per instrument | present in the prereg and the family table |
| 4 | Per-instrument data integrity check | missing for all except GRXEUR, caught after producing a 1.05R artefact. The 2023 thinning figures are a repeated report, not a saved integrity report, and are not counted here as a check that exists |
| 5 | Written definition of every rule | present for families and all 56 shapes |
| 6 | Parameter grid declared before the run | present for every family and every shape block |
| 7 | Second independent implementation per rule | present for every rule reported |
| 8 | Gate record per rule: count, entry prices, exit types | present in results/*_gate.csv and sr/out*.jsonl |
| 9 | Intrabar ordering test across implementations | missing, and not possible without a tick or minute replay |
| 10 | Fill assumption quantified, trigger price versus next open | missing, recorded as not quantified |
| 11 | Measured round-turn cost on his account | missing, a vendor figure is used |
| 12 | Position limits and correlation caps inside the sweep | missing by design, applied only in the FundingPips simulation |
| 13 | Dependency-aware standard error | missing, plain one-sample t only |
| 14 | Resampling nulls | present for four cells: drift, date-shift, session, delay-decay |
| 15 | Multiple-testing derivation with the configuration count | present, bar values 3.023 to 4.899 |
| 16 | Separate validation slice inside discovery | missing before the third block, added there as 2015-2018 |
| 17 | Additional cross-sectional sample | eight instruments were originally selected; GRXEUR is excluded for its scale break, leaving seven usable for the pooled comparison. All were exposed to the earlier families and shapes, so they can supply persistence evidence for a new hypothesis but not clean independent confirmation |
| 18 | Temporal sample, historically designated unseen | partial, USDJPY and EURUSD only, gold unavailable; partly exposed, three cells were run on it (7.3) |
| 19 | Every reported figure carrying its trade count | present throughout |
| 20 | A record of every configuration run, including the ones not reported | present, results/*.csv hold all rows, not only survivors |
| 21 | The 200-bar expiry sensitivity | missing |
| 22 | Session-boundary sensitivity | missing |
| 23 | Instrument-set sensitivity | present once, as the five-original control against the eight additional instruments |
| 24 | A held-out set never touched by any decision | absent. The eight additional instruments have been used in this programme for the seven families and the 56 shapes, so they are not held out, not untouched and not unseen in any sense that supports independent confirmation. Nothing in this package is genuinely untouched |

The four lines that matter most for his purposes are 4, 9, 10 and 13. The first is a data-quality gap that already produced one false result. The other three are the places where a different defensible choice could move a number, and none of them has been measured.

---

## 3. Previous strategy coverage and duplicate matrix

Every strategy numbered 33 to 101 appears exactly once in the outcome column below, in one of five mutually exclusive categories. Evidence quality is reported in separate columns, because quality is not an outcome: a rule can be negative on four instruments and negative on seven, and both are the same outcome with different evidence behind it. The two must not be merged, and neither is a sixth outcome.

The five outcomes, defined so that each row falls in exactly one. Negative, with nominal and unadjusted evidence against zero: pooled mean R below zero with a two-sided |t| of at least 2.

That label is nominal and unadjusted, and it is not a claim of statistical significance. A |t| of 2 is the conventional nominal threshold and it survives none of the programme's multiplicity corrections: against the smallest published bar of 3.023 not one of the 36 rows in this category would qualify, and against the programme-wide 4.899 none comes close. The category is a description of the evidence, not a finding. Descriptive classification and confirmatory significance are kept apart throughout this document: this section classifies what the evidence looks like, and section 7.5 is the only place where a confirmatory decision is defined. Near-zero or statistically inconclusive: everything else that ran, which includes negative means whose t does not reach 2 and positive means of any size. Not run: no evidence in either direction. Implementation gate failed: two implementations disagreed, so no number may be quoted. Covered by an earlier family: tested inside F1 to F7 and not re-run.

Quality fields, which may overlap and are not outcomes: the number of instruments contributing to the pooled figure out of seven usable; the total trade count; whether any contributing instrument has fewer than 30 trades; and any data limitation that applies.

| # | outcome | pooled meanR | t | trades | instruments | quality note |
|---|---|---|---|---|---|---|
| 33 | negative with evidence against zero | -0.0169 | -2.57 | 31339 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 34 | negative with evidence against zero | -0.0582 | -9.37 | 34694 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 35 | negative with evidence against zero | -0.0387 | -5.72 | 29629 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 37 | negative with evidence against zero | -0.0253 | -5.42 | 62165 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 38 | negative with evidence against zero | -0.0248 | -3.22 | 22672 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 40 | negative with evidence against zero | -0.0540 | -8.22 | 31052 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 42 | negative with evidence against zero | -0.0364 | -4.81 | 23573 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 44 | negative with evidence against zero | -0.0477 | -5.51 | 18031 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 45 | negative with evidence against zero | -0.0466 | -4.91 | 14968 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 47 | negative with evidence against zero | -0.0252 | -2.58 | 14206 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 48 | negative with evidence against zero | -0.1043 | -3.48 | 1464 | 3 | 3 of 7 usable; GRXEUR excluded throughout |
| 49 | negative with evidence against zero | -0.0341 | -2.67 | 8251 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 50 | negative with evidence against zero | -0.0490 | -4.95 | 13755 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 51 | negative with evidence against zero | -0.0781 | -5.91 | 7610 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 54 | negative with evidence against zero | -0.2135 | -3.15 | 262 | 6 | 6 of 7 usable; some instrument under 30 trades; GRXEUR excluded throughout |
| 60 | negative with evidence against zero | -0.0526 | -4.83 | 11321 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 61 | negative with evidence against zero | -0.0305 | -2.44 | 8707 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 62 | negative with evidence against zero | -0.0347 | -4.09 | 18834 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 65 | negative with evidence against zero | -0.0564 | -5.33 | 11999 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 69 | negative with evidence against zero | -0.0835 | -2.85 | 1539 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 72 | negative with evidence against zero | -0.0437 | -4.09 | 11818 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 73 | negative with evidence against zero | -0.0272 | -2.02 | 7414 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 76 | negative with evidence against zero | -0.0393 | -3.42 | 10248 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 77 | negative with evidence against zero | -0.0295 | -3.18 | 15691 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 78 | negative with evidence against zero | -0.0266 | -3.94 | 29610 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 79 | negative with evidence against zero | -0.0410 | -4.02 | 12969 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 80 | negative with evidence against zero | -0.0325 | -4.96 | 31487 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 82 | negative with evidence against zero | -0.0295 | -3.18 | 15691 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 86 | negative with evidence against zero | -0.0368 | -4.83 | 23267 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 89 | negative with evidence against zero | -0.0771 | -2.01 | 905 | 5 | 5 of 7 usable; GRXEUR excluded throughout |
| 91 | negative with evidence against zero | -0.0779 | -7.11 | 11151 | 5 | 5 of 7 usable; GRXEUR excluded throughout |
| 94 | negative with evidence against zero | -0.0375 | -4.30 | 17723 | 5 | 5 of 7 usable; GRXEUR excluded throughout |
| 96 | negative with evidence against zero | -0.0548 | -3.80 | 6396 | 4 | 4 of 7 usable; GRXEUR excluded throughout |
| 98 | negative with evidence against zero | -0.0377 | -3.06 | 8868 | 4 | 4 of 7 usable; GRXEUR excluded throughout |
| 99 | negative with evidence against zero | -0.0432 | -3.97 | 11380 | 4 | 4 of 7 usable; GRXEUR excluded throughout |
| 100 | negative with evidence against zero | -0.0317 | -3.18 | 13540 | 4 | 4 of 7 usable; GRXEUR excluded throughout |
| 36 | near-zero or statistically inconclusive | -0.0029 | -0.47 | 36639 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 39 | near-zero or statistically inconclusive | -0.0134 | -1.91 | 29068 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 41 | near-zero or statistically inconclusive | +0.0015 | +0.22 | 28229 | 7 | 7 of 7 usable; some instrument under 30 trades; GRXEUR excluded throughout |
| 43 | near-zero or statistically inconclusive | -0.0094 | -1.24 | 23890 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 52 | near-zero or statistically inconclusive | -0.0139 | -0.93 | 6167 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 53 | near-zero or statistically inconclusive | -0.0365 | -1.97 | 3937 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 55 | near-zero or statistically inconclusive | -0.0196 | -1.91 | 12736 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 56 | near-zero or statistically inconclusive | -0.0612 | -1.61 | 927 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 57 | near-zero or statistically inconclusive | -0.0407 | -1.08 | 956 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 58 | near-zero or statistically inconclusive | -0.0032 | -0.39 | 21022 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 59 | near-zero or statistically inconclusive | -0.0196 | -1.91 | 12736 | 7 | 7 of 7 usable; GRXEUR excluded throughout |
| 66 | near-zero or statistically inconclusive | +0.0046 | +0.41 | 10964 | 6 | 6 of 7 usable; some instrument under 30 trades; GRXEUR excluded throughout |
| 67 | near-zero or statistically inconclusive | -0.0121 | -1.21 | 13901 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 68 | near-zero or statistically inconclusive | -0.0088 | -0.82 | 11732 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 70 | near-zero or statistically inconclusive | -0.0165 | -1.06 | 5563 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 71 | near-zero or statistically inconclusive | -0.0241 | -1.47 | 4991 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 75 | near-zero or statistically inconclusive | +0.0015 | +0.14 | 11334 | 6 | 6 of 7 usable; some instrument under 30 trades; GRXEUR excluded throughout |
| 81 | near-zero or statistically inconclusive | -0.0127 | -0.78 | 5083 | 6 | 6 of 7 usable; GRXEUR excluded throughout |
| 92 | near-zero or statistically inconclusive | +0.0066 | +0.58 | 10636 | 5 | 5 of 7 usable; some instrument under 30 trades; GRXEUR excluded throughout |
| 97 | near-zero or statistically inconclusive | -0.0055 | -0.36 | 5847 | 4 | 4 of 7 usable; GRXEUR excluded throughout |
| 63 | not run | no number | - | - | - | not run, compute limit |
| 64 | not run | no number | - | - | - | not run, compute limit |
| 46 | implementation gate failed | no number | - | - | - | two implementations disagreed |
| 87 | implementation gate failed | no number | - | - | - | two implementations disagreed |
| 88 | implementation gate failed | no number | - | - | - | two implementations disagreed |
| 74 | covered by an earlier family | no number | - | - | - | covered by F7 |
| 83 | covered by an earlier family | no number | - | - | - | covered by F4 |
| 84 | covered by an earlier family | no number | - | - | - | covered by F4 |
| 85 | covered by an earlier family | no number | - | - | - | covered by F4 |
| 90 | covered by an earlier family | no number | - | - | - | covered by F6 |
| 93 | covered by an earlier family | no number | - | - | - | covered by F6 |
| 95 | covered by an earlier family | no number | - | - | - | covered by F6 |
| 101 | covered by an earlier family | no number | - | - | - | covered by F6 |

Counts by outcome: negative with evidence against zero 36, near-zero or statistically inconclusive 20, not run 2, implementation gate failed 3, covered by an earlier family 8. Total 69.

Reconciliation of the eleven rows the review reported as missing: 33, 36, 39, 43, 52, 58, 67, 68, 70, 81 and 97. Every one of them exists in the raw record and every one carries a number; none was inferred. They were absent from the earlier version of this section because the listing that produced it filtered on a pooled mean at or below minus 0.02, and those eleven sit between minus 0.02 and zero. A filter that was intended to order a display silently removed them from the only place they appeared. They are now listed individually, and the categories are defined by a rule rather than by a display threshold. The values: 33 -0.0169 t -2.57 on 31,339 trades; 36 -0.0029 t -0.47 on 36,639; 39 -0.0134 t -1.91 on 29,068; 43 -0.0094 t -1.24 on 23,890; 52 -0.0139 t -0.93 on 6,167; 58 -0.0032 t -0.39 on 21,022; 67 -0.0121 t -1.21 on 13,901; 68 -0.0088 t -0.82 on 11,732; 70 -0.0165 t -1.06 on 5,563; 81 -0.0127 t -0.78 on 5,083; 97 -0.0055 t -0.36 on 5,847.

Duplicate findings, where two of his shapes are the same rule written twice. These are duplicate configurations for multiplicity purposes and are counted once, not twice: 55 and 59 are identical to four decimal places, because descending swing highs with ascending swing lows already implies a contracting range; 77 and 82 are the same rule under two names and produce identical numbers; 50 applied to either boundary produces 51 and 52 on their respective sides. The mirror pairs 63 and 64, 65 and 66, 91 and 92, 96 and 97 and 41 to 44 are separate rows in his list and are reported separately, but each pair is one hypothesis and is counted as one configuration in any multiplicity family.

Overlap with the seven earlier families, so that no shape is double counted as new evidence: F1 covers his pin bar and engulfing ideas; F2 covers 33 to 36 and 41 to 45; F3 covers 69 and PA-06; F4 covers 83 to 85; F5 covers 55 and 59; F6 covers 90, 93, 95 and 101; F7 covers 74, 50, 51, 52 and 62.

Net position: 56 of 69 rows carry a number, 13 carry none, and not one of the 56 is positive outside its own noise. Two of his twelve shortlist experiments, PA-10 pin bar at a swing level and PA-12 double top and bottom, have never been run in any form.

---

## 4. Next programme research specification

### 4.1 The governing constraint, stated once and used everywhere

The target is 13R. It is 13R because the two phases require 8 percent and then 5 percent of the starting balance, and at 1 percent risk per trade each R is 1 percent, so 8 plus 5 equals 13 R in total.

The 1 percent cap is not our modelling choice. It is contractual: FundingPips Terms Appendix A, made binding by clause 9(b)(iv), caps risk at 1 percent per trade, trade idea or position and caps the largest losing trade at 1 percent of account size, with breach exposing termination and no refund under 9(d) and 9(e). The scope aggregates same-instrument same-direction positions and re-entries within ten minutes of a losing close, so the cap cannot be multiplied across correlated positions.

It follows that the research target is not 13R as a wish; it is the per-trade edge that reaches 13R inside 60 days at that cap, and that edge is not a constant. It is a function of how often the rule actually trades:

required mean R per trade = 13R divided by executable trades in 60 calendar days

0.325R is the reference value of that expression at exactly 40 executable trades, and it is the only frequency at which 0.325R is the hurdle. At 10 trades per 60 days the hurdle is 1.30R; at 100 it is 0.13R. Executable trades means trades the account can actually take after the account's own constraints, which are the 1 percent aggregate trade-idea cap, the minimum lot size and quantisation, and the daily loss limit, not the raw signal count. A rule that fires 200 times and is capped down to 60 has a hurdle set by 60. Frequency must therefore come from a preregistered method, and the method must say how executable trades are counted before any result is seen.

The best figure measured anywhere in this programme, on the instruments and period where it was found, is +0.19R per trade at only 10 trades per 60 days, so its hurdle is 1.30R and it is short by a factor of 6.8. On the additional instruments, where the earlier run was labelled out of sample, the same rule is +0.006R. The fastest rule that ever cleared a bar, the Tokyo-session cell, trades 41 times per 60 days at +0.053R, so its hurdle is 0.317R and it is short by a factor of 6.1. Nothing measured is closer than a factor of six on either route.

Every hypothesis in section 5 is therefore judged against 13R divided by its own executable trades in 60 calendar days, not against zero, and not against a fixed number. A hypothesis that produces a statistically real +0.05R is a failure for this purpose and must be reported as one.

### 4.2 What the next programme will not do

It will not re-test any of the 69 shapes in his list, the seven families, or the Donchian baseline. All are closed. It will not run a search over a large grid and report the best cell: that is what produced the bar of 4.899 in the first place. It will not add instruments after seeing results.

### 4.3 What it will do

A small set of hypotheses, each declared before it is run, each with a mechanism, a direction of expected effect, a parameter grid fixed in advance, and a decision rule fixed in advance. Discovery on the five original instruments, validation on 2015-2018 within those five, the eight additional instruments, and 2005-2009 where data exists. None of these is described as untouched or as clean out-of-sample: as section 7.3 records, the five originals are fully exposed, the eight additional instruments are exposed to the earlier families and shapes, and 2005-2009 is partly exposed. A window is called independent only where a provenance record supports it, and on the present evidence no window does.

### 4.4 Data requirements

The same vendor and build as the audit, with three additions: a per-instrument integrity check (maximum single-bar log return, longest gap, count of bars outside five standard deviations) run before anything else; GRXEUR either repaired or dropped permanently; and a documented decision on whether the eight additional instruments, historically designated unseen, continue to be described as the out-of-sample set, which 7.3 says the provenance does not support, or become part of discovery for a new hypothesis.

### 4.5 Gate and reporting requirements

Unchanged from the audit: written spec, two implementations, agreement on count, entry price per trade and exit type before any number counts, every figure with its trade count, distributions rather than summary statistics where the sample allows, and a dependency-aware standard error beside the plain t, which is the correction the audit says is missing.

### 4.6 Deliverable of the next programme

One table, one row per hypothesis, with: declared direction, measured effect, trade count, plain t, block-bootstrap t, the additional-instrument persistence effect, and a pass or fail against the frequency-adjusted hurdle. A hypothesis that fails is recorded and not repaired.

---

## 5. Prioritised new hypothesis register

**Status: provisional and non-operative pending Gate A.** Section 0 states that Gate A precedes hypothesis specification, and this section is written ahead of that approval only so that the reviewer has something concrete to review. Nothing here is authorised to run, and Gate A approval is a precondition for this section becoming operative rather than a formality.

His eight research directions were each tested against the register first. Two are already inside what we have run and are dropped. One is a duplicate of another. Six survive, and they are ordered by how much genuinely new information each carries and by whether the mechanism could plausibly produce an effect large enough to matter at the frequency-adjusted hurdle rather than at a fixed 0.325R. The sixth, H6, was added in the second review round: it was previously a second reading inside H1 and is now registered separately because it does not depend on N and is therefore a different hypothesis.

### Dropped, with the reason

Directional persistence is already inside the programme. N-bar range breakout (his 47), consecutive range expansion (61), and the whole of F1 and F2 test continuation after a directional move. A new persistence test would re-run a dead rule under a new name.

Range-state transitions are already inside the programme in their tradeable form: 48 range breakout, 53 compression breakout, 58 channel breakout and 55 and 59 triangle and wedge. The untradeable residue, whether a volatility state predicts the next state, has no mechanism that survives costs at 40 trades per 60 days.

Impulse-to-pullback sequences are the same hypothesis as pullback depth and duration and are merged into H4 below rather than tested twice.

### H1. Close location within a multi-bar range

What is genuinely different: nothing in the programme used the position of a close inside its own N-bar range as a continuous conditioning variable. Every rule tested a threshold crossing; none tested where inside the range the close sat.

Mechanism, as a hypothesis only: a close in the top or bottom fifth of the last N bars' range indicates acceptance of that extreme, and acceptance should persist for a few bars. A close in the middle indicates balance and should not.

Declared direction: positive for closes in the extreme quintile, in the direction of that extreme. If the effect is real it should be larger at N=10 than at N=40, and it should be visible on both sides of the market.

Why it could matter: the conditioning variable is continuous, so it can be binned and reported as a distribution rather than as a single threshold, which is the reporting standard this programme has been missing.

### H2. Multi-timeframe price agreement

What is genuinely different: every rule so far was single-timeframe. Nothing tested whether two timeframes agreeing adds anything to one.

Mechanism, as a hypothesis only: agreement between an H4 state and a daily state should raise follow-through and disagreement should lower it, because the same flow is being observed at two scales.

Declared direction: positive when the two agree, and the effect should be monotone in the degree of agreement. If agreement adds nothing, the two states will be independent and the effect will be flat across the agreement buckets.

Why it could matter: it is the only direction in his list that changes the data structure rather than the pattern, so it cannot be a re-description of a dead shape.

### H3. Loss of follow-through after persistence

What is genuinely different: the programme tested whether persistence continues. Nothing tested whether it stops.

Mechanism, as a hypothesis only: a trend that has run for k consecutive periods attracts the late crowd and exhausts, so continuation probability should fall as k rises, and at some k the fade becomes the better side.

Declared direction: negative on continuation as k rises, which means positive on a fade at high k. This is a declared direction, not a search: if the measured relationship is flat or rising, the hypothesis is dead and is not re-cut.

Why it could matter: it is the only surviving hypothesis whose declared direction is opposite to the momentum family that has already failed, so a positive result would be genuinely new rather than another measurement of the same effect.

### H4. Pullback depth and duration

What is genuinely different: his shape 60 tested the first pullback to a broken boundary, a binary event. This tests pullback depth as a fraction of the preceding impulse and duration in bars, as a continuous pair, with no boundary and no breakout requirement.

Mechanism, as a hypothesis only: a shallow, short pullback inside a strong impulse indicates the impulse is intact; a deep or long pullback indicates it is not. That second clause is the contrast that motivates the narrow claim and is not a registered direction: the deep-and-long reversal is unregistered and untested, as the next paragraph states.

Declared direction: positive for shallow and short pullbacks only.

The register in the earlier draft declared a relationship with a turning point: positive for shallow and short, negative for deep and long, with the sign changing at some depth. The mechanical definition never tested that, because it generates signals only for shallow pullbacks within a duration cap. A hypothesis and its definition that disagree cannot both be registered. The register is therefore narrowed to what the definition tests, and the broader claim is recorded as untested rather than deleted: whether deep or long pullbacks are followed by reversal is a separate hypothesis that would need its own definition, its own direction declaration and its own multiplicity allocation, and it is not registered here. No turning point is invented, and no depth bucket is chosen after seeing data.

### H5. Intraday directional drift without a pattern

What is genuinely different: the session shapes 91 to 101 tested patterns at session boundaries. This tests the average signed return by hour of day, with no pattern, no range and no sweep.

Mechanism, as a hypothesis only: if there is a persistent hour-of-day drift on these instruments, it should appear as a stable sign per hour across years.

Declared direction: not declared in advance, because the honest answer is that we do not know which hours, and declaring one would be a guess dressed as a hypothesis. This hypothesis is therefore ranked last and, if it is run at all, it is run as a descriptive census whose result cannot be a trading rule without a second, separately declared test on data it has not seen.

### H6. Single-bar close location

Rationale: if the information in close location is about acceptance of an extreme rather than about the range it sits in, it should appear inside a single bar as well as across N. This is a weaker claim than H1 and it is registered separately because it is a different hypothesis, not a variant of H1.

Declared direction: positive for closes in the top or bottom fifth of the bar's own range, in the direction of that extreme.

Duplicate-screen result: no rule among the 69 shapes or the seven families conditions on where a close sits inside its own bar. The nearest neighbour is his PA-10, the pin bar at a swing level, which is not in the tested set, conditions on the body-to-range ratio rather than on the close position, and adds a location requirement this hypothesis does not have.

Relationship to H1: H6 is H1 with N fixed at one bar. It was previously a second reading inside H1 and was removed because it does not depend on N and therefore left H1's grid with nothing to vary. It is not a variant of H1 for multiplicity purposes: it is a separate configuration in the family and is counted once.

Rank: unranked, and deliberately so. It is not placed in the priority order above because it is the highest-frequency hypothesis in the register, faces the lowest hurdle, and would therefore be the easiest to find something in by accident. Being unranked means it is not scheduled; it is registered so that it cannot be run later without having been declared now.

Multiplicity treatment: one configuration, included in the family of 22, receiving the same equal allocation as every other configuration.

### Rank order and the threshold each must clear

H1 first: new variable, continuous, cheap to test, plausible frequency. H2 second: new data structure, highest information content, lower frequency. H3 third: the only opposite-direction hypothesis. H4 fourth: partly covered, but the continuous form is new. H5 last: descriptive only.

Every one of them is judged against 13R divided by its own executable trades in 60 calendar days, on discovery, on validation and on the additional instruments separately, with the measured effect, the required hurdle and the shortfall reported together in every case. The additional-instrument figure is persistence evidence on instruments already exposed to the earlier families and shapes, and it is not independent confirmation (7.3). A hypothesis that reaches +0.10R with a t of 6 still fails this programme, and the report will say so in the same sentence as the number.

---

## 6. Exact mechanical definitions

**H5 is excluded from the trade-execution rules and from the confirmatory family.** H5 is a descriptive census on H1 bars. It does not inherit the H4 entry, stop, target, expiry or cost conventions that the common specification applies to tradeable hypotheses, because it generates no trades, and it carries no configuration in the family of 22. Where the common rules below say "common to all six", they govern the five tradeable hypotheses and are stated for H6 to make the count explicit; H5 is named separately so it cannot inherit them by implication.

**Status: provisional and non-operative pending Gate A.** The same dependency applies as in section 5: these definitions are written for review, not authorised for execution, and Gate A must be approved before any of them becomes operative.

Written so that two programmers working separately would produce the same trades. No phrase in this section depends on judgement. Where a value is a parameter, its grid is given; where a quantity is not yet known, the gap is named rather than filled with a guess.

Common to all six: H4 bars built in Europe/London time from one-minute quotes; ATR is Wilder 14 on H4; stop is 1.5 ATR from entry; target is 2.0 ATR from entry; maximum hold 200 bars, exit at the close; entry at the open of the bar after the signal bar; cost 1.06 basis points round turn deducted inside R; one trade per signal, overlaps permitted.

### H1. Close location within a multi-bar range

Signal at bar t. Let H = the highest high of bars t-N to t-1 inclusive and L = the lowest low of the same bars. Let q = (close[t] - L) / (H - L), computed only when H > L. Signal long if q >= 0.8, short if q <= 0.2, no signal otherwise.
Parameters: N in 10, 20, 40. Three configurations. The reported cell is N=20, fixed in advance as the median of the declared grid.
Expected trades: an estimate of 250 to 400 per instrument per ten years, to be confirmed by a signal census before any trade simulation. The census is a count of signals, not a backtest, and it will be run only with his approval.
Data requirement: H4 OHLC only. No session, no news, no volume.
Duplicate check: not covered by any of the 69 shapes or the seven families. F2 used level crossings, not the position of a close inside its own range. Nearest neighbour is his 36 resistance breakout, which is a threshold crossing at a single price rather than a quintile of the range, and 47, which is a breakout of an N-bar extreme rather than a location inside it.
The earlier draft of H1 carried a second reading that computed q against the current bar's own high and low. It is removed from H1, because that quantity does not depend on N and is therefore not the multi-bar range hypothesis at all: with N absent, the parameter grid has nothing to vary. It is registered separately as H6 below, with its own rationale, duplicate screen and multiplicity treatment, and it is not folded into H1.

### H6. Single-bar close location, registered separately

Signal at bar t. Let q = (close[t] - low[t]) / (high[t] - low[t]), computed only when high[t] > low[t]. Signal long if q >= 0.8, short if q <= 0.2, no signal otherwise.
Rationale, as a hypothesis only: if the information in close location is about acceptance of an extreme rather than about the range it sits in, it should appear inside a single bar as well as across N. This is a weaker claim than H1 and it is registered separately because it is a different hypothesis, not a variant of H1.
Parameters: none. The 0.8 and 0.2 thresholds are fixed, not searched. One configuration.
Duplicate check: no rule in the 69 shapes or the seven families conditions on where a close sits inside its own bar. Nearest neighbour is the pin-bar idea in his PA-10, which is not in the tested set and which conditions on the body-to-range ratio rather than the close position.
Expected trades: an estimate of 400 to 700 per instrument per ten years, to be confirmed by the same census. It is the highest-frequency hypothesis in the register and therefore faces the lowest hurdle, which is exactly why it must not also be the most heavily searched.

### H2. Multi-timeframe price agreement

Completed daily bars only. A daily bar is built from the same one-minute archives in Europe/London time, spanning 00:00 to 23:59 London, with the open taken from the first minute of the day, the high and low from the day's extremes and the close from the last minute. A daily bar is complete, and therefore usable, only from 00:00 London of the following day. No partial daily bar may be used, and no value derived from a partial day may enter a signal: this is the only place in H2 where look-ahead could enter and it is excluded by construction.

H4 to daily alignment. At H4 bar t, the most recent usable daily bar is the last one that completed strictly before t. If t falls on the first H4 bar of a new London day, the daily bar that has just completed is the previous day and is usable; the current day is not.

Missing bars and weekends. Days with no bars, which are weekends and holidays, produce no daily bar and are skipped rather than forward-filled: the slow state carries the value from the last completed daily bar. H4 bars are never forward-filled. A day with fewer than 20 one-minute bars is treated as a missing day rather than as a low-quality daily bar.

Fast state on H4: +1 if close > the 50-bar high of the previous 50 bars, -1 if close < the 50-bar low, 0 otherwise. Slow state on the completed daily series: the same rule with 50 daily bars.
Signal at bar t: long if fast = +1 and slow = +1, short if fast = -1 and slow = -1, no signal if either is 0 or they disagree.

First transition only, declared. The signal fires on the first bar on which the two states agree after a period in which they did not, not on every bar of an agreeing period. A period of agreement ends at the first bar on which either state leaves its side or the two disagree, and the next agreement period produces one further signal. The every-bar variant is not run: it would generate a trade on every H4 bar of a trend and would make the trade count a function of the trend's length rather than of the hypothesis.

Duplicate signals and re-entry. One signal per agreement period. No re-entry into the same period, and no signal is suppressed because a previous trade is still open: if the previous trade is open when a new agreement period begins, the new trade opens anyway and the two overlap.
Parameters: the 50-bar lookback in 20, 50, 100 on both timeframes, moved together, three cells.
Expected trades: an estimate of 40 to 120 per instrument per ten years. This is the lowest-frequency hypothesis in the register and the estimate is the least reliable of the five; it is a named gap to be filled by the census.
Data requirement: H4 and daily bars from the same source and the same timezone conversion, with the daily series built by the rule above rather than by resampling the H4 series.
Signal frequency: the state is evaluated on every H4 bar, so the frequency is bounded by the number of H4 bars on which both states are non-zero and agree, which the census will count before any trade simulation.
Duplicate check: no rule in the programme used two timeframes. Nearest neighbour is 47 at two horizons run separately, which is not agreement testing because the two states were never combined into one decision.

### H3. Loss of follow-through after persistence

Define a persistence count k at bar t as the number of consecutive H4 bars, ending at t, whose closes are each above the previous close, or each below it. Signal at bar t: short if k >= K and the run is upward, long if k >= K and the run is downward.
Firing convention, declared. The signal fires on every bar whose persistence count is at or above K, not once per run. The once-per-run variant is implemented and reported as the second convention. The declared default is per-bar because the programme's engine allows overlapping trades and every other rule in it fires per bar, so per-bar firing keeps H3 comparable to them.
Re-entry and overlap. Under the per-bar convention a qualifying run generates one signal per qualifying bar, so consecutive bars inside the same run each generate a trade and those trades overlap. There is no suppression of a new signal while an earlier one is open. Under the once-per-run convention exactly one signal is generated per run, at the first bar where the count reaches K, and no further signal until the run ends and a new run begins. The run ends at the first bar whose close is not in the same direction as the previous close. A flat close, meaning a close exactly equal to the previous close, ends the run: it counts neither as continuation nor as reversal, and the count resets to zero at that bar. The count is defined as the number of consecutive bars, ending at the bar being evaluated, whose closes are each strictly above the previous close for an upward run, or each strictly below it for a downward run; the first bar of a run is the first bar whose close differs from the previous close in the direction of the run, so a run of length one is a single bar and cannot qualify at K of 4 or more.
Parameters: K in 4, 6, 8 and convention in per-bar, once-per-run. Six configurations. The reported cell is per-bar at K=6.
Expected trades: an estimate of 60 to 150 per instrument per ten years.
Data requirement: H4 closes only.
Duplicate check: 61 consecutive range expansion tests expanding ranges, not consecutive directional closes, and it trades with the run rather than against it. F1 tests reversal candles, which is a different trigger and does not condition on run length.

### H4. Pullback depth and duration

Define an impulse at bar t as the largest absolute move from a swing low to a swing high, or the reverse, completed within the last M bars, where a swing is a pivot with two bars either side. Let depth d = (impulse extreme - current close) / impulse size, and duration u = the number of bars since the impulse extreme.
Signal at bar t: long if the impulse was upward and d is in the shallowest third and u <= U; short if the impulse was downward and the same conditions hold mirrored.

Pivot confirmation timing. A pivot high at bar p is confirmed at bar p+2 and is usable from bar p+2 onward. A pivot low is confirmed and usable on the same rule. This is the rule already used in F2 and F3, restated here so H4 does not depend on a reader knowing it.

Candidate impulse selection, with the window defined on both pivots. At bar t, consider every confirmed pivot pair (a, b) with a < b, a >= t-M and b >= t-M, so that both pivots lie inside the window of the last M bars ending at t-1 inclusive. The earlier text constrained only the extreme bar b, which left the origin pivot free to lie arbitrarily far back and made the impulse size depend on how far back the origin happened to be; that ambiguity is resolved by constraining both. The nine configurations are unchanged: M in 10, 20, 40 and U in 3, 6, 12 remain nine combinations, and no cell is removed to make a count fit. where a is a pivot low and b a pivot high for an upward impulse, or a is a pivot high and b a pivot low for a downward impulse. The impulse size is the absolute price difference between the two pivots. The selected impulse is the largest such pair whose extreme bar b is at or before t-1.

Tie-breaking. If two pairs have the same size to within one tick, the one whose extreme bar b is later is selected. If no confirmed pivot pair satisfies the window, no signal is generated: there is no fallback to a lower-timeframe swing and no substitution of the highest high for a pivot high.

Overlapping impulses and the one-trade-per-impulse policy. Two candidate impulses can overlap in time, and the selected impulse at bar t is the largest qualifying one, so at most one signal is generated per bar. Once an impulse has generated a signal it may not generate a second one: the impulse is marked consumed and cannot be selected again until a new pivot pair forms. A trade is therefore not re-entered on the same impulse, and if the selected impulse is still the largest at a later bar, no second signal is produced from it.

Impulse size and zero-size handling. Impulse size is the absolute price difference between the two pivots. If that difference is zero, or smaller than one tick, the pair is not an impulse and is discarded before selection. If every qualifying pair in the window is discarded this way, no signal is generated.

Depth boundaries and endpoint inclusivity. Depth is evaluated as a continuous quantity and the thirds are half-open on the left and closed on the right: 0.33 is in the shallowest third, and a depth of exactly 0.33 belongs to the shallowest third only. A depth of exactly 0 is a close at the impulse extreme and is eligible. A depth of exactly 1 is a close at the impulse origin and is not eligible, because the impulse has been fully retraced.

Depth outside the unit interval. Depth can be negative, when price has extended beyond the impulse extreme, and greater than one, when price has retraced past the impulse origin. Negative depth is not a pullback and generates no signal. Depth above one means the impulse has been fully retraced and also generates no signal. Only depth in 0 to 1 is eligible, and the shallowest third is 0 to 0.33 within that interval.

Signal frequency. One signal per bar at most, one signal per impulse, so the frequency is bounded above by the number of distinct impulses per window, not by the number of bars.

Mirrored depth for the short side. For a downward impulse from pivot high a to pivot low b, depth d = (close[t] - impulse low) / impulse size, which is the same expression as the long side with the sign of the move reversed: d is zero at the impulse low and one at the impulse high. A shallow pullback is a close near the impulse low, which is the mirror of a close near the impulse high on the long side. The shallowest third is d in 0 to 0.33 on both sides.
Parameters: M in 10, 20, 40 and U in 3, 6, 12, moved independently, which gives nine combinations, not six. The earlier text said six and was arithmetically wrong; all nine are declared and all nine are counted in section 7.5. The depth thirds are fixed at 0 to 0.33, 0.33 to 0.66 and 0.66 to 1.0 of the impulse and are not a parameter.
Expected trades: an estimate of 100 to 250 per instrument per ten years.
Data requirement: H4 OHLC, pivot rule fixed at two bars either side, identical to the pivot rule used in F2 and F3 so that the two are comparable.
Duplicate check: his 60 first pullback is binary, requires a broken boundary and takes only the first retracement. This takes any depth in the shallowest third inside a window, with no boundary.

### H5. Intraday directional drift, descriptive only

Observation timeframe, one only. The census uses H1 bars and nothing else. The earlier text said "the H4 or M30 bar", which treated two different bar lengths as interchangeable observations of the same hour; they are not, and H4 cannot represent an hour at all. H4 and M30 are removed from this hypothesis.

The ATR denominator, fully defined. ATR is Wilder's average true range with a 14-bar lookback, computed on completed daily bars built by the rule in H2, in Europe/London time. The value used for any bar on day D is the ATR of the last daily bar that completed strictly before day D began, so no current-day information enters a supposedly completed observation: a bar at 09:00 on day D is divided by the ATR computed through day D-1. A day with no daily bar, or with fewer than 20 one-minute bars, does not produce a daily bar and the ATR carries forward from the last completed one. If fewer than 15 completed daily bars exist before day D, no observation is produced for that day.

Aggregation, fixed. The census uses H1 bars built from the same one-minute archives, in Europe/London time, and reports for each hour h the mean of (close of the H1 bar starting in hour h minus its open), divided by the daily ATR defined above, with its count. H1 is used because an H4 bar spans four hours and cannot attribute a return to one of them, and because H1 is the finer grid that still has enough bars per hour per year to report a mean with a count.

Daylight saving. Bars are stamped in Europe/London local time, so a given clock hour shifts by one hour in UTC between summer and winter. The census groups by London clock hour, which keeps the session structure fixed across the year and is the convention used throughout this programme. The consequence is stated rather than hidden: hour 13 in July and hour 13 in January are different UTC hours, so a result at a given clock hour mixes two UTC windows. An alternative grouping by UTC hour is not run here and is recorded as a proposed future check.

Instrument and year grouping. The output table has one row per instrument, per London clock hour and per calendar year, with the mean, the count and the standard deviation. Aggregates across years are reported only where the per-year counts are all at least 50.

What the census cannot see. Hours in which the instrument does not trade, hours with fewer than 50 observations in a year, and any effect shorter than one hour. Weekend and holiday hours are absent rather than zero. The census therefore describes an average per hour and cannot support a claim about a specific minute, a specific event or a conditional effect inside an hour.
Parameters: none. This is a census, not a rule.
Expected trades: not applicable. The output is a table of means and counts by hour, instrument and year.
Data requirement: bars with a reliable hour stamp, which the London-time build provides.
Duplicate check: the session shapes 91 to 101 all condition on a pattern at a session boundary; this conditions on nothing.
Status: descriptive. No direction may be selected after observing the census and then tested on the same data. A direction suggested by the census is a hypothesis generated by that data, and any test of it must be preregistered separately and run on data the census did not use. The census output is therefore not evidence for a trading rule and cannot become one without a second, separately declared experiment.

---

## 7. Statistical validation protocol

### 7.1 The hurdle every hypothesis is judged against

required mean R per trade = 13R divided by executable trades in 60 calendar days

13R is the two-phase target at the contractual 1 percent cap: 8 percent plus 5 percent, each R being 1 percent.

Four counts are distinguished and none may be substituted for another. The raw signal count is how many times the rule fires on the data. The executable trade count is how many of those the account can take after the 1 percent aggregate trade-idea cap, minimum lot size and lot quantisation, and the daily loss limit. The skipped count is the difference, reported with its causes. The available count is how many of the executable trades fall inside the 60-day window being measured, which is smaller again because the window is finite.

The hurdle is computed from the executable count and the report states which of the four counts produced it.

The dependency this creates, and how it is resolved. Section 8 records that date-only trade records cannot establish intraday daily-loss compliance, and the daily loss limit is one of the restrictions that turns a raw signal into an executable trade. The executable count therefore cannot be measured from the records this programme holds. Two resolutions were available: specify the timestamped evidence required to measure it, or define a labelled proxy and forbid the stronger claim. Both are done. The evidence required is a trade record carrying entry timestamp, exit timestamp, entry price, stop price and exit price, plus a price path at least as fine as the daily limit's resolution. Until that exists the reported denominator is a proxy: the count of raw signals that pass the aggregate 1 percent trade-idea cap and the minimum-lot check, ignoring the daily loss limit because it cannot be evaluated. The proxy is labelled a proxy wherever it appears, and no result may describe it as the actual executable frequency.

How the 60-day frequency is summarised. The denominator is the mean number of proxy-executable trades per rolling 60-day window across the sample, computed from all rolling windows rather than from a single start date, and reported with its median and its 10th and 90th percentiles. The mean is the preregistered statistic used in the hurdle; the other three are reported beside it so a reader can see how much the choice matters. A hypothesis whose 60-day count varies widely across windows has a hurdle that varies widely too, and the report says so rather than quoting one number. Estimated frequencies may not be presented as measured frequencies: where a count has not been measured it is labelled an estimate and the hurdle derived from it is labelled provisional.

0.325R is the reference value only at exactly 40 executable trades. A hypothesis trading 20 times per 60 days faces 0.65R; one trading 80 faces 0.1625R. The hurdle is therefore stated per hypothesis, from its own preregistered frequency, and never as a single programme-wide number.

Applied consistently: for every result, in discovery, in validation and on the additional instruments, the report gives three numbers together, the measured mean R, the required hurdle at that frequency, and the shortfall as a ratio. The additional-instrument column is persistence evidence on instruments already exposed to the earlier families and shapes, and it is not described as independent confirmation (7.3). A hypothesis that clears zero, or clears the nominal reference threshold of 3.052, or clears the calibrated threshold of 7.6 once one exists, and does not clear its hurdle has failed this programme, and the report says so in the same sentence as the effect.

### 7.2 The gate

Unchanged. Written spec, two independent implementations, agreement on trade count, entry price per trade and exit type, before any statistic is computed. A rule that fails the gate has no number.

### 7.3 Data partitions and the exposure history of every window

The earlier draft proposed discovery 2010-2014, validation 2015-2018 and unseen 2019-2025. That subdivision was created after the fact and does not make 2015-2018 untouched: those years were inside the 2010-2025 sweep for every family and every one of the 56 shapes, and inside the 2015-2025 control run on the same five instruments. A window that has already been examined does not become validation data by drawing a boundary through it.

The actual exposure history, window by window.

| window | instruments | what it has been used for | status |
|---|---|---|---|
| 2010-2025 | the five originals | every family grid, every dense grid, all 56 shapes, both nulls, the harshness audit | fully exposed |
| 2015-2025 | the five originals | the control run for what was called the out-of-sample comparison | fully exposed |
| 2015-2025 | the eight additional instruments | the frozen cells, then all 56 shapes | exposed to earlier research; unseen only with respect to a new hypothesis |
| 2005-2009 | USDJPY, EURUSD | three cells only: Tokyo, level break, Donchian long | partly exposed, one test each |
| 2005-2009 | XAUUSD | unusable, vendor data begins March 2009 | not usable |
| pre-2005 | any | never fetched | not in the current archive |

What follows, stated plainly. No genuinely untouched window remains for the five original instruments. Any hypothesis specified now and tested on them, in any date range from 2010 to 2025, is tested on data already examined in this programme, and no result from that data may be described as out-of-sample.

The eight additional instruments are unseen with respect to the new hypotheses and exposed with respect to the programme. They were used to test the seven families and the 56 shapes, so a new hypothesis resembling any of those is contaminated by that earlier look, and one resembling none of them is less so but still not clean. This is a limitation of degree, not a binary.

Four different things have been called "unseen" at various points in this programme, and they are distinguished here once so that the word cannot do work it has not earned.

1. Historically designated unseen instruments: the eight additional instruments were named as the unseen set before the out-of-sample runs, and that designation is a fact about the programme's history, not about their current status.
2. Instruments unseen with respect to a new hypothesis: the eight are unseen by a hypothesis that resembles none of the 56 shapes or the seven families. This is a property of the hypothesis, not of the data, and it degrades as soon as a hypothesis resembles something already run.
3. Instruments exposed to earlier programme research: the eight are exposed in this sense, because the families and the shapes were run on them.
4. Genuinely untouched data: data that no decision in this programme has ever looked at. On the present record there is none, for any instrument or period.

The 2005-2009 window is the only material with a claim to being partly untouched, and that claim is thin: three cells were run on it, so it is untouched for any hypothesis other than those three.

What this programme therefore will not do. It will not label any proposed partition as untouched validation or as out-of-sample, because the provenance does not support it. The words discovery, validation and unseen are used here as descriptions of intended role, not as claims about data purity.

How validation may still be used, and its limit. Validation is looked at once per hypothesis, after the hypothesis and its parameters are frozen, and may not change a parameter, a threshold, a direction or a definition. Because the window is exposed, a validation result is evidence of persistence rather than of independence: it can show that an effect was not confined to one sub-period, and it cannot show that the effect generalises.

The only route to genuinely unseen data, which is a decision for the owner. Fetching a period or an instrument never examined in this programme, before any hypothesis is specified, is the only way to obtain an out-of-sample claim the provenance supports. That is a data-acquisition decision, not a documentary one, and it is recorded in the blocker register as requiring owner approval.

### 7.4 The matched null and the date-shift null, one algorithm, with its defects stated

**What round five left behind.** The previous revision introduced an entry-day joint sampler and then, in a second Step 4 and the paragraph after it, reproduced the former trade-level procedure and its preservation claims. The change log said the algorithm had been replaced; the operative text had not been. That obsolete procedure is removed here rather than annotated, the surviving steps are numbered consecutively, and this section now describes one algorithm and no other.

**The sampling unit is the entry day, drawn jointly across instruments.** The unit is the day, not the trade, because trades that entered together in the real data must land together in the replicate for cross-instrument co-occurrence to survive.

**Step 1, enumerate the real entry days.** Take the set of calendar days on which at least one real trade entered, across all instruments.

**Step 2, match each entry day to a candidate set.** For real entry day d, the candidate set is a set of other calendar days, defined by the replacement rule in the paragraph below. The defect described there is unresolved, so this step is specified as a proposal and not as an operative rule.

**Step 3, draw the day.** One candidate day is drawn uniformly with replacement for each real entry day. Every trade that entered on d, on every instrument, moves to the drawn day and keeps its own hour bucket on that day.

**Step 4, place the trade.** For a trade moved to a drawn day, the entry bar is the bar on that instrument at the trade's own hour bucket. If that bar does not exist, the trade is dropped from the replicate and the replicate is reported with its reduced count.

**The candidate-day condition in round five was unsatisfiable, and the replacement is a proposal for the owner to settle.** Round five required a candidate day to be simultaneously within 1 to 250 days of the original and in the same calendar month-of-year. Those cannot both hold: the next occurrence of the same month-of-year is about a year later, which is outside the window. The defect is recorded rather than silently repaired, because repairing it means choosing a seasonal-matching rule, and that is a methodological decision and not a documentary one. Three candidate rules are set out, and the choice between them is recorded in the blocker register as an owner decision.

Rule A, no seasonal match: candidates are every day in the sample offset from d by 1 to 250 days, excluding days that are the same weekday as d, so that the weekday structure is not reproduced.
Rule B, same-quarter match: candidates are every day offset from d by 1 to 250 days that falls in the same calendar quarter, excluding the same weekday.
Rule C, same-month-of-year match across years: candidates are days in the same calendar month, in a different year, from one to five years away.

Rule A preserves the seasonal composition of the sample on average but allows a December trade to be matched to a June day. Rule B keeps the season approximately and keeps the window short. Rule C keeps the season exactly and moves the trade by a year or more, which imports whatever regime change occurred in between. None is obviously right, which is why the choice is not made here.

**What the algorithm preserves, stated precisely.** Same-day co-occurrence across instruments, because the day is drawn jointly and every trade on it moves together. The intraday hour bucket, because each trade keeps its own. Holding-period length, direction, stop distance, target distance and cost, by inheritance. Cross-instrument dependence at the daily horizon, because all instruments move by construction.

**What it does not preserve.** Instrument-level serial dependence across days: different entry days on the same instrument receive independent draws, so the autocorrelation between successive trades on that instrument is not reproduced. The trade-by-trade overlap structure: entries move while holding periods keep their length, so the relative spacing between trades changes and overlap survives in distribution only. An earlier claim that instrument-level serial dependence was preserved because each trade was drawn from its own instrument was wrong and is withdrawn.

**What remains an assumption.** That the day-level joint draw is the right unit for the dependence being corrected. That hour-bucket matching is sufficient to carry session structure. That dropping trades whose bar does not exist does not bias the replicate. None of these has been tested.

**What has never been tested.** The algorithm has never been run. No null distribution has been produced, no percentile has been computed, and no result in this programme depends on it.

**Repetitions, seeds and the rejection region.** 1,000 replicates, seed 20261215. The statistic is the mean R over the replicate's trades.

The rejection region is two-sided, which round five did not deliver: it required the observed mean to exceed the 97.5th percentile, an upper-tail test only, while 7.5 declares a two-sided alternative. The corrected rule is that the observed mean R must fall outside the central 95 percent interval of the replicate means, meaning it must be either above the 97.5th percentile or below the 2.5th percentile. A configuration whose mean is significantly negative therefore rejects the null in the same way as one whose mean is significantly positive, which is what a two-sided test means. Since the hypotheses declare directions, a negative rejection is a finding against the declared direction and is reported as such rather than as a discovery.

**The date-shift null, measured in elapsed time.** Each replicate draws a displacement D uniformly from 1 to 250 calendar days, and every entry moves by D days. On H4 the entry is the first H4 bar at or after the original open time plus D days; on H1 the first H1 bar meeting the same condition. Instruments with different calendars roll forward to their next session, so alignment is preserved in elapsed time rather than in bar index. Displacements that are exact multiples of 7 days are excluded, because a whole-week shift preserves the weekday structure. Trades shifted outside the sample are dropped rather than wrapped. 1,000 replicates, seed 20261216, and the same two-sided rejection region as the matched null.

### 7.5 Multiplicity, sidedness and the single authoritative decision rule

**Sidedness, declared.** The confirmatory alternative for every hypothesis is two-sided. The reason is stated rather than assumed. Five of the six hypotheses declare a direction in advance: H1 declares positive for closes in an extreme quintile, H2 declares positive when the timeframes agree, H3 declares negative on continuation as the run lengthens, H4 declares positive for shallow and short pullbacks only, the deep-and-long reversal having been withdrawn from the register in section 5 as untested and unregistered, and H6 declares positive for closes in an extreme fifth of a single bar. Only H5 is directionless, and H5 is descriptive and carries no configuration. An earlier version of this paragraph said that only H1, H3 and H6 declared directions, which was a miscount: H2 and H4 declare directions and were omitted.

The uniform two-sided allocation is a deliberate choice, and the reason round six gave for it is withdrawn. That reason rested partly on the claim that H4's declared direction was two-sided within itself; section 5 has since withdrawn the deep-and-long half of that claim, so the ground no longer exists and it is not replaced by a different appeal to H4. The allocation now rests on three grounds that do not depend on any hypothesis's direction.

The first is that the decision rule's own null comparisons are two-sided by construction. Both nulls in 7.4 are built to detect a shift in either direction, and a one-sided confirmatory test attached to two-sided null comparisons would not be the same test. The second is that allocating different alpha to different configurations would need a basis for the split that is defensible before any data is seen, and none is available: each configuration tests a different mechanism on different instruments with a different trade count, and no ordering among them justifies giving one more alpha than another. The third is that a two-sided test is the more conservative of the two for a declared direction, so the choice cannot manufacture a pass.

The cost is stated rather than hidden. For the five hypotheses whose direction is declared, a two-sided test spends half its alpha in the tail the hypothesis does not predict, so it loses power and will fail to detect some effects a one-sided test would have found. That loss is real and is not compensated anywhere in this protocol. It is accepted because a uniform allocation is auditable and because no configuration is forced into one-sidedness by its own construction. Mixing one-sided and two-sided tests is not incoherent in general; it is avoided here so that the allocation is uniform and auditable. The direction declarations remain descriptive statements about what was expected, not a tightening of the test.

**The family and its allocation.** 22 configurations: H1 three, H6 one, H2 three, H3 six, H4 nine, H5 zero because it is descriptive. Alpha 0.05, two-sided, split equally: 0.05/22 = 0.0022727 per configuration, giving a nominal reference threshold of 3.052 on the standard normal scale. The null comparisons are two-sided and use both tails, the 2.5th and the 97.5th percentiles of the replicate means, to match the two-sided 5 percent.

**The nominal reference threshold and the operative threshold are different quantities, and only the first exists.** 3.052 is a nominal reference: it is what a Bonferroni split of 0.05 over 22 configurations gives when each configuration's statistic is compared with a standard normal quantile, with no allowance for dependence between configurations. It is recorded because it is the published figure and because it is the bar the historical results were read against. The operative threshold for any configuration is the calibrated one specified in 7.6, which is the 0.95 quantile of the replicate-level maximum absolute statistic across the 22 configurations. That value does not exist, and nothing in this document asserts that it equals 3.052.

The two quantities differ in what they condition on. 3.052 conditions only on the count. The calibrated threshold conditions on the joint dependence of the 22 statistics, and its value depends on that dependence: under independence it would sit close to the nominal reference, and under strong positive dependence it would be lower, approaching the single-comparison two-sided 5 percent normal quantile in the limit. Those are properties of the construction, not findings, and neither is asserted as the value this family will produce. Whether the calibrated threshold equals, exceeds or falls below 3.052 could only be established by an authorised calibration, which has not been run (O3). Until one exists, condition 5 of the decision rule cannot be satisfied by any configuration and no pass can be recorded against it.

**The single decision rule.** A configuration passes only if all six conditions hold, in this order. None is optional and none may be substituted for another.

1. Implementation gate. Both implementations agree on trade count, entry price per trade and exit type. If not, the configuration has no result and is recorded as gate failed.
2. Data-provenance eligibility. The result is reported only for a window whose exposure history is recorded, and it may not be labelled out-of-sample unless a provenance record supports that label. A result on an exposed window is eligible to pass, but its pass carries its exposure status.
3. Matched-null condition. The observed mean R falls outside the central 95 percent interval of the 1,000 matched-null replicate means, that is above the 97.5th percentile or below the 2.5th.
4. Date-shift-null condition. The same two-sided comparison against the 1,000 date-shifted replicate means.
5. Dependence-adjusted inference and multiplicity. The dependence-adjusted statistic exceeds its calibrated threshold under 7.6. Until that calibration exists, this condition cannot be satisfied and no configuration can pass.
6. Frequency-adjusted performance hurdle, screening only. The measured mean R is at least 13R divided by the proxy-executable trades in the 60-day window, as defined in 7.1. This condition is a provisional screen and not a demonstration of challenge feasibility. Because the proxy ignores the daily loss limit, its denominator can exceed the true executable count and therefore lower the hurdle; a configuration that clears the proxy hurdle may still fail the real one. Actual FundingPips eligibility remains unevaluated until timestamped trade records and an adequate price path allow daily-loss compliance to be assessed. A proxy result is never described as an actual executable-trade result, and clearing condition 6 never establishes that 13R in 60 days is reachable on his account.

Conditions 3 and 4 are pass/fail and both are required. Condition 2 is not pass/fail in the statistical sense: it governs how a result may be described. Condition 5 is currently unsatisfiable, and that is stated as the state of the protocol, not as a defect of any hypothesis.

### 7.6 The dependence-aware inference method, a proposal with its gaps named

**Status: proposal.** Nothing here has been implemented, its assumptions have not been checked, and its coverage has not been verified. This section does not claim family-wise error control by construction. Gate C remains NOT APPROVED.

**A block is one individual calendar month.** Blocks are single months and not contiguous multi-month runs. A month is defined on the Europe/London calendar. A month in which no configuration has any trade is still a block and is kept, so that the calendar structure is preserved and the block set is not selected by which months happened to contain trades.

**How block sampling is performed.** One replicate draws month indices with replacement from the full block set until the number of distinct trades covered is at least the configuration's n, then truncates the last drawn block to reach exactly n. The same drawn index sequence is used for every configuration in the replicate, which is what makes the maximum across configurations meaningful: the 22 configurations are resampled on a common calendar.

**How configurations with missing months and unequal sample counts are handled.** A configuration contributes only the trades it actually has in each drawn month, so a month in which it has no trades contributes nothing and does not pad the sample. Because each configuration's n differs, the truncation in the last block is applied per configuration at that configuration's own n. The consequence is stated rather than hidden: configurations with few trades in a drawn month are represented by those few trades, and the common index sequence does not equalise their effective sample sizes.

**The replicate standard error and studentisation, defined precisely.** For configuration c and replicate r, let the drawn trades be t in order, with R values R_t and n_c the configuration's real trade count. Define the replicate mean m_cr as the mean of the R values in that replicate. The replicate standard error is defined as the sample standard deviation of those same R values divided by the square root of the number of trades drawn in that replicate, that is se_cr = sd({R_t}) / sqrt(n_drawn). The studentised statistic is z_cr = (m_cr - mu_c) / se_cr, where mu_c is the configuration's observed sample mean, so the statistic measures the deviation of the replicate from the observed mean in units of that replicate's own standard error. The phrase used in the earlier draft, "bootstrap standard error computed from the same resample", is replaced by this definition because it did not say which resample, which trades, or which denominator. If this definition is not the one intended when the method is implemented, the difference must be declared before implementation rather than discovered afterwards.

**How the observed statistic is compared with the calibrated distribution.** The observed statistic for configuration c is |t_c|, the absolute value of the one-sample t of its R values against zero. For each replicate the maximum is taken over the 22 configurations of |z_cr|, giving one maximum per replicate. The calibrated threshold is the 0.95 quantile of those 1,000 maxima. A configuration rejects when its observed |t_c| exceeds that threshold. The absolute value is what makes the family two-sided, consistent with 7.5 and with the two-sided null comparisons in 7.4.

**What evidence would be needed to justify joint null exchangeability.** Exchangeability of month blocks across configurations under the null requires that the joint distribution of the block-level statistics be invariant to permutation of blocks. Evidence for it would be a demonstration that the cross-configuration correlation structure of block statistics is stable across sub-periods of the sample, measured on the real data before any null is built. Subset pivotality requires that the null distribution of any subset of configurations be unaffected by the parameters of the others; evidence would be that the joint distribution of a subset of the statistics is unchanged when the remaining configurations are removed from the family, which is testable by comparing calibrated thresholds computed with and without them. Neither has been examined.

**What would verify coverage.** Simulated data with a known number of true null configurations, the calibration run on each simulated dataset, and the proportion of replicates in which any true null exceeds the threshold recorded. Coverage is demonstrated for the settings tested if that proportion is at or below 5 percent, and the calibration is wrong if it is above. This is computation, it is not authorised, and it has not been done.

### 7.7 Reporting rules

Every figure carries its trade count. Distributions are reported, not only means. Direction splits are reported for every positive result. A negative result is reported with the same prominence as a positive one. No cell is re-run after it has been seen. No hypothesis is re-cut after a failure.

### 7.8 Stopping rules and how unrun hypotheses are recorded

The programme stops when the hypotheses in section 5 are answered, or earlier at the owner's discretion as a resource limit. An earlier draft said that if the first two fail, a third would be measuring the same absence. That inference is not supported: H1, H2, H3, H4 and H6 test different mechanisms, and a failure of two of them establishes nothing about the others. The early stop is therefore described for what it is, a decision to spend no further resource, and not as an inference about the remaining hypotheses. Any hypothesis not run is recorded as unrun.

A hypothesis that is not run because of an early stop is recorded as unrun. It is never recorded as empirically failed, never counted as evidence against its mechanism, and never omitted from the register: it keeps its row, its rationale and its declared direction, with the status unrun and the reason recorded. The distinction matters because an unrun hypothesis has no evidence either way, and reporting it as a failure would overstate what the programme knows.

Interaction with the multiplicity family. The declared family of 22 configurations is fixed at registration and is not reduced by an early stop, and it stays at 22 for the calibrated threshold as well: the calibration in 7.6 is taken over all 22 configurations whether or not all of them are run, because a calibration that dropped the unrun configurations would be a family selected after seeing results. An early stop changes which configurations carry a result, not the family.

Round six said at this point that the threshold stays at 3.052 for every hypothesis that is run. That sentence conflated the nominal reference with the operative threshold and is corrected. The nominal reference stays at 3.052 for every hypothesis that is run, because the family count does not change. The operative threshold is the calibrated one from 7.6, and this section does not assert that it equals 3.052, because no calibration has been authorised or run (O3). If the programme is later resumed, the unrun hypotheses are run against the same 22-configuration family and the same calibrated threshold, not a fresh one.

## 8. FundingPips challenge simulation specification

**Version 1.0 — 15 December 2026**
**Status: specification. No new results in this document. Every rule statement is quoted from the page it was read on, and the reading date is given.**
**Purpose: a reader with the trade data and this document should be able to reproduce the simulation without reading the code.**

---

### 0. The finding that constrains everything below

At the 1 percent per-trade ceiling the Terms impose, the two-phase target is 13R: phase 1 needs 8 percent of the starting balance and phase 2 needs 5 percent of the same starting balance, and at 1 percent risk per trade each R is 1 percent of the balance, so $650 on a $5,000 account is 13R.

Spread over 40 executable trades in 60 calendar days, that is **0.325R per trade**, which is the reference value of the general hurdle 13R divided by executable trades per 60 days and not a constant. Frequency matters as much as edge, so the shortfall has to be stated at each rule's own trade count.

The best per-trade edge measured anywhere in this programme is the Donchian Nasdaq long at **+0.19R**, but it trades about 10 times per 60 days, so it delivers 1.88R and would need 1.3R per trade to reach 13R: a factor of **6.8 short**.

The fastest thing that ever cleared a bar, the Tokyo-session cell, trades 41 times per 60 days at **+0.053R**, delivers 2.14R, and at 41 executable trades its hurdle is 0.317R: a factor of **6.1 short**.

Nothing measured is closer than a factor of six on either route.

This is a constraint on the research target, not a defect in the simulation. No parameter of the engine described below changes it: the shortfall is in the edge available per trade and in the number of trades available, and both are properties of the strategy, not of the account model. Any run that appears to clear 13R inside 60 days under the 1 percent ceiling is either trading above the ceiling, or has more than 40 trades in the window, or is not measuring what it claims.

---

### 1. Scope

This document specifies how to simulate an attempt to pass a FundingPips 2-Step Standard evaluation, in a way that reproduces the programme's published results and can be checked against them.

It has three parts:

- **Section 2** states the rules, each quoted, each with its source.
- **Section 3** states what the rules do not settle, so a reader knows which conventions are the firm's and which are the simulator's.
- **Sections 4 to 6** specify the engine: the unit of analysis, the state machine, the clock, the sizing, the treatment of concurrent strategies, and the outputs.

The reference account throughout is **$5,000, 2-Step Standard, 5 percent daily loss configuration, three minimum trading days per phase**. Every rule below also applies at other sizes; only the lot arithmetic changes.

---

### 2. The rules, as published

All statements read live on 15 December 2026.

| Rule | Value | Source |
|---|---|---|
| Phase 1 target | 8% of the initial account size | 2 Step Standard help page; Terms 8(c)(i)(3) |
| Phase 2 target | 5% of the initial account size | 2 Step Standard help page; Terms 8(c)(ii)(1) |
| Maximum loss | 10% of the starting account size, static | 2 Step Standard help page |
| Daily loss limit | 3% or 5% of the higher of that day's opening balance or equity | 2 Step Standard help page; Terms 8(b) |
| Minimum trading days | 3 per phase at the 5% daily configuration; 0 at the 3% configuration | 2 Step Standard help page; Terms 8(d) |
| Phase boundary | A new account with new credentials, at the initial size, with its own floor and target | 2 Step Standard help page, FAQ; Terms 8(c)(ii) |
| Maximum risk per trade | 1% per trade, trade idea or position | Terms Appendix A (binding); help centre policy (guideline) |
| Inactivity | Breach if no completed trade in 30 consecutive calendar days | 2 Step Standard help page |
| Daily reset | 00:00 platform time, 21:00 UTC in summer and 22:00 UTC in winter | 2 Step Standard help page; settled in the rules document §2.1 |

#### 2.1 The two phases

> "Achieve an 8% profit target during Phase 1." — "Complete a minimum of 3 trading days to pass. No minimum trading days when the 3% daily loss add-on is selected."
> "Achieve a 5% profit target during Phase 2." — same minimum-day wording.
> — https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard

Terms 8(c): "2-Step Standard Model: 8% of the initial account size with no time limit" (Student account) and "5% of the initial account size with no time limit" (Practitioner account). There is no time limit on either phase.

The 10 percent phase-1 target is retired: "10% Profit Target: No Longer Offered, effective 24 July 2026 at 06:00 Server Time (UTC+2)."

#### 2.2 The maximum overall loss

> "Max Loss Limit: 10% of the starting account size." — "Equity or balance cannot hit 10% below the starting account size at any time."

It is measured **against the starting size**, not against a high-water mark, so it does not trail. It is breached **on touch**, and floating P&L counts: the equity of an open position is what is tested, not the balance after it closes.

#### 2.3 The daily loss limit

> "At the start of each trading day, the system records both balance and equity. Whichever is higher becomes the baseline. Equity cannot fall by more than Daily Loss Limit of that baseline at any point during the day, including floating losses from open trades."

Terms 8(b): "based on a % of the starting equity or balance of the day. For the purpose of this rule, the higher value between equity and balance will be used ... based on the equity or balance at 00:00 CEST/server time and will remain in effect until the next 00:00 CEST/server time."

Three consequences for the engine: the baseline is **the higher of the two**, it is fixed **at the start of the day** and does not move during it, and the test is **on touch, intraday, on floating equity**.

#### 2.4 Minimum trading days

Three trading days per phase at the 5 percent daily configuration, zero at the 3 percent configuration. A phase cannot be passed before the third trading day of that phase, even if the target is reached earlier. A trading day is a day on which at least one trade is executed.

#### 2.5 The phase boundary

Phase 2 is a **new account**, not a continuation:

> "Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details appear on the dashboard under Credentials."

Its target is stated against the initial size ("5% of the initial account size", Terms 8(c)(ii)(1)), and its floor against the same reference ("10% of the starting account size"). The published reading is therefore: **each phase starts at the initial balance, with its own floor at 90 percent of it, and the drawdown does not carry across the boundary.**

#### 2.6 The maximum risk per trade, and which document governs

Two live documents state a 1 percent standard and they do not agree on what it is.

Help centre, https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy:
> "As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account."

Terms Appendix A, https://fundingpips.com/terms-and-conditions:
> "it is crucial not to risk more than 1% per trade, trade idea, or position. Your largest losing trade should not exceed 1% of the account size."
> "Failure to comply with these requirements may result in actions against the trader, including suspension or termination of trading privileges."

The Terms make the appendix binding: 9(b) requires the customer not to trade "in violation of ... (iv) the Responsible Trading Policy set out in Appendix A", and 9(d) and 9(e) attach termination of the contract and the loss of any refund.

**The contract governs.** A simulation that assumes risk above 1 percent per trade is modelling something the agreement does not permit, whatever the help centre says about the account not being closed. The scope is all three of trade, trade idea and position, and the help centre defines a trade idea as:

> "One trade; Multiple trades running together on the same instrument and in the same direction; Two or more new trades opened within 10 minutes of closing a losing trade"

So the ceiling aggregates correlated positions rather than multiplying across them.

A separate and narrower 1 percent rule exists on the Master Account under the Striking System ("The Striking System applies when the closed and floating loss on one trade idea reaches 1% of the Master Account size"), with a warning ladder rather than an instant breach. It is not an evaluation rule and must not be applied to phases 1 and 2.

#### 2.7 Inactivity

> "The account is breached if no trades are completed in 30 consecutive calendar days. At least one complete trade, opened and fully closed, must occur within any 30-day window to keep the account active."

A trade counts only when it is fully closed. Leaving a position open does not pause the timer.

#### 2.8 The reset hour

The daily baseline resets at **00:00 platform time**, which is **21:00 UTC in summer and 22:00 UTC in winter**, the platform moving to UTC+3 on the first Sunday of March and back to UTC+2 on the first Sunday of November.

Note the site's own inconsistency: three places label platform time as a flat UTC+2, including two summer-dated notices on the 2 Step Standard page. The seasonal table, the trading-day definition in Understanding Trading Mechanics ("the close of the New York session: 5:00 PM ET"), and the Master auto-close window table (20:45 to 21:00 UTC in summer, 21:45 to 22:00 UTC in winter) all agree with each other and contradict the flat labels. The seasonal table governs. Full argument in the rules document, section 2.1.

#### 2.9 Conduct constraints that bound what may be simulated

- **Hedging is prohibited.** Terms 9(b)(i) lists "hedging" among prohibited methods; the help centre states such activities "will result in account termination". Neither document defines what counts as hedging.
- **Concentration.** Terms 9(b) prohibits "opening substantially larger position sizes compared to the Customer's other trades" and "opening a substantially smaller or larger number of positions", and reserves the right to judge practices at its discretion.
- **Position caps.** A "20-Lot Max per Click / Trade" applies across all instruments, with a separate 1-lot cap on crypto. No aggregate lot cap and no maximum number of open positions are published.

---

### 3. What the rules do not settle

These are documentation gaps, not ambiguities between two published positions. Each is a convention the simulator must declare.

1. **The phase-boundary reset is supported but never stated in one sentence, and is therefore labelled inferred.** Three separate statements imply it (a new account, a target measured off the initial size, a floor measured off the starting size) and nothing contradicts it, but no page says "the drawdown resets". The convention is inferred, not published. A run must therefore carry both readings rather than choosing one: reset at the phase boundary, and carried through without reset. Both pass probabilities are reported as a pair, and no single figure is quoted without its pair. Neither reading may be presented as the settled one, because the firm has not settled it.
2. **Hedging is named but undefined.**
3. **No OCO rule is published anywhere.** A simulation must not assume one exists.
4. **Whether Appendix A's 1 percent is enforced in practice** is not published. The simulation treats it as binding because the contract does.
5. **The intraday path is not in the trade data.** Every published result rests on a trade-level approximation: one adverse excursion per trade, not a tick path. Where real intraday data exists (the Nasdaq excursion files) it should be used and the difference reported.

---

### 4. Simulation design

#### 4.1 The unit of analysis: the attempt

One attempt is a fresh $5,000 account started on a given date and run until it **passes both phases**, **breaches a rule**, or **runs out of the evaluation window**. The unit is the attempt, not the trade, not the calendar block. Rates are the fraction of attempts with each outcome.

Attempts start on a fixed grid of dates (every 21 calendar days in the published validation work, giving 85 starts over 2020-2024), so that two arms can be paired on identical start dates and identical trade sequences.

#### 4.2 State

Per attempt: phase (1 or 2), balance, equity, the day's opening baseline, the number of trading days completed in the phase, the number of calendar days elapsed, and the open positions.

#### 4.3 The trade step, superseded and non-operative

**This subsection is superseded by 4.14 and is retained only as a record of what was specified before the event-driven model replaced it. It is not part of the operative simulation specification and no run may be built from it.**

For each trade, in the order the strategy would have taken them:

1. Compute the position size from the risk rule (§4.6) and the trade's stop distance.
2. Record the worst point of the trade as the stop: equity during the trade falls to `balance − risk_amount` before resolving.
3. Test the floor and the daily limit **at that worst point** (§4.5), because both are breached on touch.
4. Resolve the trade at its realised R: `balance += risk_amount × R`.
5. Test the pass condition (§4.5).

Costs are already inside `R` in the programme's trade files (`net_R` is net of commission and spread); stop slippage is added separately as a sensitivity at 0, 0.05, 0.10 and 0.20R.

#### 4.4 The daily boundary

At the start of each trading day: `baseline = max(balance, equity)`. The daily floor for that day is `baseline × (1 − daily_limit)`, fixed until the next reset. The reset happens at 00:00 platform time (§2.8).

With date-only trade data the engine buckets trades by their exit date and treats that label as the platform day. The reset hour therefore does not move a breach count on date-only data. That is a statement about a mechanical artefact of date bucketing and not a claim that the platform day can be reconstructed: no stream in the programme carries a time of day, so a trade cannot be placed on one side or the other of a 21:00 versus 22:00 boundary, and two trades that closed on the same day cannot be ordered inside it. The operative conclusion is unchanged and is the one that governs every figure this section produces: the available data cannot establish intraday daily-loss compliance, and no breach count computed from it is an estimate of the actual daily breach probability.

#### 4.5 Breach and pass, in this order

Tested at every trade's worst point and at every close:

- **Floor**: `equity ≤ 0.90 × initial_size` for the phase → breach, cause `max_loss`.
- **Daily**: `baseline − equity ≥ daily_limit × baseline` → breach, cause `daily_loss`.
- **Inactivity**: 30 consecutive calendar days with no completed trade → breach, cause `inactivity`.

Passed, at a close only:

- `balance ≥ target` for the phase, **and** all positions are closed, **and** at least 3 trading days have completed in that phase.

Floating profit does not pass a phase: "To pass either phase, the profit target must be reached with all open trades closed." Phase 1 then advances to phase 2 with a fresh balance at the initial size.

When two conditions are touched by the same trade, the order above decides the **label**, not whether the attempt failed. Report both if both are touched.

#### 4.6 Sizing, and how risk changes

Two sizing rules, both to be reported:

- **Fixed fraction.** `risk_amount = r × initial_size`. Constant for the attempt. This is the baseline the floor-aware rule is measured against.
- **Floor-aware multiplier.** `risk_amount = r × balance × m`, with `m` falling as equity approaches the floor: a reference form is `m = clip((equity − floor) / (k × initial_size), 0, 1)` with `k` declared. The engine actually used must state its own formula; the reference form is here so a reader can implement something and check the shape.

**Risk never increases after a loss.** No martingale, no recovery doubling. This is not a rule the firm publishes; it is a design constraint, because a strategy that increases size after losses is exactly the "recovering losses by taking larger positions" conduct Appendix A describes, and a simulation that assumed it would be modelling a prohibited practice.

**Quantisation, one rule.** The required size is computed from the risk amount and the stop distance, then rounded down to the nearest multiple of the broker's actual lot step for that instrument. The order is a skip if the rounded size is below the broker's actual minimum tradable lot for that instrument. Minimum lot and lot step are not assumed equal, and neither is assumed to be 0.01: both are read from the broker's contract specification and are recorded in the missing-evidence register until they are. An earlier version of this paragraph skipped sizes below half a minimum lot and used 0.01 as a verified step; both are withdrawn, because they contradicted the rule in 4.14 and because 0.01 is an assumption rather than a recorded fact. Any run must report how many orders were skipped for quantisation and what risk each skip avoided.

#### 4.7 The calendar clock

The clock is **60 calendar days** for the two phases together, not per phase. Attempts that have not resolved by day 60 are censored as `open_at_day_60` and reported separately: censoring is not failure, and merging the two inflates or deflates every rate.

The 60 days is this programme's objective, not the firm's rule. Terms 8(c) states both targets "with no time limit" and there is no time limit on either phase. A reader must not conclude that an attempt still open at day 60 has breached anything, or that a slow pass is a failure by the firm's terms. Every run therefore reports both figures: the pass probability within 60 calendar days, which is the user's requirement, and the pass probability with no time limit, which is what the firm's own terms would produce. The second is always the higher of the two and neither is quoted alone.

Trades entered on or before the cut date are included; positions still open at the cut are closed at the last available mark or, in the harsher convention the programme adopted, truncated at the boundary and counted as open. The convention must be declared.

#### 4.8 Losing streaks

A losing streak is not a special case in the engine: it is a sequence of trades whose combined floating excursion is tested against the daily limit at each step. Three things must be reported alongside the headline, because they are where streaks do their damage:

- the number of attempts whose breach cause was the **daily limit** rather than the floor;
- the worst single-day loss as a fraction of that day's baseline;
- the longest run of consecutive losses inside one day.

The payoff shape matters more than the edge here. At equal expectancy, a 1R-win/1R-loss shape at a 50 percent win rate needs the same edge as a 3R-win/1R-loss shape at 25 percent, but the second breaches the daily limit far more often, because a 75 percent loss rate makes runs of eight losses inside one day common. A low-win-rate, high-payoff strategy is the worst possible fit for a 5 percent daily limit, which inverts the usual intuition.

#### 4.9 Multiple simultaneous strategies

The four cells of the book are **one account**, not four. That has three consequences the engine must implement:

1. **Aggregate equity.** The floor and the daily limit see the sum of all open positions' floating P&L, not each cell separately. A cell cannot breach alone; the account breaches.
2. **Correlated exposure.** Three of the four cells trade gold. Two positions in the same instrument and direction are one trade idea under the firm's own definition, so their combined risk is what the 1 percent ceiling applies to. Report the distribution of simultaneous same-direction exposure and the worst combined risk as a fraction of the account.
3. **Sequencing.** Overlapping signals consume the same daily budget. When two signals arrive while a position is open, the engine must record which was taken and which was skipped, and why.

Correlation between cells should be carried by a **block bootstrap on the joint trade stream** (resample 60-day blocks of all cells together, preserving the within-block ordering and co-movement) rather than by drawing cells independently. Independent draws destroy exactly the clustering that produces breaches.

#### 4.10 Uncertainty

Two intervals, never merged into one:

- **Historical sampling uncertainty**: from the finite history, by block bootstrap over 60-day blocks (4,000 resamples in the published work).
- **Simulation uncertainty**: from the finite number of paths, where a parametric stream is used.

A single interval that combines them hides which of the two is driving the width, and the two have different remedies: more history, or more replicates.

#### 4.11 Arms and pairing

Every arm runs on the same start dates and the same trade sequence as its control. The statistic is the **paired difference** between arms, attempt by attempt. Unpaired differences on 85 attempts are dominated by which starts happened to be lucky.

---

#### 4.12 Executable enforcement of the aggregate 1 percent trade-idea cap

The cap is enforced at order admission, not at reporting, and it is enforced on the aggregate rather than per strategy.

On every proposed order the engine computes the aggregate exposure of all open positions in the same instrument and the same direction, plus any position in that instrument reopened within ten minutes of a losing close, expresses that aggregate as a percentage of the starting balance, and rejects the order if the aggregate would exceed 1 percent.

Two conduct constraints are identified in the firm's material and neither is enforced by the rules above, which is stated rather than papered over.

Hedging. The material identifies hedging as prohibited but does not define it. A simulator that guessed at the definition would be enforcing a rule the firm has not stated, and one that ignored it would be modelling a practice the firm prohibits. Neither is acceptable, so the constraint is recorded as an unresolved convention: the run must not claim to enforce a hedging prohibition, and the definition has to be settled by the owner against the firm's own wording before any run reports compliance.

The twenty-lot maximum per click or trade. This one is published and can be enforced: order admission rejects any single order whose size exceeds twenty lots, and rejects a crypto order above one lot, with the rejection recorded and counted. It is enforced at admission in the same place as the 1 percent trade-idea cap, and a run that does not implement it may not claim to.

The aggregation is by instrument and direction, not by strategy. Two different rules holding the same instrument in the same direction share one 1 percent budget; a second order in gold long while a gold long is already open is admitted only if the combined risk stays inside the ceiling, and is otherwise rejected.

The preceding loser and the ten-minute window are part of the aggregation, not an afterthought. The check is not merely a scan of currently open positions. For a proposed order in instrument X and direction D, the aggregated risk is the sum of: the risk of every open position in X and D; the risk of every position in X and D that closed at a loss within the previous ten minutes of the proposed order's timestamp, measured from the losing close; and the proposed order's own risk. A position that has already closed at a loss therefore still consumes budget for ten minutes, which is the firm's stated trade-idea condition and the reason a re-entry immediately after a stop is not a fresh 1 percent. The same rule applies when the closed loser was opened by a different strategy, because the cap is per trade idea and not per strategy.

An implementation that only inspects open positions would admit a re-entry the firm's terms forbid and would overstate the executable trade count. The check is therefore specified as above, and the run record must state that the ten-minute rule was applied.

A rejected order is recorded with its rejection reason and counts as no trade: it is not a skipped trade in the streak sense, it does not consume a trading day, and it must be reported as its own count, because a rule that is silently truncated by the cap is a different rule from the one that was tested.

The ten-minute re-entry window is measured from the losing close, on the same instrument, regardless of which strategy closed it.

#### 4.13 Concurrent positions and missing intraday paths

When several positions are open at once, the floor and the daily limit are evaluated on the aggregate mark-to-market at every bar close. The intrabar figure is not a simultaneous excursion, because OHLC extremes from different instruments do not establish that their worst points coincided, as 4.14 D2a states: what is computed intrabar is an upper bound, being the sum of each open position's own worst excursion on that bar, together with a lower bound computed on closing prices. The operative wording here is bound, not excursion, and no result may describe it as an observed account path.

When the engine cannot see inside a bar it assumes the adverse path. The floor is treated as breached if the bar's adverse extreme would breach it, and no credit is given for the order in which the favourable and adverse moves occurred inside that bar. This is the same conservative convention the research engine uses when a bar touches both stop and target, and it is stated here so that the two are visibly consistent.

A position open across a session boundary or a weekend gap is marked at the first available price after the gap. A gap through the floor is recorded as a breach at the gap price, not at the floor, and the breach is attributed to the gap rather than to the strategy.

Where data is date-only and carries no time of day, the engine cannot place a trade on one side or the other of the daily reset hour, and this is reported as a limitation of the data rather than resolved by assumption.

#### 4.14 Event-driven architecture, and the restriction the data forces

The sequential trade step in the earlier draft was contradictory: it advanced one trade at a time while claiming to model an account whose positions overlap. It is replaced by a specification of the event-driven model, and by an explicit restriction on what the current data can support.

**D1. The event-driven model, specified.** The unit of state is the account, not the trade. The model is driven by a chronologically ordered event queue containing four event types: entry, exit, daily reset, and mark. An entry event opens a position with an instrument, direction, size, entry price, stop price and target price. An exit event closes a position at its exit price and books realised P&L. A daily-reset event recomputes the baseline as the maximum of balance and equity at 00:00 platform time and fixes that day's floor. A mark event updates the floating P&L of every open position at the current price.

Deterministic event ordering. Events at the same timestamp are processed in this fixed order, and the order is part of the specification rather than an implementation detail: first a valuation of every open position at the reset instant, then the daily reset, then exits, then marks, then entries. The valuation comes before the reset because the firm's baseline is the higher of balance and equity at 00:00, and equity at that instant can only be computed by marking every open position at the reset price; a reset applied before that valuation would fix the day's floor on stale equity. The reset precedes exits because a trade closing at that instant must be tested against the baseline of the day it closes in, not the previous one. Exits precede entries because a close frees both realised balance and trade-idea budget, and an entry that could only be admitted after a close must be admitted in the same cycle rather than the next. Marks are processed between exits and entries so that floating equity used to test the floor reflects every exit already booked and no entry not yet admitted.

Order admission when several strategies compete. When more than one strategy generates an entry at the same timestamp and they compete for the same trade-idea budget, admission is by ascending strategy identifier, a stable ordering fixed before the run. An order that would breach the aggregate 1 percent budget is rejected and recorded with its reason; the next order in the sequence is then tested against the budget that remains. Rejected orders are counted separately from skipped orders, and a run must report both.

At every event the model computes aggregate equity as balance plus the sum of floating P&L over all open positions, tests the floor and the daily limit against that aggregate, tests the aggregate same-instrument same-direction exposure against the 1 percent trade-idea cap, and records any breach with its cause. Two positions breaching on the same event are recorded as one breach with two attributed causes, not as two breaches. Phase transition is itself an event: at the moment phase 1 closes, the account is replaced, the floor and target are re-based on the initial size, and open positions are either carried or closed according to the declared convention.

**D2a. Cross-instrument simultaneity is not observable from bar data, and the wording that follows is bound by that.** OHLC extremes from different instruments do not establish that their worst excursions occurred at the same moment. Two positions in gold and Nasdaq can both show a worst intrabar excursion on the same bar without those excursions having coincided, and a model that adds them has constructed an upper bound on the drawdown rather than measured a drawdown. The model therefore does not present a bar-level worst-case sum as an observed account path. It reports a labelled bound: the sum of per-position worst excursions on the same bar, described as an upper bound on the simultaneous drawdown, together with a lower bound computed on closing prices only. A synchronised tick or one-minute panel across instruments is what would be required to establish simultaneity, and it is recorded as missing evidence in the blocker register.

**D2. Adverse excursion, three separate things.** The model must never represent every trade as having reached its stop. Three quantities are distinguished and reported separately: the reconstructed observed excursion, being the worst floating loss actually recorded for the position from mark events; the stop-based worst-case bound, being the assumption that the position reached exactly its stop and no further; and the sensitivity assumptions, being a set of declared excursions between the two. A bound is labelled a bound and is never presented as a historical equity path.

**D3. The fundamental limitation.** The trade records available to this programme carry exit dates and no time of day, and do not carry entry price, stop price, exit timestamp or exit price. Date-only records cannot establish intraday daily-loss compliance: two trades that closed on the same day cannot be ordered inside that day, so a daily limit that was touched and recovered cannot be distinguished from one that was not. The model therefore cannot claim that the actual daily breach probability, or the historical equity path, can be reconstructed from these records. That claim is withdrawn and is not made anywhere in this document.

**D4. Sizing, fully defined.** Two sizing rules, both to be reported. Fixed fraction: risk_amount = r x initial_balance, constant for the attempt. Floor-aware: risk_amount = r x balance x m, with m = clip((equity - floor) / (k x initial_balance), 0, 1). The parameter k is declared per run and has no default; r is declared per run. The risk reference is declared per run as one of initial balance, current balance or equity, and both phase-specific references are reported if both are used.

The contractual ceiling binds every sizing alternative. The maximum permitted risk parameter is r = 1 percent, and no run may declare a higher r for an evaluation attempt. The reference balance for the cap is the initial account size of the phase, not the current balance and not equity: the contract caps risk per trade, trade idea or position at 1 percent of the account size, and a sizing rule referencing a grown balance would silently exceed the cap as the account grows. The rule preventing that is a hard clip: after the floor-aware multiplier and lot quantisation, the position's risk is recomputed at the actual lot size and, if it exceeds 1 percent of the initial size for the phase after trade-idea aggregation, the order is rejected rather than reduced to fit. Rejecting rather than shrinking keeps the R normalisation exact; a shrunk position would carry a different risk per trade and would break comparability between trades.

Instrument parameters are not asserted in this document, because the broker's contract specification is the only authority for them and it has not been read into the record. Each of the following is a required field per instrument, recorded from that specification before any run: contract size, tick size, tick value, minimum lot, lot step, and the currency of the account against the currency of the instrument's P&L. They are listed as missing evidence in the blocker register. Lot quantisation, one rule. The required size is computed from the risk amount and the stop distance, then rounded down to the nearest multiple of the lot step. The skip condition is applied to the post-quantisation size: if the rounded size is zero, the order is a skip, recorded with the risk it avoided. An earlier subsection of this section used a half-lot threshold instead, which disagreed with this rule; that threshold is withdrawn and the post-quantisation test governs everywhere, including the worked example in 4.6. Trade-idea aggregation follows 4.12: same instrument and same direction, plus any re-entry within ten minutes of a losing close, share one 1 percent budget.

**D5. Phase transition and the day-60 cutoff.** The phase-reset convention is an assumption supported by three statements in the firm's material and contradicted by none: a new account, a target measured off the initial size, a floor measured off the starting size. It is labelled an assumption and the alternative, carried through without reset, is retained as a sensitivity. One primary day-60 convention is chosen: positions still open at the cutoff are closed at the last available mark and counted as resolved, and an attempt with no resolution at day 60 is censored, not failed. Censoring and failure are reported separately and are never merged into one rate.

**D5b. Four kinds of number, kept apart.** Every figure this section produces is labelled as one of four, and they are never mixed in one table. Actual historical pass probability: not reconstructable from the records available, because they lack timestamps and price paths, and therefore not reported at all. Modelled scenario pass probability: the output of the event-driven model under a stated set of assumptions, labelled a scenario and never an empirical frequency. Conservative bounds: the upper and lower drawdown bounds from D2a, labelled as bounds with the construction stated. Outcomes that cannot be estimated: named, with the reason, rather than omitted or filled.

A scenario bound is never reported as an empirical pass probability. Where a reader could confuse the two, the label is repeated in the sentence carrying the number.

**D6. Baseline contamination.** The frozen baseline used knowledge of the full history: its parameters were published, but its evaluation was on data that the programme had already examined. Absolute pass-probability estimates derived from it are therefore not unbiased out-of-sample estimates, and no such estimate is described as one.

### 5. Outputs

For each arm, report:

| Output | Definition |
|---|---|
| **Probability of passing both phases** | Fraction of attempts reaching the phase-2 target with all positions closed, at any time inside the window |
| **Probability of breaching any rule** | Fraction of attempts breaching the floor, the daily limit or inactivity, split by cause |
| **Distribution of completion times** | Calendar days from start to the close that completes phase 2: median, 25th and 75th percentile, and the full survival curve |
| **The same three inside 60 calendar days** | Each of the above restricted to completions on or before day 60, with attempts unresolved at day 60 reported as censored rather than as failures |

Supporting detail, fixed for every run so results are comparable: phase-1 rate; phase-2 conditional rate; eventual completion with no time limit; stall rate; executed and skipped trades with skip reasons; maximum floating drawdown; maximum simultaneous exposure; worst combined same-direction risk; weekend-held positions; estimated fee cost per funded account.

---

### 6. Reproducibility checklist

A run is reproducible when a reader can answer all of these from the record:

1. The exact rules used, with the reading date of each source page.
2. Which phase-boundary convention was used (§3.1), and the sensitivity to the other.
3. The sizing rule, its parameters, and the multiplier formula if one is used.
4. The lot step and contract specification for every instrument.
5. The cut convention at day 60.
6. The block length, the number of blocks, the number of resamples and the seed.
7. The number of paths, for a parametric stream.
8. Code hashes, and the result of a reconciliation run against the frozen baseline.
9. The cost basis: commission, spread and swap per instrument, and whether `R` is net or gross.

The programme's own guard is a **field-by-field comparison of every attempt against the previous engine**, with the new switches at their defaults: 85 attempts compared, 0 mismatches, before any new number is read. A port that cannot pass that test is not a port.

---

### 7. Limitations

- **No intraday path before 2026 for gold.** Three of the four cells can only be simulated on a trade-level approximation for the whole history. Every gold result is approximate and must be labelled so.
- **The entry-bar question is unresolved.** A quarter to a half of the book's trades enter and stop out on the same recorded day (23.4 percent for gold A3, 50.4 percent for Nasdaq A3, full history). Whether that is legitimate depends on where the entry sits inside the bar, which the trade files cannot show, because they record dates and no prices.
- **Date-only data.** No stream carries a time of day, so the daily reset hour cannot affect a breach count, and a close that happened after the boundary is filed one day early.
- **The trade files do not record exit type.** The `exit_kind` column is the constant string "trailed" on every row of every cell, so a port cannot be reconciled against them by exit type.
- **The frozen baseline was developed with knowledge of the full history.** A paired comparison still measures an increment correctly, but the absolute level of the control is optimistic and must be labelled as such wherever it appears.

---

### 8. Sources

All read 15 December 2026.

| Page | URL |
|---|---|
| 2 Step Standard (targets, max loss, daily loss, min days, phase 2 credentials, inactivity) | https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard |
| Terms and Conditions (8(b), 8(c), 8(d), 9(b), 9(d), 9(e), Appendix A) | https://fundingpips.com/terms-and-conditions |
| Responsible Trading Policy, help centre version | https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy |
| Trading Conduct and Security Standards (forbidden strategies, hedging) | https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards |
| Understanding Trading Mechanics (trading-day definition, worked loss examples) | https://help.fundingpips.com/hc/en-us/articles/44559256768529-Understanding-Trading-Mechanics |
| FundingPips Legacy Rules (28 September 2026 cut-off) | https://help.fundingpips.com/hc/en-us/articles/51307058233361-FundingPips-Legacy-Rules |

---

## 9. Experiment ledger: linked record types

The ledger is four linked record types, not one flat row. A parent experiment record holds what was declared; a configuration record holds each parameter combination; a run record holds each execution, including the ones that failed or were abandoned. Records are immutable once written: results are appended, never edited into a declared field, and a record that must change is superseded by a new one that names the one it replaces.

### 9.1 Parent experiment record

Fields: experiment id; specification version, being the version of this document the hypothesis was registered under; date declared; hypothesis id and its one-line rationale; declared direction of effect; approval reference, being the gate that authorised it; discovery partition; validation partition, the word naming an intended role and carrying no claim of independence (7.3); additional-instrument partition, historically designated unseen; the overall multiplicity family, being the full list of configuration ids in it and the total count; the nominal reference threshold derived from that count, recorded as a nominal reference and not as the operative threshold, with the calibrated threshold left to the run record in 9.3; the preregistration text reference; the frequency-adjustment method, meaning how executable trades per 60 days will be counted; the declared decision rule, being the threshold and the hurdle both required; the refutation criterion, being what result would count as refuting the hypothesis, written before the run; the gate approvals and their timestamps, being which of gates A, B and C authorised this experiment and when; and the status, which is declared, running, complete or stopped early with the reason.

A parent record is never edited after execution. Results are appended as child and execution records, and a change of definition, direction, parameter or partition creates a new parent record naming its predecessor.

### 9.2 Configuration record

One per parameter combination. Fields: configuration id; parent experiment id; the exact mechanical definition, which is the text that two programmers would implement; grid position, being the value of every parameter in this combination; duplicate screen result, meaning whether this configuration is a mirror or duplicate of another and which one it counts as for multiplicity; implementation A reference and implementation B reference; gate status, being passed, failed with the count or entry or exit mismatch, or not run; and, appended after execution, the discovery result, the validation result and the additional-instrument persistence result, each with trade count, mean R, plain t and block-bootstrap t. The third field is named a persistence result and not an unseen result, because the additional instruments are exposed to the earlier families and shapes and cannot supply independent confirmation. The word validation in the second field names an intended role and carries no claim of independence, on the same reasoning as 7.3.

The relationship between the two statistics recorded here. The block-bootstrap t in this record is the observed mean divided by the block-bootstrap standard error, as defined in 7.6; it is a descriptive dependence-adjusted standardisation and it is not compared with any threshold in this document, because no calibrated threshold exists. The max-statistic procedure in 7.6 is the proposed confirmatory method, and its calibrated threshold, when it exists, will be recorded in the calibration fields of the run record described in 9.3. A configuration record may therefore carry a block-bootstrap t and no calibrated decision, and that combination means exactly what it says: the dependence-adjusted figure was computed, the confirmatory test was not available, and no pass is recorded.

### 9.3 Run record

One per execution, including every failed and abandoned run. Fields: run id; configuration id; date and time started and finished; code hash; dataset hash; random seeds, being the entry-randomisation seed, the date-shift seed and the bootstrap seed; execution settings, being cost constant, stop and target multipliers, expiry, session timezone and bar timeframe; the frequency-adjusted hurdle computed for this run; the executable trade count used to compute it and how it was counted; the null settings, being eligible population size, sampling unit, replicate count, the interval recorded and both values obtained: the decision is two-sided, so the record carries both endpoints of the central 95 percent interval, the 2.5th percentile and the 97.5th percentile, together with the observed mean R and a statement of which endpoint it fell outside, or that it fell outside neither. A record carrying one endpoint is incomplete and may not be read as a two-sided decision: the original field recording a single 95th percentile, and the round-six field recording only the 97.5th, are both superseded here; the bootstrap settings, being block definition, replicate count and the standard error obtained; the calibration record, being the max-statistic method identifier and version, the list of the 22 configuration identifiers in the family, each configuration's centred and studentised statistic, the replicate-level maximum statistic for each of the 1,000 replicates, the calibrated family threshold obtained from the 0.95 quantile of those maxima, together with a statement of whether it equals the nominal reference threshold of 7.5, which is a result the calibration may produce and never an assumption, the block-sampling specification and seed, and the calibration verification artefact with its status, one of not run, run and passed, or run and failed. These fields are empty in every record written so far, because no calibration has been run, and they are defined now so that the future decision procedure can be audited against them rather than reconstructed afterwards; and the outcome, which is complete, failed with the error, or abandoned with the reason.

### 9.4 Gate-decision record

A fourth record type, separate from the three above and durable for the life of the programme. Fields: gate identifier, being A, B or C; exact document version, being the file hash and line count of the package the decision applies to; reviewer identity or role; decision date; decision status, being approved, conditionally approved or rejected; every condition attached to the decision and every unresolved objection, quoted rather than summarised; and the explicit scope of what the approval authorises, being which documents, which hypotheses and which configurations.

A gate decision applies only to the exact version it names. A later revision does not inherit an approval, and a decision recorded against an earlier hash has no force over a later one. Where a gate is conditionally approved, the conditions are themselves records and each is closed by a named artefact rather than by assertion.

### 9.5 Combined verdict field on each configuration record

Every configuration record carries a final verdict field showing the result of each of the six decision conditions in section 7.5, in order, and the reason for the verdict. The field is written as a sequence rather than a single word, so a reader can see which condition failed: gate status, provenance status, matched-null result, date-shift result, calibrated-inference result, hurdle result, then the combined verdict and its reason. A configuration that fails at condition 1 shows the remaining conditions as not evaluated rather than as failed, because an unevaluated condition is not evidence of anything.

### 9.6 Rules that bind the four record types

A configuration record with no gate status cannot carry a result. A run record that is failed or abandoned is kept and counts in the multiplicity family, because it consumed a test. The number of parent experiment records is never conflated with the number of configurations: one experiment can carry many configurations, and the multiplicity family is counted in configurations, not in experiments. The number of configuration records in a family must equal the count used to derive the threshold in section 7.5, and if it does not, the threshold is wrong and must be recomputed before any result is read. A parent experiment record may not be edited after execution: a change of definition, direction, parameter or partition creates a new parent record that names its predecessor.

### 9.7 Fields deliberately absent

The best configuration, the second-best, and any ranking within a grid. Reporting the maximum of a grid is what produced the 4.899 bar in the first programme and it is not repeated.

---


---


---


---

# Change log, round six, retained as the historical record of that round

This block is the round-six change log exactly as published in the round-six package. It is retained because the round-seven file is now the only complete version of the package in circulation and the round-six record would otherwise exist only in a superseded file. Nothing in it is amended, and no entry in it is treated as evidence that a correction exists in operative text; the round-seven matrix checks the sentences.

Categories: D documentary, M mathematical, X methodological, O owner decision.

**1. Section 2 item 24, held-out set.** Defect: the row asserted a held-out set never touched by any decision for the eight additional instruments, contradicting item 17, 1.17, 4.3, 7.3 and the round-five A3 entry. Correction: the row now records that no such set exists, that the eight are exposed to the families and shapes, and that nothing in the package is genuinely untouched. Reason: a held-out claim the record does not support is the most damaging kind of error in this document. Source: V. Category D. Review required: yes.

**2. Section 7.3, four-way distinction.** Defect: the words unseen, untouched and out-of-sample were used for four different things across the package. Correction: 7.3 now defines them once, as historically designated unseen instruments; instruments unseen with respect to a new hypothesis; instruments exposed to earlier research; and genuinely untouched data, of which there is none. The distinction is repeated in the section 2 rows and in 4.3. Reason: one word was carrying four claims. Source: V. Category D. Review required: yes.

**3. Section 7.4, the surviving old algorithm.** Defect: round five introduced the entry-day joint sampler and then reproduced the former trade-level procedure in a second Step 4 and the paragraph after it, so the change log claimed a replacement that had not happened. Correction: the obsolete procedure is deleted rather than annotated, the steps renumbered consecutively, and the section now contains one algorithm. Reason: the operative text is what a reviewer reads; a change log cannot substitute for it. Source: V. Category D. Review required: yes.

**4. Section 7.4, the impossible candidate-day condition.** Defect: a candidate day had to be within 1 to 250 days of the original and in the same calendar month-of-year, which cannot both hold. Correction: the defect is documented in the section, and three replacement rules are specified: no seasonal match with same-weekday excluded; same-quarter match; or same month-of-year across years. The choice is recorded as an owner decision and is not made here. Reason: repairing it means choosing a seasonal-matching rule, which is methodological, not documentary. Source: A. Category X and O. Review required: yes.

**5. Sections 7.4 and 7.5, two-sided rejection region.** Defect: 7.5 declared a two-sided alternative while 7.4 required only that the observed mean exceed the 97.5th percentile, which is an upper-tail test. Correction: the rejection region is the central 95 percent interval, so the observed mean must be above the 97.5th or below the 2.5th percentile; the same rule applies to the date-shift null; and the document states that a significantly negative mean is a finding against the declared direction, reported as such. Reason: an upper-tail comparison is not a two-sided test and the earlier text implied it was. Source: M. Category M. Review required: yes.

**6. Section 7.6, the max-statistic specification.** Defect: the method was described in outline only, and the phrase "bootstrap standard error computed from the same resample" did not say which resample, which trades or which denominator. Correction: the section now defines a block as one individual calendar month with empty months retained; the sampling procedure; the use of one common index sequence across all configurations; the handling of missing months and unequal sample counts; the replicate standard error as the sample standard deviation of the drawn R values divided by the square root of the number drawn, with the studentised statistic defined against the observed mean; the construction of the replicate maximum over 22 configurations; the 0.95 quantile as the threshold; the evidence that would justify joint null exchangeability and subset pivotality; and the coverage verification that would be required later. It remains a proposal and does not claim family-wise control by construction. Reason: a method that cannot be implemented from its own description is not specified. Source: P. Category X. Review required: yes.

**7. Section 5, H4.** Defect: the register declared positive effects for shallow and short pullbacks and negative for deep and long, with a sign-changing turning point, while the mechanical definition generates signals only for shallow pullbacks inside a duration cap. Correction: the register is narrowed to the relationship the definition tests; the broader claim is recorded as an untested separate hypothesis that would need its own definition, direction and allocation; and no turning point is invented. Reason: a hypothesis and its definition that disagree cannot both be registered. Source: A. Category D. Review required: yes.

**8. Section 7.8, stopping rule.** Defect: the rule said that if H1 and H2 both fail, a third would be measuring the same absence, which the stated differences between the hypotheses do not support. Correction: an early stop is now described as an owner-selected resource limit, with the explicit statement that a failure of two hypotheses establishes nothing about the others and that any unrun hypothesis is recorded as unrun. Reason: an inference dressed as a resource decision is still an unsupported inference. Source: A. Category D and O. Review required: yes.

**9. Section 8, 4.6 lot quantisation.** Defect: 4.6 still skipped sizes below half a minimum lot and hard-coded a 0.01 lot step, contradicting 4.14 and asserting an unverified value. Correction: one rule, round down to the broker's actual lot step, skip if the post-quantisation size is below the broker's actual minimum tradable lot, minimum lot and lot step not assumed equal, neither assumed to be 0.01, both kept in the missing-evidence register. Reason: two rules produce two trade counts and a hard-coded step is an assumption dressed as a fact. Source: M. Category D. Review required: yes.

**10. Section 8, hedging and the lot cap.** Defect: hedging was identified as prohibited but undefined, and the twenty-lot cap was published but not enforced in order admission. Correction: the twenty-lot cap and the one-lot crypto cap are enforced at admission and a run that does not implement them may not claim to; hedging is recorded as an unresolved convention, because guessing its definition would enforce a rule the firm has not stated and ignoring it would model a prohibited practice, and the definition is left to the owner. Reason: a simulator must not claim to enforce a constraint it does not implement. Source: R for the published cap, M for the hedging definition. Category X and O. Review required: yes.

**11. Section 8, 4.13 bound wording.** Defect: 4.13 referred to a worst simultaneous excursion while 4.14 explains that cross-instrument simultaneity is not observable. Correction: the intrabar figure is described as an upper bound, being the sum of each open position's own worst excursion on the bar, with a lower bound on closing prices, and no result may describe it as an observed account path. Reason: two sections cannot describe the same quantity as a measurement and a bound. Source: M. Category D. Review required: yes.

**12. Section 8, 4.4 date-only statement.** Defect: the sentence that the reset hour does not move a breach count on date-only data could be read as implying the platform day is reconstructable. Correction: the sentence is now explicitly a statement about a mechanical artefact of date bucketing, followed by the operative conclusion that the data cannot establish intraday daily-loss compliance and that no breach count from it is an estimate of the actual daily breach probability. Reason: a true statement about an artefact must not imply a false conclusion about the data. Source: V. Category D. Review required: yes.

**13. Section 9.2, the third result field and the two statistics.** Defect: the field was named "unseen result", inconsistent with the exposure history, and the ledger did not say how the block-bootstrap t relates to the proposed max-statistic method. Correction: the field is renamed the additional-instrument persistence result; and the section now states that the block-bootstrap t is a descriptive dependence-adjusted standardisation compared with no threshold, that the max-statistic method is the proposed confirmatory procedure whose threshold would be recorded in 9.3, and that a record carrying a block-bootstrap t and no calibrated decision means exactly that. Reason: the ledger must not imply that an unimplemented method produced a result. Source: V. Category D. Review required: yes.

**14. Header, arithmetic disclosure.** Defect: the opening statement said the only arithmetic was counting configurations and reconstructing thresholds, which understated the Cornish-Fisher approximation used in 1.13. Correction: the header now names all three, and labels the third as an analytic approximation applied to a critical value already in the record rather than a computed quantile. Reason: the statement about what was computed must itself be accurate. Source: M. Category D. Review required: yes.


---

# Clause-by-clause change log, round seven

Categories: D documentary, M mathematical, X methodological, O owner decision. Each entry names the clause, the defect, the correction as applied, the reason, the evidence label and the category. A clause is recorded as corrected only after its operative sentence was read back in the assembled file; the matrix below is where that reading is recorded.

**1. Section 7.5, H4's declared direction in the sidedness paragraph.** Defect: the paragraph listed H4 among the hypotheses declaring a direction and described it as "positive for shallow and short pullbacks and negative for deep and long ones", which is the claim section 5 withdrew in round six. It survived because round six corrected the register in section 5 and the change log recorded the correction, while the operative sentence in 7.5 was never read back. Correction: H4 now reads "H4 declares positive for shallow and short pullbacks only, the deep-and-long reversal having been withdrawn from the register in section 5 as untested and unregistered". The count of five direction-declaring hypotheses is unchanged, because H4 still declares one direction. The deep-and-long reversal is not defined, not given a direction, not given a turning point and not given a multiplicity allocation anywhere in this document. Reason: two sections cannot register different hypotheses under one identifier. Source: V for the section 5 text, A for the reading. Category D. Review required: yes.

**2. Section 7.5, the rationale for the uniform two-sided allocation.** Defect: the paragraph justified the allocation partly on the ground that "H4's declared direction is two-sided within itself", a premise that correction 1 removes, so the justification rested on a withdrawn claim. Correction: the paragraph now records that the earlier ground is withdrawn and gives three grounds that do not depend on any hypothesis's direction. The null comparisons in 7.4 are two-sided by construction, so a one-sided confirmatory test would not be the same test. Allocating different alpha between configurations would need a basis defensible before any data is seen, and none is available. A two-sided test is the more conservative of the two for a declared direction, so the choice cannot manufacture a pass. The cost is stated rather than hidden: for the five direction-declaring hypotheses a two-sided test spends half its alpha in the tail the hypothesis does not predict, loses power, and that loss is not compensated anywhere in the protocol. Reason: a justification must not outlive its premise. Source: A. Category D. Review required: yes.

**3. Section 5, H4's mechanism sentence.** Defect: "a deep or long pullback indicates it is not" was the only remaining place in section 5 where the withdrawn reversal could be read as part of the registered hypothesis. Correction: a qualifier now states that the clause is the contrast that motivates the narrow claim and is not a registered direction, and points to the paragraph recording the reversal as unregistered and untested. Reason: qualification rather than deletion, because the contrast is why the narrow hypothesis is worth testing at all. Source: A. Category D. Review required: yes.

**4. Section 6, H4's mechanical definition, checked and unchanged.** No declared-direction sentence exists in section 6. The definition generates signals only for depths in the shallowest third within the duration cap, which is what the narrowed register claims. The section was checked for a direction claim and none was found, so no correction was required. Reason: a section cannot be corrected for a claim it does not make, and silence in the matrix would have been indistinguishable from an unchecked location. Source: V. Category D. Review required: no.

**5. Section 7.5, nominal reference threshold against operative threshold.** Defect: the family paragraph gave 3.052 and the section did not say that this is a nominal reference rather than the threshold the decision rule uses, so 3.052 could be read as operative. Correction: the paragraph now says "nominal reference threshold", and a new paragraph separates the two quantities. 3.052 conditions only on the count. The calibrated threshold conditions on the joint dependence of the 22 statistics, and its value depends on that dependence: under independence it would sit close to the nominal reference, and under strong positive dependence it would be lower, approaching the single-comparison two-sided 5 percent normal quantile in the limit. Those are properties of the construction and neither is asserted as the value this family will produce. The paragraph states that nothing in the document asserts equality, that only an authorised calibration could establish it, and that until one exists condition 5 cannot be satisfied by any configuration. Reason: two thresholds that condition on different things must not be presented as one number. Source: M for the construction, V for the published figure. Category D and M. Review required: yes.

**6. Section 7.5, the null comparison percentiles.** Defect: the family paragraph said "the null comparisons use the 97.5th percentile", naming one tail after round six had made the comparison two-sided. Correction: the sentence now says the comparisons are two-sided and use both tails, the 2.5th and the 97.5th. Reason: this is the same defect the round-six change log said it had fixed in 7.4 and in conditions 3 and 4, surviving in the paragraph that states the family. Source: M. Category M. Review required: yes.

**7. Section 7.1, the closing paragraph.** Defect: it said a hypothesis clearing "t = 3.052" and not clearing its hurdle has failed, which makes the nominal reference the operative bar at the point where the decision is applied; and it said results are reported "on the unseen instruments". Correction: it now names the nominal reference threshold of 3.052 and the calibrated threshold of 7.6 once one exists as two separate bars, and it names the additional instruments with the persistence qualification and a reference to 7.3. Reason: a nominal figure used in the operative sentence becomes operative by use. Source: M. Category D. Review required: yes.

**8. Section 7.8, the stopping rule's threshold sentence.** Defect: "the threshold stays at 3.052 for every hypothesis that is run" asserted the equality the owner forbade asserting without an authorised calibration. Correction: the paragraph now keeps the family fixed at 22 for the calibrated threshold as well, states that an early stop changes which configurations carry a result and not the family, states that the nominal reference stays at 3.052 because the count does not change, and states that the operative threshold is the calibrated one and is not asserted to equal 3.052. Reason: an equality asserted for convenience is an unauthorised result. Source: A. Category D. Review required: yes.

**9. Section 9.1, the threshold field on the parent experiment record.** Defect: the record held "the threshold derived from that count", with no distinction between nominal and calibrated. Correction: the field is the nominal reference threshold derived from the count, recorded as a nominal reference and not as the operative threshold, with the calibrated threshold left to the run record in 9.3. Reason: a single threshold field invites the two quantities to be conflated at the point of entry. Source: A. Category D. Review required: yes.

**10. Section 9.3, the null settings field on the run record.** Defect: the field carried the percentile used, corrected in round six to 97.5, which is one endpoint of a two-sided decision. Correction: the field now requires both endpoints of the central 95 percent interval, the 2.5th and the 97.5th, together with the observed mean R and a statement of which endpoint it fell outside or that it fell outside neither; and the section states that a record carrying one endpoint is incomplete and may not be read as a two-sided decision. Reason: the ledger is what a later reader will have, and one tail records half a test. Source: M. Category M. Review required: yes.

**11. Section 9.3, the calibration record's threshold field.** Defect: the calibrated threshold was recorded as "the 1-0.05 quantile" and nothing required the record to say whether it equals the nominal reference. Correction: the field is the 0.95 quantile, and it now carries a statement of whether the calibrated threshold equals the nominal reference, which is a result the calibration may produce and never an assumption. Reason: the equality is an output of the calibration and belongs in the record as an output. Source: A. Category D. Review required: yes.

**12. Section 5, the closing paragraph.** Defect: "on the unseen instruments separately", in the sentence that says what every result must report. Correction: the additional instruments, with a sentence stating that the figure is persistence evidence and not independent confirmation, and a reference to 7.3. Reason: the owner named this paragraph, and it is the last place in section 5 where the word could be read as a purity claim. Source: V. Category D. Review required: yes.

**13. Sections 1.3a, 1.15, 1.17, 1.20, 2, 4.1, 4.3, 4.5, 7.3, 9.1 and 9.2, terminology.** Defect: eleven further operative locations used unseen, out-of-sample or untouched in ways that could be read as independent confirmation. Correction: each is relabelled to the additional instruments, marked as a historical designation, or qualified in place with a reference to 7.3, and no historically accurate description is deleted. The full list with the disposition of each occurrence is in the terminology audit below. Reason: a qualification in one section does not reach another. Source: V. Category D. Review required: yes.

**14. The operative-text consistency matrix, rebuilt.** Defect: the round-six matrix marked agreement in rows it had not checked. Its row for H4 named sections 5 and 6 and marked agreement yes, which was true of section 5 and said nothing about 7.5, where the contradiction was. Its row for the ledger recorded "97.5th percentile recorded" and marked agreement yes against a rule the same revision had made two-sided. Correction: the matrix is rebuilt from operative sentences. Every location is named, the operative rule is reproduced from the assembled file, contradictions are listed, and agreement is marked only where the reproduced sentences agree. Reason: a matrix that restates the change log is not an audit, and the round-six matrix was the second document in a row to claim a consistency its own sentences did not have. Source: V. Category D. Review required: yes.

**15. The round-six change log, retained.** No correction. The round-six log is retained in full above, because the round-seven file is now the only complete version of the package in circulation and that record would otherwise exist only in a superseded file. It is marked as historical and no entry in it is treated as evidence about operative text. Reason: preserve the historical record. Category D. Review required: no.

**16. Header.** Updated to round seven: the title, the gate status line, the no-computation statement, and a section stating what round seven changes and that round six's corrections stand. The statement about historical results now marks "out-of-sample" as a label used at the time and refers to 7.3 for what such a label may be taken to mean. Reason: the header is the first operative sentence a reader meets. Source: A. Category D. Review required: yes.

Count by category: 13 documentary (1, 2, 3, 4, 7, 8, 9, 11, 12, 13, 14, 15, 16), 3 mathematical (5, 6, 10), 0 methodological, 0 owner decisions taken. Entry 5 is counted once, under both D and M in its own line, and once in the total.

---

# Terminology audit, every occurrence

The owner asked for every occurrence of six terms to be found and made consistent with 7.3. This is the complete list of operative locations in the assembled file, with the disposition of each. Counts are of the operative sections 0 to 9 of the assembled file. The round-six change log, the round-seven change log, this audit and the consistency matrix quote the terms and are not included in the counts.

Terms searched: unseen, held-out, untouched, out-of-sample, independent confirmation, validation.

| term | occurrences | locations and disposition |
|---|---|---|
| unseen | 24 | Header: describes the correction, no claim. 1.1 instruments row: "historically designated unseen", with the sentence that the word is historical and that 7.3 defines what it does and does not mean. 1.3a: relabelled, the Donchian run on the additional instruments. 1.15: three partition labels, each now "historically designated unseen" and each followed by its exposure, and the heading no longer uses the word; the single-sample sentence now reads "labelled unseen at the time". 1.17: the comparison is renamed the additional-instrument comparison, with the word retained only as the historical designation; "seven usable additional instruments"; "pooled on the additional instruments". 1.20: "the eight additional instruments, historically designated unseen". 2 row 18: "Temporal sample, historically designated unseen", with the exposure stated. 2 row 24: states that the eight are "not unseen in any sense that supports independent confirmation". 4.3: "eight additional instruments, historically designated unseen", followed by the statement that the provenance does not support describing them as out-of-sample. 7.1: additional instruments. 7.3: the definitions themselves, which are the rule this audit applies, including the four numbered senses and the table rows. 9.1: "additional-instrument partition, historically designated unseen". 9.2: "named a persistence result and not an unseen result". Change logs and this audit: quoted. No occurrence remains that asserts cleanliness. |
| held-out | 3 | 2 row 24, which is the requirement itself and now records that no such set exists, that the eight are exposed, and that nothing in the package is genuinely untouched. Round-six change log entry 1 and this audit, both historical. No operative sentence asserts a held-out set. |
| untouched | 11 | 1.15: "labelled untouched out-of-sample at the time and now recorded as exposed". 4.3: the statement that none of the partitions is described as untouched. 7.3: the definition of genuinely untouched data, the statement that no untouched window remains for the five originals, and the statement that the programme will not label a partition as untouched validation. 2 row 24. Change logs and this audit. Every operative use either denies the status or marks it as a label used at the time. |
| out-of-sample | 12 | Header: "the runs described at the time as out-of-sample". 1.15: the third-block sentence, marked as a label used at the time. 1.17: "failed on the additional instruments, where the run was labelled out of sample". 4.1: the same qualification. 4.3: the prohibition on describing the eight as the out-of-sample set. 4.5: the report column is the additional-instrument persistence effect. 7.3: the table row "the control run for what was called the out-of-sample comparison", the statement that no result from exposed data may be described as out-of-sample, the definition of the historical designation, and the prohibition on labelling any proposed partition out-of-sample. 7.5 condition 2: "may not be labelled out-of-sample unless a provenance record supports that label", which is the operative rule. 8 D6: no pass-probability estimate is described as an out-of-sample estimate. Change logs and this audit. |
| independent confirmation | 8 | 2 row 17 and row 24: neither the eight instruments nor any set in the package can supply it. 5, closing paragraph: the additional-instrument figure "is not independent confirmation". 7.1: the same statement for the reporting rule. 9.2: the third field "cannot supply independent confirmation". Change logs and this audit. Every operative use denies the claim rather than making it. |
| validation | 21 | Retained wherever it names a partition's intended role, and governed by 7.3, which states that discovery, validation and unseen are descriptions of intended role and not claims about data purity, and by the 7.1 reporting rule. 7.3 also states what validation may and may not do on an exposed window, and that a validation result is evidence of persistence rather than of independence. 9.1 now states in the field itself that the word carries no claim of independence. No occurrence is a purity claim, and none was removed. |

Locations searched and found to contain none of the six terms: sections 0, 1.2 to 1.14 except where listed, 1.16, 1.18, 1.19, 1.21, 3, 4.2, 4.4, 4.6, 6, 7.2, 7.4, 7.6, 7.7, 8 except D6, 9.4 to 9.7. Section 7.5 contains no occurrence of the word unseen, which is recorded here because the owner's list named it as a location to check; the terminology row for 7.5 is therefore empty by inspection and not by omission.

---

# Unresolved-blocker register

Owner decisions are marked O and are separated from missing evidence (M) and proposed methods (P). Round seven added no blocker and closed none: every item below was already open after round six, and the corrections in this round were documentary.

**Owner decisions still required**

| # | decision | why it cannot be made here | label |
|---|---|---|---|
| O1 | Which candidate-day matching rule the matched null should use: A, no seasonal match; B, same quarter; or C, same month-of-year across years | each preserves a different structure and trades one bias for another; it is a methodological choice, not a documentary one | O |
| O2 | Whether the next programme is a persistence study on exposed data or a confirmatory study on genuinely new data | only the owner can authorise acquiring data or accept the weaker claim | O |
| O3 | Whether to authorise the calibration and coverage verification that Gate C depends on | it is computation, which the freeze forbids; without it the operative threshold does not exist and condition 5 of 7.5 cannot be satisfied | O |
| O4 | Whether to fetch data never examined in this programme | a data-acquisition decision | O |
| O5 | How hedging is defined for conduct purposes | the firm's material prohibits it without defining it; guessing would enforce an unstated rule | O |
| O6 | Whether an early stop is taken, and after which hypothesis | a resource decision for the owner, not an inference from the data | O |

**Missing evidence**

| # | item | what would close it | label |
|---|---|---|---|
| M1 | Instrument contract parameters: contract size, tick size, tick value, minimum lot, lot step, currency conversion | the broker's contract specification, read per instrument | M |
| M2 | Entry price, stop price, exit timestamp, exit price in the per-trade record | an export from the engine | M |
| M3 | Minute-level timestamps, without which daily-loss compliance and the executable-trade count cannot be measured | the same export | M |
| M4 | A synchronised cross-instrument panel, without which simultaneity cannot be established | a tick or one-minute panel across instruments | M |
| M5 | Configuration-set assignments for 280, 540, 1,643, 1,923; the abandoned-configuration count; the declared-versus-executed reconciliation | reconciliation against run logs, or recording as permanently missing | M |
| M6 | A derivation for the adequacy of the normal approximation | a recorded derivation, or acceptance of the approximation with its size stated | M |
| M7 | Vendor file identifiers or hashes, build version, saved integrity report and per-count source for the 2023 thinning | the artefacts themselves | R to V if produced |
| M8 | Per-instrument data integrity checks for every instrument except GRXEUR | running them, which is documentary rather than research computation | M |
| M9 | A measured round turn on his account | measurement, not a vendor figure | M |
| M10 | An H1 build for the H5 census | build work, not yet authorised | M |

**Proposed methods, not implemented**

| # | proposal | status |
|---|---|---|
| P1 | The max-statistic calibration in 7.6, which is where the operative threshold would come from | specified, never implemented, assumptions unchecked, coverage unverified, threshold therefore unavailable |
| P2 | The event-driven simulation architecture in 4.14 | specified, not built, and its required data does not exist |
| P3 | The entry-day joint sampler in 7.4 | specified with an unresolved candidate-day rule (O1), never run |
| P4 | The elapsed-time date-shift null | specified, never run |
| P5 | The proxy executable-trade denominator | a screening device, not a measurement |
| P6 | H1 to H6 | provisional and non-operative pending Gate A |

---

# Operative-text consistency matrix, rebuilt from operative sentences

Each row names every operative location, reproduces what the sentence now says, records the contradictions found, and marks agreement only where the reproduced sentences agree. A row marked contradicted names the round-seven entry that closed it. Nothing here is marked in agreement because a change log says so.

| claim | every operative location | the operative rule, reproduced from the assembled file | contradictions found | agree now |
|---|---|---|---|---|
| Gate and freeze status | header line; section 0, all four gate subsections; final status block | "GATE A NOT APPROVED. GATE B NOT APPROVED. GATE C NOT APPROVED. SECTION 8 NOT CLEARED. RESEARCH FREEZE MAINTAINED"; section 0: "nothing downstream of a gate is binding until that gate is passed" | none | yes |
| What arithmetic was done | header, arithmetic paragraph; statement of no research computation, closing | "counting configurations from declared grids; reconstructing the published thresholds from the formula already recorded; and one documentary approximation"; round seven adds no arithmetic | none | yes |
| Held-out data | 2 item 17; 2 item 24; 1.15; 1.17; 4.3; 7.3 | item 24: "absent. The eight additional instruments have been used in this programme for the seven families and the 56 shapes, so they are not held out, not untouched and not unseen in any sense that supports independent confirmation. Nothing in this package is genuinely untouched"; 7.3: "Genuinely untouched data: data that no decision in this programme has ever looked at. On the present record there is none" | none | yes |
| Four senses of "unseen" | 7.3, the four numbered senses and the table rows; referenced from 1.1, 2 rows 18 and 24, 4.3, 9.1, 9.2 | 7.3: historically designated unseen instruments; instruments unseen with respect to a new hypothesis; instruments exposed to earlier research; genuinely untouched data, of which there is none | none after round six | yes |
| Additional-instrument terminology | 5 closing paragraph; 5 rank paragraph; 7.3; 7.5; 9.2; and 1.1, 1.3a, 1.15, 1.17, 1.20, 2, 4.1, 4.3, 4.5, 7.1, 9.1 | 5: "on the additional instruments separately ... The additional-instrument figure is persistence evidence on instruments already exposed to the earlier families and shapes, and it is not independent confirmation (7.3)"; 9.2: "The third field is named a persistence result and not an unseen result"; 7.5 contains no occurrence of the term, checked | yes: section 5 closing said "the unseen instruments"; seven further locations used the bare word. Closed by entries 12 and 13 | yes |
| H4 direction | 5, H4 register; 5, H4 mechanism sentence; 6, H4 definition; 7.5, sidedness paragraph; 7.5, rationale paragraph; round-six change log entry 7 | 5: "Declared direction: positive for shallow and short pullbacks only", with the reversal recorded as "a separate hypothesis that would need its own definition, its own direction declaration and its own multiplicity allocation, and it is not registered here"; 6: no declared-direction sentence, and the definition generates signals only for "d is in the shallowest third"; 7.5: "H4 declares positive for shallow and short pullbacks only, the deep-and-long reversal having been withdrawn from the register in section 5 as untested and unregistered" | yes: 7.5 said "and negative for deep and long ones"; 7.5's rationale rested on "H4's declared direction is two-sided within itself"; 5's mechanism sentence left the reversal readable. Closed by entries 1, 2 and 3 | yes |
| Threshold identity | 7.1 closing; 7.5 family paragraph; 7.5 nominal-versus-operative paragraph; 7.5 condition 5; 7.6 comparison paragraph; 7.8 interaction paragraph; 9.1 threshold field; 9.3 calibration record | 7.5: "3.052 is a nominal reference ... The operative threshold for any configuration is the calibrated one specified in 7.6 ... That value does not exist, and nothing in this document asserts that it equals 3.052"; 7.6: "The calibrated threshold is the 0.95 quantile of those 1,000 maxima"; 7.8: "The nominal reference stays at 3.052 for every hypothesis that is run ... this section does not assert that it equals 3.052"; 9.1: "the nominal reference threshold derived from that count, recorded as a nominal reference and not as the operative threshold" | yes: 7.8 said "the threshold stays at 3.052 for every hypothesis that is run"; 7.1 applied "t = 3.052" as the bar; 9.1 held one undifferentiated threshold field. Closed by entries 5, 7, 8 and 9 | yes |
| Fixed multiplicity family against calibrated threshold | 7.5 family paragraph; 7.6 replicate maximum; 7.8 interaction paragraph; 9.3 calibration record; 9.6 binding rules | 7.8: "The declared family of 22 configurations is fixed at registration and is not reduced by an early stop, and it stays at 22 for the calibrated threshold as well"; 7.6: "the maximum is taken over the 22 configurations"; 9.6: "The number of configuration records in a family must equal the count used to derive the threshold in section 7.5" | yes: 7.8 conflated the fixed family with a fixed threshold. Closed by entry 8 | yes |
| Two-sided rejection interval | 7.4 rejection-region paragraph; 7.4 date-shift paragraph; 7.5 family paragraph; 7.5 conditions 3 and 4; 7.6 comparison paragraph; 9.3 null settings; 9.5 verdict sequence | 7.4: "the observed mean R must fall outside the central 95 percent interval of the replicate means, meaning it must be either above the 97.5th percentile or below the 2.5th percentile"; 7.5: "above the 97.5th percentile or below the 2.5th"; 7.6: "The absolute value is what makes the family two-sided, consistent with 7.5 and with the two-sided null comparisons in 7.4"; 9.3: "the record carries both endpoints of the central 95 percent interval, the 2.5th percentile and the 97.5th percentile ... A record carrying one endpoint is incomplete" | yes: 7.5's family paragraph named only the 97.5th; 9.3 recorded one endpoint. Closed by entries 6 and 10 | yes |
| Number of algorithms in 7.4 | 7.4, steps 1 to 4 and the paragraphs after | "this section now describes one algorithm and no other", with steps numbered 1 to 4 and no trade-level procedure remaining | none after round six | yes |
| Candidate-day rule | 7.4 step 2; 7.4 the three rules; blocker O1 | step 2: "this step is specified as a proposal and not as an operative rule"; the three rules A, B and C are set out and the choice is O1 | none after round six | yes |
| Dependence-aware method | 7.6, once only; 9.2 relationship paragraph; 9.3 calibration record | 7.6: "This section does not claim family-wise error control by construction"; 9.2: the block-bootstrap t "is not compared with any threshold in this document, because no calibrated threshold exists" | none after round six | yes |
| Stopping rule | 7.8, both paragraphs and the interaction paragraph | "The early stop is therefore described for what it is, a decision to spend no further resource, and not as an inference about the remaining hypotheses"; unrun hypotheses "keeps its row, its rationale and its declared direction, with the status unrun" | none after round six, beyond the threshold sentence closed by entry 8 | yes |
| Lot quantisation | 4.6; 4.14 D4 | "rounded down to the nearest multiple of the broker's actual lot step for that instrument", and "The order is a skip if the rounded size is below the broker's actual minimum tradable lot for that instrument"; neither value assumed, both in the missing-evidence register | none after round six | yes |
| Hedging and lot cap | 5.2 within section 8; 4.12 | the twenty-lot and one-lot crypto caps are "enforced at admission"; hedging is recorded as an undefined convention and is O5 | none after round six | yes |
| Intrabar figures | 4.13; 4.14 D2a and D5b | the intrabar figure is an upper bound, being the sum of each open position's own worst excursion on the bar, with a lower bound on closing prices, and no result may describe it as an observed account path | none after round six | yes |
| Date-only limitation | 4.4; 4.14 D2a and D5b; blocker M3 | the data "cannot establish intraday daily-loss compliance", and no breach count from it is an estimate of the actual daily breach probability | none after round six | yes |
| Ledger fields | 9.1; 9.2; 9.3; 9.5; 9.6 | 9.1: nominal reference threshold, with the calibrated threshold left to 9.3; 9.2: additional-instrument persistence result; 9.3: both endpoints, and the calibration fields empty in every record written so far; 9.5: the six-condition verdict sequence | yes: 9.3 recorded one endpoint and 9.1 one threshold field. Closed by entries 9, 10 and 11 | yes |
| H5 scope | 5, H5 entry; 6, opening paragraph; 7.5 family paragraph | 6: "H5 is excluded from the trade-execution rules and from the confirmatory family"; 7.5: "H5 zero because it is descriptive" | none | yes |

Rows contradicted and closed in round seven: additional-instrument terminology, H4 direction, threshold identity, fixed family against calibrated threshold, two-sided rejection interval, and ledger fields. Each names its closing entries above.

---

# What remains proposal rather than established

P1 the max-statistic calibration, which is where the operative threshold would come from; P2 the event-driven architecture; P3 the entry-day sampler with its unresolved rule; P4 the elapsed-time date-shift; P5 the proxy denominator; P6 the six hypotheses themselves. None has been implemented, run or verified, and none is described as established anywhere in this document. The calibrated threshold in particular does not exist: every statement about it in this document is a statement about what the proposal would produce, not about a value obtained.

# Owner decisions still required

O1 the candidate-day matching rule: A, B or C. O2 persistence study versus confirmatory study. O3 authorisation of the calibration and coverage verification Gate C depends on. O4 acquisition of genuinely untouched data. O5 the definition of hedging. O6 whether and when to stop early. All six remain open and unchanged from round six. None is decided, implied or narrowed in this document, and round seven took no decision on the owner's behalf.

# Statement of no research computation

No research computation was performed in producing this revision. Round seven performed no arithmetic at all: every figure it quotes was already in the round-six record, being 3.052, the count of 22, the 0.05/22 split and the 2.5th and 97.5th percentiles. No backtest, no strategy simulation, no performance calculation, no signal census, no frequency estimate, no parameter search, no null randomisation, no bootstrap, no calibration, no coverage verification and no price-data inspection was carried out. The statements in 7.5 about how the calibrated threshold would behave under independence and under strong positive dependence are properties of the construction, not computed values, and they are labelled as such in the sentence that makes them.

# Final status

Gate A: NOT APPROVED.
Gate B: NOT APPROVED.
Gate C: NOT APPROVED.
Section 8: NOT CLEARED.
Research freeze: MAINTAINED.

Nothing in this revision approves a gate, implies that any proposal has been implemented or validated, or authorises research. The purpose of round seven was to remove remaining documentary contradictions, and that is the only thing it did.
