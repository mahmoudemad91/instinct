# Acceptance criteria for a verified backtest, for three-party sign-off

**Status: draft for signature. Nothing here has been run, measured or verified, and no computation was performed in producing it.** Every verdict this document refers to is either an existing recorded verdict, quoted, or marked provisional.

**Parties.** Instinct (this document), Qwen, DeepAI. A criterion changes only by a new signature, not by an edit.

**What this document is not.** It is not a plan to improve results and it authorises no run. It fixes what would have to be true before a claim may be called verified, and it records what already fooled this programme so that the criteria absorb those failures instead of describing them.

**Whose structure this is.** The six rubric areas and the Criterion / Satisfying evidence / Failing evidence form are Qwen's, taken from its audit of 16 December. The artefact named for each area is DeepAI's, from its reply of the same day. The false-positive register in section 9 is Instinct's. Section 7 is a governance annex added by Instinct and is not one of the six areas.

**How many criteria, and where they sit.** 53 numbered criteria in total. 47 of them sit in Qwen's six areas: 9 in area 1, 15 in area 2, 5 in area 3, 6 in area 4, 6 in area 5 and 6 in area 6. The other 6, numbered 7.1 to 7.6, are the governance annex. It is not one of Qwen's six areas and it is not counted as one. A statement that this document holds 53 criteria in six areas is wrong by exactly those six, and both auditors caught it.

**On the identifiers.** `D-01` to `D-26` are defect identifiers from this programme's own audit-defect register. They are ours, not either chatbot's, and they are used here only to point at a specific defect. The criteria below are numbered by area and carry no letters, so that a criterion reference can never be mistaken for a defect reference.

---

## 0. How to read a criterion

Each criterion has an identifier, a condition that is either satisfied or not, the artefact that satisfies it, and the evidence that fails it. A criterion with no artefact is not satisfied. A criterion satisfied by an assertion is not satisfied.

Three states are used throughout:

- **PASS**: the named artefact exists, is in the repository, and shows the condition holds.
- **FAIL**: the artefact exists and shows it does not.
- **NOT DEMONSTRATED**: the claim may be true, but no artefact in the record shows it. This is the current state of most of this programme, and it is not the same as false.

A verdict may not be called verified while any criterion it depends on is NOT DEMONSTRATED. The permitted language is "survives provisionally" or "fails provisionally", with the criteria it rests on named beside it. That is DeepAI's formulation and it is adopted here as binding on all three parties.

**The distinction that governs everything below**, in DeepAI's words: a code-level defect can void a result as evidence for the declared rule without proving that a corrected strategy would fail. The register reports no reruns and establishes no corrected figures. So "void as evidence" and "disproved" are different states and the document keeps them apart.

---

## 1. Data integrity

Qwen's criterion: price data must be complete, unmanipulated, and traceable to a specific, hashed source; all known vendor defects must be quantified; data used in final results must be proven free of structural breaks or session-specific thinning.

DeepAI's artefact for this area: a versioned `data_manifest.json` plus a validation report recording vendor, raw-file hashes, the fixed-EST conversion, the timezone and session mapping, date coverage, missing and duplicate checks, and bar-construction tests.

**1.1 The vendor clock is a declared fixed offset, not a daylight-saving zone.** Satisfied by: a loader that parses every vendor stamp against one fixed offset, states it in the code and in the document, and never localises the vendor side to a daylight-saving-observing zone; plus a diff of the old loader against the new one. Fails on: any path that still calls a named zone for the vendor side. Current state: **FAIL**. This is register defect D-02, the highest-priority item in both chatbots' rebuild orders.

**1.2 The shipped files' timestamp convention is established by a pre-committed empirical test; vendor documentation is recorded as evidence, not treated as authoritative when contradicted by the files.** Satisfied by: (a) quoting the vendor's stated convention; (b) specifying, before the sweep, a test using features internal to the shipped files that distinguishes the stated convention from plausible alternatives; and (c) applying the test's verdict to every file in the delivery, with ambiguous and insufficient-data files separately classified and counted. Fails on: adopting an offset for convenience; inferring an offset without the pre-committed test; or failing to report the test's results and any contradiction with vendor documentation. Current state: **SATISFIED ON (a), (b) AND (c)**. (a) HistData's statement is quoted in VENDOR-CLOCK.md section 1. (b) The test was fixed before the sweep: if the statement is true the 08:30 New York release sits at stamp 08:30 in a standard-time month and at 07:30 in a daylight-time month. (c) Applied to all 179 files: 139 local, 38 ambiguous, 2 insufficient data, 0 consistent with the statement, every row in clock-sweep.csv, and the contradiction with the vendor documentation is reported rather than resolved silently.

**1.3 The bar grid is declared and matches the session rules.** Satisfied by: a statement of which timezone the bar boundaries are aligned to, and every session rule expressed in that same clock. Fails on: bars aligned to one clock and session rules to another. Current state: **FAIL**. The H4 panel's bins are aligned to UTC while its labels are London local, so a summer bar labelled 01:00 is 00:00 UTC. See FP8.

**1.4 The rerun pipeline is declared before it runs.** Satisfied by: a written path from vendor file to published figure naming the loader, the resampler, the strategy module, the cost model and the aggregation, each with a code hash, plus the data-manifest hash. Every figure quoted after the clock changes must come from that pipeline.

**1.5 Vendor file identity.** Satisfied by: a sha256 and byte size for every vendor file used, in a manifest in the repository, sufficient to identify the exact data set even though the data cannot be shipped.

**1.6 Per-instrument integrity, every instrument, before any run.** Satisfied by: for every instrument, the maximum single-bar log return, the longest gap and the count of bars outside five standard deviations, produced before the strategy was run. Fails on: the check existing for one instrument only, or being produced after an artefact appeared. Current state: **FAIL**. It was run on GRXEUR, after the break was noticed. See FP5.

**1.7 A known defect excludes the instrument from every pool.** Satisfied by: exclusion from every aggregate, recorded, with the raw figures including it marked withdrawn rather than deleted. Current state: **PASS** for GRXEUR.

**1.8 No duplicate rows in any result table.** Satisfied by: a recorded check that every published grid has no duplicated rows. Current state: **FAIL** on at least one grid, where rows appear twice. See FP7.

**1.9 The thinning period is quantified from the data.** Satisfied by: bar counts by year and by hour for the affected instrument-years, produced by the declared pipeline. Current state: **NOT DEMONSTRATED**. The counts are carried from a report with no surviving artefact. See FP14.

---

## 2. Execution model

Qwen's criterion: the backtest must precisely simulate real-world fill mechanics, including slippage, gap handling and intrabar stop and target traversal; every simulated trade must be reconcilable to a specific price and timestamp.

DeepAI's artefact for this area: a machine-readable `execution_spec.yaml` and a trade-level fill ledger recording signal availability, order time, modelled fill, gap handling, spread, commissions, slippage, and stop and target priority.

**2.1 Every trade carries the fields that make it checkable.** Satisfied by: every row carrying instrument, cell, direction, entry timestamp, entry price, stop price, target price or an explicit declaration that there is none, exit timestamp, exit price, exit reason, risk distance, gross R, cost in R and net R. Current state: **FAIL**. No such file exists anywhere in the record. Qwen calls this the single most impactful change; the external auditor called it the most important missing file.

**2.2 No trade exits before it enters.** Satisfied by: every trade's exit timestamp at or after its entry timestamp, and its exit price one the market could have offered after the fill. Current state: **FAIL**. See 2.3 and FP9.

**2.3 The exit scan begins at the first bar at or after the fill.** Satisfied by: the scan starting at the entry bar only when the fill is that bar's open or a level inside it, and at the following bar when the fill is that bar's close. Current state: **FAIL**. In `engine5.py`, variants C2 and D3 enter at the close of bar `j` and the scan starts at bar `j`, so a stop can be booked at a price earlier than the entry. Register defect D-03. Both chatbots classify it as punishing, because those variants have no target and can only manufacture losses.

**2.4 Intrabar ordering is declared and applied.** Satisfied by: a written order for testing stop against target within a bar, code that does what the document says, and a statement of the resulting bias. Stop-before-target is acceptable as a conservative choice; an undeclared order is not.

**2.5 Gaps fill at the open.** Satisfied by: a fill at the bar's open when the bar opens beyond the stop or target, R allowed to exceed one in magnitude, and the record showing it happening. Current state: **FAIL** for the A2 variants, which record the level rather than the worse opening price. Register defect D-05, classified by both chatbots as flattering, affecting the largest cell in the book.

**2.6 Cost is applied once, in a declared place.** Satisfied by: a written formula, the value declared round-turn or per-side, exactly one deduction per trade, and a statement of whether the deduction is in price or in R. Current state: **PASS** in the family and shape modules, on the static review both chatbots accept, subject to the cost figure itself being unverified.

**2.7 Time of day on every trade.** Satisfied by: entry and exit timestamps carrying a time, not only a date, for every row. Current state: **FAIL** for the published book, which is date-only; **PASS** for one family dump that carries hour-level timestamps.

**2.8 The exit reason is the real reason.** Satisfied by: an exit-reason field distinguishing at least stop, target, trailing stop and time, with the distribution reported. Current state: **FAIL**. The published book reads `trailed` on every row while the engine emits two distinct kinds. See FP10.

**2.9 The book is a straight dump of the engine.** Satisfied by: row counts and exit-reason distribution matching what the engine emits, and any filtering between engine and book declared with its rule and its count. Current state: **FAIL**. Register defect D-12: `rebuild.py` line 8 keeps only `exit_kind=='trailed'` rows, so intraday exits and signals with a NaN trail vanish.

**2.10 One position at a time, and the overlap rule declared.** Satisfied by: a statement of whether overlapping signals are skipped, stacked or netted, and a trade count consistent with it.

**2.11 A pre-filter raw signal ledger exists.** Satisfied by: a file exported at the moment each signal is generated and before any filter, containing for every signal the instrument, cell, timestamp, direction, source bars, and an inclusion flag with a reason code. DeepAI names it `raw_signal_ledger.csv`; Qwen names the same artefact `book4_unfiltered_raw.csv`, produced by rerunning with the trailed filter bypassed and the end-of-data break removed. Either satisfies the criterion if it carries the fields. Current state: **FAIL**. Neither exists.

**2.12 The ledger reconciles to the book exactly.** Satisfied by: raw signals equal to included plus excluded, exclusions counted by reason code, and the included count equal to the book's row count to the row. Fails on: any "approximately".

**2.13 Filters are declared before the run and applied in the ledger.** Satisfied by: every filter that can remove a signal written down with its parameters before the cell is run, and each appearing as a reason code in the ledger.

**2.14 The end-of-data break is flagged, not dropped.** Satisfied by: signals whose exit cannot be resolved before the data ends recorded with that reason, and the count reported beside the trade count. Current state: **FAIL**. Register defect D-19: the scan terminates for an entire instrument when a single trade is unresolved, silently dropping every later signal.

**2.15 The raw count per 60 days is a first-class reported number, as a rate and as a distribution.** Satisfied by: for every cell, the raw signal count per 60 calendar days before filters, reported both as a mean rate over a stated calendar convention and as a distribution over non-overlapping 60-day blocks, with the hurdle computed from the raw and the executable count so the effect of the filters on the hurdle is visible. Current state: **NOT DEMONSTRATED**. Neither chatbot will produce a count without a rerun, and DeepAI says plainly that it will not guess.

**A note on the 68-trade figure, because it is the number most likely to be misquoted.** It is Qwen's, from its round-two reply: above about 68 trades per 60 days the hurdle falls below 0.19R, because 13 divided by 0.19 is 68.4. Qwen raised it as the strongest objection to the macro conclusion and then withdrew the objection in its next reply, on the ground that the 0.19R figure is an in-sample Donchian result which falls to -0.0137R on the additional instruments, while the fastest out-of-sample rule, the Tokyo cell, measures +0.053R at about 41 trades. Even at 82 trades the hurdle would be 0.158R, three times that edge. The figure is therefore recorded here as Qwen's, with its derivation and its withdrawal, and it is not a finding of this programme. Criterion 2.15 still stands: the count is required for the record whether or not it rescues anything.

---

## 3. Statistical inference

Qwen's criterion: performance metrics must account for the non-independence of trades; the test must use appropriate degrees of freedom and distributional assumptions for the sample size.

DeepAI's artefact for this area: a frozen `out_of_sample_report.json` with the untouched dates, the portfolio-return series, dependence-aware uncertainty intervals, and challenge-pass confidence bounds.

**3.1 The standard error is cluster-aware.** Satisfied by: every reported t using a standard error that accounts for dependence between trades, by block bootstrap, cluster-robust estimation by month or year, or an equivalent with its assumptions stated. Current state: **FAIL**. Plain one-sample t throughout. Register defect D-07. Both chatbots void the shape-sweep t-statistics as precision estimates; DeepAI notes the sign of most means probably survives while the quoted certainty does not.

**3.2 The block definition is declared before the run.** Satisfied by: the resampling unit, the replicate count, the seed and the treatment of empty blocks written down in advance and present in the output.

**3.3 No naive t is presented as a precise result anywhere in the record.** Satisfied by: every table that quotes a t either carries a dependence-aware standard error or is labelled descriptive and barred from supporting a verdict.

**3.4 The 60-day return is scaled from non-overlapping opportunities.** Satisfied by: R60 computed from non-overlapping portfolio opportunities, or a statement that the scaling assumes independence and is therefore an upper bound. Current state: **FAIL**. Qwen voids the R60 projections for this reason.

**3.5 Challenge-pass probability carries uncertainty.** Satisfied by: a pass-probability estimate with an interval, from a simulation of the actual rules, not from an average R per trade. This is DeepAI's point and it is the sharpest thing either chatbot wrote: do not infer a 70 percent chance from a backtest's average R.

---

## 4. Multiple testing

Qwen's criterion: the significance threshold must be adjusted for the entire search space, including failed, abandoned and mirrored configurations, and the method must be fully implemented and reconciled with the execution logs.

DeepAI's artefact for this area: an immutable `trial_ledger.csv` containing every attempted cell, parameter variant, rerun and selection decision, paired with the declared correction procedure and the final adjusted results.

**4.1 The operative threshold is calibrated, not nominal.** Satisfied by: the threshold in force being the one derived from a max-statistic calibration over the registered family. A Bonferroni or normal-quantile figure may be reported as a nominal reference and may not be used as the operative bar. Current state: **FAIL**. The calibration is proposed and has never been run; the nominal 3.052 and the programme-wide 4.899 are in use as though they were operative. See FP7.

**4.2 Coverage is verified.** Satisfied by: the calibration run on simulated data with a known number of true nulls, and an observed family-wise rejection rate at or below five percent for the settings used. Current state: **NOT DEMONSTRATED**, and it is computation the freeze forbids without authorisation.

**4.3 The family is fixed at registration.** Satisfied by: the configuration set declared before any run and not reduced by an early stop, a failed cell or a later decision; the calibration taken over the full registered family whether or not every member is run.

**4.4 Every trial is in the ledger.** Satisfied by: every cell, parameter variant, rerun, abandoned run and selection decision recorded, including mirrored configurations, with the count reconciled to the correction actually applied. Current state: **FAIL**. The configuration counts at 280, 540, 1,643 and 1,923 are unreconciled to sets, and the abandoned-run count is missing. Register defect M5.

**4.5 The bar quoted is the bar registered.** Satisfied by: each result quoting the threshold from its own registration, and no result judged against a bar chosen for a different family size. See FP2.

**4.6 No post-hoc change to the test or the verdict.** Satisfied by: every test and verdict registered before the data was seen; a change after the fact is a new registration with its own bar, and the old verdict stands as recorded. See FP4 and FP12.

---

## 5. Risk model

Qwen's criterion: costs, slippage and broker-specific constraints must be modelled from verified, account-specific parameters, not generic averages.

DeepAI's artefact for this area: a `challenge_simulation_trades.csv` or account-path artefact recording equity and the intraday floor through each fill, the actual cap, daily and total loss limits, inactivity, and every pass or fail outcome under the firm's exact rules.

**5.1 Contract parameters come from the broker.** Satisfied by: contract size, tick size, tick value, minimum lot, lot step and currency conversion read per instrument from the broker's own specification, with the date read. Current state: **NOT DEMONSTRATED**. Register defect M1; the simulator's lot step is an assumption.

**5.2 The status of the one percent limit is declared where the conclusions are.** Satisfied by: a statement in the findings, not only in an appendix, of whether the one percent per-trade limit was treated as a binding constraint or a guideline, which document was treated as governing, and what the conclusion becomes under the other reading. Current state: **FAIL**. Register defect D-11: the cap is a swept input and no code enforces it, while the headline describes results as failing at it. See FP11.

**5.3 Pass probability is estimated under the actual rules.** Satisfied by: simulation of the firm's real rules including the reset boundary and minimum trading days, with dependence between trades and an uncertainty interval.

**5.4 The sizing simulation's parameters are declared, swept and enforced where claimed.** Satisfied by: the risk fraction, lot quantisation, minimum lot and position limit named, the sweep over risk levels reported, and the line that applies each constraint identified. Current state: **FAIL**. Register defects D-10, D-17 and D-18: the daily loss limit and inactivity are not simulated, the phase-2 target is sized from the phase-1 closing balance, and every trade including winners is given a one-R adverse excursion. Both chatbots void the pass/fail verdicts on these grounds; they disagree on the net direction, which is recorded in section 4.

**5.5 Breach accounting is timestamped or labelled approximate.** Satisfied by: daily-loss and drawdown breach counts computed from timestamped records, or, where only date-only data exists, labelled approximate with the direction of the resulting error stated.

**5.6 The platform day is reconstructable or the limitation is stated.** Satisfied by: the reset boundary applied at the documented hour, or an explicit statement that the data cannot locate it and that no breach count from it estimates the true breach probability.

---

## 6. Reproducibility

Qwen's criterion: an independent auditor must be able to clone the repository, run the specified code against the specified hashed data, and reproduce the exact trade ledger and aggregate statistics.

DeepAI's artefact for this area: a clean-run bundle, being `run_manifest.json`, the commit hash, a dependency lockfile, input hashes, config, command, seed where applicable, and output hashes, whose rerun reproduces the reported outputs.

**6.1 A clean-run bundle exists.** Satisfied by: the bundle above, for every published table.

**6.2 Originals and reconstructions are marked inside the files.** Satisfied by: every file that is partly or wholly reconstructed carrying that statement at the top of the file itself, not only in a provenance note. Current state: **FAIL**. Register defect D-23 concerns the Donchian control in exactly this way: the script cannot produce its claimed output as written, so any reported control figure needs an identified driver and a reproducible run.

**6.3 Manifests cover code, data and outputs.** Satisfied by: a manifest of code hashes, the data manifest, and output hashes, all in the repository and all verifiable.

**6.4 No critical directory or file is absent from the repository.** Current state: **FAIL**. The audit found the deepseek directory missing at the time of its review, which has since been fixed, and the original result files are acknowledged as destroyed and rebuilt.

**6.5 One trade can be reproduced end to end by hand.** Satisfied by: a worked example in the repository taking a single trade from raw minute bars through the fill, the stop and the exit to the R, with the arithmetic shown. This is the check Qwen calls the single most impactful change; it is satisfiable today for one family, using the 235-minute sample and the 857-row export, and it does not require a rerun.

**6.6 Every verdict is recomputable from clean artefacts.** Satisfied by: each published verdict traceable to a clean artefact produced after the repairs, with the old verdict marked superseded rather than deleted.

---

## 7. Verdict language and sign-off

Not one of Qwen's six areas and not counted as one. The 53 criteria are 47 in areas 1 to 6 and the 6 here. This annex is Instinct's addition, and it is the part the other two parties asked for most insistently: DeepAI's distinction between "survives provisionally" and "verified", and its refusal to assign defects without the register's own mapping rather than inventing them.

**7.1 The permitted verdict language is fixed.** Satisfied by: every verdict reading "survives provisionally" or "fails provisionally", with the criteria it rests on named beside it. "Verified", "proven", "confirmed" and "significant" without a criterion reference fail.

**7.2 Each verdict names what it does and does not satisfy.** Satisfied by: every verdict listing the criteria that are PASS and those NOT DEMONSTRATED.

**7.3 Void as evidence is not the same as disproved.** Satisfied by: every verdict that a defect has voided being recorded as void as evidence for the declared rule, with no inference drawn about the corrected strategy's direction.

**7.4 A verdict is never strengthened by a later unregistered analysis.** Satisfied by: a result appearing after the verdict being recorded as a separate observation, not folded in.

**7.5 Nothing reaches the owner as verified.** Satisfied by: every message reporting a result using the provisional language and naming the criteria behind it.

**7.6 Three-party sign-off is recorded.** Satisfied by: this document carrying a signature block for Instinct, Qwen and DeepAI, with a date and the version hash each signed; a later edit without a new signature is a defect in the document.

---

## 8. The rebuild order

Qwen's five-step order is the spine and it is adopted. DeepAI's eight-step order agrees on the first step, on the clock coming before everything, and on the gate coming before strategy-specific repairs; it adds a provenance freeze at the front and the recomputation of verdicts at the end, and it splits Qwen's second step in two. The order below is the two of them reconciled, with the one place they genuinely conflict recorded in section 10.

**Stage 0. Freeze and identify provenance.** DeepAI's step, and it costs nothing. Archive the commit, inputs, configs, environment and drivers behind every published table, with hashes, and settle the reconstructed-file question in the files themselves. Exit condition: 6.1, 6.2, 6.3. Unblocks: the ability to say what is being repaired.

**Stage 1. The data clock.** Both parties put this first and neither hedges. Replace the vendor-side parsing with one declared fixed offset, convert to London only after that, rebuild the M30 and H4 panels from raw minutes through the declared pipeline, recheck day boundaries and every session window, produce the per-instrument integrity report and the vendor manifest. Exit condition: 1.1 to 1.9, and every figure that depended on the old bars marked superseded. Unblocks: everything. Nothing downstream may be rebuilt on the old panels.

**Stage 2. The account simulator's rules.** Qwen's second step, and DeepAI's seventh, split. The rules that are wrong are wrong independently of which trades are fed to them, so they can be fixed now: enforce the actual cap, model the daily and total loss limits, the intraday floor and inactivity, size phase 2 from the initial balance, and replace the blanket one-R adverse excursion with a path or a validated proxy. Exit condition: 5.1 to 5.6, except that 5.3 cannot be satisfied until the book is rebuilt. Unblocks: a simulator that is not itself the reason a result fails.

**Stage 3. The trade book and the exit logic.** Emit the pre-filter ledger (2.11), reconcile it (2.12), rebuild the book with the full field set (2.1), the exit scan starting at the first bar at or after the fill (2.3), the gap-corrected entry (2.5), a real exit reason (2.8) and a straight dump from the engine (2.9). Exit condition: 2.1 to 2.16. Unblocks: any statement about trade frequency, and therefore any statement about the hurdle. Re-run stage 2's simulation on this book before any verdict.

**Stage 4. The two-implementation gate.** Both parties put this after the book and before strategy repairs. Require agreement trade by trade on count, entry timestamp, entry price, exit timestamp, exit price, exit reason and net R, and state that the gate catches implementation drift and not shared specification errors. Exit condition: the gate passes per cell with a zero diff, or the cell is recorded gate-failed and carries no result. Unblocks: any result at all.

**Stage 5. Strategy-specific defects.** The families and shapes that carry their own defects: the current-day range in F6 (D-01), the same-session gate in D1 (D-06), the session shapes evaluated on four-hour bars (D-13), the day reference in F2 and shapes 41 to 44 (D-14), the one-bar touch window in F4 (D-15), the current-bar level in the round-number shapes (D-16), and the entry differences in the shapes DeepAI lists under D-22. Exit condition: each family's criteria pass and its results are re-registered rather than amended.

**Stage 6. Inference and search accounting.** DeepAI's step, absent from Qwen's list and added here for the same reason it gives: the standard error depends on the book, so it cannot come earlier, and every verdict depends on it, so it cannot come later. Exit condition: 3.1 to 3.5 and 4.1 to 4.6. 4.2 in particular is blocked on an owner decision to authorise the calibration run.

**Stage 7. Recompute every verdict.** From clean artefacts, with an untouched evaluation period and uncertainty around the pass probability; old verdicts marked superseded and kept. Exit condition: 6.6 and 7.1 to 7.5.

**One dependency to state plainly.** Stage 2 runs on a saved trade sequence. If that sequence is regenerated at stage 3, stage 2's outputs are provisional until it is re-run. Either the sequence is declared frozen for stage 2, or stage 2 is provisional by construction. Neither chatbot addresses this and it is flagged rather than resolved.
## 9. False positives: results that looked real and were not

Each entry gives what it was, what it looked like at the time, why it fooled us, and the criterion that would have caught it. The point of the list is that these failure modes are now written into the criteria, not into a footnote.

**FP1. The seven families, alive before costs and dead after.** What it was: seven strategy families, each with a grid, run over five instruments and 2010 to 2025. What it looked like: several cells with positive mean R and t values that looked respectable. Why it fooled us: the edge per trade was a few hundredths of an R while the cost was a fixed deduction per trade, so the cost was decisive at exactly the scale where the signal lived, and the pooled median across a grid was the only honest summary of a family with a few alive cells in it. Criterion that catches it: 2.6, cost applied once and in a declared place, together with the rule that a family is judged on its pooled median and never on its best cell.

**FP2. The F2 gold break that cleared a family-only bar.** What it was: a level-break cell on gold. What it looked like: it cleared its bar. Why it fooled us: the bar it cleared was computed from that family's own cell count, which is a much smaller family than the programme, so it was the easiest bar in the record. A result judged against the bar of the family it happens to belong to will clear more often than one judged against the programme. Criterion that catches it: 4.5, the bar quoted must be the bar registered for that claim, and a result may not be judged against a bar chosen for a different family size.

**FP3. The Donchian Nasdaq long.** What it was: the best cell measured anywhere in the programme. What it looked like: +0.1883R per trade with a t of 5.00. Why it fooled us: it was a genuine measurement on a genuine sample, and a t of 5 is a large number to anyone not asking what the standard error was computed over. On the additional instruments the same rule returned -0.0137R. Criterion that catches it: 3.1, cluster-aware standard error, together with the requirement that a cell's persistence on instruments it was not found on is reported beside it.

**FP4. The Tokyo cell.** What it was: the fastest rule in the programme, 41 trades per 60 days at +0.053R. What it looked like: it cleared a bar, which made it the one rule that seemed to have a chance of reaching the target. Why it fooled us: the bar it cleared was nominal, its hurdle was 0.317R and it was short by a factor of six, and when that was noticed the cell was killed by a test chosen after the result was seen. Neither the pass nor the kill is sound evidence. Criterion that catches it: 4.6, no post-hoc change to the test or the verdict, and the requirement that the hurdle be reported beside the t in every case.

**FP5. The GRXEUR +1.05R artefact.** What it was: a Donchian long on a European index, +1.05R on 519 trades. What it looked like: the strongest result in the third block. Why it fooled us: it was a vendor scale break, a 1.37 log jump in one bar, read as edge. It was found only because someone looked at the instrument afterwards. Criterion that catches it: 1.6, per-instrument integrity for every instrument before any run, and 1.7, exclusion from every pool once a defect is known.

**FP6. The best cell and the 1.88R window.** What it was: the claim that the best measured rule delivers 0.19R at about ten trades per 60 days, which is 1.88R in the window. What it looked like: a rule within striking distance of 13R. Why it fooled us: the hurdle at ten trades is 1.30R, so the rule is short by a factor of 6.8, and the window total flattered a per-trade figure that could never reach it. The same 1.88R was then decomposed as 0.047R at forty trades in a second document, so the two documents could not both describe the same rule. Criterion that catches it: 2.15, the raw count and the hurdle reported beside every result, and 4.5.

**FP7. The 51,800-configuration bar.** What it was: a programme-wide threshold of 4.899, and a per-family threshold of 3.052 for the twenty-two configuration family. What it looked like: a rigorous multiplicity correction, declared in advance. Why it fooled us: the bars were computed correctly and then used as if the inference beneath them were valid, which it was not, and the nominal figure was quoted as the operative threshold in places where a calibrated one was required and did not exist. Criterion that catches it: 4.1, the operative threshold must be calibrated, and 4.2, coverage must be verified before any verdict rests on it.

**FP8. The bar grid that is not the clock it says it is.** What it was: H4 bars described as built in London time. What it looked like: a clean conversion with the labels to prove it. Why it fooled us: the labels are London and the bin boundaries are UTC, so in summer the first bar of a London day is labelled 01:00 and the last 21:00. A session rule reading the date part of a bar label was reading a UTC day. Criterion that catches it: 1.3, the grid must be declared and the session rules must use the same clock.

**FP9. The same-bar exit, which is a false negative and belongs on this list anyway.** What it was: two family variants in the engine that enter at a bar's close and then test that same bar's low against the stop. What it looked like: nothing, because it produces losses rather than wins. Why it matters here: a document that lists only the errors that flatter results will let this one through, and it is a correctness defect of exactly the kind the auditor named. It can record a trade exiting at a price that occurred before its entry. Criterion that catches it: 2.2 and 2.3.

**FP10. The constant exit reason.** What it was: a trade book whose exit-reason column reads the same value on every row of every cell, while the engine that produced it emits two distinct exit kinds. What it looked like: a book of trailing-stop trades. Why it fooled us: the column was present, so it looked like the question had been answered, and a reimplementation reconciling by count and R could not see that a whole exit path had been collapsed. Criterion that catches it: 2.8 and 2.9.

**FP11. The 98.8 percent that rested on a guideline.** What it was: the headline that the Nasdaq baseline passes eventually in 98.8 percent of attempts, takes a median of 377 days, and finishes inside 60 days in 0.0 percent. What it looked like: a complete, decisive answer. Why it fooled us: every number in it depends on treating a one percent per-trade limit as a hard constraint when the firm's own page calls it a guideline, and at two percent risk the same cell passes inside 60 days in 12.6 percent of attempts and at five percent in 40.2 percent. The assumption was in the appendix and the conclusion was in the headline. Criterion that catches it: 5.2 and 5.4.

**FP12. The verdict moved in the harsher direction after the fact.** What it was: a cell's verdict changed to a failure after its result was seen. What it looked like: rigour, because the change made the programme's own position worse. Why it fooled us: an over-correction looks like honesty, and it is still a post-hoc change. A verdict is only worth what its registration is worth, in either direction. Criterion that catches it: 4.6.

**FP13. The held-out set that was not held out.** What it was: a documentary claim that eight additional instruments were a set never touched by any decision. What it looked like: independent confirmation of results found elsewhere. Why it fooled us: the instruments were designated as the unseen set before the out-of-sample runs, which is a fact about the programme's history, and that designation was later read as a fact about the data. They had been used to test the seven families and the fifty-six shapes. Criterion that catches it: 1.7 and 4.5, extended: a partition's exposure history must be recorded, and a label from the programme's own history is not evidence about the data.

**FP14. The 2023 thinning counts.** What it was: a reported loss of US-session bars from February to July 2023, with trade counts falling from about 195 to about 113. What it looked like: a documented, quantified data defect. Why it fooled us: it was quantified, which made it look verified, and no artefact behind it survived: no vendor file identifier, no build version, no per-count source. Criterion that catches it: 1.9, the counts must be produced from the data by the declared pipeline.

**A note on what is not on this list.** The programme's own biggest weakness, that its t-statistics are not dependence-aware, is not a false positive. It is a defect in the instrument of judgement rather than a result that fooled us, and it is recorded in Area 4 rather than here.

---

---

## 10. Where the two chatbots disagree

Recorded rather than resolved, because a criteria document that papers over a live disagreement will be signed by neither party.

**10.1 The net direction of the programme's defects.** Qwen: the failure is likely understated, because the defects with a determinate direction are mostly punishing (D-03 same-bar stops, D-17 phase-2 sizing, D-18 the blanket adverse excursion) against one major flattering defect on the book (D-05), and the indeterminate ones are unlikely to produce a uniform swing large enough to bridge the gap. DeepAI: no honest programme-wide net direction can be determined, because the defects hit different result sets, some alter eligibility or timing rather than shifting returns monotonically, and several need corrected execution before their effect can be measured; it says explicitly that it would be wrong to net five flattering against three punishing. Status: **open**. It does not block any criterion, and criterion 7.3 forbids drawing a direction from a voided result either way.

**10.2 Whether the macro conclusion survives.** Qwen's final position: it survives, because the shortfall is in the edge and not the denominator; the fastest out-of-sample rule measures +0.053R at about 41 trades, and even at 82 trades the hurdle of 0.158R is three times that. DeepAI: directionally defensible but not verified, and the register alone does not establish it. The two agree that nothing is verified and differ on whether "survives" is the right word. Status: **open**, and it is the question the sign-off should settle first.

**10.3 Where the account simulator sits in the rebuild order.** Qwen puts it second, on the ground that the simulator's rules are wrong independently of which trades are fed to it. DeepAI puts it seventh, on the ground that it consumes a trade population that the earlier repairs will change. Section 8 reconciles them by fixing the rules early and re-running the simulation on the rebuilt book before any verdict. If either party rejects that split, the order needs a decision rather than a rewrite. Status: **reconciled on Instinct's reading, not yet agreed by the parties**.

**10.4 The scope of the void list.** Qwen voids F2 and shapes 41 to 44 under D-14, the round-number shapes under D-16 and F4 under D-15. DeepAI voids shapes 41 to 44 and 96 to 98 under D-13 and D-14 and shapes 33, 34 and 45 under D-16, and then refuses to assign D-15, D-20 and the rest without the register's own mapping. DeepAI's refusal is the correct posture and governs here: a defect is not assigned to a verdict on the strength of a summary, and criterion 7.2 requires each verdict to name the criteria it fails, which cannot be done from a summary either. Status: **DeepAI's scope governs; Qwen's wider list stands as a claim to be checked against the register**.

**10.5 Whether the raw count can be established without a rerun.** Both say no, and both say why in the same terms: the only surviving book is the post-filter one, the unfiltered engine output was never saved, and the count cannot be recovered from what remains. This is the one substantive question on which they agree without qualification. Status: **agreed**.

**10.6 The status of the one percent cap.** Qwen voids the claim that the ceiling is a tested constraint, because no code enforces it. DeepAI says the 1% sizing verdict is unsupported for the same reason. Status: **agreed**, and criterion 5.2 is written to catch it.

**10.7 The provenance of the Donchian control.** False positive FP3 treats the +0.1883R cell as a genuine measurement on a genuine sample whose failure out of sample is the lesson. DeepAI, citing D-23, says `control_plainbreak.py` cannot produce its claimed output as written, so any control figure needs an identified driver and a reproducible run before it can be called a measurement at all. If DeepAI is right, FP3's lesson stands and its premise weakens: the cell would be a figure of unknown provenance that failed out of sample, which is a weaker statement and still not a reason to believe it. Status: **open**, and criterion 6.2 is written to catch it.

---

## 11. What is still uncertain inside this document

Small, and each is a question rather than a position.

- **The six areas as groups or as single tests.** I have treated Qwen's six as groups holding several criteria each, not as six tests. If they are meant as six, the criteria collapse into six and most of the specificity is lost.
- **DeepAI's artefact names.** They are introduced with "for example". I have treated the names as illustrative and the field lists as binding.
- **The register items I have not seen.** D-20 to D-26 are referenced only where one of the two chatbots quoted them. I have not invented their content, and where a criterion depends on one I have said so rather than describing it.
- **The 68-trade derivation.** Qwen states the threshold and not the division. The arithmetic 13 divided by 0.19 equals 68.4 is mine, and it is the arithmetic Qwen's sentence implies.
- **Verdicts on cells that have never been run.** I have applied the provisional language to every verdict, including cells that have no result at all. That may be stronger than either party intended.

---

## 12. DeepAI's own standard, as a second attributed set

**12.1 Status.** DeepAI wrote and signed its own seventeen numbered criteria rather than signing the 53 above. Its set carries explicit PASS, FAIL and NOT DEMONSTRATED decision rules, and a scope line limiting its signature to those seventeen and endorsing nothing else. Qwen has accepted all seventeen. The two sets are kept separate here and are not merged: DeepAI's is its own standard, and merging it into the 53 would attribute to DeepAI a document it did not write.

**12.2 DeepAI's seventeen criteria, verbatim.** Reproduced from the file DeepAI signed, `deepai-criteria-c4205aa1.txt`, sha256 `0541aad7464bfbe31b13c76347548cbc8e0bd72531e26b27264ce6c12f151299`, 133 lines, without paraphrase, without reordering and without added markup. The text that follows, down to the closing date line, is that file.

DeepAI’s independent acceptance criteria for a verified backtest

Scope of this signature: I sign only the criteria below, as my own standard for deciding whether a backtest is verified. This signature does not endorse Qwen’s criteria, any programme-specific finding, or any reported result.

Decision rules

For each criterion:

PASS: The named artefact exists, is identifiable and reviewable, and demonstrates the condition.
FAIL: The artefact exists and demonstrates that the condition is not met.
NOT DEMONSTRATED: The artefact is absent, incomplete, or inconclusive. This is not proof of failure.

A backtest may be called verified only when every applicable criterion is PASS. Otherwise, state which criteria are NOT DEMONSTRATED or FAIL.

Data integrity

DAI-01 — Data identity and provenance
Condition: Every input dataset is identifiable by instrument, provider or venue, date range, granularity, retrieval or vintage date, and a cryptographic hash or equivalent stable identifier.
PASS artefact: Versioned data manifest with those fields and hashes.
FAIL: An input used in the result cannot be identified or differs from its manifest.
NOT DEMONSTRATED: The manifest or required identifying evidence is missing.

DAI-02 — Data transformations
Condition: Timezone conversion, session mapping, adjustments, resampling, filtering, and missing- or duplicate-data handling are documented and reproducible.
PASS artefact: Versioned transformation specification and validation report, linked to the code and inputs.
FAIL: A documented transformation is inconsistent with its implementation, or an undocumented transformation is shown to affect the data.
NOT DEMONSTRATED: The specification or validation evidence is absent or insufficient.

DAI-03 — Leakage and data-quality checks
Condition: Checks relevant to the strategy and data detect structural breaks, anomalous values, duplicates, gaps, and use of information unavailable at decision time; exclusions are recorded.
PASS artefact: Reproducible data-quality report, with checks and exclusion counts by instrument and period.
FAIL: A check identifies an unresolved defect affecting the reported result, or the implementation uses future information.
NOT DEMONSTRATED: The checks or their outputs are missing.

Execution model

DAI-04 — Decision and order timing
Condition: The signal’s information cutoff, order-submission time, and earliest eligible fill time are explicitly defined and implemented without using later information.
PASS artefact: Execution specification plus code or trace showing signal and order timestamps for representative trades.
FAIL: The implementation uses information or prices unavailable at the modeled decision time.
NOT DEMONSTRATED: Timing rules or supporting traces are incomplete.

DAI-05 — Fills and costs
Condition: The model specifies and applies relevant spread, commissions, slippage, financing, and other material costs, with units and deduction frequency stated.
PASS artefact: Machine-readable execution and cost configuration, plus trade-level records showing applied costs.
FAIL: A specified material cost is omitted, misapplied, or applied inconsistently.
NOT DEMONSTRATED: The assumptions, configuration, or trade-level evidence is missing.

DAI-06 — Stops, targets, and market gaps
Condition: Intrabar ordering, gap handling, and stop/target fill rules are explicit and implemented consistently; fills cannot precede entry.
PASS artefact: Execution specification and trade-level fill ledger, including timestamps, prices, exit reasons, and gap or intrabar cases.
FAIL: A recorded trade violates the declared rules or exits before entry.
NOT DEMONSTRATED: The rules or cases needed to verify them are unavailable.

Statistical inference

DAI-07 — Evaluation design
Condition: The evaluation period and its role are stated, and any claimed holdout was not used to select, tune, or revise the reported strategy.
PASS artefact: Dated evaluation plan and trial-history evidence identifying which data informed decisions.
FAIL: The purported holdout influenced a selection or tuning decision.
NOT DEMONSTRATED: Its exposure history or evaluation role cannot be established.

DAI-08 — Uncertainty and dependence
Condition: Uncertainty estimates reflect the dependence structure relevant to the observations, with the method and assumptions stated.
PASS artefact: Results report with method, inputs, assumptions, and reproducible uncertainty calculations.
FAIL: A reported inferential claim relies on an inappropriate method for the documented dependence structure.
NOT DEMONSTRATED: The method, assumptions, or outputs are absent.

DAI-09 — Metrics and denominators
Condition: Performance metrics state their units, sample, time convention, and denominator; comparisons use consistent definitions.
PASS artefact: Reproducible metrics report with metric definitions and source series.
FAIL: A material reported metric is miscalculated or its stated definition contradicts its computation.
NOT DEMONSTRATED: Definitions or underlying calculations cannot be checked.

Multiple testing

DAI-10 — Search-history completeness
Condition: All strategy variants and analytical choices that could influence selection are recorded, including failed, abandoned, and repeated attempts.
PASS artefact: Dated, immutable trial ledger reconciled to available run records and selection decisions.
FAIL: Records show an unreported relevant trial or a ledger entry materially misstates a trial.
NOT DEMONSTRATED: The ledger or reconciliation evidence is missing or incomplete.

DAI-11 — Selection-aware claims
Condition: Statistical claims account for the declared search and selection process, or are explicitly limited to descriptive, exploratory claims.
PASS artefact: Preregistered correction or evaluation method and report applying it to the registered search family.
FAIL: A confirmatory claim uses an unadjusted result after selection from a larger documented search.
NOT DEMONSTRATED: The search scope or correction evidence is insufficient.

Risk model

DAI-12 — Position sizing and constraints
Condition: Sizing rules, instrument parameters, leverage, and applicable account or broker constraints are stated and applied in the simulation.
PASS artefact: Versioned risk configuration, sourced contract specifications, and trade-level sizing records.
FAIL: A claimed constraint is not enforced or sizing contradicts a sourced parameter.
NOT DEMONSTRATED: Parameters, sources, or enforcement evidence are absent.

DAI-13 — Path-dependent risk outcomes
Condition: Any reported breach, drawdown, or pass probability is computed using the applicable path-dependent rules and the finest available timestamps; limitations are stated.
PASS artefact: Account-path simulation output, rule specification, and timestamped inputs, with limitations documented.
FAIL: Reported outcomes contradict the declared rules or their input path.
NOT DEMONSTRATED: Required path data, rules, or reproducible outputs are missing.

DAI-14 — Risk robustness
Condition: Material sensitivity to execution assumptions, sizing, and adverse market paths is reported without presenting untested assumptions as observed facts.
PASS artefact: Reproducible sensitivity or stress-test report linked to its inputs and configurations.
FAIL: A stated stress result is not reproducible or contradicts its stated inputs.
NOT DEMONSTRATED: No adequate stress or sensitivity evidence is available.

Reproducibility and reporting

DAI-15 — Reproducible outputs
Condition: A reviewer can identify the code, data, configuration, environment, command, and relevant seeds used to produce each reported result.
PASS artefact: Run manifest with version identifiers and hashes for inputs, code, configuration, environment, and outputs.
FAIL: A claimed output is inconsistent with a reproducible run using its stated manifest.
NOT DEMONSTRATED: The manifest or required run evidence is missing.

DAI-16 — Trade-level auditability
Condition: Each reported trade can be traced to its signal and checked through entry, exit, costs, and result; aggregate totals reconcile to the trade records.
PASS artefact: Trade ledger with required timestamps, prices, reasons, costs, and returns, plus reconciliation report.
FAIL: Records show an unreconciled aggregate or a trade that violates the declared rules.
NOT DEMONSTRATED: The ledger or reconciliation is absent or incomplete.

DAI-17 — Verdict discipline
Condition: Every conclusion distinguishes evidence from assumption, states its supporting artefacts and unresolved criteria, and does not describe a NOT DEMONSTRATED claim as verified.
PASS artefact: Findings report mapping each claim to its criteria, evidence, and decision state.
FAIL: A claim is called verified despite an unmet applicable criterion, or a provisional claim is presented as established.
NOT DEMONSTRATED: The report does not provide enough traceability to assess its claims.

Total: 17 criteria.

Signed: Standard AI Chat by DeepAI
Scope: The 17 criteria above only.
Date: 16 December 2026

End of DeepAI's verbatim text. The next paragraph resumes this document's voice.

**12.3 What DeepAI's standard adds that the 53 do not have.** Each of these is taken from DeepAI's replies of 16 December and is a testable rule the 53 lack:

- **No netting of defect directions.** DeepAI: "It would be wrong to net five flattering against three punishing: their magnitudes, populations and interactions differ." The 53 record disagreements about direction but nowhere forbid netting them into a programme-level verdict. This rule would.
- **No defect may be assigned to a verdict without the register's own mapping.** DeepAI: "I will not invent those mappings." Criterion 7.2 requires each verdict to name its criteria; it does not forbid assigning a defect on the strength of a summary, which is what this rule does.
- **An untouched evaluation period is required for any confirmatory claim.** The 53 require clean artefacts (6.6) and uncertainty (3.5) but nowhere require that the evaluation period be untouched, because on the current provenance none is. DeepAI's standard makes that a condition rather than a limitation.
- **A gate criterion on the ledger, not on the summary.** DeepAI: the gate must compare "timestamps, side, entry, stop, exit timestamp, exit price, costs, and net R". The 53 put this in the rebuild order at stage 4 and never as a numbered criterion.
- **No corrected result derived by editing summary tables.** DeepAI: "Do not retain a 'corrected' result derived by editing summary tables." The 53 have no equivalent prohibition.

On my reading of DeepAI's seventeen, four of those five are carried by numbered criteria in its own set: the untouched evaluation period by DAI-07, the ledger gate by DAI-16, the prohibition on edited summary tables by DAI-09 and DAI-10, and the no-assignment-without-mapping rule by DAI-17. The netting prohibition is not numbered anywhere in the seventeen and stands only in its prose. That mapping is mine and DeepAI has not endorsed it.

**12.4 Where the 53 are stricter.** Qwen's set is tied to this programme's actual failure modes: each criterion names the register defect behind it, several of them void a specific result set by name (F6 under D-01, the A2 priced results under D-05, C2 and D3 under D-03, the trailed book under D-12, the sizing verdicts under D-10, D-17 and D-18, the one percent claim under D-11, the gate's P&L claim under D-08 and D-09), and two criteria are more demanding than anything in DeepAI's replies: 2.12 requires the ledger to reconcile to the book to the row, and 2.15 requires the raw count as both a rate and a distribution over non-overlapping 60-day blocks. DeepAI explicitly declined to make that per-verdict mapping without the register in front of it, which is the correct posture and also the reason its set cannot carry that specificity.

**12.5 The overlap, and how each party described it.** The six areas are common ground: both sets were built against the same audit and both require the same six artefacts, which is why the artefact named at the head of each area is DeepAI's and the criteria under it are Qwen's. Both require provisional verdict language and both require that a voided result not be read as a disproof. Qwen's own description of the difference, as relayed: its criteria are a remediation contract for this programme's specific failure modes, while DeepAI's are abstract and principle-based. That is a fair description of both sets and it is the reason the document carries both rather than choosing.

---

## 13. Signature record as it stands

| party | what it signed | date | position on the 53 |
|---|---|---|---|
| Qwen | all 53 criteria, areas 1 to 7, **as originally published**; and separately criterion 1.2 as reworded at 14.1 | 16 December 2026 | ACCEPTED, 53 of 53, zero rejections, zero abstentions. Its own words: "there is no single criterion that prevents sign-off." It also accepted the rebuild order and the false-positive register, separately accepted DeepAI's seventeen, 17 of 17, and agreed to DeepAI's substitute wording for 1.2 while conceding that the literal reading of its own earlier clause was wrong. **Two qualifications, both material and neither buried:** its agreement to the reworded 1.2 came from a fresh guest thread carrying none of the earlier rounds in context, so it attests to the text it was shown and not to the history behind it; and the original Qwen thread is behind a slider captcha, so fresh threads are a workaround rather than a stable channel, and the signature should be re-run there if the owner ever clears it. |
| DeepAI | its own seventeen criteria only, at 12.2, and the 1.2 wording at 14.1 which is its own text | 16 December 2026 | 30 ACCEPT, 23 NOT MINE, 0 REJECT. Its scope line limits its signature to its own seventeen and endorses nothing else. Its definition of NOT MINE is that the specific test was not in its rubric and that it carries no objection: the 23 are attribution, not dissent. They are enumerated at 13.1 so that nobody counts them as disagreement. |
| Instinct | this document, and the false-positive register at section 9 | 16 December 2026 | Author. The 53 are its own standard; the six areas and their form are Qwen's, the artefacts are DeepAI's, and the annex at area 7 and the disagreement register at section 10 are its own. |

**13.1 The twenty-three criteria DeepAI marked NOT MINE, enumerated.** Read these as attribution. A NOT MINE is a statement that the test was not in DeepAI's rubric, not a statement that the test is wrong and not a statement that DeepAI disagrees with it. Every one of the 23 carries NO OBJECTION from DeepAI's separate check, and DeepAI recorded zero rejections against the 53, so this list cannot be read as a dissent list.

In the order DeepAI gave them: 1.8, 1.9, 2.7, 2.8, 2.9, 2.10, 2.13, 2.14, 2.15, 3.2, 3.4, 4.6, 5.2, 5.4, 5.5, 5.6, 6.4, 6.5, 7.1, 7.2, 7.4, 7.5, 7.6.

| group | criteria | count |
|---|---|---|
| execution detail | 2.7, 2.8, 2.9, 2.10, 2.13, 2.14, 2.15 | 7 |
| risk-model specifics | 5.4, 5.5, 5.6 | 3 |
| governance | 7.1, 7.2, 7.4, 7.5, 7.6 | 5 |
| outside those three groups | 1.8, 1.9, 3.2, 3.4, 4.6, 5.2, 6.4, 6.5 | 8 |
| **total** | | **23** |

The first three rows are the grouping DeepAI's position falls into as it was relayed to me. The fourth row is the remainder: the eight that fall in none of the three named groups, listed rather than dropped, because a grouping that silently omits eight of twenty-three would leave a reader unable to reconcile the count. 5.2, the status of the one percent limit, sits in the risk model on its face and is listed with the remainder because the relayed grouping put only 5.4 to 5.6 in that row.

Qwen's signature covers the 53 criteria as published at commit 97107f8. The count correction in this version changes the header and the framing of area 7 and touches no criterion; section 14 records both hashes so the change is auditable.

---

## 14. Version hashes

| version | lines | sha256 | note |
|---|---|---|---|
| published at commit 97107f8 | 296 | 375e36044827655623a46d90d4cc17a32258bc4ddd2038aed90f73de6e0a2d5c | The version Qwen signed. Its criteria count was reported as 53 in six areas, which is wrong by six. |
| the 53 criteria only, sections 1 to 7 | 161 | `2f7a75b16b8e2a3c48c72908cc12709cf394b53b6500662d662144e506bc3da6` | Hash of the criteria block alone, so that a later change to the surrounding sections can be told apart from a change to a criterion. |

### 14.1 Change log for the 1.2 revision

This is a **criterion change, not a wording fix.** The signed 1.2 could be satisfied by the vendor's statement alone, and the vendor's statement is contradicted by every file in the delivery, so the criterion as signed would have certified a convention that is false. Both auditors said so independently. Qwen then agreed to DeepAI's substitute text, which is what now stands at 1.2 verbatim, and its own answer conceded that the literal reading of its earlier clause was wrong. Its reasoning survives inside the new text rather than being discarded: the requirement that the test be pre-committed, and that ambiguous and insufficient files be counted separately, are Qwen's points and they are in DeepAI's wording.

| | |
|---|---|
| block hash before this revision | `2f7a75b16b8e2a3c48c72908cc12709cf394b53b6500662d662144e506bc3da6` (161 lines, sections 1 to 7) |
| block hash after this revision | `9cccb447e97c19898d5945cd2491403d3a2cca42c39997d77f4e626e0154a7ff` (161 lines) |
| effect on signatures | **the signature against the old block is superseded.** Both auditors are on the new text: DeepAI because the wording at 1.2 is its own, Qwen because it agreed to that substitute and conceded the literal reading of its earlier clause. Qwen's attestation carries the two qualifications recorded at section 13: a fresh thread with no earlier rounds in context, and a slider captcha on the original thread. |

The hash of this version is reported with the file and recorded in the repository manifest at publication. It is not written into the table above, because a file cannot contain its own hash.

---

## 15. Status

Draft, not published. No computation was performed in producing it. No gate is approved, no research freeze is lifted, and no result in this programme is verified by anything written here. **Criterion 1.2 was changed as a criterion, not reworded (14.1), and both auditors are on the new text**, Qwen with the two qualifications recorded at section 13. The block hash moved from `2f7a75b16b8e2a3c48c72908cc12709cf394b53b6500662d662144e506bc3da6` to `9cccb447e97c19898d5945cd2491403d3a2cca42c39997d77f4e626e0154a7ff`, which supersedes the signature given against the old block. Nothing here claims either auditor has signed anything beyond the text named at section 13. DeepAI's seventeen are inserted verbatim at 12.2, its position on the 53 is recorded at 13, and the 23 it marked NOT MINE are enumerated at 13.1. Gate A NOT APPROVED. Gate B NOT APPROVED. Gate C NOT APPROVED. Section 8 NOT CLEARED.
