# Changelog: corrected research record

Corrected file: `fundingpips_research_record_corrected_2026-12-07.md` (888 lines, same eight sections, same voice).
Original: `research_record_2026-12-07-117f2675.md`. Audit: `fundingpips_research_audit-fbbfe26d.txt`.

No new research was added. Nothing in section 5 was softened (three rows were added to it). Section 8 is intact and was tightened in two places rather than trimmed.

## Corrections made

1. **45-day objective (A).** Defined once at the top of section 1: 45 calendar days in total, both phases, counted from the first day of trading, and it is his own goal rather than the firm's rule. The same paragraph lists the windows used elsewhere in the record. Every figure computed on another clock is now labelled where it appears: Round 24 (90 days, 45 per phase, the only round on a per-phase clock), Round 27 and Round 28 funding odds (no clock), Round 33 (single 45-day budget vs 180 days), section 6 open items (11.3% on 45 days vs 33.7% on 180).
2. **Required Sharpe (F).** Round 12 rewritten: phase targets compound to 13.4%, required Sharpe over a single 45-day window is 0.134 / (annualised vol x sqrt(45/365)), giving 6.36 at 6%, 2.54 at 15%, 1.27 at 30%. The old 45%/volatility sentence and its 7.5/3.0/1.5 are named as wrong. Conclusion stated as unchanged.
3. **Paper recorders (U).** Section 6 now separates the recorders with a table: A (EURGBP alone), B (four-pair CHF/GBP cluster) and C (the fitted 14-pair version, the deliberately overfitted one) have no rows; the two GBPUSD/EURUSD rows belong to the range-break recorder, a separate book, described in its own paragraph. The opener now counts six recorders plus the appearance log, and states which of them have written anything as of 7 December.
4. **Crypto sizing (H).** Round 50c now says 2.08R is the worst trade idea (long and short on the same instrument as one idea), 1.43R is the worst single trade, and 0.48% per R comes from the 2.08R figure; 0.70% per R is what the single trade alone would allow. The stopless-books section cross-references the same two figures.
5. **Carry (T).** Section 4 has a paragraph reconciling 0.35% a year at t 0.30 (five USD legs inside the eight-pair set, no cross-section) with 2.94% a year at t 1.66 (seven-currency G10 cross-section ranked in thirds), and says the second is the construction that applies to a tradeable account. Section 2's "seven majors" was corrected to the five dollar legs.
6. **CHF/GBP cluster (D).** Section 1 and section 8 now read "passes every validity test we applied within the sample, has not passed independent selection validation, because its four pairs were selected from nineteen after looking at all nineteen".
7. **Risk ceilings (I).** Round 50c table relabelled: the size at which the historical worst loss would just fit the 1% rule, not a compliant or safe size. A paragraph states that maximum loss is unbounded for the stopless books because a future trade can lose more than any observed one. Round 55's "sizes the 1% per-idea rule permits" corrected the same way.
8. **Monte Carlo limits (J, L).** Added at the Round 55 ruin table, in the method section, and in section 8: resamples trades that happened, cannot price a tail that did not, 0.0% ruin is a property of the sample, five-trade blocks are short for multi-week holds, and the portfolio-level synchronized-daily-return test has not been run.
9. **Correlated positions (C).** New open item in section 6: aggregate risk across positions sharing a currency was never modelled, four pairs at 0.5% each is 2% on one event, and no ceiling in the document accounts for it.
10. **FOMC p-value (G).** Round 13-15 and the retraction table now give p = 1/301 = 0.0033.
11. **FOMC dates (E).** Section 6 gives event date, entry timestamp and exit timestamp separately, each with timezone (14:00 America/New_York, 19:00 UTC, 21:00 platform UTC+2), and says which date the earlier text confused.
12. **Assumptions subsection (M, N, O, P, Q, S).** New table in section 7: R denominator per family (stop-based, stopless 100bp unit, three-minute book at roughly half an ATR with the arithmetic shown, gold prior-day range), costs per family (2.5bp, 4-6bp, $5/$10 per lot, crypto 10-20bp), which are measured against a real feed and which estimated, the timezone and UTC+2 reset convention, and how stop fills were treated on gap-throughs.
13. **Trial ledger (K).** Section 7 now separates total configurations attempted (5,700 project-wide, 840 for the armed books, 570 scored), estimated independent hypotheses (8.4 for nineteen crosses, two or three for nine coins), and says plainly that the reduction to 14 and 4 is defensible as an instrument-level count and not defensible as a full accounting, with a higher bar applied where the two disagree.
14. **Daily-limit caveat (B).** Formula kept. The caveat is attached at section 1, the section 3 preamble, Round 33, Round 44, Round 45, Rounds 49b/50 and Round 50b: the simulation marks the close while the firm counts an intraday touch, so every daily-death rate is optimistic.

## Additional fixes found while applying the above (not in your list)

- Round 33's 11.3% was on 1.5% and 2.0% risk per R, which the 1% rule does not permit; it is now labelled, with 3.4% inside 45 days and 18.2% ever at the 0.48% ceiling. Same issue in section 1 for the CHF cluster: 0.6% at 1.5% risk is now paired with 0.0% at the 0.16% ceiling.
- Round 50c's "the 1% rule is binding, not the daily limit" contradicted Round 44's "the daily limit ends most attempts". Reconciled: they describe two sizings, not two findings.
- Section 6's opener said "four recorders are live" while listing five, and now counts six recorders plus the appearance log, with row status for each.
- Three rows added to the section 5 retraction table (the 45%/volatility Sharpe, the "seven majors" carry figure, the recorder misattribution). Nothing removed or softened.

## Audit findings declined or only partly applied

- **F, the audit's own arithmetic.** The method is right; its numbers (6.75 / 2.70 / 1.35) are not. 0.134 / (0.06 x sqrt(45/365)) is 6.36, not 6.75. Applied with your corrected figures, not the audit's.
- **I, "either impose a genuine protective loss limit or classify maximum loss as unbounded".** The first branch was already tested and failed: twenty-six exit variants, and the best (a 4 ATR stop) kept 71% of the edge, cut the tail from 5.29R to 4.40R, and still funded 0.0%. Relabelling and the unbounded statement applied; imposing a stop is not available.
- **J, the stress scenarios (2x/3x/5x excursions, overnight gaps, correlated shocks, forced liquidation).** Not run. That is new simulation, not a correction, and the record now states the gap and names the test that would close it.
- **C, "model the conservative interpretation".** Not modelled; recorded as an open item, which is what you asked for. Modelling it would change every funded figure in the document.
- **U, the row schema (book ID, version, signal timestamp, costs, R).** Not applied to the two existing rows: those fields do not exist for them and filling them would mean inventing values. The recorder separation is applied instead.
- **R, a code version and data range for every result.** Cannot be applied retrospectively; the earlier rounds kept aggregate statistics and no dated trade lists, which is already a retraction. Recorded in the assumptions table as pinning that starts 7 December.
- **Audit priority 2-4 (rebuild the risk engine, stop experimenting, full reproducibility audit).** Out of scope for a correction pass and not applied.
