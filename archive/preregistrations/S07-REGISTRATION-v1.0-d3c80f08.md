# S07 — Registration: gold dollar-stop-risk eligibility

**Slot:** S07, plan section 6, 4D gold regime. Fixed hypothesis and fixed change; this registration adds only the operational detail the plan leaves to the run.
**Version:** 1.0, frozen at first hash.
**Written:** 15 December 2026, 04:26 EET, before any validation or holdout trade was read for this slot.
**Authority:** the owner's "run it" at 04:16 EET, 15 December 2026, relayed by main, extended at 04:23 to this slot.
**Status:** registered and hashed. **Not yet run.** The engine that produced the frozen baseline is not on this agent's filesystem and has been requested.

---

## 1. Hypothesis, as the plan states it

> "The gold stop-width expansion is a granularity problem, not a regime problem. Replacing any regime or volatility filter with a pure dollar-risk test on the minimum executable size keeps the strategy executable through wide-stop periods and raises completion."

## 2. The change, fixed before any look

Gold cells only (XAUUSD A2, A3, B1). The Nasdaq cell is untouched.

For each gold signal, at entry:

    R_min   = the dollar risk of one minimum executable size at that trade's stop
              (minimum executable size and contract specification taken from the engine,
              unchanged)
    I       = the intended dollar risk for that trade under the control configuration
              (nominal 0.65 percent of balance, times the engine's floor-aware multiplier m)

    if R_min > 1.5 × I:  skip the trade
    else:                take the minimum executable size

The threshold 1.5 is fixed here and is not tuned. No ATR, no volatility estimate and no regime label enters the decision: the only inputs are the trade's stop width, the account balance and the engine's own multiplier.

**What this changes relative to the control.** The control skips when the required size falls below half a minimum executable size and otherwise takes the sized position. The treatment replaces that boundary with the 1.5-times dollar-risk test and takes the minimum executable size whenever the test passes. On gold at $5,000 the two boundaries are different and the treatment is the tighter one wherever one minimum size risks more than 1.5 times the intended risk.

## 3. Control

The delivered engine, unmodified, at the frozen configuration: four cells, $5,000, nominal 0.65 percent per trade, floor-aware multiplier, skip when required size is below half a minimum lot, flatten at market with the exit leg charged, daily loss 5 percent, maximum loss 10 percent static, phase 1 +8 percent, phase 2 a fresh account at +5 percent.

**Corrected engine: `min_days = 3`.** The delivered engine as described to this agent books a pass at first touch with no minimum-trading-days term. The rules document requires three trading days on the 5 percent configuration. The control is therefore the engine with `min_days = 3`, and the treatment runs on the same engine with the same setting. The corrected control is 41.2 percent; the uncorrected figure is not used anywhere in this study.

The frozen 45.8 percent headline is not quoted as current in this study or in anything reported from it. It is overstated by roughly the same correction, about 2.3 points.

## 4. Data, split and grid

- **Validation window: 2020-01-01 to 2024-12-31.** Single look. No development-window trade enters the decision; no holdout trade is read at all.
- **Grid: 85 starts, every 21 calendar days, from 2020-01-03 to 2024-11-01.** Each start is a fresh $5,000 account run until both phases complete, breach, or the 60-day window ends.
- **Position stream cut at 2024-12-31 23:59.** No position entered on or before that cut is carried past it.
- **Eras, for the gate's two-of-three condition.** Three eras by start date, splitting the 85 starts into 29, 28 and 28: era 1 2020-01-03 to 2021-09-30, era 2 2021-10-01 to 2023-05-31, era 3 2023-06-01 to 2024-11-01.
- **Pairing.** Both arms run on the same start dates and the same underlying trade sequence. The paired difference is the test statistic.

## 5. Endpoints

Primary: both-phase completion within 60 calendar days, and breach rate. Reported for both arms on both gold aggregates (each cell separately and the three gold cells pooled), with the Nasdaq cell shown unchanged as a control that the change did not leak.

Also reported, and required: **the count of gold trades the rule actually changes.** If the 1.5 threshold binds on almost nothing, the slot is inert and that is the finding, stated as such.

## 6. The gate, verbatim from plan section 5

> "A slot is screened in if the point estimate is at least +5 points, the lower bound of a paired 90% interval is above zero, breach stays under 10%, the compliance audit is clean, and the effect is non-negative in at least two of the three eras."

All five conditions are required. Failing any one rejects the slot. A screened-in result is not a confirmed improvement and is not reported as one.

## 7. The attribution check, registered in advance

The hypothesis and the failure mode look identical in the pass-rate column: a rule that removes wide-stop trades for granularity reasons, and a rule that removes losing trades, both raise completion. This study therefore reports the decomposition before the headline, and the headline is reported only alongside it.

For the set of gold trades the rule changes from taken to skipped:

1. Their mean and median `net_R`, their win rate, and their share of the book's total loss.
2. Their dollar outcome under the control's sizing, which is where an oversizing effect shows up: if the rule works through granularity, the skipped trades carry dollar losses larger than their R would imply at the intended risk, because the minimum size overshot the budget on exactly those trades.
3. The same statistics for the gold trades the rule leaves taken.
4. The rule's decision inputs are outcome-independent by construction: only `risk_bp`, the balance and the multiplier enter. This is asserted and can be checked in the code; it is not evidence about the effect.

**Registered interpretation.** If the completion gain comes from trades whose dollar risk was above the intended budget because the minimum size overshot, the rule has done what it claims: removed a granularity artefact. If the skipped trades are simply the losers, at or below the intended dollar risk, the gain is an artefact of the threshold meeting the stop-width distribution, the hypothesis is not supported, and the slot is rejected even if the gate passes.

## 8. Not permitted under this registration

- No threshold other than 1.5. No second pass at 1.25 or 2.0.
- No change to the grid, the eras, the cut date or the pairing after the first look.
- No holdout read. S10 cannot follow: it requires two screened-in components and none has screened in.
- No reporting of a cell-level result as a portfolio result, or the reverse.

## 9. Hash

Recorded in `S07-REGISTRATION-v1.0.sha256` and in the message that transmits this file. Any edit invalidates the registration.
