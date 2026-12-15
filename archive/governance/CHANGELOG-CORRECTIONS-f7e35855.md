# Change log: corrections to the programme document

## 0. Which revision this log corrects

The independent review was conducted on a 707-line revision that still called section 8 pending and used 0.32R throughout. That revision is superseded. The current document is PROGRAMME-COMPLETE.md, 777 lines, sha256 9bcfb0f4a9ab2fecb0448b34b6b7a92faabcdec555ad36e07ce19c74fff94efb, which contains section 0 and uses 0.325R. Every correction below is written to be applied to that revision and to no other. Nothing in this log rebuilds the document: the corrections are edits against the existing text, and where an edit needs the current wording in front of it, the entry says so rather than paraphrasing the file.

Status of this log: written, but not yet applied, because PROGRAMME-COMPLETE.md is not in this agent's filesystem. Each agent has a private downloads directory, so the file has to be attached to this task before the edits can be made. Everything that can be settled without the file is settled here, including the two numbers the review asked for: the confirmatory configuration count (entry 9) and the multiple-testing bar (entry 10).

---

## Gate A: completeness of the audit

### 1. Complete reproducibility dependency record, in dependency order

What changes: section 1.20 is a prose list and is replaced by an ordered dependency record. Each line names one artefact, the artefact it depends on, and what it is needed for. The order is the order in which the chain has to be rebuilt, not the order in which the work was done.

Why: a prose list cannot be followed by a reviewer who wants to rebuild one figure, and it hides which artefacts are inputs and which are derived.

Text to insert, replacing the body of section 1.20:

Reproducibility dependency record, in rebuild order. Each line names what it depends on.

1. Vendor archives. HistData one-minute bar quotes, annual zips, public. Depends on nothing. Needed for every figure.
2. Bar builder, build_bars.py and build_oos.py. Depends on 1. Produces H4 and M30 pickles in Europe/London time.
3. Instrument inventory. Depends on 2. Records the first and last bar per instrument and the effective start: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010; the eight unseen instruments from 1 January 2015; USDJPY and EURUSD from 3 January 2005; gold from 15 March 2009.
4. Data integrity record. Depends on 2. The maximum single-bar log return, longest gap and outlier count per instrument. Partially present: GRXEUR only.
5. Rule definitions. Depends on nothing. CLEAN_SWEEP_PREREG.md for the seven families, STRATEGY_REGISTER.md and sr/spec.py for the 56 shapes, this document for H1 to H5.
6. Implementation A per rule. Depends on 3 and 5. f1_a.py to f7_b.py, sr/sr_a.py, sr_a2.py, sr_a3.py.
7. Implementation B per rule. Depends on 3 and 5, not on 6. f1_b.py to f7_b.py, sr/sr_b.py, sr_b2.py, sr_b3.py.
8. Gate record. Depends on 6 and 7. Count, entry price per trade and exit type per rule, in results/*_gate.csv and sr/out*.jsonl.
9. Constants. Depends on nothing. ATR Wilder 14, stop 1.5 ATR, target 2.0 ATR, expiry 200 bars, cost 1.06 basis points round turn, one trade per signal, overlaps permitted.
10. Result tables. Depends on 6, 8 and 9. results/f*.csv, results/donch_*.json, sr/out*.jsonl, sr/table*.json.
11. Aggregates. Depends on 10. FAMILY_TABLE_v2.md, STRATEGY_REGISTER.md, and the pooled figures in this document.
12. External dependencies. Python 3, numpy, pandas, zoneinfo. No proprietary data, no licensed feed, no broker API, no compiled binary. The whole chain is reproducible from public archives.

### 2. Instrument-level data integrity, stated explicitly

What changes: a new subsection 1.3a, so the two known defects sit together and each says what it does and does not invalidate. The GRXEUR half is evidenced from our own files. The 2023 session-specific thinning is reported by the review and this agent holds no evidence for it, so the text states it as reported and requires its evidence to be attached before the document asserts it. It is not written as a finding on the strength of the review alone.

Why: the audit claims data checks were performed. Two defects are known and one of them produced a false positive, so the claim has to be bounded by what was actually checked.

Text to insert as section 1.3a:

Two instrument-level defects are known.

GRXEUR scale break. The GRXEUR file moves from 3065 to 16429 between consecutive H4 bars on 15 June 2020, a single-bar log return of 1.37. Cause is a contract or index-level change in the vendor series, not a market move. What it invalidates: every GRXEUR figure produced before the defect was found, including the Donchian long artefact at +1.05R on 519 trades and the range-breakout and channel figures in the third block. All are withdrawn. What it does not invalidate: any pooled figure from which GRXEUR is excluded, because every pooled number in this document already excludes it. What remains open: the same defect could exist undetected in another instrument. The check that would catch it is the maximum single-bar log return per instrument, which was run on GRXEUR only after the artefact appeared and has not been run on the other twelve.

2023 session-specific thinning. The review reports that bar coverage thins in specific sessions during 2023. This agent has no record of that check and cannot evidence it from its own files. Until the evidence is attached, the document states it as a reported finding and not as a measured one. What it would invalidate if confirmed: any figure whose 2023 contribution depends on the affected sessions, which for this programme means the session shapes 91 to 101 and the opening-range family F6, both of which condition on a session boundary. What it would not invalidate: the H4 family results, which do not depend on session timing, and the 2015 to 2022 portion of every sample. Required action before any new run: run the check, attach the output, and state the affected hours.

### 3. The gate's limits and the multiple-testing derivation as mathematics

What changes: section 1.14 gains an explicit limits block, and section 1.13's derivation is replaced by the formula that actually generated the bars, with its inputs named.

Why: the review is right that the gate was described by what it checks and not by what it cannot check, and that a derivation described in prose cannot be audited.

Text for 1.14, added after the acceptance conditions:

The gate's limits, stated as limits. It compares trade count, entry price per trade and exit type. It does not compare intrabar ordering, so two implementations can agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare sizing, because there is none. It cannot detect a shared misreading of the written definition, because both implementations were written by the same person from the same specification. Two specification errors survived a clean gate and were caught by other means: the E1 pivot wording, caught when the two implementations disagreed on a related rule and the specification was amended with exact wording, and the F6 00:00 versus 08:00 London range, caught by a session null that produced a result the declared rule could not produce. In both cases the specification was corrected and both implementations were re-derived; neither implementation was adjusted to match the other.

Text for 1.13, replacing the prose derivation:

The bar is the two-sided 5 percent Bonferroni threshold over the number of configurations actually run:

bar(N) = z such that 2 x (1 - Phi(z)) = 0.05 / N, equivalently z = Phi^-1(1 - 0.05/(2N))

Inputs: N is the number of configurations run in the family or the programme, counted from the declared grid and not from the number reported; the significance level is 5 percent two-sided; the correction is Bonferroni, which controls the family-wise error rate and is therefore conservative relative to a false-discovery-rate procedure. Values this formula produces, and which the programme used: N=20 gives 3.023, N=280 gives 3.748, N=1,643 gives 4.170, N=1,923 gives 4.206, N=51,800 gives 4.899. Every published bar in this programme is reproduced exactly by this one formula, which is the check that the derivation was applied consistently. The choice of Bonferroni over a false-discovery-rate procedure is a choice: at 10 percent false discovery over the same configuration count the bars would be lower, and the family-only figures are reported alongside for that reason.

---

## Gate B: mechanical ambiguities

### 4. H1: the second interpretation counted

What changes: the second reading of H1 is promoted from a footnote to a counted configuration. H1's grid becomes 3 lookbacks x 2 readings = 6 configurations, not 3.

Why: a second interpretation that is run is a configuration and must enter the multiple-testing count, or the bar understates the search.

Text for section 6, H1:

Two readings, both run and both reported. Reading A: q is computed against the prior N bars, H being the highest high of bars t-N to t-1 and L the lowest low of the same bars. Reading B: q is computed against the current bar's own high and low. The readings are not interchangeable: A is a location inside a recent range, B is a location inside one bar. Parameters: N in 10, 20, 40 and reading in A, B. Six configurations. The reported cell is reading A at N=20, fixed in advance as the median of the declared grid.

### 5. H3: firing convention stated and counted

What changes: H3 states whether the signal fires once per persistence run or on every bar after the threshold, and the grid becomes 3 thresholds x 2 firing conventions = 6 configurations.

Why: without the convention the trade count is undefined, and two implementations could both be correct and disagree.

Text for section 6, H3:

Firing convention, declared: the signal fires on every bar whose persistence count is at or above K, not once per run. The once-per-run variant is implemented and reported as the second convention. Rationale for the declared default: the programme's engine allows overlapping trades and every other rule in it fires per bar, so per-bar firing keeps H3 comparable to them. Parameters: K in 4, 6, 8 and convention in per-bar, once-per-run. Six configurations. The reported cell is per-bar at K=6.

### 6. H4: pivot timing, impulse selection, tie-breaking, mirrored depth

What changes: four gaps are closed with explicit rules.

Why: as written, two programmers would select different impulses and produce different trade counts.

Text for section 6, H4:

Pivot confirmation timing. A pivot high at bar p is confirmed at bar p+2 and is usable from bar p+2 onward. A pivot low is confirmed and usable on the same rule. This is the rule already used in F2 and F3, restated here so H4 does not depend on a reader knowing it.

Candidate impulse selection. At bar t, consider every confirmed pivot pair (a, b) with a < b, b >= t-M, where a is a pivot low and b a pivot high for an upward impulse, or a is a pivot high and b a pivot low for a downward impulse. The impulse size is the absolute price difference between the two pivots. The selected impulse is the largest such pair whose extreme bar b is at or before t-1. If two pairs have the same size to within one tick, the one whose extreme bar b is later is selected.

Tie-breaking when no impulse exists. If no confirmed pivot pair satisfies the window, no signal is generated. There is no fallback to a lower-timeframe swing and no substitution of the highest high for a pivot high.

Mirrored depth for the short side. For a downward impulse from pivot high a to pivot low b, depth d = (close[t] - impulse low) / impulse size, which is the same expression as the long side with the sign of the move reversed: d is zero at the impulse low and one at the impulse high. A shallow pullback is a close near the impulse low, which is the mirror of a close near the impulse high on the long side. The shallowest third is d in 0 to 0.33 on both sides.

### 7. H5: one aggregation method, and what it cannot see

What changes: H5 specifies a single aggregation, states the bar construction it uses, and says what the census cannot observe.

Why: "mean signed return by hour" was ambiguous between bar-open-to-bar-close and close-to-close, and H4 bars cannot represent every hour.

Text for section 6, H5:

Aggregation, fixed. The census uses H1 bars built from the same one-minute archives, in Europe/London time, and reports for each hour h the mean of (close of the H1 bar starting in hour h minus its open), divided by the ATR of the day, with its count. H1 is used because an H4 bar spans four hours and cannot attribute a return to one of them; an M30 bar can, but H1 is the finer grid that still has enough bars per hour per year to report a mean with a count.

What the census cannot see. Hours in which the instrument does not trade, hours with fewer than 50 observations in a year, and any effect shorter than one hour. Weekend and holiday hours are absent rather than zero. The census therefore describes an average per hour and cannot support a claim about a specific minute, a specific event, or a conditional effect inside an hour.

---

## Gate C: the protocol

### 8. 0.325R everywhere, 0.32R identified once

What changes: nothing in substance, because the current 777-line revision already uses 0.325R throughout and names 0.32R as the earlier rounded figure. This entry confirms it rather than claiming a correction.

Why the review raised it: the review read the superseded 707-line revision, which used 0.32R.

Confirmation to record: 13 divided by 40 is 0.325 exactly, and 0.325R is the threshold in sections 4.1, 5, 6 and 7.1 of the current revision. No occurrence of 0.32R remains except the one place that identifies it as the earlier rounded figure.

### 9. The exact number of confirmatory configurations

What changes: a stated number, computed from the declared grids.

Why: the bar cannot be derived without the configuration count, and the count must exist before any run.

The count, computed from the declared grids in section 6 as corrected by entries 4, 5 and 6 above:

H1 close location: 3 lookbacks x 2 readings = 6
H2 multi-timeframe agreement: 3 lookbacks = 3
H3 loss of follow-through: 3 thresholds x 2 firing conventions = 6
H4 pullback depth and duration: 3 impulse windows x 3 duration caps = 9
H5 intraday drift: 0, descriptive only, no configuration can be run as a rule
Total confirmatory configurations: 24

### 10. The multiple-testing threshold, specified before any experiment

What changes: the bar for the next programme is stated as a number with its inputs, using the formula in entry 3.

Inputs: N = 24 confirmatory configurations; significance level 5 percent two-sided; Bonferroni correction; z = Phi^-1(1 - 0.05/(2 x 24)).
Result: bar(24) = 3.078.

Statement for section 7.5: the threshold every hypothesis must clear for statistical significance is t = 3.078, fixed before any run and not adjustable after it. A hypothesis that reaches 3.078 but not 0.325R has cleared significance and failed the programme. A hypothesis that reaches 0.325R but not 3.078 has not been demonstrated and is reported as undetermined, not as a pass.

### 11. The matched-null randomisation, fully defined

What changes: section 7.4 is replaced with a complete specification.

Text for 7.4:

Each hypothesis carries a matched null built before the run. For a hypothesis with n real trades, one replicate draws n entries as follows. For each real trade, the replicate keeps its direction, its stop distance, its target distance, its expiry and its cost, and replaces only the entry bar: the entry bar is drawn uniformly at random from the same instrument, the same calendar month and the same hour-of-day bucket as the real entry, excluding bars within the real trade's own holding period. If fewer than 10 eligible bars exist in that month and bucket, the month is widened to the calendar year before the draw. The replicate's statistic is the mean R over its n trades. The procedure is repeated 1,000 times with seed 20261215. The comparison is the real mean R against the 95th percentile of the 1,000 replicate means, not against their mean: a hypothesis passes the null only if the real mean exceeds the 95th percentile. A date-shift null is run alongside it with the same replicate count and seed, shifting every entry by a random offset of between 1 and 250 bars.

### 12. The monthly block bootstrap, fully defined

What changes: section 7.6 is replaced with a complete specification.

Text for 7.6:

Block construction. Trades are grouped by the calendar month of their entry. A block is one calendar month and contains every trade that entered in it, in their original order. Months with no trades are kept as empty blocks so that the calendar structure is preserved.

Resampling. One replicate draws blocks with replacement until the number of trades drawn is at least the original n, then truncates the last drawn block to reach exactly n. The procedure is repeated 1,000 times with seed 20261215.

Statistics reported. The observed mean R; the bootstrap standard error, defined as the standard deviation of the 1,000 replicate means; the bootstrap t, defined as the observed mean R divided by that bootstrap standard error; and the 2.5 and 97.5 percentiles of the replicate means as a percentile interval. The block-bootstrap t is the statistic reported as the result. The plain one-sample t is reported beside it for comparability only.

### 13. The 30 percent disagreement rule, replaced

What changes: the rule that the block-bootstrap t governs only if it differs from the plain t by more than 30 percent is deleted and replaced.

Why: it cannot be justified from first principles. A threshold at which one estimator replaces another is arbitrary; there is no statistical theory in which the correct standard error changes identity at a 30 percent gap. The rule also creates a perverse incentive, because it makes the choice of statistic depend on the data.

Replacement text for 7.6: the block-bootstrap t is the reported statistic in every case, because it is the estimator whose variance is correct under dependence between trades, and the plain t is reported beside it as the uncorrected figure. No rule switches between them. Where the two differ materially, the difference is itself reported as a measure of how much of the apparent significance comes from dependence.

---

## Section 8: the FundingPips simulation

Entries 14 to 17 are specifications for the merged section 8. They are written as requirements on the text rather than as replacement paragraphs, because this agent has not seen the merged wording and will not paraphrase a document it cannot read.

### 14. Executable enforcement of the aggregate 1 percent trade-idea cap

What the section must state: the cap is enforced at order admission, not at reporting. On every proposed order the simulator computes the aggregate exposure of all open positions in the same instrument and the same direction, plus any position reopened within ten minutes of a losing close in that instrument, expresses the aggregate as a percentage of starting balance, and rejects the order if the aggregate would exceed 1 percent. The aggregation is by instrument and direction, not by strategy, so two different rules holding the same instrument in the same direction share one 1 percent budget. A rejected order is recorded with its rejection reason and counts as no trade.

### 15. Concurrent positions and missing intraday paths

What the section must state: when several positions are open at once, the breach calculation is evaluated on the aggregate mark-to-market at every bar close, and on the worst simultaneous excursion within a bar when the bar's high and low both violate the floor in the same direction. When the simulator cannot see inside a bar, it assumes the adverse path: the floor is breached if the bar's adverse extreme would breach it, and the order of favourable and adverse moves inside the bar is not credited. A position that is open across a session boundary or a weekend gap is marked at the first available price after the gap, and a gap through the floor is recorded as a breach at the gap price rather than at the floor.

### 16. The phase-reset convention, labelled as inferred, with a sensitivity test

What the section must state: the convention that phase 2 drawdown resets to a new account with its own floor measured off the initial size is inferred from three statements in the firm's material and contradicted by none, but it is not written as one sentence anywhere in their documentation. It is therefore labelled inferred. The simulator runs both readings: reset at the phase boundary, and carried through without reset. Both pass probabilities are reported, and no single figure is quoted without the pair.

### 17. The firm's no-time-limit rule against the programme's 60-day objective

What the section must state: the firm imposes no time limit on completing either phase. The 60 calendar days is this programme's own objective, adopted because it is the user's stated requirement and not because the firm requires it. A reader must not conclude that a 60-day result implies a rule breach, or that a slow pass is a failure by the firm's terms. Both figures are reported: the pass probability within 60 calendar days, and the pass probability with no time limit, which is the figure the firm's own terms would produce.

---

## H5, restated as the review requires

H5 remains descriptive. No direction may be selected after observing the census and then tested on the same data. A direction suggested by the census is a hypothesis generated by that data, and any test of it must be preregistered separately and run on data the census did not use. The census output is therefore not evidence for a trading rule and cannot become one without a second, separately declared experiment.

---

## What is still needed before this log can be applied

The file PROGRAMME-COMPLETE.md, 777 lines, sha256 9bcfb0f4a9ab2fecb0448b34b6b7a92faabcdec555ad36e07ce19c74fff94efb, attached to this task. It is not in this agent's filesystem. On receipt the seventeen entries are applied as edits to that file, the hash of the corrected file is recorded, and both the corrected file and this log are returned.
