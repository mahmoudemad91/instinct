# Closure review: slots S05, S06 and S08

**Released scope:** S05, S06 with S02 as its competing comparison arm, and S08. S07 is not released and was not run. The holdout is sealed: nothing dated 2025 or later was evaluated. Two input loaders read files that run to 2025-12-31, so 2025 rows pass through the parser; every position dated 2025 or later is dropped before any simulation, and no 2025 mark enters an attempt. Verified on the run set: 0 positions dated 2025 or later, latest exit 2024-12-31 16:45.

**Window:** validation only, 2020-01-01 to 2024-12-31. Start grid every 21 calendar days from 2020-01-03 to 2024-11-01, 85 starts. The grid stops at 2024-11-01 so that the 60-day endpoint of every attempt lands inside the window; the position stream is cut at 2024-12-31 23:59.

**Unit and endpoint:** the attempt, and both-phase completion within 60 calendar days, identical to the frozen baseline definition. Every arm runs on the same 85 start dates over the same trade sequence, so a pair of attempts differs only in the change under test.

**Pass trigger:** closed balance, target reached with all open trades closed, flattening at market counted and the exit leg charged. The intratrade-equity arm appears only as a stated counterfactual in section 6.

## 1. Executive conclusion

No released slot improves the configuration. All three fail the preregistered screening gate, and for three different reasons, each of which is informative.

- **S05 fails on breach.** Removing the floor-aware multiplier raises 60-day completion by +11.8 points, from 41.2% to 52.9%, and raises breach by +24.7 points, from 2.4% to 27.1%. The hypothesis under test was that fixed risk wins at equal breach. It does not win at equal breach, it wins by spending breach. The multiplier is therefore load-bearing: it is worth about twelve points of completion and it is what holds breach at one twentieth of the fixed arm's.
- **S06 is inert, provably.** It produces a bit-identical run to the control: same entries, same rejections, same lots, same outcomes on all 85 starts. The rule cannot bind at this account size, and section 4 shows why in arithmetic rather than in results.
- **S08 is negative.** Running phase 2 at 0.45% instead of 0.65% lowers 60-day completion by 4.7 points and leaves eventual completion unchanged. It buys no survival and costs calendar time, which is the opposite of what the slot was designed to test.

Two findings outrank all of that, and both are in section 3: the engine as delivered books a phase pass at the first moment the target is touched, with no minimum-trading-days term at all, and the configuration as frozen trades above FundingPips' 1% trade-idea ceiling on 95% of paths.

Because fewer than two components screen in, S10 cannot run and the outcome is C in the plan's own classification. The best defensible number on the validation window is the control's 41.2% within 60 days, 68.2% eventual, 2.4% breach. Nothing here approaches 70%.

## 2. What was run, and the two corrections made before any number was read

The engine is the canonical package as delivered, unmodified in its frozen behaviour. Three experiment switches were added as config fields, all defaulting to the delivered behaviour: `mult` (floor-aware or fixed), `p2_R` (phase-2 risk fraction), `reserve` (capacity reservation), `recover` (S02), `only_instrument` (per-cell scoping for attribution), and `min_days`.

The guard on those additions is a field-by-field comparison of every AttemptResult against the delivered engine, run on all 85 validation attempts with the switches at their defaults: **85 attempts compared, 0 mismatches.** `src/sim_orig.py` is the delivered file kept beside the patched one; hashes are in `results/code_hashes.txt`.

Two corrections were then applied, both required by rule verification and both reported to the parent before any slot number:

1. **Minimum trading days.** The delivered engine has none. See section 3.1. All numbers here are with `min_days = 3` per phase, the rule the packager's own rules document records for the 5% daily configuration.
2. **Validation-only position set.** Built by calling `prep.py`'s own builders and omitting the 2026 leg entirely. The two 2020-2025 loaders do read source files that run to 2025-12-31, so 2025 rows pass through the parser; every position whose entry or exit falls on or after 2025-01-01 is dropped before any simulation, and no 2025 mark enters an attempt. Result: 1,803 positions, gold A3 880 and Nasdaq A3 923, 2020-01-03 to 2024-12-31, latest exit 2024-12-31 16:45.

## 3. Two rule findings that gate the numbers

### 3.1 The pass is booked at first touch, and there is no minimum-trading-days rule in the engine

`src/sim.py:523`, `if trig >= target:`, sets `p1_pass = True`, `phase = 2`, resets the balance to B and clears open positions in the same event. A grep of the whole package for `min_days` or "trading days" returns nothing in `src/`; the only day counter in the engine is the 30-day inactivity rule.

The packager's rules document, `frozen/05-ACCOUNT-RULES-299f5103.md` section 2.5 (v1.9.1), states the rule and prescribes the simulator behaviour: three minimum trading days per phase on the 5% configuration, zero on the 3%, `min_days = 0 if daily_pct <= 0.03 else 3`, and "a phase whose target is reached on fewer qualifying days cannot pass until the days exist". The engine implements the rest of that document and omits this clause.

With `min_days = 3` (a trading day is a platform day with at least one completed trade in the phase, and the target must still be met when the third exists) the validation control falls from 37 to 35 of 85, 43.5% to 41.2%. Eventual completion and breach are unchanged. The frozen 45.8% headline was produced by the same first-touch engine and is overstated by roughly this much; the exact full-period figure cannot be recomputed without opening the holdout, and was not.

### 3.2 The configuration trades above the 1% trade-idea ceiling on 95% of paths

Measured on the validation stream and on the control attempts, not argued from the terms:

| Measure | Value |
|---|---|
| Gold A3 positions in a same-direction overlapping pair | 487 of 880 (55%) |
| Maximum simultaneous same-direction gold positions | 4 |
| Maximum simultaneous same-direction Nasdaq positions | 4 |
| Control attempts holding at least one same-direction overlap | 81 of 85 (95%) |
| Overlapping position-instances across those attempts | 2,132 |
| Worst combined risk in a single trade idea | 2.57% of balance (ceiling 1%) |
| Same-direction re-entries within ten minutes of a losing close | 62 |

At 0.65% per position, two same-direction positions in one instrument are 1.30% of one idea and four are 2.60%. If Terms Appendix A is binding through 8(e) and 8(f), those paths are terminal rather than drawn down, and this outranks every pass rate in this report. It applies to the frozen baseline as much as to the new arms.

One conflict is unresolved and I did not resolve it myself: the same rules document, line 274, records Appendix A as "policy language rather than a hard breach", with discretion reserved under Terms 9(b). The rule-verification reading makes it binding with no refund and no reset. Those cannot both be right, and the answer changes whether the account survives these paths at all. Settling it is a documentation question, not a simulation question. If it is binding, the fix is a position-level rule (one position per instrument and direction, plus a ten-minute cooling-off after a losing close) and it needs its own slot identifier; it is not a change to S05, S06 or S08.

## 4. Slot results

### 4.1 Headline, all arms, identical 85 starts

| Arm | Pass 60 d | Wilson 95% | Pass ever | Phase 1 | Phase 2 given 1 | Breach | floor/daily | Inactivity | Median days [IQR] | Phase 1 med | Phase 2 med |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Control (frozen rule E, floor-aware multiplier) | 35 (41.2%) | 31.3-51.8 | 58 (68.2%) | 75.3% | 90.6% | 2 (2.4%) | 0/2 | 29.4% | 51 [28-95] | 24.5 | 14.0 |
| S05 fixed 0.65%, both cells | 45 (52.9%) | 42.4-63.2 | 55 (64.7%) | 74.1% | 87.3% | 23 (27.1%) | 21/2 | 8.2% | 37 [26-54] | 20.0 | 13.0 |
| S05 applied to gold only | 41 (48.2%) | 37.9-58.7 | 58 (68.2%) | 74.1% | 92.1% | 19 (22.4%) | 18/1 | 9.4% | 40 [26-68] | 21.0 | 12.5 |
| S05 applied to Nasdaq only | 41 (48.2%) | 37.9-58.7 | 54 (63.5%) | 72.9% | 87.1% | 24 (28.2%) | 24/0 | 8.2% | 44 [26-58] | 20.0 | 14.0 |
| S02 capacity-skip recovery, both cells | 34 (40.0%) | 30.2-50.6 | 60 (70.6%) | 78.8% | 89.6% | 1 (1.2%) | 0/1 | 28.2% | 54 [28-105] | 26.0 | 14.0 |
| S02 applied to gold only | 35 (41.2%) | 31.3-51.8 | 61 (71.8%) | 76.5% | 93.8% | 4 (4.7%) | 0/4 | 23.5% | 54 [28-103] | 26.0 | 15.0 |
| S02 applied to Nasdaq only | 34 (40.0%) | 30.2-50.6 | 61 (71.8%) | 78.8% | 91.0% | 1 (1.2%) | 0/1 | 27.1% | 55 [28-111] | 26.0 | 14.0 |
| S06 60% daily-capacity reservation, both cells | 35 (41.2%) | 31.3-51.8 | 58 (68.2%) | 75.3% | 90.6% | 2 (2.4%) | 0/2 | 29.4% | 51 [28-95] | 24.5 | 14.0 |
| S06 applied to gold only | 35 (41.2%) | 31.3-51.8 | 58 (68.2%) | 75.3% | 90.6% | 2 (2.4%) | 0/2 | 29.4% | 51 [28-95] | 24.5 | 14.0 |
| S06 applied to Nasdaq only | 35 (41.2%) | 31.3-51.8 | 58 (68.2%) | 75.3% | 90.6% | 2 (2.4%) | 0/2 | 29.4% | 51 [28-95] | 24.5 | 14.0 |
| S08 phase 2 at 0.45%, both cells | 31 (36.5%) | 27.0-47.1 | 58 (68.2%) | 75.3% | 90.6% | 2 (2.4%) | 0/2 | 29.4% | 55 [34-105] | 24.5 | 21.0 |
| S08 applied to gold only | 33 (38.8%) | 29.2-49.5 | 60 (70.6%) | 75.3% | 93.8% | 2 (2.4%) | 0/2 | 27.1% | 55 [32-113] | 24.5 | 16.5 |
| S08 applied to Nasdaq only | 33 (38.8%) | 29.2-49.5 | 57 (67.1%) | 75.3% | 89.1% | 2 (2.4%) | 0/2 | 30.6% | 55 [27-100] | 24.5 | 14.0 |

Phase 1 med and phase 2 med are calendar days from the start of the attempt to the phase-1 pass and from there to the phase-2 pass, medians among the attempts that got there.

### 4.2 Paired comparison against the control

| Arm | Delta 60 d (pts) | Paired 90% interval | Discordant against / for | McNemar p | Delta breach (pts) | Era diffs (2020-21, 2022-23, 2024) | Gate |
|---|---|---|---|---|---|---|---|
| S05 fixed 0.65%, both cells | +11.8 | +5.9 to +18.8 | 1 / 11 | 0.006 | +24.7 | +17.1, +8.6, +6.7 | FAIL, breach |
| S05 applied to gold only | +7.1 | +2.4 to +11.8 | 0 / 6 | 0.031 | +20.0 | +8.6, +8.6, +0.0 | FAIL, breach |
| S05 applied to Nasdaq only | +7.1 | +2.4 to +12.9 | 1 / 7 | 0.070 | +25.9 | +8.6, +2.9, +13.3 | FAIL, breach |
| S02 capacity-skip recovery, both cells | -1.2 | -3.5 to +0.0 | 1 / 0 | 1.000 | -1.2 | -2.9, +0.0, +0.0 | FAIL, no gain |
| S02 applied to gold only | +0.0 | +0.0 to +0.0 | 0 / 0 | 1.000 | +2.4 | +0.0, +0.0, +0.0 | FAIL, no gain |
| S02 applied to Nasdaq only | -1.2 | -3.5 to +0.0 | 1 / 0 | 1.000 | -1.2 | -2.9, +0.0, +0.0 | FAIL, no gain |
| S06 60% daily-capacity reservation, both cells | +0.0 | +0.0 to +0.0 | 0 / 0 | 1.000 | +0.0 | +0.0, +0.0, +0.0 | FAIL, inert |
| S06 applied to gold only | +0.0 | +0.0 to +0.0 | 0 / 0 | 1.000 | +0.0 | +0.0, +0.0, +0.0 | FAIL, inert |
| S06 applied to Nasdaq only | +0.0 | +0.0 to +0.0 | 0 / 0 | 1.000 | +0.0 | +0.0, +0.0, +0.0 | FAIL, inert |
| S08 phase 2 at 0.45%, both cells | -4.7 | -10.6 to +1.2 | 6 / 2 | 0.289 | +0.0 | -8.6, +0.0, -6.7 | FAIL, negative |
| S08 applied to gold only | -2.4 | -5.9 to +1.2 | 3 / 1 | 0.625 | +0.0 | -2.9, +0.0, -6.7 | FAIL, negative |
| S08 applied to Nasdaq only | -2.4 | -5.9 to +1.2 | 3 / 1 | 0.625 | +0.0 | -8.6, +2.9, +0.0 | FAIL, negative |
| Control with the intratrade-equity trigger (counterfactual) | +1.2 | +0.0 to +3.5 | 0 / 1 | 1.000 | +0.0 | +0.0, +2.9, +0.0 | counterfactual, not a candidate |

The gate is the preregistered one: point estimate at least +5 points, lower bound of the paired 90% interval above zero, breach under 10%, compliance clean, and the effect non-negative in at least two of the three eras. S05 clears the first two and the era test and fails on breach by 17 points. S06 clears everything trivially because the difference is exactly zero. S08 fails on sign.

### 4.3 S05, floor-aware multiplier versus fixed risk

The hypothesis was that the multiplier beats fixed 0.65% at equal breach, by shrinking risk near the floor. The comparison arm is the fixed sizer, and it is not a variant invented here: it is the frozen sizing rule with `m` forced to 1, one line in `size_position`, so the budget is 0.65% of the initial balance at every entry.

- 60-day completion: 45 of 85 against 35, +11.8 points, 90% interval +5.9 to +18.8, 11 starts flip toward the arm and 1 away.
- Breach: 23 of 85 (27.1%) against 2 (2.4%), all floor breaches, +24.7 points.
- Eventual completion is slightly worse, 55 against 58: the fixed sizer converts some eventual passes into floor breaches.
- **Mechanism attribution, and it is not the skip decision alone.** Both channels are live. The multiplier's skips: 1,123 rejected entries against 21 in the fixed arm across the same attempts, so most of the control's skips exist because `m < 1` pushed the required size under half a lot. The multiplier's sizing: mean gold lot 0.029 against 0.036 in the fixed arm over each attempt's first 60 days, a 24% smaller position on the same signals. Entry counts are not comparable across arms with different survival, so those are measured inside the fixed 60-day window.
- **Gold is not quantised out of the comparison.** Of the gold positions both arms take at the same entry, 1,023 of 2,123 carry a different lot size, 48.2%; Nasdaq, 876 of 2,116, 41.4%. Flexible gold sizing is real on this window and the caveat that would have voided a gold claim does not apply here. The reason is in section 5.

### 4.4 S06 against S02, competing capacity mechanisms

Both are capacity rules and the plan says they screen on the same run and the stack takes at most one. They behave completely differently.

**S06 is inert and cannot be otherwise at this size.** The rule caps a position at 60% of the remaining distance to the daily loss limit. At the start of a day on a $5,000 account with a 5% limit that distance is $250, so the cap is $150, while a position can never be budgeted more than 0.65% of B, $32.50, because `m <= 1`. The cap is therefore 4.6 times the largest possible single-position risk. The run confirms it exactly: zero attempts differ from control in entries, rejections or lots. Where it would start to bite was measured rather than asserted: re-running the same 85 starts with the reservation on, it changes 0 attempts at 0.65%, 12 at a 2% nominal risk, 30 at 3% and all 85 at 4%. The slot tests nothing at this account size, and the arithmetic is the finding rather than the null result.

**S02 binds and is a wash on the primary endpoint.** Recovery fires 448 times across the 85 attempts with both cells in scope, 253 times when the change is scoped to gold only and 324 when it is scoped to Nasdaq only, so both cells generate recoverable skips and neither is the whole story. It takes eventual completion from 58 to 60 and breach from 2 to 1, and it leaves 60-day completion at 34 against 35, -1.2 points. It recovers trades that pay later, not trades that arrive early enough to matter. Between the two, S02 is the mechanism with content and S06 is not, but neither earns a place in a stack.

### 4.5 S08, phase-specific risk

Phase 1 at 0.65%, phase 2 at 0.45%: 31 of 85 within 60 days against 35, -4.7 points, 90% interval -10.6 to +1.2.

- Phase-1 completion is unchanged, 75.3% against 75.3%.
- Phase-2 survival given phase 1 is unchanged, 90.6% against 90.6%. **This is the point the brief said not to call success on, and it is not a success: nothing improved.**
- The whole effect is calendar time. Median phase-2 duration rises from 14.0 days to 21.0 days, and median total completion from 51 to 55 days.
- Era consistency is negative in two of three eras, so it fails the era test as well as the sign test.

## 5. The quantisation finding, corrected

The brief's premise, and what the user was told yesterday, is that at $5,000 one minimum gold lot risks 0.4 to 0.6 percent, so gold is one lot or a skip and risk allocation is not a free variable on three of four cells. That is true at the 2026 gold price the calculation used, around $3,800. It is not true on the validation window, where gold trades between roughly $1,800 and $2,000: one 0.01 lot risks about 0.2% of $5,000, the budget buys about 0.03 lots, and the 0.01 lot grid is fine enough that the sizing rule moves the actual position on half the trades.

So the structural claim holds for the account as it would be traded today and does not hold across the history it was offered as arithmetic about. The $10,000 granularity question keeps its point for 2026 prices; the statement "risk allocation is not a free variable" should not be repeated unqualified, and S05 and S08 both had real content on gold on this window, contrary to what the plan predicted.

## 6. The intratrade-equity counterfactual

The rule is settled as closed balance and was not up for selection. The counterfactual marks the pass on floating equity at every mark, with no exit leg, which is the arm the original engine used.

| Arm | Closed balance (the rule) | Intratrade equity | Delta | Discordant |
|---|---|---|---|---|
| Control (frozen rule E, floor-aware multiplier) | 35 (41.2%) | 36 (42.4%) | +1 starts | 1 toward equity / 0 away |
| S05 fixed 0.65%, both cells | 45 (52.9%) | 45 (52.9%) | +0 starts | 0 toward equity / 0 away |
| S06 60% daily-capacity reservation, both cells | 35 (41.2%) | 36 (42.4%) | +1 starts | 1 toward equity / 0 away |
| S08 phase 2 at 0.45%, both cells | 31 (36.5%) | 31 (36.5%) | +0 starts | 0 toward equity / 0 away |

On the control the rule is worth one start of 85, 1.2 points, and it moves no breach count. The reservation arm is the same one start, because it is the same run. Under the fixed-sizing arm and under S08 the trigger moves nothing at all. The reason is structural: the two triggers differ only by the exit leg, about $0.29 on gold and $1.09 on Nasdaq against a $32.50 risk unit, so a path has to land within a dollar or two of the target to flip. The closed-balance rule costs almost nothing here, and that is a cleaner statement of its worth than the 0.9 points the full-period record reported.

## 7. Uncertainty, and what this design cannot settle

- **85 paired starts, about 28 non-overlapping 60-day blocks.** The starts overlap by construction (21-day stagger, 60-day horizon), so the Wilson intervals on the levels are slightly narrow and the paired intervals are the honest ones. The preregistered power calculation assumed about 40 effective blocks; at 28 the minimum detectable effect at alpha 0.005 is nearer 12 points than 9.6.
- **At alpha 0.005 nothing here is confirmatory anyway.** S05's paired p of 0.006 is a screening result on a single look, and it fails the gate regardless. No slot is reported as an improvement.
- **Right-censoring.** The position stream stops at 2024-12-31, so attempts starting late in 2024 are censored: 0 of 85 in this grid, because the grid stops at 2024-11-01, but the censoring rule matters for the eventual-pass column and is applied identically to every arm.
- **Gold entry times are reconstructed at a documented 09:30 clock**, not observed. Nasdaq entry times are observed. This is the frozen package's own convention and is applied to every arm equally, but a gold path that depended on intraday timing could not be tested on this data.
- **Slippage is at zero**, as in the frozen baseline. The execution-realism audit is a separate piece of work; nothing here should be read as a slippage-adjusted result.
- **The trade-idea ceiling is not modelled.** Section 3.2 stands outside the simulator: if Appendix A is binding, every number here is conditional on an account that would have been terminated on 95% of paths.

## 8. Reproducibility

| File | What it is |
|---|---|
| `src/sim.py` | delivered engine plus the config switches, defaults identical to delivered |
| `src/sim_orig.py` | the delivered engine, kept beside it for the equivalence check |
| `equiv_test.py` | 85-attempt field-by-field comparison, prints EQUIVALENT or not |
| `prep_validation.py` | builds the validation position set from prep.py's own builders, 2026 leg omitted |
| `runner.py` | runs every arm on the shared grid; `--min-days 3` is the corrected rule |
| `analyze.py`, `report_tables.py` | paired inference, intervals, era consistency |
| `idea_ceiling.py` | the Appendix A exposure measurement |
| `results/val_attempts_md3.csv` | per-attempt results, corrected rule |
| `results/val_attempts.csv` | per-attempt results, delivered engine's first-touch booking |
| `results/val_logs_md3.pkl` | every entry with its cell, lots and dollar risk |

Code hashes are in `results/code_hashes.txt`. The frozen artifacts in `frozen/` were not touched.

