# Hypothesis audit: the five objections, the repairs, and what survives

Audit of item 3 of the brief received 10 Dec 2026 02:39 (Telegram 87986350), incorporating the holdout-provenance sweep relayed by main at 02:41. Documentary work only: no backtest, no parameter optimisation, no inspection of the 2016-2025 window. Every specification quoted below is from `02_new_universe.md` as delivered; every correction is stated as a change with its reason.

---

## 1. Method, and the one thing that changed after the brief

Each of your five objections is treated as correct until the specification shows otherwise. Where the objection is right, the hypothesis is corrected and the correction is written out in full so it can be registered and hashed. Where a defect exists that the objection does not name, it is added. Where the hypothesis cannot be made adequate with the data on disk, it leaves the cycle and stays in the register marked underpowered.

The thing that changed is the window. The provenance sweep found that the 2016-2025 period was never untouched: 116 of 764 ledger rows report a statistic on it, 84 name it, 61 call it held out, 25 call it validation, and the promotion gate itself is defined on it in `systems/backlog_prereg.md`. I confirmed the "validation 2016" count independently at 25 and found 81 ledger rows whose note, family or decision names 2016. So RESERVED can now only mean "no further inspection from here", and the window-design question is no longer "which window is clean" but "which window, and how many prior looks must the correction carry".

That has a second consequence, which you named and which is the more important one. **The 13 hypotheses are structurally not blind.** They were generated from a record that is full of 2016-2025 outcomes on these same instruments. Where a hypothesis rests on the record disagreeing with the literature, the record's disagreement is itself a measurement on that window. That is a property of the set, not a defect to be corrected away, and it belongs in the register as a property of the set: every cell in this family carries `eval_window_prior_reads = 116` and a note that the hypothesis was generated from the window it will be evaluated on.

---

## 2. First finding: the 13 cells are 4 mechanisms

Before the individual objections, the structural point, because it changes how the count should be read.

| Mechanism | Cells | What is actually being tested |
|---|---|---|
| Uncovered equity parity | N101 | Whether a two-market equity return differential predicts the currency pair. |
| Risk appetite | N102, N103 | Whether US equity strength predicts high-beta currencies up and funding currencies down. This is one mechanism with two instruments, and the two cells are positively correlated because both are risk-on expressions. |
| Terms of trade | N104 | Whether the oil price predicts the CAD. |
| Commodity currency | N105 | Whether gold predicts the AUD. |

So 13 cells are 4 mechanisms, and N102 with N103 is one of them twice. A family of 13 cells that returns one passing cell in the risk-appetite mechanism has not found two things. The pass criteria in the earlier document already require the cells to be judged separately; what they did not require is that the *findings* be counted by mechanism. The register should carry `mechanism_id`, which is why the schema has that field.

---

## 3. N102: you are right, and the defect is worse than "weaker construction"

**As written:** AUDUSD, signal = SPX500 daily log return alone, "against a zero benchmark", same sign prediction as N101, entry 08:00 London t+1, one-session hold.

**Your objection:** no Australian equity leg, so this is not a differential and does not test uncovered equity parity.

**Verdict: correct.** Three distinct problems, in increasing order of seriousness.

1. **It is not a differential.** UEP compares the return on domestic equity with the return on foreign equity. Subtracting zero tests whether US equity returns predict AUDUSD. That is a different hypothesis.
2. **That different hypothesis already has a name, and it is in this family.** "US equity up, high-beta currency up" is the risk-appetite channel, which is exactly what N103 states. So N102 as written is not a weak version of N101; it is a second instrument of N103.
3. **The sign prediction is inherited rather than derived.** N101's sign comes from Hau and Rey, where the differential matters because it is the relative return that drives the hedging flow. Strip out the foreign leg and the same sign is being asserted for a channel that the cited paper does not address. That is the silent specification change the standing instruction forbids, and I made it.

**Repair, and the honest choice.** There are two coherent cells here and only one of them can be run.

- *Option A: obtain an Australian equity series.* ASX 200 daily closes are available publicly and would restore the differential. That is a new data dependency, and I have not added data to this programme without asking.
- *Option B: restate the cell honestly as risk appetite.* Instrument AUDUSD, signal = SPX500 daily return z-scored, mechanism `risk_appetite`, declared sign as the literature's risk-on prediction, and recorded as the second instrument of the mechanism N103 belongs to.

I take Option B, because it needs no new data and because the resulting cell is a real test of a real hypothesis. N102 therefore moves out of the UEP mechanism and into the risk-appetite one, and the UEP test is EURUSD only. The count of cells is unchanged at 13; the count of mechanisms falls from 5 in family N1 to 4.

If you want the UEP differential on AUD, that is Option A and it is a separate cell with a new data dependency, registered when the series exists.

---

## 4. N101: the GER40 proxy limits, named in full

**Your objection:** GER40 is a proxy, and its limits need stating.

**Verdict: correct, and there are five limits rather than one.** Three of them I had not stated, and two of those are severe enough to require a specification change rather than a caveat.

1. **Country coverage.** DAX is a German index, not a euro-area index. It excludes France, Italy, Spain and the Netherlands, which are a large share of euro-area equity and of euro-area cross-border flows. The "domestic" leg is therefore a German leg, and the theory's domestic market is the euro area.
2. **Constituent bias, which runs against the test.** DAX constituents earn a large majority of their revenue outside Germany. A weak euro raises their reported earnings, so the index itself responds to the exchange rate. That makes the signal partly a function of the variable being predicted, and it biases the measured relationship in an unpredictable direction rather than simply adding noise.
3. **Price index versus total return.** Both legs are price indices, so the dividend differential is absent. The dividend yield differential is part of the expected-return differential that UEP is about, and its omission is a real gap rather than a scaling detail.
4. **Synchronisation, which is the severe one.** As specified, the signal is computed "on the US cash close" but the German leg is the GER40 close at 16:30 London, which is 4.5 hours earlier. The differential therefore contains 4.5 hours of US price action that the German leg cannot contain, while the pair being predicted trades through that whole period. This is a mechanical correlation between signal and target, not a modelling imperfection. **It must be fixed.**
5. **Numeraire.** SPX is in USD and DAX in EUR. Comparing local-currency returns is the standard practice in this literature, but it means the test is of the local-currency differential, not of the common-currency one. That is a defensible choice and it must be stated rather than left implicit.

**Repair.** Two changes, both before any run, so both are legitimate amendments rather than adaptive tests (`result_seen_at_the_time` = false for each).

- **Both legs at 21:00 London.** The GER40 CFD trades to 22:00 CET, which is 21:00 London, so a synchronised pair is available on disk with no new data. Compute `d_t` from SPX at 21:00 London and GER40 at 21:00 London. This removes limit 4 entirely.
- **The entry moves to the signal close.** The specification entered at 08:00 London on day t+1, which is 11 hours after the signal was complete. That window does not test the stated hypothesis: part of the predicted move happens between 21:00 and 08:00 and is missed, and the measured return runs 08:00 to 08:00 while the signal is from 21:00. The corrected specification enters at the 21:00 London close on day t, the session in which the signal is formed, and exits at the 21:00 close on day t+1. One session, no gap, signal and holding period adjacent.

Two further corrections that fall out of the same read:

- **The stop is inert and should be removed.** R is defined as 0.5 x ATR20 and the stop as 2 x ATR20, so the stop sits 4R away on a one-session hold. A 4R move inside one session is close to unobservable in these pairs, so the stop almost never binds and contributes only a same-bar resolution question that the specification does not answer. Drop it. A one-session hold with no stop is a cleaner object and is what the theory describes.
- **The 20-day z-score is too short to be a scaling device.** A standard deviation estimated on 20 daily observations has a relative standard error near 16 percent, so the signal's scale is dominated by the volatility estimate rather than by the differential. Set it to 60 days, or drop the standardisation and use the raw differential, which is what the theory is written in. I recommend 60 days so that the signal is comparable across instruments.

Limits 1, 2, 3 and 5 remain after the repairs. They are stated on the cell, not corrected away, because none of them can be fixed with the data on disk. Limit 2 in particular means that a positive result here is consistent with the hedging-flow story and also with a mechanical index-versus-currency relationship, and the cell cannot separate them. That is the honest ceiling on what N101 can show.

---

## 5. N201 to N203: five ambiguities, and the rewritten specification

**Your objections:** the compression definition, the breakout range, the direction, the entry timestamp and the stop execution are all ambiguous.

**Verdict: correct on all five, plus a sixth I had not seen (the test is two-sided but the pass criterion is one-sided) and a seventh (R is defined differently from N101).**

### 5.1 The ambiguities, named

| # | As written | Why it cannot be run |
|---|---|---|
| 1 | "20-day high-low range percentile, computed on the prior 20 sessions, in the bottom quintile for at least five consecutive sessions" | A quintile of 20 observations is 4 observations, and the trailing window contains the very sessions being tested, so the threshold moves with the state it is measuring. Five consecutive sessions each in the bottom 4 of their own trailing 20 is close to degenerate: it defines an unusually quiet *run*, and how unusual is unknown because the threshold is endogenous. |
| 2 | "the 5-day range" | The five days are the five compressed sessions, but the range is not defined as their max high and min low. It could be the range of the last of them, or the sum of their ranges. |
| 3 | "in either direction" | The direction is not predicted, so the cell is two-sided, while the pass criterion is a one-sided t. The two are inconsistent and the effective number of opportunities is double what a one-sided test assumes. |
| 4 | "first 60-minute close beyond the range" | 60-minute bars aligned to which clock, and does the breakout count outside the main session? The overnight spread is not the spread the cost model uses. And the entry is not stated as the close of that bar or the open of the next. |
| 5 | "Exit: 5 sessions or 2R, whichever first. Stop: 2 x ATR20" | R is not defined in N201. In N101, R = 0.5 x ATR20, so 2R = 1 x ATR20, which is *inside* the 2 x ATR20 stop, so the target is hit before the stop by construction. If instead R means the stop distance, 2R = 4 x ATR20 and the target almost never binds. The two readings give different strategies. Nothing says which of stop and target wins when one bar contains both. |
| 6 | Pass criterion | One-sided t on a two-sided signal. |
| 7 | R definition | Inconsistent with N101. |

### 5.2 The rewritten specification

Stated once, for all three instruments, with the instrument-specific fields called out. This is what should be hashed and registered.

- **Sessions.** FX (EURUSD, GBPUSD, USDJPY): London 00:00 to 24:00, server clock, no break. NAS100: 14:30 to 21:00 London (US cash). Gold: 01:00 to 23:00 London.
- **Daily range.** `R_t = H_t - L_t` on the session defined above, using the panel's own session boundaries.
- **Compression state.** `R_t` at or below the 20th percentile of the 250 sessions ending at `t-1`, excluding `t`, and the same condition true for each of the four sessions before `t`. Five consecutive sessions, threshold estimated on 250 prior sessions, never on the tested window. This replaces the 20-day trailing window.
- **Breakout range.** `B_hi = max(H)` and `B_lo = min(L)` over the same five compressed sessions, on the session bars.
- **Direction.** Declared by the first 60-minute bar, on the instrument's session clock, whose close is outside `[B_lo, B_hi]`. Long above `B_hi`, short below `B_lo`. The test is two-sided and the pass criterion is a two-sided t at the same level. One signal per compression episode; the episode ends when a breakout occurs or when `R_t` exits the bottom quintile, whichever comes first, and no new episode can start for five sessions.
- **Entry timestamp and price.** At the close of that 60-minute bar, filled at the open of the next 1-minute bar, with the measured spread at that minute plus commission. Breakouts that first occur outside the session are not traded, and this is recorded as an excluded observation rather than silently dropped.
- **Risk unit.** `1R = 2 x ATR20` of the daily series at the signal session. Stop at `1R` from the entry fill, so the stop and R are the same distance. Target at `2R`. This makes the target twice the stop and removes the N101 inconsistency.
- **Same-bar resolution.** If one 1-minute bar contains both the stop and the target, the stop is assumed to have been hit first. Conservative, and fixed before the run.
- **Gap handling.** If the bar opens beyond the stop, the fill is at the bar open, not the stop price.
- **Exit.** First of: target, stop, or the close of the fifth session after entry.
- **Cost.** Measured spread at the fill minute plus 0.6 pip commission for FX; 1 index point for NAS100 and 0.2883 per oz for gold, both flagged by T545 as upper bounds, so a failure here is a failure by more than the printed number.

### 5.3 Power: these cells are removed

Even with the specification repaired, the frequency is the problem. A five-session compression run followed by a breakout inside the session occurs on the order of 15 to 25 times a year per instrument. Over a three-year evaluation window that is 45 to 75 events per cell. At the closed-family threshold of 2.394 an edge ratio of 0.37 would be needed, and at the window-corrected threshold of 3.35 an edge ratio of 0.42. The best measured breakout edge ratio anywhere in this record is about 0.05 (the ORB grid's surviving cells sit near t 2.0 to 2.6 on 3,000 or more trades). The gap is a factor of seven, not a factor of two.

**N201, N202 and N203 are removed from this cycle.** They stay in the register as `considered_underpowered`, with the specification above attached, so that they can be run if a longer panel or a pooled multi-instrument design makes them viable. Pooling is not a rescue: pooling correlated instruments to raise n while the effect is instrument-specific is the same error as N401, addressed below.

---

## 6. N301 and N302: same problem, smaller

Both are retained as specifications and removed from the cycle for the same reason.

- **N301 (deceleration fade):** five consecutive higher closes with the last two ranges each under 60 percent of the first, on EURUSD and USDJPY. About 15 to 20 signals a year per instrument, so 45 to 60 in a three-year window, needing an edge ratio of 0.41 at the corrected threshold.
- **N302 (acceleration continuation):** second difference of the daily close above its 250-day 90th percentile on NDX100. About 25 a year, needing 0.37.

One structural note that applies to both, and that the earlier document understated. Each carries a **required distinctness check** against T704, which means each cell is two tests: the mechanism and the check. Under the counting rule in the register schema both enter the count, so N301 and N302 are four tests, not two. A cell that needs a second test to establish that it is a different thing from an earlier cell is already evidence that the family was not independent of what came before.

Both removed, both registered as `considered_underpowered`.

---

## 7. N401: the effective sample size is the whole objection

**Your objection:** the effective sample size and the pooling are wrong.

**Verdict: correct, and the cell cannot be rescued.**

**As written:** twelve costed pairs pooled into one cell; monthly estimate of VR(5); trade in the direction of mean reversion when VR is below 1 by more than its own sampling band, continuation when above; rebalance monthly.

Three defects.

1. **The pooling is the error, not a convenience.** Twelve pairs over three years is 432 pair-months. Those are not 432 observations. The pairs share a dollar leg, so their returns are correlated in the same months. The VR estimate for each pair is computed from about 21 daily observations, so its own sampling error is large: for VR(5) on 21 observations the standard error is on the order of 0.3. A rule that trades when VR deviates "by more than its sampling band" is therefore trading mostly on the estimation noise of a short window.
2. **The dependence between consecutive months is high.** A 21-day month contains four non-overlapping 5-day blocks, and the VR is a ratio of variances estimated on the same 21 days, so consecutive monthly estimates are far from independent. The number of genuinely independent units is closer to 12 pairs times 7 independent five-day blocks per quarter-year, which is about 84 over three years.
3. **The holding period does not match the signal horizon.** VR(5) is informative about a five-day horizon. The cell rebalances monthly, so it holds for four times the horizon at which the signal has content. If the effect exists it has decayed by the time the position is held, and if it does not the position is a monthly bet on noise.

**Power.** With `n_eff` around 84 the required edge ratio is 0.34 at the closed-family threshold and 0.34 at the corrected one, against a monthly-rebalanced panel where the best measured edge ratio in the record is 0.14. **Removed from the cycle**, registered as `considered_underpowered`, with the note that pooling correlated pairs is not a route to power and that a five-day signal needs a five-day holding period.

If this mechanism is ever revisited, the version that could work is a single pair at a five-day horizon with non-overlapping windows, which is a different cell and a different count.

---

## 8. N402: two look-ahead paths and a contradiction in the timing

**Your objection:** look-ahead in the rolling autocorrelation and in the weekly execution.

**Verdict: correct on both, and the specification contradicts itself.**

**As written:** 60-day rolling first-order autocorrelation of daily returns; long when it turns positive, short when it turns negative; rebalance weekly; stop 2 x ATR20; exit on the sign change.

1. **Contradiction.** "Rebalance weekly" and "exit on the sign change" cannot both hold. If the exit is on the sign change then the position changes whenever the sign changes, which is not weekly. If the rebalance is weekly then the exit is weekly and the sign change is observed at the weekly grid. The earlier text describes both, and the two give different strategies.
2. **Look-ahead in the signal.** A 60-day autocorrelation computed on returns ending at day `t` and traded at day `t`'s close is contemporaneous: the last return in the window is the return the trade is about to take. It must end at the last completed session before the decision.
3. **Data-dependent timing.** "When it turns positive" makes the trade date a function of the series. With a noisy sign that flips often, the choice of which day counts as the turn is a free parameter with a large effect, and it is chosen after seeing the series.
4. **The signal is mostly noise.** The sampling error of a first-order autocorrelation on 60 daily observations is about 1/sqrt(60) = 0.13. Daily FX autocorrelations are of order 0.00 to 0.05. The estimated sign is therefore close to a coin flip on the estimation error alone, and the cell is a test of whether coin flips predict FX.

**Repair, for the register.** Signal computed on the 60 daily returns ending at the last completed session before a fixed weekly grid point (Friday 21:00 London). Sign read only at that grid. Entry at the first 1-minute bar of the next London session. Exit at the next grid point where the sign has flipped, or at a maximum hold of four weeks. Stop 1R = 2 x ATR20 with the same-bar rule as N201. No intra-week action of any kind.

**Power.** Six majors on a weekly grid give 156 decisions a year pooled, but the weeks are common across pairs, so `n_eff` is near 156 over three years and 520 over ten. The required edge ratio is 0.25 at the corrected three-year threshold and 0.15 at the ten-year one, against a signal that is a coin flip by construction. **Removed from the cycle**, registered as `considered_underpowered`.

---

## 9. N501: one defect your objection list does not cover

N501 (daily direction, hourly pullback entry) was not in your five objections, and it has a look-ahead of its own that should be fixed before it is registered.

**As written:** exit "at the daily close on the day the daily direction flips". The direction flips because of that day's close, so the exit is at the same close that produced the signal. That is the same contemporaneous-timestamp defect as N402's signal.

**Repair:** exit at the first 1-minute bar of the next London session after the flip, or hold to the following daily close. I recommend the next session open, because it is the same rule as the entry and keeps the two symmetrical.

The other two fields are fine as written: the entry is a pullback to the 20-period 60-minute mean after the direction is set, which is defined on completed bars, and the stop at 1.5 x ATR60 is a real stop with a defined reference.

**Power.** Four pairs, roughly 100 to 120 entries a year pooled, so 360 over three years and 1,200 over ten. Required edge ratio 0.17 at the corrected three-year threshold and 0.097 at the ten-year one. This is the one marginal cell: viable only on the ten-year window.

---

## 10. The power table, on both window designs

Two designs, because the window decision is yours and the answer differs.

- **Design A, holdout preserved in the only sense left:** evaluate on 2013-2015. This window is not clean either: 61 ledger rows used a training window of 2005-2014 or 2005-2015, which contains 2013-2015, so the gate and the ORB cut were fitted inside it. Counting those prior looks, the family is 6 cells plus 61 prior looks, M = 67, threshold **t = 3.176**.
- **Design B, ten-year window:** evaluate on 2016-2025, with the 116 prior reads on that window in the family. M = 6 + 116 = 122, threshold **t = 3.346**.

The bars the table compares against: closed family alone 2.394, Design A 3.176, Design B 3.346, historical 4.3283.

| Cell | n, Design A | Edge ratio needed, A | n, Design B | Edge ratio needed, B | Best plausible edge ratio | Verdict |
|---|---|---|---|---|---|---|
| N101 EURUSD | 750 | 0.116 | 2,500 | 0.067 | 0.09 to 0.14 | **Borderline on A, viable on B** |
| N102 AUDUSD (risk appetite) | 750 | 0.116 | 2,500 | 0.067 | 0.09 to 0.14 | **Borderline on A, viable on B** |
| N103 USDJPY (risk appetite) | 750 | 0.116 | 2,500 | 0.067 | 0.09 to 0.14 | **Borderline on A, viable on B** |
| N104 USDCAD (oil) | 750 | 0.116 | 2,500 | 0.067 | 0.09 to 0.14 | **Borderline on A, viable on B** |
| N105 AUDUSD (gold) | 750 | 0.116 | 2,500 | 0.067 | 0.09 to 0.14 | **Borderline on A, viable on B** |
| N201 EURUSD (compression) | 75 | 0.367 | 250 | 0.212 | about 0.05 | **Removed** |
| N202 NAS100 | 75 | 0.367 | 250 | 0.212 | about 0.05 | **Removed** |
| N203 gold | 75 | 0.367 | 250 | 0.212 | about 0.05 | **Removed** |
| N301 EURUSD, USDJPY | 60 | 0.410 | 200 | 0.237 | about 0.05 | **Removed** |
| N302 NDX100 | 75 | 0.367 | 250 | 0.212 | about 0.05 | **Removed** |
| N401 pooled 12 pairs | 86 | 0.342 | 288 | 0.197 | 0.14 | **Removed** |
| N402 pooled 6 majors | 156 | 0.254 | 520 | 0.147 | 0.05 to 0.14 | **Removed** |
| N501 four pairs | 360 | 0.167 | 1,200 | 0.097 | 0.09 to 0.14 | **Removed on A, marginal on B** |

Two things the table makes visible that the earlier document did not.

**The removed set is design-independent.** N201, N202, N203, N301, N302, N401 and N402 fail on both windows and fail by a wide margin, so the removal does not depend on the window decision at all. That is the part of this audit that needs no further authorisation.

**Design B is better powered despite a larger correction.** The ten-year window needs an edge ratio of 0.067 for the daily cells against 0.116 on the three-year window, because n grows by a factor of 3.3 while the correction grows from 67 to 122. The extra window buys more than its own contamination costs. That is the argument for Design B, and it is an argument about power only. It says nothing about whether the resulting verdict is out of sample, because it is not.

---

## 11. The reconciled count

Your brief asks for the stated 13 to be reconciled against the exclusion of N4. Here is the full reconciliation, including the inconsistency you spotted.

| Statement | Cells | Where it comes from |
|---|---|---|
| Stated in `02_new_universe.md` headline | 13 | N101 to N105, N201 to N203, N301 to N302, N401 to N402, N501 |
| Cells the same document already said could not clear the bar | 2 | N401 and N402, section 7 of that document, which says N4 "cannot clear" the bar. The headline and section 7 contradicted each other. **Your reading is correct.** |
| Mechanisms behind the 13 cells | 4 | Section 2 above; N102 and N103 are one mechanism |
| Removed by this audit, underpowered | 7 | N201, N202, N203, N301, N302, N401, N402 |
| Retained, Design A | 5 viable, 1 marginal | N101 to N105 borderline; N501 below threshold |
| Retained, Design B | 6 | N101 to N105 viable, N501 marginal |
| Blocked, not counted | 1 | N601, no event calendar |
| Closed family size for the register | 6 | M_max = 6 for the retained set, threshold 2.394 before window correction, 3.346 with Design B |

So the honest sequence is 13 proposed, 11 that could in principle clear a bar, 6 that survive a power test, 4 mechanisms, and at most 2 findings if everything passes, because five of the six cells are two mechanisms.

The seven removed cells are registered with status `abandoned_unrun` and a note `considered_underpowered`, with the full specification attached and the numbers above. They are not deleted and they do not enter the count, which is the rule the schema sets out: a cell that never produced a statistic is not a test, and a cell that is retained as a record of a decision is not one either.

---

## 12. Execution order, if the cycle is authorised

1. **N101 first.** It is the cleanest cell in the set: two equity markets, a published sign, a synchronised pair of closes, and a mechanism that is not shared with any other cell. If it fails, the UEP mechanism is closed and the literature note's claim is not supported on this data.
2. **N102 and N103 together.** They are one mechanism with two instruments and opposite USD legs. They should be run as a pair and read together, because a result in one and not the other is informative about the mechanism, not about the instrument.
3. **N104.** An independent signal (oil) on a different pair (USDCAD), with a short training window that is recorded on the row.
4. **N105.** Independent signal (gold) on AUDUSD, which shares its instrument with N102. Run it after N102 so that the shared instrument is read once.
5. **N501 last.** It is the marginal cell and it needs the exit-timestamp fix. It should be run only if the first four leave the family's error budget unspent, which under a closed family it does not: the budget is fixed at 0.05 regardless of how many cells run. So N501 runs in the family or not at all, and my recommendation is that it runs, on the ten-year window, as the sixth cell.

The three re-tests (R901 to R903) are separate. They re-examine cells that were already examined, so they do not consume new information in the window, and their verdicts are corrections rather than out-of-sample confirmations. They should be run before the new cells, because a corrected ORB engine may change what the ORB family's edge ratio actually is, and that number is the benchmark the compression cells are judged against.

---

## 13. Appendix: provenance of the 2016-2025 window, from the record

This answers the first question of your item 4 from the ledger, and it is the input to section 10. The decision to freeze or use the window is yours; this is what the record shows.

| Finding | Evidence |
|---|---|
| The window was the programme's validation set throughout | 116 of 764 ledger rows report a statistic on 2016-2025; 84 name the window; 61 describe it as held out; 25 as "validation 2016". My own count of ledger rows whose note, family or decision names 2016 is 81, and of those naming "validation 2016", 25, which agrees. |
| The promotion gate is defined on it | `systems/backlog_prereg.md`: the gate is a held-out mean above +0.0678R after cost on 2016-2025. |
| The predecessor did the same | Walk-forward out-of-sample on the same window. |
| It was read repeatedly, not once | T515 onward for the book, T528 for the parameter screen, T557 for the cut comparison, T646 for the ordinary-day audit, T722 for the rank form, T733, T746 and T749 for the three-window verdicts, T754 to T759 for RSI(2), T760 to T763 for the reopened gate. |
| The alternative window is not clean either | No ledger row names 2013-2015, and 61 rows used a training window of 2005-2014 or 2005-2015, which contains it. The gate and the 0.9074 cut were fitted inside 2013-2015. |
| There is no untouched window on disk | 2005-2012 was training for the early families, 2013-2015 was training for the later ones, and 2016-2025 was validation read at least 116 times. |

**What follows for the family.** Any 2016-2025 claim from this programme is a re-read of a spent window. That does not make it worthless: a re-read that carries the prior looks in its correction is a real statement about whether an effect survives a correction for having been looked for. What it cannot be is a confirmation, and it must never be described as out-of-sample.

**What follows for RESERVED.** If RESERVED means "no further inspection", the cycle has no evaluation window with adequate power and the honest output of this audit is that nothing in the 13 is runnable. If RESERVED means "no inspection that is not counted", Design B is available and the count is 122. Both are defensible; they are different programmes and the register needs to know which one it is recording.

**One point that is not mine to decide but is worth naming.** The 116 prior reads are on the same instruments the new cells use. If the new cells pass, the most likely reason is not that the mechanism is real but that the instrument and the window have already been selected for producing exactly this kind of statistic. That is what the correction prices, and it is why the correction has to include the reads and not only the cells.
