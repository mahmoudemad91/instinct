# 07 - Slot S11 preregistration: the trade-idea-compliant portfolio variant

**Version 1.0, 14 December 2026**
**Status: proposed, awaiting release. No validation or holdout data has been read to produce this document, and no simulator has been run for it.**
**Authorizer: Mahmoud Emad**
**Companion to 06-EXPERIMENT-PLAN v1.0 and 06-EXPERIMENT-LEDGER v1.1. S11 is a continuation of that plan, not a replacement for any part of it.**

---

## 0. What this document is

It declares one new slot, S11, with its hypothesis, its arms, every parameter fixed before any look, its endpoints, its decision rule, the data it may touch and its compute cost. It then answers his final question: whether this experiment offers a credible path to the greater-than-70-percent objective, and if not, what else could move opportunity efficiency.

Two things it is not. It is not a result: every number quoted below is already in the record, from the closure review, the concentration count, the rule verification or the execution audit. And it is not a recommendation to adopt the treatment. The treatment removes trades, so it can only lower completion, and the honest framing of the slot is that it measures the price of a constraint.

---

## 1. The four pre-work items

Three are answered and one cannot be answered as he framed it. All four are stated here rather than redone.

### 1.1 The trading-rules page incorporated by Terms 8(e)(iii) does not resolve

Terms 8(e)(iii) incorporates "the current trading rules of FundingPips which are available at https://www.fundingpips.com/trading-rules". That URL returns 404, "This page could not be found", opened in a browser on 14 December 2026 at 10:02 EET. The site's own navigation carries no such link. The live equivalent is https://fundingpips.com/trading-objectives, which is JavaScript-rendered and returns an empty body to a plain fetch.

**Recorded as a documentation defect in their contract, not as a risk to him.** One of the three documents 8(e) binds a customer to cannot be read at the address the contract gives. It is worth one line to support if he ever wants it fixed, and nothing more.

### 1.2 The 1 percent ceiling is a guideline, not a hard breach

The Trading Objectives page, 2 Step Standard tab, opened in a browser at 10:03 EET, files the clause inside a block headed GUIDELINES kept deliberately separate from a block headed LIMITS, HARD BREACHES. Its words:

> "Trade responsibly: keep risk within our 1% guideline per trade idea or position. A guideline, not a hard breach. Measures may apply under our Responsible Trading Policy."

The help centre agrees: "As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account."

Against that sit Appendix A of the Terms, in the imperative ("it is crucial not to risk more than 1% per trade, trade idea, or position"), section 8(e) making the policy a thing the customer shall not violate, and 8(f) attaching termination without refund to a failure of 8(e). Read alone those three sentences support a termination reading, which is what an earlier version of the rule table took.

**The position this preregistration rests on:** the contract is the binding text, but a clause that converts a published guideline into a termination ground is not a reading the firm takes anywhere, and the consequence it actually names is discretionary measures under their Responsible Trading Policy. So a trade idea above 1 percent is a conduct flag with measures available. It is not a void, it is not an automatic breach, and it does not belong in the cost model. The server-side automatic breaches remain the daily loss, the maximum loss and inactivity.

### 1.3 The aggregation rule is the firm's, and applying it to the contract is our inference

The firm's definition, from the Responsible Trading Policy help article and repeated in the 2 Step Standard article under the Striking System:

> "All results from a single trade idea are counted together. A trade idea can be any of the following: One trade; Multiple trades running together on the same instrument and in the same direction; Two or more new trades opened within 10 minutes of closing a losing trade."

The contract never defines the term: "trade idea" appears once in the whole of it, in the Appendix A sentence, undefined. **Applying the firm's definition to the contract clause is inference, and is labelled as inference throughout this slot.** Because the clause is a guideline rather than a hard breach, the inference carries no termination even if it is right.

What it means for the book at 0.65 percent per position:

| Case | Treatment | Risk as one idea |
|---|---|---|
| Two open positions, same instrument, same direction | aggregate | 1.30% of B |
| Three or four open, same instrument, same direction | aggregate | 1.95% / 2.60% |
| Long and short on the same instrument | net, do not aggregate | 0.65% or less |
| New entry on an instrument within 10 minutes of a losing close | aggregate | 1.30% |

The measured exposure, from the structural count over development and validation: the book holds two or more same-direction positions in one instrument on 20.0 percent of validation weekdays for gold (26.0 percent of open days) and 25.9 percent for Nasdaq (30.8 percent of open days), three on 1.4 to 3.4 percent of weekdays, maximum four, worst combined idea risk 2.57 percent. Development gives 21.3 and 16.4 percent, so the two windows agree and this is a property of the book rather than of one era.

### 1.4 The gold exit timestamps cannot be repaired on owned data, and that constrains the design

His item 4 asks that the gold exit timestamps be repaired or independently validated. **They cannot be repaired on data we own, and the honest answer is a design constraint rather than a repair.**

The gold trade list places exits at the entry clock, so the gap to the next entry comes out as exactly zero by construction: 153 zero-gap cases in development and 74 in validation, against 17 and 12 genuine cases on Nasdaq where timestamps are observed. The zero in the gold ten-minute column is an artefact of that convention, not evidence that gold has no re-entries.

The reason is in the data inventory: there is no intraday gold path before 2026 on this machine at all. M1 bars exist for both instruments for 2026 only, and that leg sits inside the sealed holdout. So:

- **The ten-minute cooling-off limb is measurable on Nasdaq**, on real timestamps, across the full sample.
- **It is not measurable on gold inside the validation window.** Gold's contribution to that limb is a stated gap in the result, not a number.
- **Repairing it requires buying gold M1 bars for 2010 to 2025.** That is a spending decision for him, not a research decision, and no part of S11 depends on it.

One consequence is fixed into the design in section 3: the cooling-off arm's gold component is inert by construction, and any gold effect attributed to it is a lower bound of zero information rather than a measured zero.

---

## 2. Hypothesis, stated so that it can fail

### 2.1 The honest headline, first

**This experiment cannot reach 70 percent, and it is not designed to.** The treatment removes entries from a book whose completion depends on having entries. Its best possible outcome on the primary endpoint is the control's own 41.2 percent, and the realistic outcome is below it. What S11 measures is the price of the constraint, in points of completion, so that the price can be compared against the value of the exposure it removes. Section 7 answers the 70 percent question properly, and the answer there is no.

Anyone reading a 41.2 percent control and a treatment that only subtracts trades should expect the sign before the run. The slot's value is in the size of the number and in whether it is small enough to make the compliant variant worth carrying anyway.

### 2.2 What has already been measured on this mechanism, and what has not

**No concurrency restriction has ever been run on this book.** S04, the correlated-gold-signal deferral, was declared and never released. S03, the portfolio cap of two positions, was declared, deferred and never released, because its gold half cannot be validated on owned data.

The nearest prior evidence is S02, and it is a different mechanism: capacity-skip recovery, which *adds* trades that the multiplier's skip decision had rejected. It is worth being exact about what it showed, because it is the only released slot that touches the count of entries rather than their size.

| Arm (S02, validation, 85 starts) | 60-day | Eventual | Breach |
|---|---|---|---|
| Control | 35 (41.2%) | 58 (68.2%) | 2 (2.4%) |
| S02, both cells | 34 (40.0%) | 60 (70.6%) | 1 (1.2%) |
| S02, gold only | 35 (41.2%) | 61 (71.8%) | 4 (4.7%) |
| S02, Nasdaq only | 34 (40.0%) | 61 (71.8%) | 1 (1.2%) |

Paired delta on the primary endpoint minus 1.2 points, 90 percent interval minus 3.5 to plus 0.0. It recovered 448 trades and converted them into later passes, not earlier ones.

Two readings of that, and only one of them is safe to carry into S11:

- **Safe:** adding back marginal trades at minimum size did not accelerate completion. The book's problem is not a shortage of marginal opportunities, it is that its completed opportunities are slow.
- **Not safe:** that a concurrency restriction is therefore close to neutral. S02 adds low-quality trades and keeps the good ones. S11 removes entries from the good ones too, including entries that overlap in time with a winner. There is no prior measurement of that, and the 20 to 26 percent overlap figures say the removal touches most attempts: 81 of 85 control attempts hold at least one same-direction overlap.

### 2.3 The hypothesis

**H-S11, primary.** Imposing at most one open position per instrument per direction, and blocking new entries on an instrument for ten minutes after a losing close, each lowers both-phase completion within 60 calendar days, and the combined variant lowers it by more than either component alone, because both act by removing entries from a book whose completion depends on the concurrent opportunities they remove.

**H-S11a.** The concurrency restriction alone costs more than the cooling-off alone, because the concurrency days are 20 to 26 percent of weekdays while the ten-minute limb is nearly absent on the one instrument where it can be measured (17 development cases, 12 validation cases on Nasdaq).

**H-S11b.** Neither component raises breach, and the combined arm's breach is at or below the control's 2 of 85. Removing entries cannot create floor breaches, and the control's two breaches are both daily-limit breaches that occur early in an attempt, before concurrency has accumulated.

### 2.4 What would falsify it

Stated before the run, so none of it can be chosen afterwards:

- **F1.** If any arm's paired delta on the primary endpoint is positive with the lower bound of its 90 percent interval above zero, then "the constraint costs completion" is false. That result would mean the book's overlapping entries are net harmful to speed, which contradicts the mechanism story and would be the most informative result the slot could produce.
- **F2.** If the combined arm is no worse than the better single component by more than the paired interval, then the components are not additive and "each acts by removing entries" is an incomplete account of the mechanism.
- **F3.** If any arm is bit-identical to the control, the rule does not bind on this configuration at this account size. That is the S06 outcome, and it would be a finding about the configuration rather than about the rule. It is a live possibility for the cooling-off arm on gold, by construction, and for the whole arm if the entry timestamps reconstruct too coarsely to collide.
- **F4.** If the combined arm reduces same-direction overlap days by less than half of the 20 and 26 percent measured, the treatment does not deliver the property it exists to deliver, and it should not be adopted at any price.

A null or negative result on F1 is the expected outcome and is written into the ledger in the same detail as a positive one.

---

## 3. Design, and every parameter fixed before any look

### 3.1 Control

The frozen A3 + NDX baseline, unchanged in every respect: $5,000, FundingPips 2-Step Standard 5 percent daily configuration, XAUUSD A3 and NSXUSD A3, nominal risk 0.65 percent per position, floor-aware multiplier with skip when the required size falls below half a minimum lot, minimum three trading days per phase, phase pass on closed balance with the target still met when the third qualifying day exists, daily reset at server 00:00 (21:00 / 22:00 UTC seasonal), gap-through on stops, exit leg charged on a discretionary flatten, slippage zero as the primary assumption.

Its validation figures, from the closure review on the corrected rule: 35 of 85 within 60 days (41.2 percent, Wilson 31.3 to 51.8), eventual 58 (68.2), breach 2 (2.4, both daily), inactivity 29.4 percent, median 51 days [28 to 95], phase 1 median 24.5 days, phase 2 median 14.0 days.

### 3.2 Arms

| Id | Arm | Rule |
|---|---|---|
| A0 | Control | as 3.1 |
| A1 | Concurrency only | at most one open position per instrument per direction; an entry that would be a second same-direction position in that instrument is skipped and counted, not deferred and not re-queued |
| A2 | Cooling-off only | after a position closes with net_R < 0, no new entry on that instrument for 600 seconds, either direction |
| A3 | Combined | A1 and A2 together |
| A1g / A1n | Attribution | A1 scoped to gold only, then to Nasdaq only, same convention as S05 and S08 |
| A3g / A3n | Attribution | A3 scoped to gold only, then to Nasdaq only |

Six arms plus control, all on the same 85 start dates over the same position stream.

### 3.3 Parameters, all fixed now

- **Instrument scope.** "Instrument" means XAUUSD or NSXUSD. The frozen configuration runs one gold cell and one Nasdaq cell, so instrument and cell coincide here; the rule is written per instrument so it would still hold if A2 or B1 were added later.
- **Direction scope.** Long and short are separate. A long and a short in the same instrument may be open together, because the firm's own treatment of opposite-direction positions is that they net and do not aggregate.
- **Concurrency test.** An entry is skipped when a position in the same instrument and same direction is open at that entry's timestamp. A position is open from its entry timestamp to its exit timestamp, both included.
- **Skip, not defer.** A blocked entry is dropped. It is not re-queued to the next session and it does not re-qualify later. This is a deliberate choice: deferral would let the arm take the same trade at a different time and would confound the concurrency effect with a timing effect.
- **Cooling-off length.** 600 seconds exactly, measured from the losing exit timestamp to the candidate entry timestamp. Not 5 minutes, not 15, and not a parameter to be varied inside S11.
- **Cooling-off scope, direction-agnostic.** The firm's limb reads "two or more new trades opened within 10 minutes of closing a losing trade" with no direction restriction, so the arm blocks both directions on that instrument. This is the stricter reading and it is declared as the stricter reading rather than the convenient one.
- **What counts as a losing close.** net_R strictly below zero after costs. A scratch at exactly zero does not start the clock.
- **Exit timestamps.** Nasdaq uses the observed exit from the excursion-horizon replay. Gold uses the trade list's documented convention: entry 09:30 New York on the trade date, exit at entry plus `nights`, with zero nights held four hours. This is the same convention the concentration count used, so the arm's gold overlap is exact at day level and approximate within the day.
- **Everything else is frozen.** No change to entry signal logic, exit logic, target, floor, daily limit, minimum trading days, risk fraction, multiplier, lot grid, cost model or pass trigger. No forced minimum lots. No increase in nominal risk.
- **Slippage.** Primary result at zero, as the control. The combined arm is also reported at 0.10R per stopped trade, where the control falls to 42.5 percent, so the reader can see whether the constraint and the slippage interact.

### 3.4 The design limitation this slot cannot escape

The concurrency rule is enforced on reconstructed timestamps. On Nasdaq those timestamps are observed, so A1n and A3n are honest event-driven measurements. On gold they come from a documented clock, which resolves day-level overlap exactly and minute-level overlap approximately. **A1g and A3g are therefore measured under a convention, and the result must be reported with that label, not as an observed gold property.** No amount of work inside this slot fixes it; only bought bars would.

---

## 4. Endpoints and the decision rule

### 4.1 Primary endpoint

Both-phase completion within 60 calendar days, paired by start date against A0. Test statistic: the paired difference in completion counts across the 85 shared starts, with a 90 percent interval from the paired bootstrap (1,000 resamples, seed fixed at declaration) and an exact McNemar p on the discordant pairs.

### 4.2 Secondary endpoints, all pre-declared

| Group | Endpoint |
|---|---|
| Completion | eventual completion; phase 1 rate; phase 2 conditional rate; completion within 30 and 90 days |
| Survival | breach rate with floor and daily split; inactivity closures; total failure |
| Calendar | median and quartile completion days, overall and per phase |
| Exposure | maximum simultaneous positions; maximum floating drawdown; weekend-held positions |
| The property under test | attempt peak same-direction overlap count; days per attempt holding two or more same-direction positions; weekday share above 1, 1.5 and 2 percent of idea risk; peak idea risk median, p90, max |
| Mechanism | entries skipped by the concurrency rule; entries blocked by the cooling-off; skipped entries by cell; mean lot on executed entries |
| Inference | paired 90 percent interval; Wilson 95 percent on levels; discordant counts both ways; McNemar p; sign of the effect in each of the three eras (2020-21, 2022-23, 2024) |

Simulation uncertainty (the 1,000-replicate bootstrap) and historical sampling uncertainty (85 starts, about 28 non-overlapping 60-day blocks) are reported as two numbers and never merged into one interval.

### 4.3 Decision rule

Three parts, all fixed now.

**(i) The standing screening gate, unchanged.** Point estimate at least plus 5 points, lower bound of the paired 90 percent interval above zero, breach under 10 percent, compliance audit clean, effect non-negative in at least two of three eras. The gate is applied and reported, and on the expected sign S11 fails it. A failure on sign here is the measurement, not a null result, and it is recorded as the measured cost of the constraint.

**(ii) An adoption test, declared before the look.** The combined arm may be proposed for the stack on risk-management grounds, and explicitly not on performance grounds, only if all four hold:

1. the paired cost on the primary endpoint is at most 5.0 points, with the lower bound of the 90 percent interval no worse than minus 8.0;
2. breach stays at or below the control's 2 of 85;
3. attempt-level same-direction overlap falls to zero on every attempt, and weekday overlap days fall by at least 90 percent;
4. the effect is non-negative in at least one era, so the cost is not concentrated in a single regime.

The 5.0 point threshold is fixed here, before any number exists, because it is the number most tempting to choose after seeing the result. If the cost exceeds it, the recommendation is not to adopt the constraint, and the concentration is carried as a disclosed exposure under a discretionary standard rather than a mechanical one.

**(iii) No re-parameterisation under this identifier.** A cap that allows two positions, a cooling-off of 30 minutes, a direction-specific cooling-off, or a deferral instead of a skip is a new slot id and consumes declared budget. S11 tests one setting of each limb and one combination.

### 4.4 Alpha and the family

S11 takes one allocation of 0.005, one look, validation window only, in the same uniform screening tier as S01 to S10. Adding an eleventh slot moves the family-wise error rate from about 0.049 to about 0.054 at that per-slot alpha. The recommendation is to keep 0.005 and record the drift rather than to shave every slot's bar for a slot that is not expected to pass; the confirmatory test on the holdout is a single test at 0.05 and is unaffected. If he prefers a strict family-wise 0.05, the per-slot allocation becomes 0.0045 and every slot's bar tightens by the same amount.

---

## 5. Data ranges, split and compute

| Item | Value |
|---|---|
| Split | validation only, 2020-01-01 to 2024-12-31 |
| Start grid | every 21 calendar days, 2020-01-03 to 2024-11-01, 85 starts, identical to the closure run |
| Position stream | cut at 2024-12-31 23:59; latest exit 2024-12-31 16:45; 1,803 positions, gold A3 880, Nasdaq A3 923 |
| Censoring | grid stops at 2024-11-01 so every 60-day endpoint lands inside the window; 0 censored attempts expected, and the rule is applied identically to every arm |
| Holdout | sealed, not opened, not read. No position dated 2025-01-01 or later enters any arm |
| Development window | not used for S11. The structural overlap counts already exist and are quoted, not recomputed |
| New data | none. No purchase is required for any arm |

**Compute.** Trade-level replay with timestamp bookkeeping for six arms over 85 starts, plus 1,000 bootstrap resamples: 15 to 30 minutes on the existing harness, with no path replay and no M1 access. The engine additions are two config fields, `max_per_dir` and `cooloff_s`, both defaulting to the delivered behaviour, guarded by the same 85-attempt field-by-field equivalence check the closure run used.

**Reproducibility.** The run reuses `prep_validation.py`, `runner.py` and `analyze.py` from the closure package, with the same `--min-days 3` corrected rule, the same seed and the same paired bootstrap. Code hashes, config hashes and the data manifest hash go into the ledger record before the run starts.

---

## 6. Ledger record, as it would be appended

The record follows the shape of S01 to S10 in 06-EXPERIMENT-LEDGER v1.1. Every null field is null because the slot has not run.

```json
{
  "slot_id": "S11",
  "brief_section": "4B",
  "title": "Trade-idea-compliant portfolio variant",
  "hypothesis": "At most one open position per instrument per direction, plus a 600-second cooling-off after a losing close, each lowers 60-day both-phase completion, and the combination lowers it by more than either component alone.",
  "change_under_test": "A1 max_per_dir=1, skip not defer. A2 cooloff_s=600, direction-agnostic, from a net_R<0 exit. A3 both. No other change.",
  "primary_endpoint": "both-phase completion within 60 calendar days",
  "data_period": "validation 2020-01-01 to 2024-12-31, 85 starts",
  "training_period": "not used by this slot",
  "validation_period": "2020-01-01 to 2024-12-31",
  "holdout_period": null,
  "alpha_allocation": 0.005,
  "previous_attempts": 0,
  "declaration_ts": "2026-12-14T10:45:00+02:00",
  "release_id": null,
  "authorizer": "Mahmoud Emad",
  "code_commit": null,
  "config_hash": null,
  "data_manifest_hash": null,
  "seed": "deterministic engine; paired bootstrap default_rng(7)",
  "replicates": 1000,
  "status": "declared",
  "feasibility": "testable_now_gold_cooloff_unmeasurable",
  "cost_note": "15 to 30 minutes",
  "report_card": null,
  "paired_delta_60d": null,
  "paired_delta_ci90": null,
  "breach_ci_upper": null,
  "era_consistency": null,
  "compliance_audit": null,
  "decision": "not_run",
  "reason": null,
  "holdout_opens": 0,
  "artifacts": [],
  "note": "Cost measurement, not a route to target. Adoption test fixed at 5.0 points before any look. Gold cooling-off limb unmeasurable before 2026; gold concurrency approximate at minute level."
}
```

---

## 7. Does S11 offer a credible path to 70 percent? No, and the arithmetic is short

Take the control's 85 validation starts and decompose them.

| Outcome | Attempts |
|---|---|
| Pass within 60 days | 35 |
| Pass eventually but after 60 days | 23 |
| Never pass: inactivity closure | 25 |
| Never pass: breach | 2 |
| **Total** | **85** |

Seventy percent of 85 starts is 59.5, so 60 attempts. The book already produces 58 eventual passes. **Reaching 70 percent within 60 days therefore requires every single attempt that ever passes to pass inside 60 days, plus two of the 27 that never pass at all.** Not an improvement in the pass rate: a complete elimination of late passes, and two rescues from the failure set, simultaneously.

Nothing on the table does that, and S11 is the furthest thing from it. S11 removes entries. Every entry it removes is a chance to reach the target sooner, so its effect on the gap is negative by construction. Its measured cost is useful precisely because it prices one of the two things that could ever be traded against the other.

Three further checks, all against numbers already in the record:

- The largest paired effect ever measured on this endpoint is S05's plus 11.8 points, and it buys that by spending breach, 2.4 to 27.1 percent. Closing a 28.8 point gap would need two and a half S05s stacked, with no breach cost, from components that do not exist.
- The minimum detectable effect at this alpha and 28 effective blocks is about 12 points. A real 10-point improvement could be estimated but not proven here. The programme was built around that limit, and 70 percent is not a 10-point question.
- The 90-day rate is 43 of 85, 50.6 percent. Even if the objective were relaxed to a quarter, the book would be at half. The 60-day target is not a near miss on this configuration.

**The honest statement, for the record: on owned data and inside his constraints, no declared slot and no combination of them reaches 70 percent within 60 days. S11 is not a route to the target. It is a cost measurement that makes a separate decision, whether to carry the concentration, answerable in points.**

---

## 8. Directions that could move opportunity efficiency, ranked by what they would actually need

The decomposition in section 7 says where the gap is. Twenty-three attempts pass too late and 25 never pass because no signal arrives for 30 days. Both are problems of opportunity supply, not of portfolio rules, and that is the filter applied to this list.

### 8.1 Add the excluded gold cells (the only untested direction that needs no purchase)

The frozen configuration runs XAUUSD A3 and NSXUSD A3. The trade lists carry XAUUSD A2 and B1 as well, at full history, trade level. A second and third gold signal stream would raise entries per unit time without raising risk per trade, which is exactly the lever the gap calls for.

- **What it requires.** One 4B slot, declared before any look, with the same 85 starts and the same rule. It must also report concurrency, because more gold cells means more same-direction gold overlap, and the exposure S11 exists to price would rise rather than fall.
- **What would falsify it.** A paired 60-day gain under plus 5 points; breach above 10 percent; or overlap days rising beyond the current 20 percent in a way that makes the book's conduct position worse while buying no speed.
- **Honest expectation.** This is the most credible next step on owned data and it is not a 70 percent candidate on its own. It attacks the 25-stall set at the margin, and the marginal trades are the ones S02 already showed to be late rather than early. It could plausibly be worth a few points, not thirty.
- **The tension worth stating.** If S11 comes back with a large cost, that is direct evidence that concurrency is what carries completion in this book, which is an argument for more concurrent opportunity rather than less. The two results are read together, and neither is interpretable alone.

### 8.2 Nasdaq exit horizon (S01, declared and never run)

Close the Nasdaq cell at the 1-session horizon when neither stop nor trail has fired. Full sample, real paths, five minutes of compute.

- **What it requires.** Release of S01 as already declared. No new design.
- **What would falsify it.** A cell-level gain under plus 5 points, or a portfolio delta whose interval spans zero. The dilution caveat is in the declaration: one cell of two.
- **Honest expectation.** It attacks the 23-late-passes problem directly, by shortening holding time, and it is the cheapest test of the only mechanism that has ever looked like it could accelerate completion. It cannot deliver 29 points.

### 8.3 Gold dollar-stop-risk eligibility (S07, declared and never run)

Skip gold when one minimum lot's dollar risk exceeds 1.5 times the intended risk for that trade. Trade level, full history, `risk_bp` carries the real stop width, threshold fixed at 1.5 before any look.

- **What it requires.** Release of S07 as declared.
- **What would falsify it.** No change in completion or breach, which is a live possibility given that S05 showed the multiplier already does most of this work through the skip decision.
- **Honest expectation.** It changes which trades are taken, not how fast the book compounds. Cheap, informative, not a target candidate.

### 8.4 Buy gold M1 bars, 2010 to 2025

This is the only thing that makes S03 and S04 runnable as declared, makes the gold cooling-off limb measurable, and turns gold concurrency from a clock convention into an observed property.

- **What it requires.** A vendor, a price and his authorization. Neither the vendor nor the price is known here, and no estimate is offered without them.
- **What would falsify the purchase's value.** If gold path-dependent rules turn out not to differ materially from the clock convention on the 2026 leg, the bars bought nothing that changes a decision. That test is available today inside the holdout and is not worth opening the holdout for.
- **Honest expectation.** It removes a stated gap and unlocks two declared slots. It does not by itself add opportunity; it makes gold rules measurable.

### 8.5 A new strategy family (S09, blocked)

The highest ceiling and the only route that adds genuinely independent opportunities rather than re-slicing the existing book. It is also unquantifiable until a family is named with its economic rationale, its data source and its broker specification, and it is a purchase.

- **What it requires.** Naming the family before touching its data, and money.
- **What would falsify it.** Its own untouched holdout, per the declaration rule.

### 8.6 The lever his constraints remove

On a fixed +8 percent then +5 percent target, the fastest lever on completion speed is risk per trade. He has excluded it, correctly, because it is the same lever that produces breach: S05 is the measurement, plus 11.8 points bought with 24.7 points of breach. It is named here only so the arithmetic is complete and so nobody rediscovers it as an idea. Raising nominal risk is not a research direction under his brief.

### 8.7 What the list adds up to

No direction on the table reaches 70 percent within 60 days on owned data, and saying otherwise would be dressing a portfolio-rule programme as a performance programme. The two directions with real upside both change the supply of opportunities: adding the excluded gold cells, which is cheap and bounded and can run on data we own, and a new family, which is a purchase with an unknown ceiling. Everything else in the declared plan is a cost measurement, a granularity fix or a documentation question.

---

## 9. The release he would sign

One slot, one look, validation only. Nothing runs until this is in the ledger with his name and a timestamp.

```
RELEASE 4 - slot S11, validation only
I authorize slot S11, the trade-idea-compliant portfolio variant, with arms A0 to A3
and the gold-only and Nasdaq-only attribution arms.
Data: validation window 2020-01-01 to 2024-12-31 only, the 85-start grid of the closure run.
No holdout access. No new data purchase.
Parameters as declared in 07-PREREG-S11 v1.0 section 3.3: max one open position per
instrument per direction, skip not defer; 600-second cooling-off after a losing close,
direction-agnostic; no change to risk, multiplier, entry, exit, target, floor or min_days.
Adoption test as declared in section 4.3: 5.0 points of cost, breach at or below 2 of 85,
attempt-level overlap at zero, non-negative in at least one era.
Alpha allocation: 0.005 / 0.0045 (circle one). Holdout: sealed.
Authorizer: Mahmoud Emad
Date and time: ____
```

Two decisions sit beside the release and are not part of it:

1. **The family alpha.** Keep the uniform 0.005 with an eleventh slot (family-wise about 0.054) or tighten every slot to 0.0045. The recommendation is to keep 0.005, because S11 is not expected to pass and the confirmatory holdout test is unaffected.
2. **What runs next.** Section 8.2 (S01) and 8.3 (S07) are already declared and need only release; section 8.1 (the excluded gold cells) needs a new slot declared before it sees data; section 8.4 is a purchase decision.

---

## 10. What would make me withdraw this slot

Stated now, so it cannot be said later:

- If the harness cannot reproduce the control on the 85 starts to the count, nothing in S11 is interpretable and the slot does not run.
- If the two config fields do not default to the delivered behaviour under the 85-attempt field-by-field equivalence check, the slot does not run until they do.
- If the reconstructed entry and exit timestamps place fewer than 5 percent of attempts in any overlap at all, the concurrency rule cannot bind on this data and the slot is inert by construction. That is F3, and it is reported rather than worked around.
- If he releases S11 expecting a performance gain, this document has failed and the release should not be signed. S11 prices a constraint. Section 7 says plainly that no slot on this plan reaches the target.
