# 06 - Preregistered Experiment Plan and Ledger

**Version 1.0 - 14 December 2026**
**Status: awaiting release. No evaluation or holdout data has been read to produce this document.**
**Authorizer: Mahmoud Emad**
**Scope: sections 5 and 10 of the research mission brief of 14 December 2026. Plan and ledger only. No results.**

---

## 0. What this document is, and what it is not

It is the preregistration: the ten experiment slots, what each one changes, the data it may touch, the split it is judged on, and the rule that accepts or rejects it. It is the ledger schema and the ten empty records.

It is not a result, a recommendation, or a new performance number. Nothing here was computed by running the simulator on new data. The baseline figures quoted below are the frozen ones already in the record.

Two things it does do that the brief did not ask for, because the data forced them:

- Section 3 states which of your six research areas can actually be validated with the data on this machine, and which cannot be validated at all without buying data. This changes what is worth releasing tonight.
- Section 5 states the statistical power honestly. At the alpha your governance specifies, a real 10-point improvement cannot be proven from sixteen years of daily-level history. The plan is built around that limit rather than pretending it away.

---

## 1. The decision in front of you

Three things, in order of consequence:

1. **Which slots do you release?** Section 6 has ten. Four are cheap, touch gold, and can run tonight on trade-level data. Two cannot be validated on the data you own. One needs a data purchase.
2. **Does the holdout get opened at all?** One open, on one configuration, at the end. Not per slot.
3. **Do you accept the power limit in section 5?** If not, the honest alternative is to buy more history, not to loosen the test.

The exact release wording is in section 9. You can reply with it as-is.

---

## 2. The frozen baseline and the measurement system underneath it

Everything in this plan is measured against one object, and inherits one set of conventions.

**Frozen control: A3 + NDX, four cells** (XAUUSD A2, XAUUSD A3, XAUUSD B1, NSXUSD A3), $5,000, FundingPips 2-Step Standard, nominal risk target 0.65% per trade, floor-aware multiplier, skip when the required size is below half a minimum lot, flatten at market with the exit leg charged.

**Frozen headline: 45.8% both-phase completion within 60 days (55 of 120 paired starts, completion-day interval 37 to 55), 68.3% eventual, 4.2% breach (5 of 120).** The 46.7 / 71.7 / 18.3 floating-mark arm is recorded beside it as the non-rule-compliant comparison. Your brief's 30.8 to 46.7 range is the span of the earlier engine disagreement, which is now closed.

**Rules as verified from FundingPips' own pages** (account rules document v1.9.1, section 2):

| Rule | Value |
| --- | --- |
| Floor | 0.90 B, static, never moves, breach if floating equity touches it |
| Phase 1 target | 1.08 B |
| Phase 2 | a new account at B with a 1.05 B target and its own floor |
| Daily loss limit | 5% of the higher of that day's opening balance or opening equity, floating P&L counts |
| Time limit | none; inactivity is one completed trade per 30 days |
| Pass condition | target reached with all open trades closed; closing at market counts; progression immediate |

**Conventions this plan inherits and does not re-litigate:** floating equity for open positions, mark-to-market applied identically to gains and losses, gap-through on stops, the 21:00/22:00 UTC seasonal daily reset, phase replacement rather than continuation, gold 1 lot = 100 oz, Nasdaq 1 lot = 20 units, minimum 0.01 lot on both, costs already netted in `net_R` with stop slippage added separately at 0, 0.05, 0.10 and 0.20 R.

Two of those conventions are load-bearing for every result in this plan and are worth one line each in the manifest: the daily reset convention (00:00 server versus 21:00/22:00 UTC changes the breach column), and the stop-fill convention (the 18.18 R single-trade invariant rests on a bounded downside of about -1.055 R typical and -3.46 R worst, measured on 207 stopped trades). If either changes, every slot's breach number moves and the ledger must be reissued.

---

## 3. The data you actually have, and what that costs you

This is the section to read first. It is the constraint that decides which research areas are real.

| Source | Coverage | What it supports |
| --- | --- | --- |
| Four cell trade lists (`*_trailed`) | 2010-01-27 to 2026, one row per closed trade: date, side, `risk_bp`, `nights`, `net_R` | Trade-level sequential simulation, full history, all four cells. No intraday path, no entry/exit timestamp. |
| NSXUSD A3 excursion + range files | 2010-12-15 to 2025-12-31, 18,992 rows, horizons 15m to 5 sessions, MFE / MAE / close R per bucket, real `entry_ts_utc` and `risk_distance_price` | True event-driven simulation with real intraday path for the Nasdaq cell, full sample. |
| M1 bars, XAUUSD and NSXUSD | January to November 2026 only | True event-driven simulation for all four cells, 11 months. |
| Gold M1 bars 2010 to 2025 | **not on this machine** | Nothing. Absent, not workable-around. |

The consequence, stated plainly:

- **The Nasdaq cell can be validated properly across history.** Entry timestamps, real path extremes, eight horizons. Every exit, overlap and concurrency question can be tested there out of sample.
- **The gold cells cannot be validated intraday before 2026.** Three of your four cells have no path before January 2026. Any gold rule that depends on floating equity, concurrent exposure or the daily limit can only be measured on the trade-level approximation before 2026, and on eleven months of real path inside the holdout.
- **Anything that requires re-deriving entries is impossible for gold.** Re-running entry eligibility, session filters or signal sequencing needs bars, not trade outcomes. Bars exist for 2026 only. So a slot that asks "which legitimate opportunities did the rules reject" can only answer that for eleven months, and those eleven months are the holdout.

What that does to your six research areas:

| Area | Validatable on owned data? |
| --- | --- |
| 4A opportunity efficiency | Partly. Exit and holding-horizon changes: yes, Nasdaq only. Re-deriving rejected entries: 2026 only. Capacity-skip recovery: yes, all cells, trade level. |
| 4B portfolio composition | Nasdaq: yes, full sample. Gold: 2026 only. |
| 4C risk allocation | Yes at trade level, all cells, but see the quantisation finding below. |
| 4D gold regime | Yes at trade level, because `risk_bp` carries the real stop width per trade. No path needed. |
| 4E phase transition | Yes at trade level, all cells. |
| 4F complementary strategy | No. Needs a new instrument's history. That is a purchase. |

**The quantisation finding, which reshapes 4C and 4E.** At $5,000, one minimum gold lot risks roughly 0.4 to 0.6% of the account depending on the stop width of that trade (the prior audit's figure at current wide stops is 0.55%). The risk budget is 0.65%. So the achievable gold risk per position is either one minimum lot, which undershoots the budget and varies trade to trade, or two lots, which overshoots to over 1.0%. There is no intermediate.

Two implications, both of which the slots are designed around:

- Any experiment that varies the risk *fraction* is inert on three of your four cells at $5,000. The gold position size is all-or-nothing before the floor-aware multiplier even applies. A risk-allocation study at this account size moves the Nasdaq cell only.
- The floor-aware multiplier degenerates to trade-or-skip on gold at $5,000. That is not a bug in the sizer, it is the account size meeting the contract minimum. It is also why the multiplier converts breach into stall.

This is the single most useful thing to know before releasing slots: **at $5,000, account size, not risk rule, is the binding constraint on three of the four cells.** Slot S07 and the descriptive audit D4 are built to quantify it. Whether to also evaluate at $10,000 is a decision for you, because your brief fixes $5,000.

---

## 4. Design

**Unit of analysis: the attempt.** A fresh $5,000 account started on a given date and run until it passes both phases, breaches, or stalls (no completed trade for 30 days, or the evaluation window ends). This is the unit the decision is made on. Calendar-block rates and per-trade resamples are not, and the earlier record's disagreement between 25.3% and 64.9% was largely a unit mismatch.

**Primary endpoint: both-phase completion within 60 calendar days.** Identical definition to the 45.8% baseline. Completion day is the day the last position closing the phase 2 target is closed.

**Report card, fixed for every slot** (your section 6, in one block so results are comparable without re-reading prose): completion within 30 / 60 / 90 days; eventual completion; phase 1 rate; phase 2 conditional rate; breach rate; stall rate; total failure; median completion day with 25th and 75th percentile; executed trades; skipped trades with reason; maximum floating drawdown; maximum simultaneous exposure; weekend-held positions and worst weekend excursion; estimated fee cost per funded account.

**Pairing.** Every arm runs on the same start dates and the same underlying trade sequence as the control. The difference between arms is the change under test and nothing else. Paired differences are the test statistic, because pairing is the only thing that makes a 10-point question answerable at all on this history.

**Splits, chronological, per instrument:**

| Split | Window | Use |
| --- | --- | --- |
| Development | 2010-12-15 to 2019-12-31 | Parameter choices, descriptive work, anything a human looks at while thinking |
| Validation | 2020-01-01 to 2024-12-31 | The single look each slot gets |
| Sealed holdout | 2025-01-01 to 2026-11-30 | Opened once, for one configuration, at the end |

Dates are indicative and must be pinned to the frozen baseline manifest when it lands; the rule, not the date, is what is preregistered: development is the first roughly 60% of each instrument's own eligible history, validation the next 25%, holdout the final 15%, never overlapping, always forward in time.

**Replicates.** 1,000 bootstrap resamples of the trade sequence per start date for simulation uncertainty. This is reported separately from historical sampling uncertainty, which is fixed by the sixteen years of history and cannot be reduced by more replicates. Two numbers, never merged into one interval.

**A contamination you inherit and cannot undo.** The frozen baseline's entry and exit logic was developed with knowledge of the full history, including the holdout. The baseline is frozen but it is not blind. A paired comparison still measures the increment of a candidate over that baseline correctly, but the absolute level of the baseline on the holdout is optimistic and must be labelled as such in every result table. This is disclosed, not fixed.

---

## 5. Governance, and the power limit stated honestly

**Alpha budget.** 0.05 in total, allocated in two tiers on disjoint data, which is why they do not have to share:

- **Screening tier: 0.005 per slot**, ten slots, uniform, on the validation window. One look each.
- **Confirmatory tier: 0.05, one test**, on the sealed holdout, for one configuration.

Single-look testing throughout. No group-sequential, because the joint null law across these endpoints is not established. No anytime-valid methods, because nothing here justifies them.

**The power limit.** For a paired binary endpoint, the smallest effect detectable at 80% power is approximately

    MDE = (z_crit + z_power) * sqrt(q / B)

with q the rate at which blocks flip and B the effective number of independent blocks. At alpha 0.005, z_crit is 2.576. Five years of validation with 60-day horizons gives about 30 independent blocks, and overlapping monthly starts lift the effective count to roughly 40.

| Flip rate q | Effective blocks B | MDE at alpha 0.005 |
| --- | --- | --- |
| 0.05 | 40 | 9.6 points |
| 0.10 | 40 | 13.6 points |
| 0.20 | 40 | 19.2 points |
| 0.30 | 40 | 23.5 points |

Read that table before releasing anything. **A slot that genuinely adds 10 points to the 60-day rate can be estimated but cannot be proven at this alpha.** A slot that adds 25 points can be proven. This is a property of sixteen years of daily-level history, a 45% base rate and a 60-day binary endpoint, not of the test chosen.

The plan does not weaken the bar to get around this. It splits the decision instead:

- Screening decides only whether a component earns a place in the stacked configuration. A slot is screened in if the point estimate is at least +5 points, the lower bound of a paired 90% interval is above zero, breach stays under 10%, the compliance audit is clean, and the effect is non-negative in at least two of the three eras. A screened-in slot is explicitly **not** a confirmed improvement and will never be reported as one.
- Confirmation happens once, on the holdout, for the stacked configuration only, at alpha 0.05 with fresh data. That is the one test the whole programme can afford to make convincing.

**Multiple testing.** Bonferroni across the ten slots is the allocation itself. No slot may be re-parameterised under the same identifier. A revised parameter is a new identifier and consumes declared budget. If the budget is exhausted, that is the answer, not a reason to widen the family.

**The rule that overrides all of the above.** If the holdout point estimate is below 70%, the outcome is classified B, C or D per your section 9 and the number reported is the holdout number. No re-slicing, no era selection, no "excluding 2020". A failure is written into the ledger in the same detail as a success.

---

## 6. The ten declared slots

Each slot states the hypothesis in testable form, the exact change, the data it may touch, the split, the decision rule, feasibility on owned data, and rough cost. Decision rule is the same screening gate everywhere (section 5) plus the slot-specific threshold stated.

### S01 - 4A, exit horizon on the Nasdaq cell

**Hypothesis.** The A3 trailing exit leaves completion speed on the table. Closing at the 1-session horizon when the trail has not fired raises 60-day both-phase completion by at least 5 points with no rise in breach.
**Change.** NSXUSD A3 only: if neither stop nor trail has closed the position by the close of session 1, close at that session's `close_R`. Gold cells untouched.
**Data.** NSXUSD excursion and range files, full sample. Real paths, so this is a legitimate event-driven test.
**Split.** Development 2010-12 to 2019-12. Validation 2020-2024. Holdout 2025.
**Decision rule.** Screening gate, plus point estimate at least +5 points on the portfolio 60-day rate.
**Feasibility.** Testable now. **Caveat that matters:** the change touches one cell of four, so its portfolio-level effect is diluted and may be small even if the cell-level effect is real. Expect the cell result to be clear and the portfolio result to be inside the noise.
**Cost.** Minutes. 18,992 rows, trivial replay.

### S02 - 4A, capacity-skip recovery

**Hypothesis.** A share of skipped trades is skipped because the floor-aware multiplier or remaining daily capacity pushed the required size below the 0.01 lot minimum, not because the signal was weak. Taking those at minimum size under an explicit capacity reservation raises 60-day completion.
**Change.** When the required size falls below 0.01 lot solely through `m < 1` or thin remaining capacity, take 0.01 lot if its dollar risk is at most 40% of remaining daily-limit capacity and at most 25% of remaining floor capacity; otherwise skip as now. Two thresholds, fixed here, not tuned.
**Data.** Trade lists, all four cells, 2010-2026. Trade-level model.
**Split.** Standard.
**Decision rule.** Screening gate.
**Feasibility.** Testable now, and this is one of the few 4A candidates that touches gold.
**Cost.** Low, minutes.

### S03 - 4B, concurrency cap

**Hypothesis.** Capping simultaneous open positions at two cuts concurrent floating exposure enough to reduce breach and daily-limit hits, without costing more than 3 points of 60-day completion.
**Change.** Portfolio-wide cap of two open positions, first-come, later signals skipped.
**Data.** Needs intraday. Nasdaq full sample. Gold 2026 only.
**Split.** Cannot use the standard split for the gold half. This slot would be judged on Nasdaq validation plus an eleven-month gold check inside the holdout.
**Decision rule.** Screening gate on the Nasdaq component only, with the gold component reported as descriptive. **No gold claim may be stated as validated.**
**Feasibility.** Partly. The gold claim is not validatable on owned data. Recommended: defer this slot until gold M1 2010-2025 exists, or accept a Nasdaq-only finding that cannot be extended to the majority of the book.
**Cost.** Nasdaq replay is cheap. Gold 2026 M1 replay is minutes per pass over roughly 20 million rows per instrument-month set.

### S04 - 4B, correlated-signal deferral

**Hypothesis.** Three of four cells trade the same metal. When a gold signal arrives while another gold position is open, deferring it rather than taking both raises completion by removing correlated double risk.
**Change.** At most one gold position at a time; a second concurrent gold signal is deferred to the next session and dropped if it does not re-qualify.
**Data.** Trade lists give date-level overlap, which supports an approximate version now. Exact overlap needs paths, which means 2026 for gold.
**Split.** Standard, date-level approximation, labelled as an approximation.
**Decision rule.** Screening gate. Because the mechanism is approximate before 2026, a pass here is a candidate for the stack, not a finding.
**Feasibility.** Approximate now, exact only in the holdout. Same structural problem as S03, one level softer.
**Cost.** Low.

### S05 - 4C, floor-aware multiplier versus fixed risk

**Hypothesis.** The floor-aware multiplier beats a fixed 0.65% at equal breach, because it shrinks risk near the floor and therefore survives sequences a fixed size does not.
**Change.** Fixed 0.65% of initial balance, no multiplier, as the comparison arm. Everything else identical.
**Data.** Trade lists, all cells.
**Split.** Standard.
**Decision rule.** Screening gate.
**Feasibility.** Testable now, cheap. **But read the quantisation finding first:** on gold at $5,000 both sizers resolve to the same 0.01 lot or a skip, so this comparison has real content only in the Nasdaq cell and in the skip decision. If it screens in, the finding is "the multiplier matters through the skip decision and the Nasdaq sizing", which is narrower than the hypothesis as written.
**Cost.** Very low. Good first slot.

### S06 - 4C, portfolio risk reservation

**Hypothesis.** Letting the first signal of the day consume the whole remaining daily budget is worse than reserving capacity. Capping any single position at 60% of remaining daily capacity raises completion.
**Change.** A position may use at most 60% of the remaining distance to the daily loss limit; the unfilled remainder is not carried.
**Data.** Trade lists, all cells.
**Split.** Standard.
**Decision rule.** Screening gate.
**Feasibility.** Testable now. Overlaps S02 in mechanism (both are capacity rules) so they should be screened on the same run to see which of the two carries the effect, and the stack may take only one.
**Cost.** Low.

### S07 - 4D, gold dollar-stop-risk eligibility

**Hypothesis.** The gold stop-width expansion is a granularity problem, not a regime problem. Replacing any regime or volatility filter with a pure dollar-risk test on the minimum executable size keeps the strategy executable through wide-stop periods and raises completion.
**Change.** Skip a gold trade when the dollar risk of one minimum lot exceeds 1.5 times the intended dollar risk for that trade; take one minimum lot when it is within 1.5 times. No ATR or volatility threshold of any kind, so nothing is fitted to the stop-width distribution.
**Data.** Trade lists with `risk_bp`, all cells, full history.
**Split.** Standard. The threshold is fixed at 1.5 before any look, which is the point of the slot.
**Decision rule.** Screening gate.
**Feasibility.** Testable now. This is the cleanest 4D design available, because `risk_bp` carries the real stop width per trade and needs no path data.
**Cost.** Very low.

### S08 - 4E, phase-specific risk

**Hypothesis.** The binding constraint is phase 2 survival after a phase 1 that has already consumed calendar time. Running phase 2 at a lower risk than phase 1 raises the probability of completing both within 60 days.
**Change.** Phase 1 at 0.65%, phase 2 at 0.45%. One fixed pair. A second pair would be a new slot identifier.
**Data.** Trade lists, all cells, with the canonical phase transition.
**Split.** Standard.
**Decision rule.** Screening gate.
**Feasibility.** Testable now, cheap. Same quantisation caveat as S05 for gold: the 0.45% phase-2 setting may be inexpressible in gold lots at $5,000, in which case the slot tests a Nasdaq-only effect and must be reported that way.
**Cost.** Very low.

### S09 - 4F, one complementary strategy family

**Hypothesis.** Reserved. To be declared only when a specific family is named with its economic rationale, its data source, its broker specification, and its own validation plan. The declaration must precede any access to that family's data.
**Change.** Undefined by design. A slot held open so that a new family cannot be introduced later without consuming declared budget.
**Data.** None owned. Requires acquisition.
**Split.** To be declared with the family.
**Decision rule.** Screening gate, plus a requirement that the family's data has an untouched holdout of its own.
**Feasibility.** Blocked. This is a money decision for you, not a research decision.
**Cost.** Unknown until the family is named. Any honest estimate requires knowing the vendor.

### S10 - the stack

**Hypothesis.** The combination of screened-in components raises 60-day completion by more than the largest single component.
**Change.** The combined configuration, built only from components that passed screening. No new parameters, no re-tuning at combination time.
**Data.** Validation for the estimate, holdout for the confirmation.
**Split.** This is the only slot that touches the holdout.
**Decision rule.** Confirmatory: the target is declared achieved only if the holdout point estimate is at least 70%, the lower 95% bound is at least the baseline's 45.8% point estimate, holdout breach is at most 10%, and the sign of the effect matches validation. Anything else is classified B, C or D.
**Feasibility.** Requires at least two screened-in components. If fewer than two screen in, S10 does not run and the outcome is C.
**Cost.** One run, one open.

---

## 7. Descriptive work, kept away from the holdout

The brief separates counting from testing. This is how, mechanically.

**Descriptive tier (D).** Counting and characterising only. No p-values, no accept or reject, no comparison that could be read as a result. Development window only.

| Id | Question | Output |
| --- | --- | --- |
| D1 | Skip census: how many trades were skipped, and why (below minimum size, insufficient daily capacity, insufficient floor capacity) | counts by cell and era |
| D2 | Exposure census: maximum simultaneous positions, maximum floating drawdown, weekend-held positions and worst weekend excursion | distribution per cell |
| D3 | Holding-time distribution per cell and era | median, quartiles |
| D4 | Granularity census: what share of the 60-day rate is attributable to lot quantisation, and how it changes at $10,000 | one table, $5,000 versus $10,000 |
| D5 | Eligibility census: how many signals the entry rules rejected, and why | 2026 only, because bars exist only for 2026 |
| D6 | Cost per funded account: challenge fee, expected resets, fee per pass | one table |
| D7 | Baseline reproduction by era: 2010-2019, 2020-2024, 2025-2026 | three columns, labelled as baseline, not as a result |

**The firewall, four controls:**

1. **Data gating by manifest.** The harness mounts only the development window for descriptive work. Validation and holdout files are excluded from the mount, not merely unused. A descriptive script that tries to open them fails rather than succeeding quietly.
2. **Access log.** Every read of validation or holdout data writes a record: timestamp, slot id, release id, file checksum. The ledger carries the count of opens per file. Any read without a matching release is a governance failure and is reported as one.
3. **One open per family.** The harness refuses a second holdout open for the same slot family. There is no override flag in the code path; a re-open requires a new release id issued by you.
4. **No tuning after a look.** Once a slot has seen validation, its parameters are frozen. A changed parameter is a new slot id and consumes declared budget.

**The rule that stops the descriptive tier becoming a fishing trip:** if a descriptive finding suggests a parameter value, it must be re-declared as a hypothesis with the parameter fixed *before* validation data is touched, and it must have been seen only in development. A descriptive finding that was noticed after a validation look cannot become a slot. It is reported as a hypothesis for a future programme.

---

## 8. Ledger schema

One JSON Lines file, one record per slot, appended never edited. The human table is generated from it so the two can never disagree. The companion file `06-EXPERIMENT-LEDGER-v1.0.jsonl` carries the ten empty records.

| Field | Type | Notes |
| --- | --- | --- |
| `slot_id` | string | S01 to S10, immutable |
| `brief_section` | string | 4A to 4F |
| `title` | string | |
| `hypothesis` | string | testable form, as written in section 6 |
| `change_under_test` | string | exact, including fixed parameter values |
| `primary_endpoint` | string | both-phase completion within 60 days |
| `data_period` | string | the full window the slot may touch |
| `training_period` | string | |
| `validation_period` | string | |
| `holdout_period` | string | sealed, null until opened |
| `alpha_allocation` | number | 0.005 |
| `previous_attempts` | integer | starts at 0, incremented on any re-run |
| `declaration_ts` | string | when the slot was declared, before any look |
| `release_id` | string | null until released |
| `authorizer` | string | Mahmoud Emad |
| `code_commit` | string | git hash of the harness |
| `config_hash` | string | hash of the slot's config file |
| `data_manifest_hash` | string | hash of the pinned data manifest |
| `seed` | integer | |
| `replicates` | integer | 1000 |
| `status` | enum | declared, released, running, screened_in, screened_out, holdout_open, confirmed, closed |
| `report_card` | object | the fixed block in section 4 |
| `paired_delta_60d` | number | point estimate, null until run |
| `paired_delta_ci90` | [number, number] | null until run |
| `breach_ci_upper` | number | null until run |
| `era_consistency` | object | sign of the effect in each of the three eras |
| `compliance_audit` | string | pass, fail, or the specific rule at issue |
| `decision` | enum | accept_for_stack, reject, not_run |
| `reason` | string | written at decision time, quoting the rule applied |
| `holdout_opens` | integer | |
| `artifacts` | array | paths to config, logs, report card |

Every field that is null today is null because the slot has not run. Nothing in the ledger is backfilled from memory.

---

## 9. What this plan cannot settle without you, and the exact release

Five things are yours, not mine:

1. **Which slots run.** Section 6 has ten; four are cheap and testable tonight; two cannot be validated on owned data; one needs a purchase.
2. **Whether the holdout opens at all**, and that it opens once.
3. **Whether the $10,000 granularity audit is in scope.** Your brief fixes $5,000. Section 3 says the account size is the binding constraint on three of four cells, so this is the highest-value question in the document and it is a scope change.
4. **Whether new data may be bought**, for gold M1 2010-2025 (S03, S04, and any honest gold concurrency claim) and for a new family (S09). Both are spending decisions.
5. **Whether you accept the power limit in section 5.** If you do not, the answer is more history, not a looser test.

Release wording, to reply with as-is:

```
RELEASE 1 - validation only
I authorize slots: S__ , S__ , S__ , S__
Data: validation window 2020-01-01 to 2024-12-31 only. No holdout access.
I authorize the descriptive audits D1 to D7 on the development window.
Granularity audit at $10,000 (D4): yes / no
Authorizer: Mahmoud Emad
Date and time: ____
```

```
RELEASE 2 - holdout, one open
I authorize one holdout open, 2025-01-01 to 2026-11-30, for configuration ____ (S10).
Authorizer: Mahmoud Emad
Date and time: ____
```

```
RELEASE 3 - data purchase
I authorize spending up to $____ on ____ .
Authorizer: Mahmoud Emad
Date and time: ____
```

Nothing runs against validation or holdout data until the matching release is in the ledger with your name and a timestamp.

---

## 10. Cost, and what to release first

| Slot | Compute | Data | Rough wall clock |
| --- | --- | --- | --- |
| S02 | 1,000 replicates x 4 cells, trade level | owned | under 10 minutes |
| S05 | same | owned | under 10 minutes |
| S07 | same | owned | under 10 minutes |
| S08 | same | owned | under 10 minutes |
| S06 | same, plus capacity bookkeeping | owned | 10 to 20 minutes |
| S01 | 18,992-row path replay x 8 horizons | owned | under 5 minutes |
| S04 | date-level approximation | owned | under 10 minutes |
| S03 | Nasdaq path replay; gold 2026 M1 replay | owned for Nasdaq, 11 months for gold | 1 to 2 hours, and the gold half cannot be validated |
| S09 | unknown | purchase | unknown |
| S10 | one run of the stack, both windows | owned | under 30 minutes |

**Recommended release order.** S02, S05, S07, S08 in one batch: all trade level, all cheap, all touching gold, about forty minutes of compute, and between them they test the two mechanisms most likely to move the number (capacity skips and gold granularity). Then S01 and S06 if the first batch leaves room. Hold S03 and S04 until there is a decision on gold M1, because on today's data they can produce a Nasdaq finding that does not generalise to three quarters of the book. Leave S09 until a family is named.

---

## 11. What would make me tear this plan up

Stated now, so it cannot be said later:

- If the canonical simulator's manifest changes the daily reset convention or the stop-fill convention, every breach number in every slot moves and the plan is reissued before release.
- If the baseline cannot be reproduced on the validation window within its stated interval, no slot result is interpretable and the programme stops at measurement.
- If the frozen baseline turns out to have been fitted on data that includes the holdout, the holdout loses its status as confirmation and the best available outcome becomes B, not A.
- If two slots both screen in through the same mechanism, the stack takes one and the ledger records which and why, because the second adds no independent evidence.
- If nothing screens in, the answer is C and it is reported as C. A null programme is a result.

---

## Appendix A - MDE arithmetic

For a paired binary endpoint with discordance rate q over B effective independent blocks, the standard error of the paired difference is sqrt(q / B) and the smallest effect detectable at power 0.80 and one-sided alpha a is (z_a + 0.84) * sqrt(q / B).

At a = 0.005, z = 2.576, so MDE = 3.416 * sqrt(q / B). At B = 40: q = 0.05 gives 9.6 points, q = 0.10 gives 13.6, q = 0.20 gives 19.2, q = 0.30 gives 23.5.

B is estimated from five validation years with 60-day horizons: about 30 non-overlapping blocks, lifted to roughly 40 by overlapping monthly starts, net of the correlation that overlap introduces. This is a planning estimate, not a measurement, and it is the number most worth arguing with.

## Appendix B - slot to brief map

| Brief section | Slots |
| --- | --- |
| 4A opportunity efficiency | S01, S02 |
| 4B portfolio composition | S03, S04 |
| 4C risk allocation | S05, S06 |
| 4D gold regime | S07 |
| 4E phase transition | S08 |
| 4F complementary strategy | S09 |
| 8 combined comparison | S10 |
| 5 governance | sections 5, 7, 8 |
| 10 deliverables | this document plus the ledger |
