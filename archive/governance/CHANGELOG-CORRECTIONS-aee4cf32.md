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

