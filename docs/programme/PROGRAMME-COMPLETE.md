# Next-stage research programme, corrected revision

> This file carries a change log at the top. The document body begins at "0. Approval gates and dependencies between the nine documents".

# Change log

**Revision corrected:** PROGRAMME-COMPLETE.md, 777 lines, sha256 9bcfb0f4a9ab2fecb0448b34b6b7a92faabcdec555ad36e07ce19c74fff94efb.
**Basis of the review:** the independent review was conducted on an earlier 707-line revision that still called section 8 pending and used 0.32R throughout. That revision is superseded. Every correction below is an edit against the 777-line revision, verified by hash before editing. Nothing was rebuilt and no section was retyped.

Every entry states what changed and why. No experiment was run in producing this revision; the only arithmetic is the configuration count and the Bonferroni values in entries 9 and 10, both computed over declared grids.

---

**Entry 0. Revision statement, added at the top of this log and in the document header.** The review read the superseded 707-line revision. The current document is the 777-line revision with section 0 and 0.325R. Recorded so that a later reader cannot mistake which artefact the review applies to.

**Entry 1. Section 1.20 replaced with a reproducibility dependency record in rebuild order.** It was prose; a prose list cannot be followed by a reviewer rebuilding one figure and hides which artefacts are inputs and which are derived. The replacement is twelve numbered lines, each naming its dependencies and its purpose, ending with the external dependencies: Python 3, numpy, pandas, zoneinfo, no proprietary data, no licensed feed, no broker API, no compiled binary.

**Entry 2. New section 1.3a, instrument-level data integrity, both known defects.** The GRXEUR half is evidenced from our own files: a 3065 to 16429 move on 15 June 2020, a 1.37 log jump, what it invalidates (every GRXEUR figure including the +1.05R Donchian artefact and the third-block range and channel rows) and what it does not (any pooled figure, since all exclude it). The 2023 half is now written as measured, with its provenance named: the figures come from the agent holding the minute panel, from freshly fetched vendor files, not from an older artefact. Bar counts by year, London days with a bar, the February to July hole deepest in April and July, the session split at 0.98 to 0.99 of normal for hours 00 to 10 against 0.51 to 0.63 for hours 11 to 23, the consequence that cells enter in the US session so the hole removes trades rather than degrading them (113 and 115 trades against roughly 195 to 200), and the check that the surviving days are not worse (+0.0561 over 155 clean days, between 2022's -0.0693 and 2024's +0.0823). The hedge that said the check would have to be run before the document asserts it is dropped, because the check exists and is on the record.

**Entry 3. Section 1.13 rewritten as mathematics, and section 1.14 given an explicit limits block.** The derivation was prose. It is now bar(N) = Phi^-1(1 - 0.05/(2N)), with the inputs named (N counted from the declared grid, 5 percent two-sided, Bonferroni) and with the reproduction check stated: the formula gives 3.023 at N=20, 3.748 at 280, 4.170 at 1,643, 4.206 at 1,923 and 4.899 at 51,800, which are exactly the bars the programme used, so the derivation is now checked against its own outputs. Section 1.14 now states the gate's limits as limits, including that it cannot detect a shared misreading of the specification, and records how the two specification errors that survived it were caught (E1 by the two implementations disagreeing on a related rule, F6 by a session null producing a result the declared rule could not produce) and that in neither case was one implementation adjusted to match the other.

**Entry 4. H1 second reading counted in the specification and in the configuration count.** It was a footnote; a reading that is run is a configuration. H1 is now six configurations, three lookbacks times two readings, and the reported cell is declared in advance as reading A at N=20.

**Entry 5. H3 firing convention stated and counted.** The rule did not say whether the signal fires once per persistence run or on every bar past the threshold, so two correct implementations could disagree on the trade count. Declared: per-bar firing, with once-per-run implemented and reported as the second convention, six configurations, reported cell per-bar at K=6. Rationale for the default is stated: the engine allows overlaps and every other rule fires per bar.

**Entry 6. H4 given pivot confirmation timing, impulse selection, tie-breaking and the mirrored depth formula.** As written, two programmers would have selected different impulses. Added: pivots confirmed and usable at p+2, the candidate pair rule with the window on the extreme bar, the largest-pair selection, the later-extreme tie-break at one tick, no fallback when no pair qualifies, and the short-side depth formula written out so that shallow means the same thing on both sides.

**Entry 7. H5 given one aggregation and its blind spots.** The census now uses H1 bars, because an H4 bar spans four hours and cannot attribute a return to one of them, reports close-minus-open divided by the day's ATR with counts, and states what it cannot see: non-trading hours, hours under 50 observations, effects shorter than an hour, and anything conditional inside an hour.

**Entry 8. 0.325R confirmed, not corrected.** The current revision already uses 0.325R throughout and names 0.32R once as the earlier rounded figure. Verified after editing: 18 occurrences of 0.325R and exactly one of 0.32R, in the sentence that identifies it as the rounded figure. No change was needed and none is claimed.

**Entry 9. The confirmatory configuration count, computed.** H1 six, H2 three, H3 six, H4 nine, H5 zero because it is descriptive. Total 24, written into section 7.5 as a number rather than a range.

**Entry 10. The multiple-testing threshold fixed before any experiment.** Section 7.5 now states the formula, the inputs and the result: bar(24) = 3.078. It also states the two failure modes separately, so that a hypothesis clearing significance but not 0.325R is reported as having failed the programme, and one clearing 0.325R but not 3.078 is reported as undetermined rather than as a pass.

**Entry 11. The matched-null randomisation fully defined.** Section 7.4 now specifies: what is held fixed (direction, stop distance, target distance, expiry, cost) and what is randomised (the entry bar, drawn from the same instrument, calendar month and hour-of-day bucket, excluding bars inside the real trade's holding period), the widening rule when fewer than 10 eligible bars exist, the replicate count of 1,000, seed 20261215, the statistic compared (mean R) and the comparison point (the 95th percentile, not the mean), plus the date-shift null with its offset range and the same seed.

**Entry 12. The monthly block bootstrap fully defined.** Section 7.6 now specifies: blocks are calendar months including empty ones, one replicate draws with replacement until n trades are reached then truncates to exactly n, 1,000 replicates, seed 20261215, and the statistics reported (observed mean R, bootstrap standard error as the standard deviation of the replicate means, bootstrap t as the observed mean divided by that standard error, and the 2.5 and 97.5 percentiles).

**Entry 13. The 30 percent disagreement rule replaced, not justified.** It could not be justified from first principles: no theory makes the correct standard error change identity at a 30 percent gap, and the rule made the choice of statistic depend on the data. Replaced by: the block-bootstrap t governs in every case, the plain t is reported beside it as the uncorrected figure, and the gap between them is reported as the measure of how much of the apparent significance comes from dependence. The withdrawal is recorded in the section itself, not only in this log.

**Entry 14. Section 4.11 added: executable enforcement of the aggregate 1 percent trade-idea cap.** Enforcement at order admission, not at reporting. Aggregate exposure of all open same-instrument same-direction positions plus any position in that instrument reopened within ten minutes of a losing close, expressed against starting balance, with the order rejected if the aggregate would exceed 1 percent. Aggregation is by instrument and direction, not by strategy, so two rules share one budget. Rejected orders are counted and reported separately, because a rule silently truncated by the cap is not the rule that was tested.

**Entry 15. Section 4.12 added: concurrent positions and missing intraday paths.** Aggregate mark-to-market at every bar close and at the worst simultaneous excursion inside a bar; the adverse-path assumption when the engine cannot see inside a bar, stated to match the research engine's stop-before-target convention; gap handling at the first available price with the breach attributed to the gap; and the date-only limitation stated rather than resolved by assumption.

**Entry 16. Phase-reset convention labelled inferred, with both readings required.** Section 3 item 1 now says the convention is inferred and not published, and requires both readings (reset at the boundary, and carried through without reset) to be carried as a pair, with no single figure quoted alone and neither reading presented as settled.

**Entry 17. The firm's no-time-limit rule separated from the programme's 60-day objective.** Section 4.7 now states that 60 calendar days is this programme's objective and that Terms 8(c) imposes no time limit on either phase, so a reader cannot mistake an attempt still open at day 60 for a breach or a slow pass for a failure by the firm's terms. Both figures are required in every run: the pass probability within 60 days and the pass probability with no time limit.

---

**H5, restated.** H5 remains descriptive. No direction may be selected after observing the census and tested on the same data. A direction suggested by the census is a hypothesis generated by that data; any test of it must be preregistered separately and run on data the census did not use. This is stated in section 5, in section 6 and again here.

**What is unchanged.** No family result, no shape result, no bar from the first programme, no section 0 gate definition, and no number in sections 1 to 5 other than those listed above. The corrected file is the 777-line revision plus these edits.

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

Document 7 depends on documents 4 and 6. Document 4 supplies the governing constraint, which is 0.325R per trade at 40 trades per 60 days, and document 6 supplies the grids the multiple-testing count is computed from.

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
| instruments | five discovery instruments (EURUSD, GBPUSD, USDJPY, XAUUSD, NSXUSD), eight unseen (SPXUSD, GRXEUR, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY) |
| timeframes | H4 for levels, structure, geometry, order blocks, failed breakout and every one of his shapes; M30 for the opening-range family |

### 1.2 Exact definitions

Every family rule is written as code in f1_a.py to f7_b.py with a parallel second implementation in the same file pair. Every one of his shapes is in sr/spec.py, sr/sr_a.py, sr/sr_b.py, sr/sr_a2.py, sr/sr_b2.py, sr/sr_a3.py and sr/sr_b3.py. The prose definition of each family is in CLEAN_SWEEP_PREREG.md at the section named in the family table, and of each shape in STRATEGY_REGISTER.md.

A definition is only as good as its weakest parameter. Every parameter grid was declared in the prereg before the run: zone tolerance 0.1, 0.25, 0.5 ATR; retest window 3, 6, 12 bars; consecutive count 2, 3, 4; impulse 1.5, 2.0, 3.0 ATR; regression window 20, 50, 100 bars; N-bar 10, 20, 40. The cell is the median configuration, not the best.

### 1.3 Data vendors and quality checks

Source: HistData.com, one-minute bar quotes, downloaded as annual zips, converted to London time, resampled to H4 and M30 with the open taken from the first minute and the close from the last.

Checks performed: duplicate timestamps removed, empty bars dropped, index sorted, per-instrument first and last bar recorded. Effective starts: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010, so 208 H4 bars exist in 2010 rather than a full year; gold before March 2009 is not available at this vendor at all, which is why the gold level cell could not be tested on the pre-2010 period.

A vendor defect was found and is recorded: the GRXEUR file contains a scale break on 15 June 2020, moving from 3065 to 16429 in one bar, a 1.37 log jump. Every GRXEUR figure in the third block and in the unseen-instrument Donchian run is that break. GRXEUR is excluded from every pooled figure in this programme. It is named here because the same defect could exist undetected in another instrument, and one check that would catch it is a maximum single-bar log return per instrument, which we did not run on the other twelve.

### 1.3a Instrument-level data integrity, both known defects

Two instrument-level defects are known, and both are stated here with what they do and do not invalidate.

**GRXEUR scale break.** The GRXEUR file moves from 3065 to 16429 between consecutive H4 bars on 15 June 2020, a single-bar log return of 1.37. The cause is a contract or index-level change in the vendor series, not a market move. What it invalidates: every GRXEUR figure produced before the defect was found, including the Donchian long artefact at +1.05R on 519 trades and the range-breakout and channel figures in the third block. All are withdrawn. What it does not invalidate: any pooled figure from which GRXEUR is excluded, because every pooled number in this document already excludes it. What remains open: the same defect could exist undetected in another instrument. The check that would catch it is the maximum single-bar log return per instrument, which has been run on GRXEUR only, and only after the artefact appeared.

**2023 session-specific thinning.** This was measured by the agent holding the minute panel, on freshly fetched vendor files rather than on an older artefact, and the figures are that agent's rather than this document's own work. Bar counts by year: NSXUSD 342,771 in 2022, 299,349 in 2023, 340,986 in 2024; XAUUSD 354,628, 308,812 and 355,652. London days with at least one bar: NSXUSD 310, 302, 311; XAUUSD 310, 294, 313. The hole runs from February to July 2023, deepest in April and July at about a third of each month's bars missing, and gone by August. It is not a contiguous gap: the longest 2023 gaps are ordinary holidays, so this is thinning inside those six months rather than a clean block. It is session-specific: bars by London hour for February to July 2023 against the 2022 and 2024 average run at 0.98 to 0.99 of normal for hours 00 to 10, and at 0.51 to 0.63 for hours 11 to 23. Asian and European morning are intact; the US session and the evening are gutted.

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

### 1.13 The multiple-testing derivation

The bar is the two-sided 5 percent Bonferroni threshold over the number of configurations actually run:

bar(N) = z such that 2 x (1 - Phi(z)) = 0.05 / N, equivalently z = Phi^-1(1 - 0.05/(2N))

Inputs. N is the number of configurations run in the family or in the programme, counted from the declared grid and not from the number reported. The significance level is 5 percent two-sided. The correction is Bonferroni, which controls the family-wise error rate and is therefore conservative relative to a false-discovery-rate procedure.

The values this formula produces, and which the programme used: N=20 gives 3.023, N=280 gives 3.748, N=1,643 gives 4.170, N=1,923 gives 4.206, N=51,800 gives 4.899. Every published bar in this programme is reproduced to four decimal places by this one formula, which is the check that the derivation was applied consistently across the whole search.

The choice of Bonferroni over a false-discovery-rate procedure is a choice: at 10 percent false discovery over the same configuration count the bars would be lower, and a per-family bar with no cross-family correction would be lower still. The family-only figure of 3.023 is reported alongside for that reason, so that a reader who thinks the cross-family correction is too harsh can see what passes without it. One cell does: the gold level cell at t 3.12.

### 1.14 The two-implementation gate and its acceptance conditions

Every rule is implemented twice by different code paths: an array-construction version and a sequential loop version, sharing no signal logic. The gate passes only if, trade by trade, the two implementations agree on (a) the number of trades, (b) the entry price of every trade in order, and (c) the exit type of every trade. Agreement on the average is not agreement and is not accepted. A count difference with identical entry prices is treated as a filter difference and fails the gate.

Acceptance conditions, stated plainly: the gate compares count, entry price and exit type. It does not compare the intrabar ordering that produced the exit, so two implementations could agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare position sizing, because there is none. It does not detect a shared misreading of the written definition: both implementations were written by the same person from the same spec, so a spec error survives the gate. Two such spec errors did survive a clean gate. The E1 pivot wording was caught when the two implementations disagreed on a related rule, the specification was amended with exact wording and both implementations were re-derived. The F6 00:00 versus 08:00 London range was caught by a session null that produced a result the declared rule could not produce; the specification was corrected and both implementations were re-derived. In neither case was one implementation adjusted to match the other.

The gate's limits, stated as limits. It compares trade count, entry price per trade and exit type. It does not compare intrabar ordering, so two implementations can agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare sizing, because there is none. It cannot detect a shared misreading of the written definition, because both implementations were written by the same person from the same specification. It does not check that the specification matches the published or declared rule, which is the failure mode the two spec errors above belong to.

### 1.15 Discovery, validation and unseen separation

Discovery: the five original instruments, 2010-2025, all 2,103 family cells and all his shapes. Everything in FAMILY_TABLE_v2.md and STRATEGY_REGISTER.md was found there.

Unseen, cross-sectional: the eight additional instruments, 2015-2025, run once, rules frozen, no re-parameterisation.

Unseen, temporal: 2005-2009 for USDJPY, EURUSD and XAUUSD, of which gold has no usable data.

There was no separate validation slice between discovery and unseen for the family work. His standard asks for one and it was added only in the third block: 2015-2018 validation, 2019-2025 untouched out-of-sample. Every result before that block used a single unseen sample.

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

Every family is negative or zero at its pooled median. The best cell anywhere was the Donchian Nasdaq long at +0.1883R, t 5.00, and it failed out of sample at -0.0137R. His 56 shapes run between -0.21 and +0.0066 pooled on unseen instruments. The eight unseen instruments are worse than the five originals on every cell tested, which is the signature of a selected sample rather than a general effect. No rule in the programme produces the 0.325R per trade needed to reach 13R inside 60 days at the contractual 1 percent cap.

### 1.18 Unresolved questions

Whether the effect in the five originals is real and specific to them, or an artefact of the 2010-2015 period in those five. The evidence leans to artefact: the level cell is +0.10R over 2010-2025 and +0.0001R over 2015-2025 on the same five instruments.

Whether a dependency-aware standard error would leave any cell positive. Unknown; not computed.

Whether the cost model is close to his actual fills. Unknown; not measured.

Whether the Tokyo cell's pre-2010 result (+0.0659R, t 2.81, 1,247 trades, both sides positive) is a genuine instrument effect or a period effect. Unknown; one instrument, one period.

### 1.19 Methodological weaknesses, ranked

1. No dependence-aware inference. Every t in the programme is a plain one-sample t on overlapping trades.
2. A single discovery sample that was used repeatedly, with the cross-sectional unseen set introduced only after the discovery was complete.
3. Two spec errors survived the two-implementation gate, so the gate proves code agreement, not spec correctness.
4. The cost model is unmeasured.
5. Position limits and correlation caps are absent from every family figure.
6. Session definitions are single-valued and untested against alternatives.
7. Instrument selection is by availability, not by design.

### 1.20 Reproduction requirements

Reproducibility dependency record, in rebuild order. Each line names what it depends on and what it is for.

1. Vendor archives. HistData one-minute bar quotes, annual zips, public. Depends on nothing. Needed for every figure.
2. Bar builder, build_bars.py and build_oos.py. Depends on 1. Produces H4 and M30 pickles in Europe/London time.
3. Instrument inventory. Depends on 2. Records the first and last bar per instrument and the effective start: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010; the eight unseen instruments from 1 January 2015; USDJPY and EURUSD from 3 January 2005; gold from 15 March 2009.
4. Data integrity record. Depends on 2. The maximum single-bar log return, longest gap and outlier count per instrument. Present for GRXEUR and for the 2023 thinning; missing for the other twelve instruments.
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
| 4 | Per-instrument data integrity check | missing except for GRXEUR, which was caught by eye after producing a 1.05R artefact |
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
| 17 | Unseen cross-sectional sample | present, eight instruments, run once with rules frozen |
| 18 | Unseen temporal sample | partial, USDJPY and EURUSD only, gold unavailable |
| 19 | Every reported figure carrying its trade count | present throughout |
| 20 | A record of every configuration run, including the ones not reported | present, results/*.csv hold all rows, not only survivors |
| 21 | The 200-bar expiry sensitivity | missing |
| 22 | Session-boundary sensitivity | missing |
| 23 | Instrument-set sensitivity | present once, as the five-original control against the eight unseen |
| 24 | A held-out set never touched by any decision | present for the eight instruments; absent for the five originals, which have been looked at repeatedly |

The four lines that matter most for his purposes are 4, 9, 10 and 13. The first is a data-quality gap that already produced one false result. The other three are the places where a different defensible choice could move a number, and none of them has been measured.

---

## 3. Previous strategy coverage and duplicate matrix

Every one of his 69 numbered strategies, in exactly one of six categories. No-result is not a positive result: a row in the not-run, gate-failed or covered category has no evidence either way and must not be read as a survivor.

Negative, pooled below zero with a t that rules out zero:
34 Resistance Rejection (-0.0582), 35 Support Breakout (-0.0387), 37 Break and Retest (-0.0253), 38 Role Reversal (-0.0248), 40 Multiple-Touch Resistance (-0.0540), 42 Previous Day Low Breakdown (-0.0364), 44 Previous Week Low Breakdown (-0.0477), 45 Round Number Rejection (-0.0466), 47 N-Bar Range Breakout (-0.0252), 48 Range Breakout (-0.1043), 49 Breakout and Retest (-0.0341), 50 Failed Breakout (-0.0490), 51 Bull Trap (-0.0781), 53 Compression Breakout (-0.0365), 54 Inside Bar Cluster (-0.2135), 56 Bull Flag (-0.0612), 57 Bear Flag (-0.0407), 60 First Pullback After Breakout (-0.0526), 61 Consecutive Range Expansion (-0.0305), 62 Failed Range Breakout (-0.0347), 65 Previous High Sweep (-0.0564), 69 Sweep + BOS (-0.0835), 71 Sweep + Displacement (-0.0241), 72 Internal Liquidity Sweep (-0.0437), 73 External Liquidity Sweep (-0.0272), 76 Bearish FVG (-0.0393), 77 FVG 50% Retracement (-0.0295), 78 FVG Full Fill (-0.0266), 79 Inverse FVG (-0.0410), 80 FVG + BOS (-0.0325), 82 Consequent Encroachment (-0.0295), 86 Breaker Block (-0.0368), 89 Balanced Price Range (-0.0771), 91 Asian High Sweep (-0.0779), 94 London False Breakout (-0.0375), 96 Previous Session High Sweep (-0.0548), 98 Daily Open Reclaim (-0.0377), 99 Opening Range Retest (-0.0432), 100 Session Reversal (-0.0317)

Near-zero, pooled above zero but inside the noise band of plus 0.02R:
41 Previous Day High Breakout (+0.0015, t +0.22), 66 Previous Low Sweep (+0.0046, t +0.41), 75 Bullish FVG (+0.0015, t +0.14), 92 Asian Low Sweep (+0.0066, t +0.58)

Not run, no evidence in either direction:
63 Equal High Sweep (not run, compute limit), 64 Equal Low Sweep (not run, compute limit)

Gate failed, two implementations disagreed, no number may be quoted:
46 Supply/Demand Retest, 87 Mitigation Block, 88 Displacement Retracement

Covered by an earlier family, tested there and not re-run:
74 Failed Swing Breakout (F7), 83 Bullish Order Block (F4), 84 Bearish Order Block (F4), 85 Order Block Retest (F4), 90 Asian Range Breakout (F6), 93 London Range Breakout (F6), 95 New York Opening Range Breakout (F6), 101 First-Hour Breakout (F6)

Partial coverage, a number exists but rests on fewer than seven usable instruments or on a thin sample:
41 Previous Day High Breakout (7), 48 Range Breakout (3), 54 Inside Bar Cluster (6), 66 Previous Low Sweep (6), 75 Bullish FVG (6), 89 Balanced Price Range (5), 91 Asian High Sweep (5), 92 Asian Low Sweep (5), 94 London False Breakout (5), 96 Previous Session High Sweep (4), 97 Previous Session Low Sweep (4), 98 Daily Open Reclaim (4), 99 Opening Range Retest (4), 100 Session Reversal (4)

Duplicate findings, where two of his shapes are the same rule written twice:
55 triangle breakout and 59 wedge breakout are identical to four decimal places: descending swing highs with ascending swing lows already implies a contracting range, so the extra wedge condition adds nothing.
50 failed breakout and 51 bull trap and 52 bear trap are one rule with two names: 50 applied to either boundary produces 51 and 52 on their respective sides.
37 break and retest and 38 role reversal were separated only by requiring a close back beyond the level in 38; without that they are the same shape.
77 FVG 50 percent retracement and 82 consequent encroachment are the same rule under two names and produce identical numbers.
63 and 64 equal high and equal low sweep are mirrors of each other, as are 65 and 66, 91 and 92, 96 and 97, and 41 to 44. Mirror pairs are reported separately because his list has them separately, but they are one hypothesis tested twice.

Overlap with the seven earlier families, stated so that no shape is double counted as new evidence:
F1 candlesticks covers his pin bar and engulfing ideas; F2 levels covers 33 to 36 and 41 to 45; F3 structure covers 69 and his PA-06; F4 order blocks covers 83 to 85; F5 geometry covers 55 and 59; F6 opening range covers 90, 93, 95 and 101; F7 failed breakout covers 74, 50, 51, 52 and 62.

Net position: 56 of 69 rows carry a number, 13 carry none, and of the 56 not one is positive outside its own noise. Two of his twelve shortlist experiments, PA-10 pin bar at a swing level and PA-12 double top and bottom, have never been run in any form.

---

## 4. Next programme research specification

### 4.1 The governing constraint, stated once and used everywhere

The target is 13R. It is 13R because the two phases require 8 percent and then 5 percent of the starting balance, and at 1 percent risk per trade each R is 1 percent, so 8 plus 5 equals 13 R in total.

The 1 percent cap is not our modelling choice. It is contractual: FundingPips Terms Appendix A, made binding by clause 9(b)(iv), caps risk at 1 percent per trade, trade idea or position and caps the largest losing trade at 1 percent of account size, with breach exposing termination and no refund under 9(d) and 9(e). The scope aggregates same-instrument same-direction positions and re-entries within ten minutes of a losing close, so the cap cannot be multiplied across correlated positions.

It follows that the research target is not 13R as a wish; it is the per-trade edge that reaches 13R inside 60 days at that cap. At the frequency the best rules actually trade, roughly 40 trades per 60 days, 13R in 60 days requires 0.325R per trade exactly: 13 divided by 40 is 0.325 with no rounding. Earlier messages from me used 0.32R; that was this figure rounded down and 0.325R is the number the programme is judged against. The best figure measured anywhere in this programme, on the instruments and period where it was found, is +0.19R per trade at only 10 trades per 60 days, and out of sample it is +0.006R. Stated at each rule's own frequency, the gap to 13R is a factor of six at best and a factor of fifty in practice.

Every hypothesis in section 5 is therefore judged against 0.325R at its own measured frequency, not against zero. A hypothesis that produces a statistically real +0.05R is a failure for this purpose and must be reported as one.

### 4.2 What the next programme will not do

It will not re-test any of the 69 shapes in his list, the seven families, or the Donchian baseline. All are closed. It will not run a search over a large grid and report the best cell: that is what produced the bar of 4.899 in the first place. It will not add instruments after seeing results.

### 4.3 What it will do

A small set of hypotheses, each declared before it is run, each with a mechanism, a direction of expected effect, a parameter grid fixed in advance, and a decision rule fixed in advance. Discovery on the five original instruments; validation on 2015-2018 within those five; untouched out-of-sample on the eight unseen instruments; and a temporal holdout on 2005-2009 where data exists.

### 4.4 Data requirements

The same vendor and build as the audit, with three additions: a per-instrument integrity check (maximum single-bar log return, longest gap, count of bars outside five standard deviations) run before anything else; GRXEUR either repaired or dropped permanently; and a documented decision on whether the eight unseen instruments remain the out-of-sample set or become part of discovery for a new hypothesis, since using them twice would destroy their status.

### 4.5 Gate and reporting requirements

Unchanged from the audit: written spec, two implementations, agreement on count, entry price per trade and exit type before any number counts, every figure with its trade count, distributions rather than summary statistics where the sample allows, and a dependency-aware standard error beside the plain t, which is the correction the audit says is missing.

### 4.6 Deliverable of the next programme

One table, one row per hypothesis, with: declared direction, measured effect, trade count, plain t, block-bootstrap t, out-of-sample effect, and a pass or fail against the 0.325R threshold. A hypothesis that fails is recorded and not repaired.

---

## 5. Prioritised new hypothesis register

His eight research directions were each tested against the register first. Two are already inside what we have run and are dropped. One is a duplicate of another. Five survive, and they are ordered by how much genuinely new information each carries and by whether the mechanism could plausibly produce an effect large enough to matter at 0.325R.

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

Mechanism, as a hypothesis only: a shallow, short pullback inside a strong impulse indicates the impulse is intact; a deep or long pullback indicates it is not.

Declared direction: positive for shallow and short, negative for deep and long, with the turning point declared in advance as the depth bucket where the sign changes rather than chosen afterwards.

### H5. Intraday directional drift without a pattern

What is genuinely different: the session shapes 91 to 101 tested patterns at session boundaries. This tests the average signed return by hour of day, with no pattern, no range and no sweep.

Mechanism, as a hypothesis only: if there is a persistent hour-of-day drift on these instruments, it should appear as a stable sign per hour across years.

Declared direction: not declared in advance, because the honest answer is that we do not know which hours, and declaring one would be a guess dressed as a hypothesis. This hypothesis is therefore ranked last and, if it is run at all, it is run as a descriptive census whose result cannot be a trading rule without a second, separately declared test on data it has not seen.

### Rank order and the threshold each must clear

H1 first: new variable, continuous, cheap to test, plausible frequency. H2 second: new data structure, highest information content, lower frequency. H3 third: the only opposite-direction hypothesis. H4 fourth: partly covered, but the continuous form is new. H5 last: descriptive only.

Every one of them is judged against 0.325R per trade at its measured frequency, and against 0.325R on the unseen instruments specifically. A hypothesis that reaches +0.10R with a t of 6 still fails this programme, and the report will say so in the same sentence as the number.

---

## 6. Exact mechanical definitions

Written so that two programmers working separately would produce the same trades. No phrase in this section depends on judgement. Where a value is a parameter, its grid is given; where a quantity is not yet known, the gap is named rather than filled with a guess.

Common to all five: H4 bars built in Europe/London time from one-minute quotes; ATR is Wilder 14 on H4; stop is 1.5 ATR from entry; target is 2.0 ATR from entry; maximum hold 200 bars, exit at the close; entry at the open of the bar after the signal bar; cost 1.06 basis points round turn deducted inside R; one trade per signal, overlaps permitted.

### H1. Close location within a multi-bar range

Signal at bar t. Let H = the highest high of bars t-N to t-1 inclusive and L = the lowest low of the same bars. Let q = (close[t] - L) / (H - L), computed only when H > L. Signal long if q >= 0.8, short if q <= 0.2, no signal otherwise.
Parameters: N in 10, 20, 40 and reading in A, B, where reading A is q against the prior N bars as written above and reading B is q computed against the current bar's own high and low. Six configurations, not three. The reported cell is reading A at N=20, fixed in advance as the median of the declared grid.
Expected trades: an estimate of 250 to 400 per instrument per ten years, to be confirmed by a signal census before any trade simulation. The census is a count of signals, not a backtest, and it will be run only with his approval.
Data requirement: H4 OHLC only. No session, no news, no volume.
Duplicate check: not covered by any of the 69 shapes or the seven families. F2 used level crossings, not the position of a close inside its own range. Nearest neighbour is his 36 resistance breakout, which is a threshold crossing at a single price rather than a quintile of the range, and 47, which is a breakout of an N-bar extreme rather than a location inside it.
Second reading, implemented and labelled. Reading B computes q against the current bar's own high and low rather than the prior N bars. The two are not interchangeable: A is a location inside a recent range, B is a location inside one bar. Both are run, both are reported, and both enter the configuration count in section 7.5.

### H2. Multi-timeframe price agreement

Two states. Fast state on H4: +1 if close > the 50-bar high of the previous 50 bars, -1 if close < the 50-bar low, 0 otherwise. Slow state on the daily series built from the same one-minute data: the same rule with 50 daily bars.
Signal at bar t: long if fast = +1 and slow = +1, short if fast = -1 and slow = -1, no signal if either is 0 or they disagree.
Parameters: the 50-bar lookback in 20, 50, 100 on both timeframes, moved together, three cells.
Expected trades: an estimate of 40 to 120 per instrument per ten years. This is the lowest-frequency hypothesis in the register and the estimate is the least reliable of the five; it is a named gap to be filled by the census.
Data requirement: H4 and daily bars from the same source and the same timezone conversion.
Duplicate check: no rule in the programme used two timeframes. Nearest neighbour is 47 at two horizons run separately, which is not agreement testing because the two states were never combined into one decision.

### H3. Loss of follow-through after persistence

Define a persistence count k at bar t as the number of consecutive H4 bars, ending at t, whose closes are each above the previous close, or each below it. Signal at bar t: short if k >= K and the run is upward, long if k >= K and the run is downward.
Firing convention, declared. The signal fires on every bar whose persistence count is at or above K, not once per run. The once-per-run variant is implemented and reported as the second convention. The declared default is per-bar because the programme's engine allows overlapping trades and every other rule in it fires per bar, so per-bar firing keeps H3 comparable to them.
Parameters: K in 4, 6, 8 and convention in per-bar, once-per-run. Six configurations. The reported cell is per-bar at K=6.
Expected trades: an estimate of 60 to 150 per instrument per ten years.
Data requirement: H4 closes only.
Duplicate check: 61 consecutive range expansion tests expanding ranges, not consecutive directional closes, and it trades with the run rather than against it. F1 tests reversal candles, which is a different trigger and does not condition on run length.

### H4. Pullback depth and duration

Define an impulse at bar t as the largest absolute move from a swing low to a swing high, or the reverse, completed within the last M bars, where a swing is a pivot with two bars either side. Let depth d = (impulse extreme - current close) / impulse size, and duration u = the number of bars since the impulse extreme.
Signal at bar t: long if the impulse was upward and d is in the shallowest third and u <= U; short if the impulse was downward and the same conditions hold mirrored.

Pivot confirmation timing. A pivot high at bar p is confirmed at bar p+2 and is usable from bar p+2 onward. A pivot low is confirmed and usable on the same rule. This is the rule already used in F2 and F3, restated here so H4 does not depend on a reader knowing it.

Candidate impulse selection. At bar t, consider every confirmed pivot pair (a, b) with a < b and b >= t-M, where a is a pivot low and b a pivot high for an upward impulse, or a is a pivot high and b a pivot low for a downward impulse. The impulse size is the absolute price difference between the two pivots. The selected impulse is the largest such pair whose extreme bar b is at or before t-1.

Tie-breaking. If two pairs have the same size to within one tick, the one whose extreme bar b is later is selected. If no confirmed pivot pair satisfies the window, no signal is generated: there is no fallback to a lower-timeframe swing and no substitution of the highest high for a pivot high.

Mirrored depth for the short side. For a downward impulse from pivot high a to pivot low b, depth d = (close[t] - impulse low) / impulse size, which is the same expression as the long side with the sign of the move reversed: d is zero at the impulse low and one at the impulse high. A shallow pullback is a close near the impulse low, which is the mirror of a close near the impulse high on the long side. The shallowest third is d in 0 to 0.33 on both sides.
Parameters: M in 10, 20, 40; U in 3, 6, 12; both moved independently, six cells. The depth thirds are fixed at 0 to 0.33, 0.33 to 0.66 and 0.66 to 1.0 of the impulse and are not a parameter.
Expected trades: an estimate of 100 to 250 per instrument per ten years.
Data requirement: H4 OHLC, pivot rule fixed at two bars either side, identical to the pivot rule used in F2 and F3 so that the two are comparable.
Duplicate check: his 60 first pullback is binary, requires a broken boundary and takes only the first retracement. This takes any depth in the shallowest third inside a window, with no boundary.

### H5. Intraday directional drift, descriptive only

Aggregation, fixed. The census uses H1 bars built from the same one-minute archives, in Europe/London time, and reports for each hour h the mean of (close of the H1 bar starting in hour h minus its open), divided by the ATR of the day, with its count. H1 is used because an H4 bar spans four hours and cannot attribute a return to one of them, and because H1 is the finer grid that still has enough bars per hour per year to report a mean with a count.

What the census cannot see. Hours in which the instrument does not trade, hours with fewer than 50 observations in a year, and any effect shorter than one hour. Weekend and holiday hours are absent rather than zero. The census therefore describes an average per hour and cannot support a claim about a specific minute, a specific event or a conditional effect inside an hour.
Parameters: none. This is a census, not a rule.
Expected trades: not applicable. The output is a table of means and counts by hour, instrument and year.
Data requirement: bars with a reliable hour stamp, which the London-time build provides.
Duplicate check: the session shapes 91 to 101 all condition on a pattern at a session boundary; this conditions on nothing.
Status: descriptive. No direction may be selected after observing the census and then tested on the same data. A direction suggested by the census is a hypothesis generated by that data, and any test of it must be preregistered separately and run on data the census did not use. The census output is therefore not evidence for a trading rule and cannot become one without a second, separately declared experiment.

---

## 7. Statistical validation protocol

### 7.1 The threshold every hypothesis is judged against

0.325R per trade at the frequency the hypothesis actually trades, which is what 13R inside 60 days requires at the contractual 1 percent cap and about 40 trades per 60 days. A hypothesis that clears zero, or clears a conventional significance level, and does not clear 0.325R, has failed this programme. The report states both numbers in the same sentence: the measured effect and the distance to 0.325R.

Where a hypothesis trades fewer than 40 times per 60 days, the required per-trade edge rises and is stated for that hypothesis at its own frequency: 13R divided by its trades per 60 days.

### 7.2 The gate

Unchanged. Written spec, two independent implementations, agreement on trade count, entry price per trade and exit type, before any statistic is computed. A rule that fails the gate has no number.

### 7.3 Data separation

Discovery: the five original instruments, 2010-2025.
Validation: 2015-2018 within the same five, used once per hypothesis to check the discovery effect is not a period artefact.
Untouched out-of-sample: the eight unseen instruments, 2015-2025. Used once per hypothesis. Once a hypothesis has been run on them, it may not be modified and re-run; a modified version is a new hypothesis with no out-of-sample data left.
Temporal holdout: 2005-2009 for USDJPY and EURUSD, gold unavailable.

### 7.4 Nulls

Each hypothesis carries a matched null built before the run. For a hypothesis with n real trades, one replicate draws n entries as follows. For each real trade the replicate keeps its direction, its stop distance, its target distance, its expiry and its cost, and replaces only the entry bar: that bar is drawn uniformly at random from the same instrument, the same calendar month and the same hour-of-day bucket as the real entry, excluding bars inside the real trade's own holding period. If fewer than 10 eligible bars exist in that month and bucket, the month is widened to the calendar year before the draw. The replicate's statistic is the mean R over its n trades.

The procedure is repeated 1,000 times with seed 20261215. The comparison is the real mean R against the 95th percentile of the 1,000 replicate means, not against their mean. A hypothesis passes the null only if the real mean exceeds that percentile.

A date-shift null is run alongside it with the same replicate count and the same seed, shifting every entry by a random offset of between 1 and 250 bars.

### 7.5 Multiple testing

The bar is computed from the number of confirmatory configurations declared in section 6, by the formula in section 1.13, and fixed before any run.

The count: H1 six configurations, H2 three, H3 six, H4 nine, H5 zero because it is descriptive and cannot be run as a rule. Total 24.

The bar: z = Phi^-1(1 - 0.05/(2 x 24)), which gives bar(24) = 3.078.

The threshold every hypothesis must clear for statistical significance is therefore t = 3.078, fixed before any run and not adjustable after it. A hypothesis that reaches 3.078 but not 0.325R has cleared significance and failed the programme. A hypothesis that reaches 0.325R but not 3.078 has not been demonstrated and is reported as undetermined, not as a pass.

### 7.6 Dependence

Block construction. Trades are grouped by the calendar month of their entry. A block is one calendar month and contains every trade that entered in it, in their original order. Months with no trades are kept as empty blocks so that the calendar structure is preserved.

Resampling. One replicate draws blocks with replacement until the number of trades drawn is at least the original n, then truncates the last drawn block to reach exactly n. The procedure is repeated 1,000 times with seed 20261215.

Statistics reported. The observed mean R; the bootstrap standard error, defined as the standard deviation of the 1,000 replicate means; the bootstrap t, defined as the observed mean R divided by that bootstrap standard error; and the 2.5 and 97.5 percentiles of the replicate means as a percentile interval.

Which statistic governs. The block-bootstrap t is the reported statistic in every case, because it is the estimator whose variance is correct under dependence between trades. The plain one-sample t is reported beside it as the uncorrected figure. No rule switches between them. Where the two differ materially, the difference is itself reported as a measure of how much of the apparent significance comes from dependence.

The earlier draft of this section contained a rule that the block bootstrap governed only when it differed from the plain t by more than 30 percent. That rule is withdrawn. It could not be justified from first principles: no theory makes the correct standard error change identity at a 30 percent gap, and the rule made the choice of statistic depend on the data.

### 7.7 Reporting rules

Every figure carries its trade count. Distributions are reported, not only means. Direction splits are reported for every positive result. A negative result is reported with the same prominence as a positive one. No cell is re-run after it has been seen. No hypothesis is re-cut after a failure.

### 7.8 Stopping rules

The programme stops when the five hypotheses are answered, or earlier if the first two both fail the 0.325R threshold on the unseen instruments, since a third would then be measuring the same absence.

---

## 8. FundingPips challenge simulation specification

**Version 1.0 — 15 December 2026**
**Status: specification. No new results in this document. Every rule statement is quoted from the page it was read on, and the reading date is given.**
**Purpose: a reader with the trade data and this document should be able to reproduce the simulation without reading the code.**

---

### 0. The finding that constrains everything below

At the 1 percent per-trade ceiling the Terms impose, the two-phase target is 13R: phase 1 needs 8 percent of the starting balance and phase 2 needs 5 percent of the same starting balance, and at 1 percent risk per trade each R is 1 percent of the balance, so $650 on a $5,000 account is 13R.

Spread over 40 trades in 60 calendar days, that is **0.325R per trade**. Frequency matters as much as edge, so the shortfall has to be stated at each rule's own trade count.

The best per-trade edge measured anywhere in this programme is the Donchian Nasdaq long at **+0.19R**, but it trades about 10 times per 60 days, so it delivers 1.88R and would need 1.3R per trade to reach 13R: a factor of **6.8 short**.

The fastest thing that ever cleared a bar, the Tokyo-session cell, trades 41 times per 60 days at **+0.053R**, delivers 2.14R, and would need 0.325R: a factor of **6.1 short**.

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

#### 4.3 The trade step

For each trade, in the order the strategy would have taken them:

1. Compute the position size from the risk rule (§4.6) and the trade's stop distance.
2. Record the worst point of the trade as the stop: equity during the trade falls to `balance − risk_amount` before resolving.
3. Test the floor and the daily limit **at that worst point** (§4.5), because both are breached on touch.
4. Resolve the trade at its realised R: `balance += risk_amount × R`.
5. Test the pass condition (§4.5).

Costs are already inside `R` in the programme's trade files (`net_R` is net of commission and spread); stop slippage is added separately as a sensitivity at 0, 0.05, 0.10 and 0.20R.

#### 4.4 The daily boundary

At the start of each trading day: `baseline = max(balance, equity)`. The daily floor for that day is `baseline × (1 − daily_limit)`, fixed until the next reset. The reset happens at 00:00 platform time (§2.8).

With date-only trade data the engine buckets trades by their exit date and treats that label as the platform day. The reset hour therefore does not move a breach count on date-only data, and this must be stated rather than implied: no stream in the programme carries a time of day, so a trade cannot be placed on one side or the other of a 21:00 versus 22:00 boundary.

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

**Quantisation.** Positions are whole lots at the instrument's minimum step (0.01 lot). At $5,000, one minimum gold lot risks roughly 0.4 to 0.6 percent of the account depending on the trade's stop width, so a 0.65 percent target is expressible only within that band, and a required size below half a minimum lot is a skip. Any run must report how many trades were skipped for this reason and what dollar risk each skip avoided.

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

#### 4.11 Executable enforcement of the aggregate 1 percent trade-idea cap

The cap is enforced at order admission, not at reporting, and it is enforced on the aggregate rather than per strategy.

On every proposed order the engine computes the aggregate exposure of all open positions in the same instrument and the same direction, plus any position in that instrument reopened within ten minutes of a losing close, expresses that aggregate as a percentage of the starting balance, and rejects the order if the aggregate would exceed 1 percent.

The aggregation is by instrument and direction, not by strategy. Two different rules holding the same instrument in the same direction share one 1 percent budget; a second order in gold long while a gold long is already open is admitted only if the combined risk stays inside the ceiling, and is otherwise rejected.

A rejected order is recorded with its rejection reason and counts as no trade: it is not a skipped trade in the streak sense, it does not consume a trading day, and it must be reported as its own count, because a rule that is silently truncated by the cap is a different rule from the one that was tested.

The ten-minute re-entry window is measured from the losing close, on the same instrument, regardless of which strategy closed it.

#### 4.12 Concurrent positions and missing intraday paths

When several positions are open at once, the floor and the daily limit are evaluated on the aggregate mark-to-market at every bar close, and on the worst simultaneous excursion inside a bar when the bar's high and low both violate the floor in the same direction.

When the engine cannot see inside a bar it assumes the adverse path. The floor is treated as breached if the bar's adverse extreme would breach it, and no credit is given for the order in which the favourable and adverse moves occurred inside that bar. This is the same conservative convention the research engine uses when a bar touches both stop and target, and it is stated here so that the two are visibly consistent.

A position open across a session boundary or a weekend gap is marked at the first available price after the gap. A gap through the floor is recorded as a breach at the gap price, not at the floor, and the breach is attributed to the gap rather than to the strategy.

Where data is date-only and carries no time of day, the engine cannot place a trade on one side or the other of the daily reset hour, and this is reported as a limitation of the data rather than resolved by assumption.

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

## 9. Experiment ledger template

One row per experiment, filled before the run and never edited afterwards except to append the result fields. The ledger is the audit trail; if a row is missing, the result does not exist.

Fields, in order: ledger id; date declared; hypothesis id; one-line description; written spec reference; parameter grid; cell to be reported; instruments; date range; timeframe; engine version; cost constant; stop and target rule; expiry; null design; bar for this experiment; number of configurations in the grid; two-implementation gate status; trade count; mean R; plain t; block-bootstrap t; direction split; effect on the unseen set; distance to the 0.325R threshold; verdict; and, in a final column, what would have refuted it.

Rules for the ledger: a row is opened before the run and closed after it; a row with no gate status cannot carry a number; a row that was run and abandoned is kept with the reason; and the count of closed rows must equal the number of configurations used in the multiple-testing derivation, or the bar is wrong and must be recomputed.

Fields deliberately not in the ledger: the best cell, the second-best cell, and any ranking within a grid. Reporting the maximum of a grid is what produced the 4.899 bar and it is not repeated.
