# Second-round audit: the revised slope methodology

**Subject:** the full-sample slope alternative proposed in `prereg_audit_9dec.md` sections 3.7, 4.2 and 11.
**Date:** 9 December 2026.
**Status:** audit only. No backtest, no price-panel inspection, no data loaded or modified, no pre-registration, no search over threshold, hour, pair, sign, stop, exit or coefficient. The bar stays at one-sided 4.3 in the predicted direction. RSI(2), ORB and every previously rejected candidate stay closed.

Tags: **[M]** mathematical error, **[W]** methodological weakness, **[S]** missing specification, **[D]** genuine limitation of the available data.

Verdicts on his objections are marked **VALID**, **PARTLY VALID**, or **WRONG**.

---

## 1. Verdict on the revised design

**Revise again.** The slope direction survives. My specification of it does not.

His first objection is correct and it is fatal to the model as I wrote it. Putting `r_idx(t)` and `z_idx(t) = r_idx(t)/sd20` in the same regression does not estimate transmission. It estimates the interaction between the index return and inverse index volatility, because the two regressors are the same variable scaled by a second one. I wrote the standardised form for interpretability and did not check what it becomes once the raw form is also present. That is a mathematical error in the object he is being asked to approve.

The second fatal finding is mine as well, and it is not in his list. With all four corrected signs equal to +1, a pair-specific free slope on `r_idx` absorbs the common slope entirely, so `theta` is unidentified in the panel form I proposed. The fix is to drop the pair-specific slope, or drop the panel and work on the basket. Both are specified in section 10.2.

Beyond the specification, his seventh objection is correct about the character of my numbers. The effective sample sizes and required edge ratios I reported were scenario outputs from assumed dependence parameters, presented as requirements. Two of them were mislabelled. What is established and what is conditional is now separated in section 2 and again in section 9.

What has not changed: the threshold-event design still cannot reach the bar, and that conclusion holds across the whole plausible range of the unmeasured parameters. The slope design remains the only shape that can, and whether it can in fact depends on quantities nobody has measured.

---

## 2. What is established, and what is conditional

This distinction governs everything below, so it comes first.

**Established by arithmetic, no data needed.**

- The count of independent units required to reach a one-sided t of 4.3 at a per-unit edge ratio `k` is `(4.3/k)^2`. That is 1,849 at k = 0.10, 1,000 at k = 0.136, 604 at k = 0.175, 321 at k = 0.24.
- Row count is not unit count when rows share a date. Four pairs on one day are four measurements of one event.
- For m observations per cluster with equicorrelated errors of correlation `rho`, the variance of the mean inflates by `1 + (m-1)rho`, exactly under equicorrelation and approximately otherwise.
- For a series with first-order autocorrelation `phi`, the variance of the mean inflates by `(1+phi)/(1-phi)`.
- A sign-aligned basket of four legs has an effective leg count between 1 and 4, and it is 1 in the limit where the legs are perfectly correlated. It cannot exceed 4.
- For a Gaussian signal, the total information in a threshold design, `P(|z| >= c)` times `c^2`, is 0.317 at c = 1.0, 0.331 at 1.2 and 0.301 at 1.5. No threshold rescues an underpowered design.
- With both `r` and `r/s` in a regression, the coefficient on `r/s` is the coefficient on an interaction term, not on a main effect. Section 3.
- A stop is a path-dependent transformation of the return. It changes the mean, the variance and the t. Section 7.
- The New York to London offset is not a constant five hours. It is 4 hours for 120 weekdays and 6 hours for 50 weekdays in the 2016 to 2025 holdout. Section 6.

**Conditional on quantities nobody has measured.**

- The signed correlation of the four legs, `rho`, and the autocorrelation of the return series, `phi`.
- The SPX500 and NDX100 event overlap.
- The standard deviation of the basket, and the standard deviation of the index.
- The per-pair dollar betas, which is what dollar neutrality actually requires.
- The spread at the fill hour for AUDUSD and USDCHF, which is absent from the record at every hour.
- The size of the effect, which is the whole question.

Every number in sections 3 to 9 that depends on the second list is labelled as a scenario. I have not measured any of them and I will not present an assumed value as a measured one.

---

## 3. Objection 1. What the coefficient on the standardised return estimates

**Verdict: VALID.** The specification is wrong for the intended estimand.

### 3.1 The algebra

The model I wrote, in the panel form, was:

`y(p,t+1) = a(p) + b(p)*r_idx(t) + c(p)*r_p(t) + d(p)*v_p(t) + theta*s(p)*z_idx(t) + e`

with `z_idx(t) = r_idx(t)/s(t)` and `s(t) = sd20(r_idx)`.

Collect the two terms that contain `r_idx(t)`:

`y(p,t+1) = a(p) + [ b(p) + theta*s(p)/s(t) ] * r_idx(t) + c(p)*r_p(t) + d(p)*v_p(t) + e`

So the response of the pair to a unit index return is `b(p) + theta*s(p)/s(t)`, which is not a constant. It varies with the inverse of the index volatility.

The coefficient on `z_idx` therefore estimates **how much the response to a given index return changes as index volatility falls**, holding the index return itself fixed. That is a volatility interaction. It is not transmission. The average transmission slope in this model is `b(p) + theta*s(p)/s(t)`, which contains `theta` but also a free per-pair parameter and a time-varying denominator. There is no single number in the model that answers the question he asked.

Two consequences follow, and the second is worse than the first.

**The sign of `theta` has no direct economic reading.** A positive `theta` with a negative `b(p)` is a response that is negative in high volatility and positive in low volatility. That can be true of a market with no transmission at all.

**The estimand is not identified in the panel form.** With `b(p)` free for each pair, the pair slope `b(p) + theta*s(p)/s(t)` can be reproduced by any value of `theta` together with a compensating `b(p)`. Since all four corrected signs are +1 (section 5), `s(p)` is a constant, so `theta` and `b(p)` are perfectly collinear: any `theta` is consistent with the observed slopes. **`theta` is unidentified.** This defect is mine and it is not in his list.

### 3.2 The mathematically correct specification

The intended estimand is: does the index return on day t predict the basket's return over the next 24 hours, linearly, beyond the basket's own recent return, its drift and its volatility state.

Corrected model, one parameter tested:

`B(t+1) = a + theta*r_idx(t) + c*B(t) + d*v_B(t) + e(t)`

where `B` is the equal-weighted sign-corrected basket of the four legs, `v_B` is the basket's log volatility state as a ratio to its own 250-day median, and `theta` is the slope in units of basket return per unit of index log return.

Three properties of this specification:

- **Identified.** `theta` is a single coefficient on a single regressor. There is no free pair slope to absorb it.
- **The general hypothesis.** `theta` is the average response of the basket to the index return, not a response conditional on a volatility state. That is the claim he asked me to test.
- **The pair dimension is gone, and that is a gain.** It removes the duplicate-signal problem, the four-leg dependence problem, and the clustering question in one step. The basket is one series per day, so the only remaining dependence is serial, and section 9 handles it.

If the panel form is wanted for descriptive pair-level results, the identified version drops the free pair slope and keeps only pair intercepts:

`y(p,t+1) = a(p) + theta*r_idx(t) + c*r_p(t) + d*v_p(t) + e`

Here `theta` is a common slope imposed on all four pairs, and the pair-specific slopes are reported as descriptive only. This version is identified and it is a legitimate alternative. It is not the primary, because the basket form has fewer parameters and no pair-slope question to argue about.

### 3.3 If the volatility interaction is wanted, centre it

The interaction can be included without destroying the main effect, by centring the inverse-volatility term at a pre-declared constant `k0`:

`B(t+1) = a + theta*r_idx(t) + lambda*r_idx(t)*(1/s(t) - k0) + c*B(t) + d*v_B(t) + e`

Now `theta` is the transmission slope **at index volatility equal to 1/k0**, and `lambda` is how the slope changes as volatility moves away from that point. `k0` must be fixed from the training window before the run, and `lambda` is a nuisance parameter that is estimated but not tested. The primary test remains on `theta` alone.

This is the only defensible way to have both a main effect and a volatility interaction in one model. Without the centring, the main effect is not interpretable at any volatility level, which is the defect in what I wrote.

### 3.4 The three hypotheses, and what separates them

He asks me to distinguish three claims and not to pick the one that looks best. Here is what each means and what evidence would separate them.

**H-linear.** The basket's next-24-hour return is a linear function of the index return, with the same slope at every move size. Model: the corrected specification in 3.2. Economic reading: a one percent index move predicts a fixed number of basis points of basket return the next day, whatever the volatility regime and whatever the size of the move.

**H-volnormalised.** The basket responds to the index move measured in units of its own recent volatility. Model: replace `r_idx` with `z_idx` as the single regressor, not both. Economic reading: a two standard deviation move in a calm week carries the same information as a two standard deviation move in a violent one. That is a behavioural claim about how participants size their response to a surprise.

**H-threshold.** The relation exists only above some size. Model: `r_idx` interacted with an indicator for `|z_idx| >= c`. Economic reading: the transmission is a tail phenomenon, driven by the flow that appears only when a move is large enough to force repositioning.

What separates them, all of it pre-declarable and all of it descriptive:

| Question | Test | What each answer means |
| --- | --- | --- |
| Is the slope the same in calm and turbulent months? | `theta` estimated separately in volatility terciles | Stable slope supports H-linear. A slope that rises with volatility supports H-volnormalised. |
| Does the slope on `z_idx` alone beat the slope on `r_idx` alone? | Both models estimated, same sample | A materially better fit for `z_idx` supports H-volnormalised. But this is a specification comparison, so it cannot be used to choose the primary after the fact. |
| Is the conditional mean at 1.5 standard deviations larger than the linear prediction? | Event-day mean against `theta` times the event move | Agreement supports H-linear. A larger event mean supports H-threshold. |
| Does the slope on the index return two sessions earlier match the current one? | Placebo lag, section 4 R4 | A slow decay supports transmission. A flat profile across lags supports a common trend. |

**Which one is primary, and why not by expected result.** The primary must be chosen on mechanism, before any of the above is computed. The mechanism in the proposal is information transmission from a fast market to a slow one. Information is measured in price units, not in volatility units, so the mechanism supports **H-linear**. H-volnormalised is a different mechanism: it says participants respond to surprises in standardised units, which is a claim about behaviour under uncertainty rather than about information flow. H-threshold is a third mechanism: forced repositioning at large moves.

**My recommendation is H-linear as the primary, with the other two reported descriptively.** The reason is not that it will produce the largest t. It is that it has one parameter, it is the claim the mechanism implies, and it is the only one of the three whose power requirement can be met on the available history. If he judges that the mechanism is really the threshold story, then the event design is the honest primary and its power failure is the answer: the direction closes. I will not choose that for him.

---

## 4. Objection 2. The rejection criteria, audited one by one

**Verdict: VALID.** Four of the eight were written for the event design and do not test the slope. Two more cannot bind given the bar.

The table below audits each criterion against the corrected slope estimand in 3.2. "Redundant with R1" means the criterion cannot fire unless R1 also fires, given a bar of 4.3.

| # | Original form | Tests the slope estimand | Statistically valid | Redundant with R1 | Can reject a genuine effect for an unrelated reason | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | One-sided t on `theta` at or above 4.3, two-way clustered | yes, once the estimand is the corrected slope | yes | is the primary | no | **keep, formal** |
| R2 | `theta` negative in the training window | yes, same estimand, different window | yes, with the false-rejection rate stated | no, different sample | yes, at a stated rate | **keep, formal, rate disclosed** |
| R3 | Gross edge below twice the round turn | only after translation to a slope | yes as a floor | effectively yes | no | **keep as a floor, disclose that it cannot bind** |
| R4 | Event-day mean against the same-dates buy-and-hold | no, event-based | yes but wrong object | no | yes | **replace with the placebo-lag test** |
| R5 | Real t below the 99th percentile of an episode-block permutation | no, event-based | yes but wrong object | yes, mathematically | no | **make descriptive** |
| R6 | Real t below the 95th percentile of a matched-volatility random-sign control | no, random signs have no meaning for a slope | yes but wrong object | yes, mathematically | no | **replace with a volatility-proxy control, descriptive** |
| R7 | Correlation with the banked legs at or above 0.3 | yes, on the basket series | yes | no | yes, if the banked leg is correlated by construction | **keep, formal, disclose the empirical risk** |
| R8 | Opposite sign at both shifted hours | yes | yes | no | yes | **keep, formal** |

The reasoning behind each disposition, since the dispositions are the substance.

**R1, the bar.** Unchanged. On the corrected specification it is a single coefficient on a single regressor, which is the cleanest form the bar has ever been applied to in this record.

**R2, decade dependence.** Valid, because it applies the same estimand to a different window. The false-rejection rate is worth stating rather than hiding. In the basket design the training window is 2010-11 to 2015-12, about 1,290 weekdays, about 1,030 after removing Fridays, and about 980 after the serial adjustment. At a required ratio of 0.10 the training t would be about 3.1, so the probability that a genuine effect of exactly the required size shows a negative sign in training is about 0.1 percent. That is a fair criterion, unlike the event version where the same rule fired 7.6 percent of the time. Keep it, and put the number in the pre-registration.

**R3, the cost floor.** Translating to the slope: the implied gross edge is `theta` times the average absolute index move, and it must exceed twice the round turn in basis points. With a round turn of 1.15 bp on EURUSD and an average absolute daily index move of about 0.8 percent, the floor is a `theta` of about 0.000029, which is trivially small compared with any `theta` that could clear 4.3. **The floor cannot bind.** It should be retained as a sanity check and the pre-registration should say plainly that it is not expected to bind, rather than presenting it as a constraint.

**R4, the buy-and-hold benchmark. Replace it.** It was built for a design where the unit of observation was an event day with a signed mean. In a slope design the dependent variable is already the return over the next 24 hours, and the contemporaneous response is excluded by the one-hour gap between the 16:00 close and the 17:00 entry. There is no "same-day buy and hold" to subtract, because there is no event-day mean to compare.

The valid replacement is a **placebo lag**. Estimate the same slope on the index return from one session earlier, `r_idx(t-1)`, and on the session before that, `r_idx(t-2)`, in the same specification and on the same sample. Rule: **reject if the slope on the first lag is at least as large as the slope on the current index return.** No new threshold, no arbitrary fraction. If the relation does not decay across lags, it is a slow-moving common trend between the index and the basket, not a one-day transmission, and the T542 failure (the index effect is a subset of the equity premium) is exactly what it would look like.

**R5, the permutation. Make it descriptive.** A permutation at the 99th percentile cannot bind when the bar is 4.3, because 4.3 is far beyond any percentile of a null distribution that a permutation can generate. Keeping it as a formal criterion would repeat the error I criticised in round one: a rule that cannot fire. It remains worth computing, because if the real t sits inside the permutation distribution the inference is broken, and that is information. It is not a rejection rule.

If a permutation is wanted as a formal criterion, the only version that can bind at 4.3 is one whose null is calibrated to the observed dependence, for example a stationary bootstrap of the residuals with the regressor held fixed. That is a legitimate design, it is more work, and it does not change the answer at 4.3. I recommend the descriptive version.

**R6, the random-sign control. Replace it.** Random signs have no meaning for a slope: the sign of the regressor is the hypothesis, and there is no "signed mean" to flip. The valid version of the same idea is a **volatility-proxy control**: regress the basket return on the absolute index return, `|r_idx(t)|`, and on the basket's own volatility state. If `|r_idx|` predicts the basket return with the same sign and a comparable magnitude, the result is a volatility effect and not a directional transmission. Disposition: **descriptive**, because the decision rule would need a new threshold and this audit is not going to invent one. It is the diagnostic that tells the reader what the result means.

**R7, correlation with the banked legs. Keep it, and be honest about it.** It tests the slope design's own dependent variable, so it is consistent with the estimand. It is not redundant with R1. It can in principle fire: a basket that is secretly the fade would show it. It is also expected not to fire, because the record measures pairwise FX correlation at 0.05 to 0.15 (T713). The difference from R5 and R6 is that R7's non-firing is an empirical fact about these series, not a mathematical consequence of the bar. That is the line I would draw.

**R8, the hour. Keep it.** Re-estimate `theta` with entry at 15:00 and at 19:00 New York, everything else identical. Rule: reject if the slope has the opposite sign at both. It is the only criterion that catches the liquidity-hour artifact, which is the most likely way a false positive would arise in this design. The primary hour stays at 17:00 New York and is never selected from the three.

**What the family is.** One test, `theta` at the primary hour on the holdout. Every other estimate, including the three other hours, the pair-level slopes, the volatility terciles, the lag profile and the Friday subsample, is descriptive and cannot promote. If any descriptive result is used to promote, the family grows and the bar no longer applies at 4.3.

---

## 5. Objection 3. Is the corrected basket dollar-neutral

**Verdict: PARTLY VALID. It is neutral in sign, and only in sign. My round-one statement that the basket "isolates a risk-appetite factor rather than a dollar-direction bet" was too strong.**

### 5.1 Three different claims, only one of which holds

**Zero net directional signs: true by construction.** With the corrected map, all four legs are long. In dollar terms: EURUSD long is short USD, AUDUSD long is short USD, USDJPY long is long USD, USDCHF long is long USD. The count is two short and two long, so the net sign is zero. That is arithmetic and it needs no measurement.

**Zero net dollar notional: false in general, and unmeasured.** Sign is not exposure. The dollar exposure of the basket is the sum of the four legs' dollar betas, not the sum of their signs:

`dollar exposure = (beta_EUR + beta_AUD - beta_JPY - beta_CHF) / 4`

where each beta is the sensitivity of that pair's return to the dollar factor. If the four betas are equal in magnitude the sum is zero. Nothing guarantees that. The yen and franc legs are USD-base and the euro and aussie legs are USD-quote, so their betas to a dollar index are of opposite sign by construction but not of equal size, and the sizes vary over time with relative volatilities and with the level of the cross rates. **This requires measurement and cannot be established by inspection.**

**Zero variance contribution from the dollar factor: false.** Even if the betas summed to zero in expectation, the residual dollar exposure is a difference of two correlated sums, and its variance is not zero unless the within-group correlations equal the between-group correlations. The two short-dollar legs are correlated with each other, the two long-dollar legs are correlated with each other, and the two groups are negatively correlated. So the basket's dollar exposure has a variance that is a real component of the basket's total variance, and it is not removed by equal weights.

### 5.2 Unequal volatility, exchange rates, and what they do to the result

**Unequal pair volatility.** An equal-notional basket weights the legs by notional, not by risk. If the yen leg's daily volatility differs from the euro leg's, the basket's variance and its response to the index are dominated by the more volatile legs. The transmission slope `theta` is then a notional-weighted average, which is a legitimate object but not the "average pair response" a reader would assume. The pre-registration must say which weighting it uses and that it is notional.

**Exchange rates.** The legs are quoted in different numeraires. A log return on USDJPY is a return on a yen-denominated position, and averaging it with a log return on EURUSD assumes the two are comparable. To first order they are, since both are dollar-factor exposures, but the comparison drifts as the cross rates move over a decade. No correction is possible without introducing a weighting scheme, which the brief forbids. It must be disclosed as an approximation.

**USD exposure.** A pure dollar-direction prediction would produce offsetting contributions across the two groups and largely cancel in the basket. That is a feature for identification, since it means the test is not a dollar call. It is a defect for power, because it discards whatever dollar component the transmission has. Both statements must be in the pre-registration.

### 5.3 What must be measured, and whether it needs returns

All of the following are properties of prices and volatilities, not of strategy returns, so **they can be measured without touching the hypothesis**:

1. The correlation matrix of the four legs' daily returns over the training window.
2. Each leg's beta to a dollar factor, with the factor defined in advance as the equal-weighted average of the four legs' dollar-direction returns. That definition uses no fitted weights.
3. The basket's realised daily volatility, and its correlation with the index's realised volatility.
4. The contribution of the dollar factor to the basket's variance, from the same decomposition.

If the measured dollar exposure is material, the honest response is to report it and to state that the test is a risk-appetite basket test with a residual dollar loading of a stated size. **The dishonest response is to fit weights until the exposure vanishes**, which the brief forbids and which would be a parameter search in any case. I recommend reporting the exposure and keeping the equal weights, because equal weights are the only weighting that is not chosen by looking at the data.

One further consequence, and it goes against my own round-one power number: because all four legs are the same sign, the basket is close to a single factor, and the effective number of legs is closer to 1 than to 4. At a signed leg correlation of 0.4 the effective leg count is 1.8; at 0.6 it is 1.4. My earlier range of 3,291 to 6,999 effective units assumed 4 legs' worth of information at low correlation. On the basket formulation the unit count is the number of days, and section 9 gives the corrected figures.

---

## 6. Objection 4. The timezone and DST claim

**Verdict: PARTLY VALID. The constant-offset claim is wrong for 170 weekdays in the holdout, which is 6.5 percent of it, and my round-one statement that "there is no DST drift in the spread hour" was an overstatement.**

### 6.1 The actual offset

New York is five hours behind London only while both sides are in the same daylight-saving state. The transitions do not coincide:

- The United States changes on the second Sunday of March and the first Sunday of November.
- The United Kingdom changes on the last Sunday of March and the last Sunday of October.

That produces two mismatch windows each year:

| Window | Period | London offset | New York offset | NY to London | 17:00 New York is |
| --- | --- | --- | --- | --- | --- |
| A | second Sunday of March to last Sunday of March | 0 | -4 | **4 hours** | 21:00 London |
| B | last Sunday of October to first Sunday of November | +1 | -5 | **6 hours** | 23:00 London |
| Rest of year | | 0 or +1 | -5 or -4 | 5 hours | 22:00 London |

Counted on the 2016 to 2025 holdout calendar: **120 weekdays in window A and 50 in window B, 170 in total out of 2,609.** My claim of a constant five-hour offset is false for all of them.

### 6.2 Why it matters more than the day count suggests

The spread table in T638 is indexed by London hour, and the cost at the entry hour is not smooth across those hours. From that table, the tick-weighted mean EURUSD spread is:

- 0.42 pips at 21:00 London, which is where 17:00 New York falls in window A.
- 0.76 pips at 22:00 London, the normal case.
- 1.39 pips at 23:00 London, median 1.00, p90 3.00, which is where 17:00 New York falls in window B.

So the fill lands on a different row of the cost table in each window, and in window B it lands on the most expensive row in the table, roughly twice the normal entry cost and three times the window A cost. **A cost model that assumes a constant offset misprices 6.5 percent of the sample and misprices the worst of it by a factor of two.**

The same problem applies to the position of the entry relative to the London session. A 21:00 London entry is inside the late New York afternoon; a 23:00 London entry is past the rollover. Those are different liquidity environments, and an effect that exists in one and not the other is exactly the liquidity artifact R8 is meant to catch. Under a fixed New York anchor, R8's plus or minus two hours covers 15:00 and 19:00 New York, which in window B correspond to 21:00 and 01:00 London. The diagnostic therefore already spans both, which is an argument for keeping the New York anchor rather than moving it.

### 6.3 How to map historical spread estimates to a New York timestamp

The rule, and it must be in the pre-registration:

1. Every entry and exit timestamp is stored in UTC.
2. The New York local time of each timestamp is computed from the historical tz database, not from an assumed offset.
3. The London local time of the same timestamp is computed the same way.
4. The applicable spread is the row of the T638 table for the London hour that the timestamp actually falls in.
5. The mismatch windows are flagged on every observation, and the cost table is reported both pooled and split by window.

This costs nothing to implement and it removes one of the six clock defects this project has already produced. It also produces a useful diagnostic: whether the result survives when the 170 mismatch-window observations are removed. That is descriptive, not a rejection rule.

**Keep the New York anchor.** The signal is a New York event, the offset from New York to the spread table is computable exactly, and moving the anchor to London would move the signal-to-entry lag across the DST boundary, which is a worse defect than a moving spread row.

---

## 7. Objection 5. Does a stop change the t-statistic

**Verdict: VALID. My round-one statement was wrong.**

I wrote that "the primary statistic is a mean of returns with a clustered standard error, and a stop only truncates the return distribution. The stop does not change the t-statistic of the underlying mean." The first sentence is true. The second is false, and it is false in a way that matters, because it was the stated justification for removing the stop.

### 7.1 What a stop actually does

Take a raw return `R` and a stop at `-s` with a time exit at the end of the hold. The realised return is:

`R_stopped = R` if the path never touches `-s`, and `-s` if it does.

Both the mean and the variance change, and neither change has a predictable sign.

**The mean.** Three effects, all of which are present:

- Losses larger than `s` are capped. This raises the mean by `E[max(-s - R, 0) | stop hit]` times the stop-hit probability.
- Paths that would have recovered are converted into `-s` losses. This lowers the mean by the expected recovery of the stopped paths.
- Paths that would have ended profitable but dipped through `-s` on the way are also converted. This is the same effect as the second, and it is the one that usually dominates for a mean-reverting return and is usually smaller for a trending one.

The net effect on the mean is therefore **indeterminate without measurement**, and it depends on the joint distribution of the path, not just of the endpoint. A daily-bar backtest cannot even see it: the stop can only be applied with intraday data at the stop resolution, which is why this record has already produced a stop-side defect (T640, the mirror stop placed on the profit side) and an entry-bar defect (T516).

**The variance.** Capping the left tail reduces the variance, and it reduces it by an amount that depends on how much of the variance was in the capped tail. For a return distribution with fat left tails the reduction can be large. For a near-symmetric distribution it is small.

**The standard error.** The standard error of the stopped mean is `sd(R_stopped)/sqrt(n)`, so it falls with the variance, provided the stopped returns are not strongly serially dependent. A stop can induce dependence: a stop that fires more often in a volatility cluster makes the stopped series heteroskedastic and autocorrelated, which raises the true standard error above the naive one.

**The t-statistic.** It is the ratio of a mean whose change is indeterminate to a standard error that falls. It can rise, fall, or change sign. There is no general statement that it is invariant. My round-one claim was simply wrong.

### 7.2 Why the primary should still use unstopped returns

The justification has to be the estimand, so here it is.

The hypothesis is that the index return on day t predicts the basket's return over the next 24 hours. That object is a **conditional mean of a return over a fixed window**. A stop replaces it with a path-dependent payoff whose mean is a different functional of the same distribution, and whose evaluation requires intraday data at the stop resolution.

Three consequences of including it:

1. **The estimand changes.** `theta` would no longer be "the expected next-day return per unit of index return". It would be "the expected return of a 24-hour position with a stop at 2 ATR". Those are different quantities and only the first is the hypothesis.
2. **A parameter enters.** The stop width is a choice. Any choice invites a comparison with 1.5 ATR and 3 ATR, which is a parameter search that the estimand does not need and the power does not reward.
3. **A defect surface opens.** Every stop implementation in this record has produced a defect. The intraday resolution needed to evaluate a stop honestly is a second data source with its own clock, and the record already has six clock defects.

**The correct statement is therefore: the primary uses unstopped 24-hour returns because that is the estimand, not because a stop cannot affect significance. A stop would change the estimand, and it would change the t by an unmeasured amount.**

### 7.3 Keeping execution modelling separate

The challenge arithmetic needs R, stops and a drawdown path. That is a separate exercise on a separate object, run after the statistical question is settled, and it does not feed back into the test. If the transmission slope clears the bar, the next question is whether a position sized at 0.40 to 0.50 percent with a 2 ATR stop passes the firm's rules often enough inside 60 days, and that is the Part 5 arithmetic of the first document. It has no bearing on `theta` and `theta` has no bearing on it.

---

## 8. Objection 6. Friday entries and the weekend

**Verdict: VALID. The first-available-quote rule creates a heterogeneous holding period, and I did not address it.**

### 8.1 What the proposed rule produces

A Friday 17:00 New York entry cannot exit at Saturday 17:00, because the market is closed from Friday 22:00 London to Sunday 22:00 London. The first available quote is the Sunday reopen, so the hold is **49 hours** measured from Friday 17:00 New York, against 24 hours for a Monday to Thursday entry.

The consequences, in order of importance:

**A different holding-period distribution.** The dependent variable for Friday observations is a two-day return spanning a weekend. Its variance is larger than a one-day return's, by a factor that is not the square root of two because the weekend contains no trading. Empirically a weekend return is typically 1.4 to 1.7 times the standard deviation of a weekday return, but that is a property to be measured, not assumed. Whatever the factor is, the Friday observations are **heteroskedastic relative to the rest of the sample**, and pooling them into a single `theta` mixes two different dependent variables.

**Weekend gap risk.** The return includes the Sunday reopen, which absorbs weekend news. That is a genuine part of a Friday-to-Monday position and it is not part of the hypothesis, which is about a one-day transmission.

**A different exposure to the signal.** A Friday index close is followed by a two-day market closure. If the transmission is a next-session effect, the "next session" is 49 hours away, which is a different mechanism from the one being tested.

**A mechanical artefact in the regressor.** The index return on a Friday is measured over the same one-day window as any other day, so the regressor is homogeneous while the dependent variable is not. That asymmetry is the defect.

### 8.2 The three options, with their statistical and execution consequences

**Option 1, exclude Friday from the primary.** The sample becomes Monday to Thursday entries, 2,011 of 2,514 trading days. The estimand becomes "the transmission slope for entries with a homogeneous 24-hour holding period". Statistical consequence: a homogeneous dependent variable and a clean interpretation. Execution consequence: the slope does not describe Friday behaviour, which is 20 percent of the calendar and matters for the challenge arithmetic. Cost: about 20 percent of the sample, which raises the required edge ratio from about 0.090 to about 0.101 (section 9).

**Option 2, retain Friday with a separately defined weekend holding period.** Friday observations are included but enter as their own term: a Friday indicator interacted with `r_idx`, estimated in the same model. Statistical consequence: the Friday slope is estimated on its own 503 observations and the primary `theta` is estimated on the rest. The Friday slope is a different estimand and cannot promote. This preserves the information without contaminating the primary, at the cost of one extra parameter and one extra reported coefficient.

**Option 3, another fixed convention.** Three candidates, none of which I recommend:

- Scale the Friday return by the square root of the holding time. Rejected: the scaling assumes variance grows with calendar time, and it does not, because the weekend contains no trading. The correction would be biased and the bias would be largest exactly where the observation is most informative.
- Move the Friday entry to Monday 17:00. Rejected: it changes the signal-to-entry lag for those observations from one hour to 73 hours, so the regressor no longer corresponds to the same mechanism.
- Exit at the last available Friday quote. Rejected: the hold becomes about five hours, a different dependent variable again, and it truncates the transmission window.

### 8.3 Recommendation, chosen on structure and not on results

**Option 1 as the primary, with Option 2 reported descriptively.** The primary is estimated on Monday to Thursday entries, where every hold is exactly 24 hours. The Friday subsample is estimated with its own slope and reported with no promotion power.

The reason is homogeneity of the dependent variable, which is a property of the design and not of the data. Any option that pools a 24-hour return with a 49-hour return has a heteroskedasticity problem that no standard error fixes, because the two are different variables.

Two further points on the clock, which interact with section 6:

- If the hold is defined as exactly 24 hours in UTC, then every Monday to Thursday entry exits at 17:00 New York the next day, except on the two US DST transition days each year, where it exits at 16:00 or 18:00 New York. Those days are flagged and reported. The hold is homogeneous by construction.
- If the hold is defined as 17:00 New York to 17:00 New York, then the UTC duration is 23 or 25 hours on those same days. Either convention is defensible; the UTC one is simpler to audit and I recommend it.

The Friday count, the 49-hour hold and the weekend variance ratio all belong on the measurement list, and none of them can be resolved by argument.

---

## 9. Objection 7. Effective sample size and power

**Verdict: VALID on the labelling, PARTLY VALID on the mathematics.**

### 9.1 What the calculations got right and wrong

**The formula is right.** `(4.3/k)^2` is the required number of independent units for a one-sided t of 4.3 at a per-unit edge ratio `k`. Nothing about that is in doubt.

**The variance-inflation formula is an approximation, and its assumptions do not hold here.** `1 + (m-1)rho` is exact only for equicorrelated errors in equal-sized clusters. The panel I proposed has unequal cluster sizes, because the four pairs do not share a holiday calendar and therefore have different observation counts, and its correlations are not equicorrelated, because EURUSD and USDCHF are far more related than EURUSD and AUDUSD. So the effective-n figures are a mean-level approximation whose error is not bounded in any way I can state. **The operative estimate is the clustered variance estimator, not the formula.** The formula's job is to tell us the order of magnitude before any data is touched, and it does that.

**Two-way clustering by date and pair-month was the wrong answer, and the question has since disappeared.** Cameron-Gelbach-Miller clusters handle cross-sectional correlation within a cluster. They do not handle time-series autocorrelation, because the clusters are not defined along the time axis. For this design the dependence has three sources: shared signal dates, common FX shocks, and serial dependence of the event set. Clustering by date handles the first two. It does not handle the third. So even in the panel form, two-way clustering was necessary and not sufficient, and a HAC estimator or a block bootstrap was also required.

The basket formulation removes the first two sources by construction: there is one observation per day, so there is no cross-sectional dimension left to cluster. **What remains is serial dependence, which is handled by a Newey-West estimator with a pre-declared lag and a month-block bootstrap as a cross-check.** That is the practice already in the record (T759 reported plain, Newey-West lag 5 and a 2,000-rep month-block bootstrap side by side), and it is the right instrument here.

**The labelling was wrong.** In the round-one document and in the message that carried it, I described the required edge ratio as a requirement. It is a requirement **conditional on a dependence scenario**. The correct phrasing is: "under the dependence scenario in row n, the requirement is x". Whether the design is feasible is a conditional statement until `rho` and `phi` are measured. I have corrected every figure below to carry its condition.

### 9.2 The corrected figures for the basket design

The dependent variable is the equal-weighted sign-corrected basket. One observation per day. `n` is the number of days, and the only adjustment is for serial dependence.

| Sample | Days | `phi` | Effective units | Required per-unit ratio | Conditional on |
| --- | --- | --- | --- | --- | --- |
| All entries | 2,514 | 0.00 | 2,514 | 0.086 | nothing beyond the calendar |
| All entries | 2,514 | 0.05 | 2,275 | 0.090 | an assumed autocorrelation |
| All entries | 2,514 | 0.10 | 2,057 | 0.095 | an assumed autocorrelation |
| Monday to Thursday | 2,011 | 0.00 | 2,011 | 0.096 | nothing beyond the calendar |
| Monday to Thursday | 2,011 | 0.05 | 1,819 | 0.101 | an assumed autocorrelation |
| Monday to Thursday | 2,011 | 0.10 | 1,645 | 0.106 | an assumed autocorrelation |

Converting the ratio into a basis-point effect needs the basket's own standard deviation, which is unmeasured:

| Basket daily sd (assumed) | Required effect per 1 sd of the index move, at a ratio of 0.090 | At 0.101 |
| --- | --- | --- |
| 40 bp | 3.6 bp | 4.0 bp |
| 44 bp | 4.0 bp | 4.4 bp |
| 50 bp | 4.5 bp | 5.1 bp |

**So the honest statement of the requirement is: 3.6 to 5.1 basis points of basket return per standard deviation of the index move, conditional on an assumed basket volatility of 40 to 50 basis points and an assumed autocorrelation of 0 to 0.10.** Every one of those three quantities is unmeasured. The spread of the answer across the plausible scenarios is a factor of 1.4 in the required effect, which is smaller than the uncertainty in the effect itself, so the scenario spread does not change the decision. But it does mean the number cannot be quoted as a fact.

### 9.3 What holds in every scenario and what does not

**Holds in every scenario: the event design cannot reach the bar.** Its best case in my round-one table was 896 effective units, which requires a per-trade ratio of 0.144. The best per-trade ratio ever measured on held-out data in this record is 0.136. There is no combination of unmeasured parameters inside the plausible range that closes that gap, because the effective unit count is bounded above by the number of event dates times the effective leg count, and both bounds are tight.

**Does not hold in every scenario: whether the slope design can reach the bar.** Its required effect is 3.6 to 5.1 bp per standard deviation, and whether that is plausible depends on the size of the effect, which nobody has measured. The design is arithmetically capable; it is not thereby feasible.

**The one number that could settle it without a backtest** is the same-day response. If the contemporaneous slope of the basket to the index is measured, the required next-day residual can be expressed as a fraction of it. If the required fraction exceeds about a quarter, the hypothesis requires the market to leave a quarter of the cross-asset repricing on the table for a full day, which is not credible. That measurement is contemporaneous, it involves no strategy returns, and it does not touch the holdout.

---

## 10. Deliverable 1. Flaw register

| # | Finding | Tag |
| --- | --- | --- |
| F1 | `z_idx` alongside `r_idx` is an interaction with inverse volatility, not a main effect. The coefficient on `z_idx` does not estimate transmission. | **[M]** |
| F2 | In the panel form, `theta` is unidentified: with all four signs equal and a free pair slope, `theta` is absorbed entirely by `b(p)`. Not in his list; found in this round. | **[M]** |
| F3 | The round-one claim that a stop truncates the distribution without changing the t of the mean is false. Both the mean and the variance change, in indeterminate directions. | **[M]** |
| F4 | The round-one claim that the New York to London offset is a constant five hours is false for 170 of 2,609 holdout weekdays, including the row of the spread table with the highest cost. | **[M]** |
| F5 | Effective-n figures were described as requirements when they are outputs of assumed dependence parameters. | **[W]** |
| F6 | The round-one slope-design range of 3,291 to 6,999 effective units assumed four legs' worth of information. A sign-aligned basket has 1.2 to 2.5 effective legs, so that range was too high. | **[W]** |
| F7 | R4, R5 and R6 were carried over from the event design and do not test the slope. R5 and R6 cannot bind at a bar of 4.3. | **[W]** |
| F8 | R2's false-rejection rate was quoted for the event design at 7.6 percent and never recomputed for the slope, where it is about 0.1 percent. | **[W]** |
| F9 | A block permutation of the regressor breaks its link to the volatility regime, so the null it generates is not the null of interest. | **[W]** |
| F10 | Friday entries produce a 49-hour hold against a 24-hour hold for other days. Heterogeneous dependent variable, unaddressed. | **[S]** |
| F11 | The dollar factor was never defined, so "dollar-neutral" was unverifiable and I stated it too strongly. | **[S]** |
| F12 | The basket weighting (notional, equal, unweighted) was never stated. | **[S]** |
| F13 | The exit convention (24 hours in UTC against 17:00 to 17:00 New York) was never stated, and the two differ on DST transition days. | **[S]** |
| F14 | The centring constant for a volatility interaction, if one is included, must come from the training window and was never specified. | **[S]** |
| F15 | Dollar betas, leg correlations, basket volatility, index volatility and the effect size are all unmeasured, and the design's feasibility depends on them. | **[D]** |
| F16 | AUDUSD and USDCHF spreads are absent from the record at every hour, so half the cells cannot be costed as specified. | **[D]** |
| F17 | The event overlap between SPX500 and NDX100 is unmeasured, so the "two signals" claim is unverified. | **[D]** |

---

## 11. Deliverable 2. Corrected mathematical specification

**Primary, the general transmission hypothesis.**

`B(t+1) = a + theta*r_idx(t) + c*B(t) + d*v_B(t) + e(t)`

- `B(t+1)`: equal-weighted sign-corrected basket log return, from 17:00 New York on day t to the same timestamp plus 24 hours in UTC.
- `r_idx(t)`: index log return, 16:00 New York close on t-1 to 16:00 New York close on t.
- `B(t)`: the basket's own return over the 24 hours ending at the entry timestamp.
- `v_B(t)`: log of the basket's 20-day realised volatility divided by its 250-day median.
- `theta`: the transmission slope, in basket return per unit of index log return. **The one tested parameter.**

Sample: Monday to Thursday entries, 2,011 days. Inference: Newey-West with a pre-declared lag of 5, cross-checked by a 2,000-rep month-block bootstrap. One-sided t at or above 4.3.

**Secondary, descriptive only.**

- The volatility-interaction version: `B(t+1) = a + theta*r_idx(t) + lambda*r_idx(t)*(1/s(t) - k0) + c*B(t) + d*v_B(t) + e`, with `k0` fixed from the training window and `lambda` estimated but not tested.
- The volatility-normalised version: `B(t+1) = a + theta*z_idx(t) + c*B(t) + d*v_B(t) + e`, with `z_idx` as the only index regressor.
- The threshold version: `B(t+1) = a + theta*r_idx(t)*1{|z_idx| >= 1.5} + c*B(t) + d*v_B(t) + e`. This is the original design in basket form. It is included so that the three hypotheses can be compared on one sample. Its power is the reason it cannot be the primary.
- Pair-level slopes, volatility terciles, the lag profile, the Friday subsample and the DST-window subsample.

**What is forbidden in the specification.** No free pair-specific slope on `r_idx` in any model whose `theta` is tested. No fitted sign. No fitted weights. No choice among the four models on the basis of their t.

---

## 12. Deliverable 3. Revised controls and rejection criteria

Six formal criteria, all testing the slope estimand. Rejection on any one. Promotion requires all six.

| # | Rule | What it tests | Status |
| --- | --- | --- | --- |
| R1 | One-sided t on `theta` below 4.3, Newey-West lag 5 | the hypothesis | formal, primary |
| R2 | `theta` negative in the training window, 2010-11 to 2015-12 | decade dependence, same estimand | formal, false-rejection about 0.1 percent |
| R3 | Implied gross edge, `theta` times the training-window mean absolute index return, below twice the round turn in bp | cost floor | formal, disclosed as non-binding |
| R4 | The slope on `r_idx(t-1)` at least as large as the slope on `r_idx(t)` | decay, against a slow common trend | formal |
| R5 | Daily correlation of the basket with any banked leg at or above 0.3 | whether it is an addition | formal, expected not to fire |
| R6 | Opposite sign at both 15:00 and 19:00 New York | liquidity-hour artifact | formal |

Descriptive, no promotion power: the volatility-interaction `lambda`, the volatility-normalised model, the threshold model, pair-level slopes, volatility terciles, the residual permutation distribution, the absolute-index-return proxy, the Friday subsample, the DST-window subsample, the ex-outlier means.

What was removed and why: the event-day buy-and-hold benchmark (wrong object for a slope, replaced by R4), the random-sign control (undefined for a slope, replaced by the absolute-return proxy as a diagnostic), the 99th-percentile permutation as a formal rule (cannot bind at 4.3, retained as a diagnostic), the 1,500-observation gate (a deterministic count, cannot fire).

---

## 13. Deliverable 4. Corrected clock and execution specification

| Item | Specification |
| --- | --- |
| Signal cutoff | 16:00 America/New_York, day t, index cash close |
| Signal value | log return from the 16:00 close on t-1 to the 16:00 close on t |
| Standardisation | sd of the 20 index returns ending at t, used only for the descriptive threshold model |
| Entry | 17:00 America/New_York, day t |
| Exit | entry timestamp plus exactly 24 hours, in UTC |
| Hold | 24 hours, homogeneous, Monday to Thursday entries |
| Friday | excluded from the primary, estimated separately, descriptive |
| Quote tolerance | five minutes either side of the entry and exit timestamps |
| Missing quote | observation dropped, counted and reported per pair |
| DST | New York anchor; London hour computed from the tz database per timestamp; the 170 mismatch weekdays flagged; exit at 16:00 or 18:00 New York on the two transition days, flagged |
| Spread mapping | the T638 row for the actual London hour of each timestamp, not an assumed offset |
| Cost basis | p75 fill-instant spread at the entry hour per pair, plus $5 a lot round turn, p90 sensitivity reported |
| Stop | none in the statistical test; execution modelling is a separate exercise |
| Order of computation | cost table first, from spread and volatility series only, with no return data loaded; then the primary; then the criteria; then the descriptive set |

---

## 14. Deliverable 5. Power analysis, measured against assumed

| Quantity | Value | Status |
| --- | --- | --- |
| Trading days, 2016 to 2025 | 2,514 | arithmetic on the calendar |
| Monday to Thursday entries | 2,011 | arithmetic on the calendar |
| Friday entries | 503 | arithmetic on the calendar |
| Weekdays in DST mismatch windows | 170 of 2,609 | computed from the tz rules |
| Required units at ratio 0.10 | 1,849 | arithmetic |
| Required units at ratio 0.136 | 1,000 | arithmetic |
| Basket daily sd | 40 to 50 bp used as scenarios | **assumed, must be measured** |
| Index daily sd | 1.0 to 1.1 percent used as a scenario | **assumed, must be measured** |
| Basket autocorrelation `phi` | 0.00, 0.05, 0.10 as scenarios | **assumed, must be measured** |
| Leg correlation `rho` | not needed in the basket form | measured only for the descriptive dollar decomposition |
| Effective units, basket form | 1,645 to 2,514 depending on `phi` and the Friday rule | conditional |
| Required effect | 3.6 to 5.1 bp of basket return per sd of the index move | conditional |
| Round turn, EURUSD | 1.15 bp | measured, T638, at the normal entry hour |
| Round turn, AUDUSD and USDCHF | none | **not measured anywhere in the record** |
| The effect itself | unknown | **unmeasured, and it is the question** |

The single sentence that follows from this table: **the requirement is arithmetic and the feasibility is conditional, and no one can tell whether the corrected design is worth running until the basket volatility, the basket autocorrelation and the contemporaneous index slope have been measured.**

---

## 15. Deliverable 6. Descriptive properties to measure before registration

None of these requires a strategy return, a backtest or a parameter choice. All are properties of prices, calendars and spreads.

1. The basket's daily return standard deviation over the training window.
2. The index's daily return standard deviation over the same window.
3. The basket's return autocorrelation at lags 1 to 5, to fix `phi` and the Newey-West lag.
4. The correlation matrix of the four legs' daily returns, and the effective leg count.
5. Each leg's beta to the equal-weighted dollar factor, and the resulting residual dollar exposure of the basket.
6. The contemporaneous slope of the basket on the index return, measured on the same 24-hour windows. **This is the yardstick, and it is the one number that can close the direction without a test.**
7. The SPX500 and NDX100 event overlap, for the descriptive threshold model.
8. The p75 and p90 fill-instant spread at 17:00 New York for all four pairs, split by DST window.
9. The 2 ATR20 stop distance per pair, for the separate execution exercise.
10. The Friday weekend-return variance ratio, to describe the excluded subsample.

---

## 16. Deliverable 7. Final verdict

**Revise again. Not approve, not abandon.**

The reasons, in order of weight.

**The specification error is real and it is mine.** `z_idx` beside `r_idx` estimates a volatility interaction, and in the panel form `theta` is unidentified. A design cannot be approved on a specification that does not estimate its own hypothesis, and that is where the revised methodology stood until this round.

**The corrected specification is defensible.** A single slope on a single regressor, on the equal-weighted basket, on Monday to Thursday entries, with unstopped returns, a Newey-West standard error and a month-block bootstrap. Every element of that sentence follows from the estimand rather than from a search, and each has a stated reason in this document.

**The controls and criteria now test the same hypothesis as the regression.** Six formal criteria, each mapped to the slope estimand, with the two that cannot bind removed to descriptive status and the two event-based ones replaced. That was his second objection and it was correct.

**But the design is still conditional on unmeasured quantities, and two rounds of audit have not reduced that.** What the audits have done is remove the parts that were wrong: an underpowered event design, an unidentified panel slope, a mislabelled power claim, an overstated dollar-neutrality claim, a false statement about stops, and a false statement about the time offset. What remains is a clean specification whose feasibility depends on the size of an effect nobody has measured.

**My recommendation on sequencing is unchanged from round one and this audit strengthens it.** The cable `prior_R` point-in-time retest first. It is one series, one frozen cut, four checks that already exist, and its expected information per unit of effort is higher than a third round on a direction whose effect size is still unknown. If he wants the cross-market direction pursued, the cheapest next step is not a pre-registration, it is items 1, 2, 3 and 6 of the measurement list, which are descriptive and would take less time than this audit has.

---

## 17. Decisions that require his approval

I am not making any of these.

1. **Which hypothesis is primary**: linear in the move, volatility-normalised, or threshold. My recommendation is linear, on mechanism grounds. The other two are different claims and both are legitimate.
2. **The Friday convention**: exclude from the primary and report separately, or retain with its own coefficient. My recommendation is exclude, on homogeneity grounds.
3. **The basket weighting**: equal notional, which is the only weighting not chosen by looking at the data, with the residual dollar exposure reported. Any other weighting would be fitted.
4. **The exit convention**: 24 hours in UTC against 17:00 to 17:00 New York. They differ on two days a year. My recommendation is UTC.
5. **Whether the volatility interaction is included as a nuisance parameter** in the primary model, which changes the estimand to "transmission at average volatility".
6. **Whether to fund this direction at all before the `prior_R` retest**, or after it, or not at all.
7. **Whether the six descriptive measurements in section 15 may be run**, since they require opening the panels even though they involve no strategy returns and no holdout data.
