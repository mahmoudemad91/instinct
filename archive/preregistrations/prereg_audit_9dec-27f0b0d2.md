# Pre-registration audit of the cross-market transmission proposal

**Subject:** `next_direction_9dec.md`, Part 4, the recommended research cycle.
**Date:** 9 December 2026.
**Status:** audit only. No backtest run, no dataset touched, no pre-registration filed, no threshold searched, no rejected candidate reopened. The 4.3 bar is unchanged in everything that follows.

Tags used throughout: **[M]** mathematical error, **[W]** methodological weakness, **[S]** missing specification, **[D]** genuine limitation of the available data.

---

## 1. Verdict

**Revise, and the revision changes the estimand. Do not approve as written, and do not run the design as written.**

The single number that decides this: the proposal's justification for 2,000 observations assumes those observations are independent draws. They are not, and the design's own structure is what makes them dependent. Corrected for the dependence the design creates, the same ten-year holdout supports a test that needs a per-trade edge ratio of **0.17 to 0.24**, not the 0.096 the proposal assumes. The largest per-trade edge ratio this project has ever measured on held-out data is **0.136** (T726, EURUSD, n 236, t 2.10). So the design as written needs an effect between 1.3 and 1.8 times larger than the best one in 759 rows, or roughly **29 years of index history** at the event frequency it chose. The store holds 15 years, of which 10 are the holdout.

That is not a reason to abandon the mechanism. It is a reason to stop testing it through a threshold. The same data, estimated as a slope over every day rather than a mean over threshold days, supplies about **seven times** the independent information and needs a per-unit ratio of **0.051 to 0.075**. That version can reach the bar on the history that exists. It also tests a different claim, which is why it needs his agreement rather than my substitution.

Three further findings rank above the arithmetic in consequence:

- **The declared sign map is wrong on one leg** (F1). It is long USDCHF's mirror image. Fixed, the basket becomes dollar-neutral, which is strictly better for identification. Fixed silently later, it would look like fitting.
- **The cost model is sound and is not the binding constraint.** Round turn is 0.013 to 0.021 R, against a 0.10 R screen. The proposal argued the cost case at length and it holds. What does not hold is the power case, and the proposal treated power as settled.
- **The document's own priority statement is correct and the audit confirms it.** The cable `prior_R` retest comes first, and the case for that ordering is now stronger, not weaker.

---

## 2. What this audit could and could not measure

I audited the proposal against the ledger and the method notes. I did not open price data, because opening it would begin the test.

That means several numbers the brief asks for are **not measurable from where I sit** and are marked so. The dependence parameters (the correlation of the four signed legs on a shared signal date, the autocorrelation of the event-day return series, the SPX500 and NDX100 event overlap) all require the panels. What I can do, and have done, is express every one of them as a function and show that the conclusion does not depend on where in the plausible range they land. The worst case and the best case both fail the design as written.

The counts that follow from the calendar and the threshold are arithmetic and are labelled as such. They are the numbers the proposal should have used and did not.

---

## 3. Question 1. Sample size and independence

### 3.1 The counts, and where 2,700 came from

The proposal's arithmetic: 2 signals (SPX500, NDX100) times 4 pairs times the number of event days. At a 1.5 standard deviation threshold on a roughly normal daily return, the two-sided firing rate is 0.1336, so a 2,514-day holdout produces **336 event days** per signal and **2,688 rows** across eight cells. That is the 2,700.

| Quantity | Value | Status |
| --- | --- | --- |
| Weekdays, 2016-01-01 to 2025-12-31 | 2,609 | arithmetic |
| Less about 9.5 US market holidays a year | 2,514 | arithmetic, approximate |
| Event days per signal at 1.5 sd, two-sided | 336 | arithmetic on a normal approximation |
| Rows, 2 signals x 4 pairs x 336 | 2,688 | arithmetic |
| **Unique signal dates, one signal** | **336** | arithmetic |
| Unique signal dates, union of both signals | 336 to 420 | **needs measurement** |
| Unique FX trade dates per pair | about 330 | needs measurement, year-end and holiday effects |
| Observations per pair per signal | 336 | arithmetic |
| SPX500 and NDX100 event overlap | unmeasured, expected high | **needs measurement** |
| Correlation of the eight cell return series | 2 of 6 pairs unmeasured in the record | **needs measurement** |

Two things follow immediately from the table.

The **unique FX trade dates are about 336, not 2,688**. The pairs share the calendar. On any given event date the four pairs are four measurements of the same event, and the two signals are two measurements of nearly the same event.

The record already contains a partial answer on the pair correlation. T713 measured mean pairwise daily correlation across six pairs at **0.05, range 0.00 to 0.15**, with EURUSD against AUDUSD at 0.11. That is on daily R series over a different pair set and window, so it is a guide and not the number. The number that matters is the correlation of the four legs **after the declared signs are applied**, because it is the signed correlation that governs how much independent information the four legs carry. The proposal never computed it.

### 3.2 The dependence the design creates

Four sources, all structural rather than accidental.

**Near-duplicate signals.** SPX500 and NDX100 daily returns are close substitutes, and both are standardised by their own trailing volatility, so their event sets largely coincide. The second signal adds whatever the overlap is not. Until the overlap is measured, the honest reading is that the design has **one signal**, not two, and the eight cells are four cells counted twice.

**Shared dates.** All four pairs trade the same event date. Whatever happens to the dollar that day moves all four.

**Shared sign structure.** The declared map puts every leg on the same risk-on side. Whether that raises or lowers the signed correlation depends on the pair correlation matrix, and on the current map it is partly self-cancelling, which is the defect in F1.

**Serial dependence of the event set.** A trailing 20-day standard deviation threshold fires in runs. Volatility clusters, so event days arrive in episodes rather than as isolated draws, and the returns on consecutive event days are positively autocorrelated. This is the dependence the proposal does not mention at all and it is the largest of the four.

### 3.3 Effective sample size

Two standard results. For m observations per cluster with average intra-cluster correlation rho, the effective count is N/(1+(m-1)rho). For a series with first-order autocorrelation phi, the variance of the mean inflates by (1+phi)/(1-phi).

With the duplicate signal collapsed (m = 4 legs per date, N = 1,344):

| Signed leg correlation rho | Effective n before serial adjustment | After phi = 0.2 | After phi = 0.3 |
| --- | --- | --- | --- |
| 0.0 | 1,344 | 896 | 724 |
| 0.1 | 1,034 | 689 | 557 |
| 0.2 | 840 | 560 | 452 |
| 0.3 | 707 | 472 | 381 |
| 0.4 | 611 | 407 | 329 |
| 0.5 | 538 | 358 | 289 |

**The independent-information content of this holdout is somewhere between about 290 and about 900 units, not 2,000 and not 2,688.** The middle of the plausible range, rho = 0.2 to 0.3 and phi = 0.3, is 380 to 560.

### 3.4 Corrected power

The bar is a one-sided t of 4.3, so the required per-trade edge ratio is 4.3 / sqrt(n_eff).

| Effective n | Required edge ratio | Multiple of the proposal's 0.096 | Multiple of the record's best (0.136) |
| --- | --- | --- | --- |
| 2,000 (proposal's assumption) | 0.096 | 1.00 | 0.71 |
| 896 | 0.144 | 1.50 | 1.06 |
| 689 | 0.164 | 1.71 | 1.21 |
| 560 | 0.182 | 1.89 | 1.34 |
| 452 | 0.202 | 2.11 | 1.49 |
| 381 | 0.220 | 2.29 | 1.62 |
| 289 | 0.253 | 2.64 | 1.86 |

At the record's best-ever ratio of 0.136, the required count is 1,000 independent units. At 34 independent event units a year (336 dates over ten years), that is **29 years of index history**. The index panel begins 2010-11, so 15 years exist and 10 are the holdout. **The holdout cannot support the inference as designed.**

In price terms, with a 60-pip daily standard deviation, the required conditional response is **9 to 15 pips, or 8 to 14 basis points, per 1.5 standard deviation index event.** Nothing in the record measures a conditional cross-asset response anywhere near that on a one-day lag, and no row in the ledger has ever produced a per-trade ratio above 0.136.

### 3.5 The threshold is not where power lives

A natural objection: use a lower threshold, get more events. This does not work, and it is worth showing because it also disposes of the threshold as a parameter-search risk.

For a linear transmission effect, total information scales with the number of events times the squared conditional mean per event, which is P(|z| >= c) times c squared:

| Threshold c | Firing rate | Events in 2,514 days | P times c squared |
| --- | --- | --- | --- |
| 0.8 | 0.424 | 1,065 | 0.271 |
| 1.0 | 0.317 | 798 | 0.317 |
| 1.2 | 0.230 | 579 | 0.331 |
| 1.5 | 0.134 | 336 | 0.301 |
| 2.0 | 0.046 | 114 | 0.182 |
| 2.5 | 0.012 | 31 | 0.078 |

The index is flat between 1.0 and 1.5 and peaks near 1.2. Moving the threshold from 1.5 to the optimum buys about 10 percent in the squared t, which is 5 percent in t. **No threshold choice rescues an underpowered design**, so the 1.5 is not load-bearing for the test. It is load-bearing only for the challenge arithmetic, where the trade count matters.

### 3.6 Is pair-month clustering sufficient

No. This is the clearest of the statistical answers.

Pair-month clustering controls for correlation within a pair across a month. It does **not** control for the correlation between the four pairs on the same date, which is the dominant dependence here, because the four pairs share the signal realisation and the dollar shock. Nor does it control for the two signals firing on the same date, nor for the serial dependence of the event set.

The registered inference must be **two-way clustered by calendar date and by pair-month**. Cameron-Gelbach-Miller. With about 336 date clusters and about 480 pair-month clusters, the date dimension is the binding one and the degrees of freedom must be taken from it. The proposal specifies pair-month only, which is the T731 and T733 machinery, and that machinery was built for a six-pair book where the pairs genuinely are near-independent (T713: 0.05). It is the wrong instrument for a design where four pairs share one signal.

A diagnostic that must be reported: the ratio of the two-way clustered standard error to the pair-month-only standard error. T731 reported such a ratio for its own case (1.01). If the ratio here is not close to 1, that single number is the proof that pair-month clustering was insufficient.

### 3.7 The one version that can reach the bar

Drop the threshold as the primary. Estimate the relation on every day instead of 336 days:

`y(p,t+1) = a(p) + b(p)*r_idx(t) + c(p)*r(p,t) + d(p)*v(p,t) + theta*s(p)*z_idx(t) + e`

One parameter is tested, theta, common across pairs, with the signs s(p) declared in advance. Rows: 2,514 days times 4 pairs, with two-way clustering. The independent units become the **dates**, not the events:

| Signed leg correlation rho | phi = 0.05 | phi = 0.10 | Required ratio | Basis points per 1 sd at a 60bp sd |
| --- | --- | --- | --- | --- |
| 0.1 | 6,999 | 6,329 | 0.051 to 0.054 | 3.1 to 3.2 |
| 0.2 | 5,686 | 5,142 | 0.057 to 0.060 | 3.4 to 3.6 |
| 0.3 | 4,789 | 4,330 | 0.062 to 0.065 | 3.7 to 3.9 |
| 0.5 | 3,639 | 3,291 | 0.071 to 0.075 | 4.3 to 4.5 |

**Required effect: 3.1 to 4.5 basis points per standard deviation of the index move.** That is a plausible magnitude for a cross-asset spillover and it is roughly a third of what the threshold design needs.

It is also a different hypothesis. The event version asks whether a large move predicts a signed move on the following day. The slope version asks whether the relation is linear in the size of the move across all days. A market could satisfy one and not the other. **That is a decision for him, not a substitution I can make.**

---

## 4. Question 2. Is the hypothesis identified

### 4.1 The sign map has an error, and it matters

The proposal declares: risk-on means the index rose by at least 1.5 standard deviations, and the response is long AUDUSD, long EURUSD, long USDJPY, short USDCHF.

Risk-on means the funding currencies weaken. CHF is a funding currency. CHF weakening means **USDCHF rises**. The risk-on position in USDCHF is **long**, not short. As declared, the fourth leg is a long-CHF position, which is the risk-off direction.

This is a mathematical error in the frozen object, and it is the most consequential finding in this audit for a specific reason: the sign map is the one thing that must be fixed before the data is touched, and it is wrong. Run as written, one of four legs is inverted, which reduces the expected signal by roughly a quarter and makes a positive result harder. Fix it after seeing a result and the fix looks like fitting, which is exactly what the design was built to avoid.

The corrected map is also better for identification. Dollar loadings, with EURUSD long meaning short dollar: short USD, short USD, long USD, long USD. **Net zero.** The corrected basket is dollar-neutral, so it isolates a risk-appetite factor rather than a dollar-direction bet. The map as written carries a net short-dollar tilt of two legs out of four, which the proposal never disclosed and which would have made the test partly a dollar call.

**This one finding is worth the audit on its own.**

### 4.2 The frozen benchmark

The proposal states that H1 must survive the pair's own recent return, its drift and its volatility state, and then specifies no procedure. The frozen specification below does that with one tested parameter and no coefficient fitted on anything but the data it is estimated on.

Definitions, all fixed before the run:

- y(p,t+1): log return of pair p from 17:00 New York on day t to 17:00 New York on day t+1. The window starts one hour **after** the index cash close, so the immediate repricing is outside it.
- r_idx(t): index log return from the 16:00 New York close on t-1 to the 16:00 New York close on t.
- z_idx(t) = r_idx(t) / sd20(r_idx), the twenty returns ending at t.
- r(p,t): the pair's own return over the same 24-hour window that ends at the entry timestamp, so it is aligned with the dependent variable.
- v(p,t) = log(sd20(r(p)) / median250(sd20(r(p)))), the volatility state as a ratio to its own recent norm, not a raw level.
- s(p): the declared sign, corrected per 4.1.

What each term does to the five confounds the brief lists:

| Confound | Control |
| --- | --- |
| Ordinary USD exposure or equity beta | b(p)*r_idx(t) absorbs the same-day response. The 16:00 to 17:00 gap means the contemporaneous move is already in b(p) and cannot leak into y. |
| FX momentum or reversal | c(p)*r(p,t), the pair's own last 24 hours. |
| Volatility state | d(p)*v(p,t), plus the matched-volatility control in 6.3. |
| Contemporaneous correlation mislabelled as prediction | Structural: y begins at 17:00 New York, the signal is fixed at 16:00 New York. The two windows do not overlap. |
| A fitted sign map | s(p) is declared. theta is one parameter. No per-pair sign is estimated. |

**The 16:00 to 17:00 gap is the strongest part of the original design and it should be kept.** It is the reason the test is a prediction test rather than a correlation test, and it costs one hour of the effect.

What this specification still cannot separate, and the document must say so:

- **A delayed dollar factor.** If the index move predicts the dollar on the next day and the basket is not dollar-neutral, the test cannot tell transmission from a dollar forecast. The corrected sign map makes the basket dollar-neutral, which removes most of this. It does not remove it entirely, because the four legs are not equally volatile.
- **A common calendar effect.** Day-of-week and month-end effects that load on both the index and FX. Mitigation: the date-block permutation in 6.1 preserves the calendar structure of the FX side, and the event-date structure of the signal.
- **A nonlinearity that only exists above the threshold.** The full-sample slope in 3.7 would average it away. This is a genuine argument for the event version and it is the reason the estimand choice is his to make rather than mine.

---

## 5. Question 3. The clock and the entry

The proposal says one fixed entry hour and never names it. That is a specification gap of the first order, because the entry hour is the hypothesis: a transmission effect that is arbitraged inside the hour is invisible at a one-day lag, and an effect that only exists at one hour is a liquidity artifact.

**Exact timestamps, anchored to New York local time:**

| Event | Timestamp | Note |
| --- | --- | --- |
| Signal cutoff | 16:00 America/New_York, day t | the index cash close |
| Entry | 17:00 America/New_York, day t | one hour after the close |
| Exit | 17:00 America/New_York, day t+1 | 24-hour hold |
| Signal availability before entry | yes, by one hour | this is the identification |

**Why 17:00 New York and not another hour.** Two reasons, one structural and one from the record.

Structurally, the signal is a New York event, so the entry must be anchored in New York time. New York is a constant five hours behind London in both summer and winter, so a New York anchor maps to a **fixed London hour all year**. There is no DST drift in the spread hour. Anchoring in London or server time would move the fill hour twice a year, which is one of the six clock defects this project has already produced (T606, T609, T639, T691, T730).

On cost, 17:00 New York is the rollover hour and it is expensive. From the FundingPips server table in T638, tick-weighted mean EURUSD spread by London hour: 0.76 pips at 22:00 London, which is 17:00 New York, against 0.36 to 0.41 in the liquid London hours. T722 independently names the same figure, 0.76 to 1.39 pips at the rollover against a 0.225 daily mean. So the entry hour costs about twice the liquid-hour spread. Section 7 shows this is affordable. **The alternative, waiting for a cheaper hour, is a choice made on cost alone and would have to be declared before returns are read.** If he prefers it, 20:00 New York (01:00 London, 0.42 pips) is the first hour after the close within 1.2 times the liquid-hour floor.

**Holidays, missing sessions, DST, mismatched calendars:**

- **US index holiday**: no 16:00 close, so no signal. Event dates are drawn from US trading days only.
- **FX holiday or thin session**: FX trades 24/5 but year-end sessions are thin. Rule: if no quote exists within five minutes of the entry or exit timestamp, the observation is dropped and **counted in the pre-registration output**. Drops must be reported per pair, because the four pairs will not drop the same days and the "2,700 identical rows" claim is already false for this reason.
- **DST**: the entry is anchored in New York local time, so the London equivalent is constant. The **hold interval** is not: it is 23 or 25 hours across the two US DST changes each year, which affects about 20 event days in ten years. Rule: hold in UTC for exactly 24 hours from the entry timestamp, which keeps the interval fixed and lets the New York clock drift by one hour twice a year. Report both. Do not switch rules mid-sample.
- **Mismatched calendars**: the four pairs have four different holiday calendars. This is the reason the per-pair counts must be reported separately rather than pooled as one number.
- **Friday events**: a 24-hour hold from Friday 17:00 New York exits Saturday 17:00, when the market is closed. The proposal does not address this. Rule: Friday events are **included**, and the exit is the first quote after the 24-hour mark (Sunday 17:00 New York, the weekly open). Excluding them would be a filter chosen for a reason that could later look result-driven. The ex-Friday subsample is reported as a secondary statistic with no promotion power.

**The plus or minus two hour check.** The proposal leaves its status open. It cannot stay informal. Defined:

- It is a **diagnostic run**, not part of the primary. Two extra runs, entry at 15:00 and 19:00 New York, identical in every other respect.
- It is also a **rejection criterion with one binary condition** (R8 in section 12): reject if the effect has the opposite sign at **both** shifted hours. A single-hour effect that reverses on both sides is a liquidity artifact, and the record has the precedent.
- The primary hour is fixed in advance and is **never** selected from the three. Choosing the best of three hours would be a parameter search across 24 tests and would invalidate the count.

---

## 6. Question 4. The controls and their status

Three controls are mentioned across the document. None has a definition or a status. Here they are, with both.

### 6.1 Shuffled-signal control. **Formal rejection criterion (R5).**

As written in the proposal ("relabel the signal dates, rescan the identical eight cells") this is broken. Relabelling individual dates destroys the episode structure and the serial dependence the test must survive, and it does not preserve the shared structure across the eight cells.

Corrected construction:

1. Define an **episode** as a maximal run of consecutive event days. The event set is a set of episodes, not a set of independent dates.
2. Draw a random non-overlapping reassignment of episodes to slots in the holdout calendar, **without replacement**, preserving each episode's length and the total number of event days.
3. Re-run the identical cells with the identical entry hour, exit, cost, sizing and stop on the reassigned dates. All cells move together, so the shared structure is preserved.
4. 1,000 permutations. The real statistic is compared with the **99th percentile** of the permutation distribution of the pooled t.

The 99th percentile, not the 95th, because at the 95th the control would be a 5 percent false-rejection test that R1 already subsumes. With 1,000 draws the 99th percentile is estimated to within about a tenth of a standard deviation of the statistic, which is adequate.

What this control does **not** preserve: the volatility environment of the original dates. A shuffled date inherits another day's volatility. That is why 6.3 exists.

### 6.2 Same-session buy-and-hold benchmark. **Formal rejection criterion (R4).**

Definition: on the identical dates, the same pairs, the same entry and exit timestamps, no signal, the signed mean return in R units. This is the drift on those days.

Rule: **reject if the event-day signed mean minus the same-day buy-and-hold signed mean is not positive.** A binary sign condition, no new threshold, no bar lowered. Its purpose is the T542 failure: an index-linked effect that is a subset of the equity premium and carries nothing extra.

### 6.3 Matched-volatility random-sign control. **Formal rejection criterion (R6).**

Definition: the same dates, the same volatility bucket (terciles of trailing 20-day realised volatility, edges frozen from the training window), the same entry and exit timestamps, the same costs, the same position sizing, and a sign drawn at random with probability one half. 1,000 draws.

Rule: reject if the real pooled t is below the **95th percentile** of this distribution. Because the signs are random, the control has mean zero on the same dates in the same volatility states, which is the zero-mean null the method notes require (T655). It is the test that the sign map carries information rather than the volatility filter.

The proposal describes this control as "same days, same vol bucket, random sign" and stops. That is close to right. The missing parts are the draw count, the bucket definition, the frozen edges and the status.

### 6.4 The status rule, stated once

Each control is a **formal rejection criterion**, each with its own frozen rule, none of them able to promote a failed primary. **No control may be reinterpreted after the result.** If a control fires, the hypothesis is rejected even if R1 passed. That ordering must be in the pre-registration verbatim, because the failure mode this prevents is the one where a control result is explained away.

---

## 7. Question 5. The cost and execution model

### 7.1 The proposal over-charges one leg and under-specifies another

Part 4.2 charges "the measured spread at the actual fill hour on **both legs**". There is one traded leg. The index is a signal, not a position. Charging a round turn on the index overstates cost and, more importantly, muddles what is being tested. Only the FX round turn applies. (Part 2.1's argument about the index spread is a statement about why the effect might survive cost, and it is fine as that; it should not appear in the cost model.)

### 7.2 The cost table, in pips, basis points and R

Inputs and their provenance, which the audit must separate:

| Input | Value | Source and status |
| --- | --- | --- |
| EURUSD mean spread, 22:00 London (17:00 NY) | 0.76 pips | **measured**, T638, FundingPips server, tick-weighted |
| EURUSD mean spread, liquid London hours | 0.36 to 0.41 pips | **measured**, T638 |
| Commission | $5 per lot round turn | FundingPips terms; 0.5 pip on a USD-quoted pair, 0.5 bp of notional generally |
| Yen to EURUSD spread ratio | 2.59 | **measured**, T682, additive case (1.94 / 0.75 pips) |
| Cable to EURUSD spread ratio | 2.64 | **measured**, T682 |
| AUDUSD and USDCHF spreads | none | **not in the record** at any hour |
| EURUSD 2 ATR stop | about 99 pips | **implied by T724**: 0.825 pip round turn at 0.0083 R |
| USDJPY, AUDUSD, USDCHF 2 ATR stops | estimated | **needs measurement** |

The calculation, per cell:

| Pair | Round turn (pips) | In basis points | Stop (pips) | Stop (bp) | Cost / stop | Basis for the stop |
| --- | --- | --- | --- | --- | --- | --- |
| EURUSD | 1.26 | 1.15 | 99 | 90 | **0.013 R** | implied by T724 |
| USDJPY | 2.72 | 1.82 | 130 | 87 | **0.021 R** | estimated |
| AUDUSD | 1.45 | 2.23 | 100 | 154 | **0.014 R** | estimated, spread **unmeasured** |
| USDCHF | 1.65 | 2.06 | 100 | 125 | **0.017 R** | estimated, spread **unmeasured** |

**Cost is 0.013 to 0.021 R, against the proposal's own 0.10 R screen. It passes by a factor of five and is not the binding constraint.** The binding constraint is the power requirement in section 3, which needs a conditional response of 8 to 14 basis points per event against a 1.2 to 2.1 basis point cost. Cost is 9 to 26 percent of the required edge. The proposal spent its strongest paragraphs on the case that does not need defending.

### 7.3 Two flaws in the cost estimator

**Tick-weighted mean is the wrong statistic for a market order.** T638 says so itself: the table "is the level of the tape rather than what any single fill pays". A market order pays the spread at the instant of the fill, so the cost model needs a quantile of the fill-instant spread distribution, not a time-weighted average. The record has p90 for only two hours (00:00 and 23:00 London). The p75 and p90 at the chosen entry hour must be measured. The registered cost uses **p75**, with a p90 sensitivity that is reported and cannot change the verdict.

**Two of four pairs have no measured spread at any hour.** AUDUSD and USDCHF are absent from both T638 (EURUSD only) and T682 (EURUSD, cable, yen). The proposal claims "the hourly table exists (T638, T682)" as if it covered the design. It covers half of it.

### 7.4 The stop, and why it should be removed from the test

The 2 ATR20 stop must be built from the twenty completed 24-hour bars ending at the entry timestamp, so nothing after entry enters it. Gaps: if the market gaps through the stop, the fill is the worse of the stop price and the next available quote. That is the conservative convention and it must be written down.

But the deeper point: **the primary statistic is a mean of returns with a clustered standard error, and a stop only truncates the return distribution.** The stop does not change the t-statistic of the underlying mean. It changes the challenge arithmetic, not the test. Keeping it in the primary adds a parameter (2 ATR, or 1.5, or 3) that cannot improve the t and can only create a search. **Recommendation: test on raw signed 24-hour returns with no stop, and use R units only for the challenge arithmetic.** That removes one parameter from the freeze list at no cost to the evidence.

---

## 8. Question 6. Priority against the cable `prior_R` retest

The document says in Part 1.3 and again in Part 6 that the `prior_R` retest should precede this cycle. It is my document, and the audit does not soften that. **The retest comes first.** Four reasons, in order of weight:

1. **Cost.** One series, one frozen cut, four checks that already exist. Days, not months.
2. **Expected information.** It is a filter on a book that exists, not a new family. If it survives, the effect on the challenge arithmetic is immediate and large. If it fails, a whole branch closes cheaply.
3. **The audit in this document lowers the case for the new cycle, not raises it.** The proposal's power claim was wrong by 1.7 to 2.7 times. That is a reason to spend the next unit of research time where the cost is lower and the information is higher.
4. **The record's best measured return-to-drawdown, 17.3, came from it** (withdrawn at T575 for look-ahead in the stored series, not because the gate failed).

The honest counter-argument, which must travel with the recommendation: the `prior_R` gate, even if it survives a valid point-in-time reconstruction, is a filter on a book with **no out-of-sample evidence at all** (T749). Its pass rate inside 60 days is 30.6 to 34.3 percent with a negative median trade (T626, T696). A valid gate may improve the return-to-drawdown without fixing the median. So the retest is first because it is cheap and informative, not because it is certain to help.

The two are not substitutes and should not be presented to him as a choice between them. The sequence is: retest, then decide whether the direction in this document is worth its own pre-registration in revised form.

---

## 9. Deliverable 1. Flaw register

Every design flaw, ambiguity and unresolved assumption, tagged.

| # | Finding | Tag |
| --- | --- | --- |
| F1 | The declared sign map is inverted on USDCHF. Risk-on means CHF weakens, so the leg is long USDCHF, not short. Corrected, the basket becomes dollar-neutral, which improves identification. | **[M]** |
| F2 | The 2,000-observation justification uses the independent-observation formula on rows that are dependent by construction. Corrected requirement is a per-trade ratio of 0.17 to 0.24, not 0.096. | **[W]** |
| F3 | The "fewer than 1,500 observations, do not run" gate is on a count that is deterministic given the threshold and the calendar. It cannot fire, and it reads as a safety feature that is not one. | **[S]** |
| F4 | AUDUSD and USDCHF have no measured spread at any hour in the record, so the cost screen cannot be completed for half the cells. | **[D]** |
| F5 | The cost model charges a round turn on the index, which is not traded. | **[W]** |
| F6 | Tick-weighted mean spread is the wrong estimator for a market order; no p75 or p90 exists at the proposed entry hour. | **[W]** |
| F7 | The entry hour is never named. At 17:00 New York it is the rollover, at twice the liquid-hour spread. | **[S]** |
| F8 | The plus or minus two hour check has no defined status, and its three runs would add 16 tests with no stated family. | **[S]** |
| F9 | None of the three controls has a definition, a draw count, or a status. The shuffled control as described destroys the dependence it must preserve. | **[S]** |
| F10 | No frozen benchmark model. H1 claims to survive three confounds and specifies no procedure for any of them. | **[S]** |
| F11 | The 2 ATR20 stop is irrelevant to the primary statistic, since a stop truncates the distribution and does not change the mean's t. It adds a parameter that can only be searched. | **[W]** |
| F12 | R2 ("wrong sign in either half") has a false-rejection rate of about 7.6 percent under a true effect at exactly the required size. | **[W]** |
| F13 | On the original numbering, R3, R4, R5 and R6 cannot fire given the construction. R3 needs a gross edge of 2.3bp against a required 8 to 14bp; R4's median is positive by construction when the mean is; R5's 95th percentile is far below a t of 4.3; R6 cannot fire when the record measures pairwise FX correlation at 0.05 to 0.15. Four of six criteria are decoration. | **[W]** |
| F14 | The five-year training window has no stated function. The sign map is not fitted, the threshold is not fitted, so nothing is trained on it. | **[S]** |
| F15 | Friday events and weekend gaps are unaddressed. A Friday entry exits on a closed market. | **[S]** |
| F16 | The four pairs have four holiday calendars, so the per-pair date counts differ and the "2,700 identical rows" claim is already false. | **[S]** |
| F17 | SPX500 and NDX100 are near-duplicate signals. The event overlap is unmeasured, and until it is, the design has one signal counted twice. | **[D]** |
| F18 | Serial dependence of the event set is not mentioned. Events arrive in episodes, which is the largest single reduction in effective n. | **[W]** |
| F19 | Multiplicity is unaddressed: eight cells, three hours, two signals. The registered family must be one test, and per-cell results must be declared descriptive. | **[S]** |
| F20 | Pair-month clustering is the wrong instrument for four pairs sharing one signal date. Two-way clustering by date and pair-month is required. | **[W]** |
| F21 | The document's own priority statement (the `prior_R` retest first) is contradicted by its recommendation, and the contradiction is not resolved. | **[W]** |
| F22 | The index panel begins 2010-11. Combined with the corrected power requirement, the available history is 2 to 3 times short of what the event design needs. | **[D]** |

What the audit found **correct** and recommends keeping:

- The 16:00 to 17:00 gap between the index close and the FX entry. It is the identification, and it is the reason this is a prediction test.
- A sign map fixed in advance, with no per-pair sign estimated.
- One tested parameter rather than a grid.
- The cost screen calculated before returns are read.
- The claim that no row in 759 conditions an FX position on a non-FX price. That survives the audit and remains the strongest argument for the direction.

---

## 10. Deliverable 2. Corrected calculations

**Independent information content of the proposed holdout.**

Rows 2,688. Unique signal dates 336 per signal. Unique FX trade dates about 330 per pair. Effective independent units **289 to 896**, with 380 to 560 the plausible middle. The proposal assumed 2,000.

**Corrected requirement, event design.**

| Assumed per-trade ratio | Independent units needed for t 4.3 | Years at 34 units a year |
| --- | --- | --- |
| 0.096 (the proposal's assumption) | 2,007 | 59 |
| 0.136 (the record's best, T726) | 1,000 | 29 |
| 0.175 (realistic dependence) | 603 | 18 |
| 0.200 | 462 | 14 |
| 0.240 | 322 | 9 |

Read the last column against the 15 years of index history that exist and the 10 that are holdout. **At the record's best-ever edge ratio the design needs 29 years and has 10.**

**Corrected requirement, full-sample slope design.**

Rows 10,056, effective units 3,291 to 6,999, required per-unit ratio 0.051 to 0.075, which is 3.1 to 4.5 basis points of next-day FX return per standard deviation of the index move. **Feasible on the available history.**

**Threshold sensitivity.** No threshold rescues the event design: the information index P(|z| >= c) times c squared is 0.317 at 1.0, 0.331 at 1.2 and 0.301 at 1.5. Moving from 1.5 to the optimum gains 5 percent in t.

**Cost.** 0.013 to 0.021 R per round turn, 1.2 to 2.1 basis points. Against a required conditional response of 8 to 14 basis points per event, cost is 9 to 26 percent of the edge.

**Rejection-criteria firing rates for the original six criteria, at a true effect exactly at the required size.**

| Criterion | Fires under a true effect | Binding |
| --- | --- | --- |
| R1, t below 4.3 | 50 percent by construction | yes |
| R2, wrong sign in a half | 7.6 percent at 168 events a half | yes, too often |
| R3, gross below twice cost | near 0 | no, threshold 6x too weak |
| R4, median not positive | near 0 when the mean is positive | no |
| R5, below the 95th percentile of the permutation null | near 0 when t is 4.3 | no, redundant with R1 |
| R6, correlation at or above 0.3 | near 0, record measures 0.05 to 0.15 | no |

---

## 11. Deliverable 3. Revised methodology

Stated as the version I would register, with the one change that requires his decision marked.

**Estimand, which is the decision.** Primary: the full-sample slope in 3.7, on every day, four pairs, SPX500 only as the signal, NDX100 as a pre-declared descriptive replication. Reason: it is the only version with the power to reach 4.3 on the history that exists. **This changes H1 from a thresholded event test to a linear relation. If he wants the event version, the answer is that it cannot reach the bar and should not be run.** I cannot make that call for him and will not.

**Data.**
- Signal: SPX500 daily closes, 2010-11-14 to 2025-12-31, from the panel T503 to T505 already used. One signal.
- Pairs: EURUSD, USDJPY, AUDUSD, USDCHF, 2005-2025, 2023 patched from the FXCM pull in T648 (METHOD_NOTES 17: the unpatched 2023 archive leaves 142 sessions against 258).
- Split: training 2010-11 to 2015-12, holdout 2016-01 to 2025-12. The training window is used for the volatility bucket edges and the descriptive comparison only.
- Costs: the p75 fill-instant spread at the entry hour per pair, plus $5 a lot round turn, with a p90 sensitivity.

**Specification, frozen before the run.** The model in 4.2, estimated once on the holdout, four pair-specific intercepts and slopes on three controls, one common theta. No specification search. Per-pair theta is not reported as evidence; if it is reported at all it is descriptive.

**Inference.** Two-way clustered by calendar date and by pair-month, degrees of freedom from the date dimension. Report the ratio of the two-way to the pair-month-only standard error. One-sided t at or above 4.3 in the predicted direction.

**Controls.** As defined in section 6, all three formal, each with a frozen rule, 1,000 draws each, no post-result reinterpretation.

**Clock.** As section 5. Entry 17:00 New York, exit plus 24 hours in UTC, 16:00 New York signal, five-minute quote tolerance, drops counted and reported per pair, Friday events included with the weekend exit, ex-Friday reported as a secondary statistic.

**Sequence.** Cost table first, printed into the pre-registration, computed from spread and volatility series only with no return data loaded. Then the primary. Then the controls. Then the descriptive replications. In that order, in one pass, no second look.

---

## 12. Deliverable 4. Revised rejection criteria

Promotion requires all of them. Rejection on any one. Each is a frozen rule with a stated firing rate.

- **R1. The bar.** Two-way clustered one-sided t on theta below 4.3 in the predicted direction. Unchanged.
- **R2. Decade dependence.** theta negative in the training window. False-rejection rate at the required effect size: about 0.5 percent, which is why it is acceptable as a criterion here and was not in the event design.
- **R3. The cost floor.** The conditional response per standard deviation of the index move below twice the round turn in basis points (2.3 bp for EURUSD at the p75 spread). Not the primary test, a floor.
- **R4. Drift.** The excess of the event-day signed mean over the same-dates buy-and-hold signed mean is not positive.
- **R5. Shuffled dates.** The real t below the 99th percentile of the episode-block permutation distribution, 1,000 draws.
- **R6. Random sign.** The real t below the 95th percentile of the matched-volatility random-sign distribution, 1,000 draws.
- **R7. Correlation with the banked legs.** Daily correlation at or above 0.3 with any banked leg, which rejects it as an addition whatever its edge (T625: 4.9 percent of the theoretical diversification benefit survives at that correlation).
- **R8. The hour.** The effect has the opposite sign at both the 15:00 and the 19:00 New York entry. A single-hour effect that reverses on both sides is a liquidity artifact.

Removed from the original set, with reasons: the 1,500-observation gate (F3, cannot fire), the positive-median rule (F13, implied by a positive mean in this construction), and the 95th-percentile shuffle (replaced by the 99th in R5, which is not redundant with R1).

The **family is one test**. Per-cell, per-pair, per-hour and ex-Friday results are descriptive and cannot promote. If any of them is used to promote, the family becomes eight or twenty-four tests and the bar no longer applies at 4.3.

---

## 13. Deliverable 5. Specifications that must be frozen before registration

1. The sign map, corrected per F1, with the dollar loadings written out.
2. The estimand: slope or event. One of the two, not both.
3. The signal instrument and the number of signals. One, with the second as a descriptive replication.
4. The four pairs, and the declaration that they were chosen on cost grounds, not on edge.
5. The standardisation window (20) and the volatility state definition.
6. The entry timestamp (17:00 America/New_York), the exit convention (plus 24 hours UTC), and the five-minute quote tolerance.
7. The holiday and drop rules, including Friday events and the weekend exit.
8. The training and holdout split, and the statement that the training window is used only for bucket edges and the descriptive comparison.
9. The cost basis: p75 fill-instant spread per pair, $5 a lot round turn, the p90 sensitivity, and the rule that the cost table is produced before returns are read.
10. The clustering: two-way by date and pair-month, degrees of freedom from the date dimension.
11. The eight rejection criteria above, verbatim.
12. The three controls, their draw counts, their percentiles and their status.
13. The family: one test, everything else descriptive.
14. The bar: one-sided, 4.3, predicted direction, holdout data. Written in the pre-registration as a number, not a principle.

---

## 14. Deliverable 6. Recommendation

**Revise, and the revision changes the estimand. As written, do not run it.**

Three findings carry the verdict:

1. **F1, the inverted leg.** The one object that must be right before the data is touched is wrong. That alone blocks approval, because a sign map corrected after a result is indistinguishable from a fitted one.
2. **F2 and the power arithmetic.** The design needs a per-trade ratio of 0.17 to 0.24 on a holdout whose independent content is 290 to 900 units. At the best edge ratio this project has ever measured it needs 29 years of history and has 10. The 2,000-observation justification was an independent-observation formula applied to dependent rows.
3. **F13 and the rejection set.** Four of six criteria cannot fire. A rejection section that cannot reject is worse than a short one, because it reads as rigor.

The mechanism itself is not disqualified. The full-sample slope version needs 3.1 to 4.5 basis points per standard deviation of the index move, which is plausible, and it keeps the 4.3 bar untouched. That version deserves its own pre-registration if he wants it. **It is a different hypothesis, and it is his decision, not mine.**

**Sequence I recommend:** the cable `prior_R` point-in-time retest first, for the reasons in section 8. Then, if the cross-market direction still interests him, a pre-registration for the slope version, with the sign map corrected and the freeze list above.

**What I did not do, deliberately:** no backtest, no threshold, hour, pair, stop, exit or sign search, no reopening of RSI(2) or ORB, no change to 4.3, no pre-registration filed, and nothing sent anywhere but to the two of you.

---

## 15. What must be measured before any of this is settled

These are the numbers the audit could not produce without opening the panels, listed so that whoever does it cannot avoid them. None of them requires a backtest; all are descriptive properties of the data and the calendar.

1. Unique event dates per signal, and the SPX500 and NDX100 overlap.
2. The signed correlation matrix of the four legs on shared event dates, and the resulting effective pair count.
3. The autocorrelation of the event-day signed return series, and the mean episode length.
4. The p75 and p90 fill-instant spread at 17:00 New York for AUDUSD and USDCHF, which are absent from the record at every hour.
5. The 2 ATR20 stop distance per pair, in pips and in basis points, to replace the estimates in 7.2.
6. The same-day index-to-FX response per pair, which is the yardstick for whether the required next-day residual is credible. **This one is directional but contemporaneous, so it does not touch the hypothesis or the holdout.** If the required residual turns out to be more than about a quarter of the same-day response, the hypothesis is not credible at any specification and the direction closes without a test.
