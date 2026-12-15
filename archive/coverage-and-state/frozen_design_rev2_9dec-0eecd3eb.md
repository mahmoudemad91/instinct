# Frozen design: cross-market transmission, basket level

**Subject:** closure of the audit chain. Three corrections verified, then the design as it will be frozen. **Revision two** adds one correction to my own covariance discussion and freezes the operational details.
**Date:** 9 December 2026.
**Status:** **not executed.** Documentation only. No market data loaded, no holdout inspected, no coefficient estimated, no backtest, no change to the preregistered test. The threshold is 4.3, one-sided, unchanged. The cross-market hypothesis remains parked, not rejected, and its holdout remains untouched.

**Provenance.** Every document in this chain is mine except the objections, which are the user's. All six of his objections have been correct. The covariance correction in this revision is also his, and it is correct: the boundary-band representation I wrote assumes the structure the design refuses to assume.

---

## Status of the three corrections

**1. The stability conditions. Accepted, and the wording is wrong.** S1 to S3 are sufficient for recovery, not necessary. The necessary and sufficient condition is that the transport-error expression is zero, and it can be zero while all three conditions fail. A counterexample is in section 1.3. A fourth condition I listed, transmission stability, is not a recovery condition at all and is removed from that list.

**2. The bounds and the threshold. Accepted as a unit error.** A coefficient interval and a t-statistic threshold are different units and cannot be compared. The error appears in two documents and is corrected in section 2. No valid inferential procedure is established here, so the bounds are sign and sensitivity bounds only.

**3. The cross-sample covariance. Accepted, and then corrected.** A HAC estimator on the concatenated series does not solve the problem, because its consistency requires covariance stationarity across the boundary, which is the assumption this design refuses to make. That part stands. But the treatment I substituted for it made the same assumption in a quieter place: writing the cross-covariance as `gamma(|i-j|)` says it depends on the distance between observations and not on which side of the boundary they fall. **The boundary-band reading and the `O(m/n)` scaling are therefore withdrawn as results and reclassified as conditional intuition, labelled as such wherever they appear.** Section 3.1 keeps the double sum, which is a definition and assumes nothing; section 3.3 is rewritten; the Cauchy-Schwarz bracket in section 3.4 is now the whole treatment rather than a complement to a scaling argument.

**4. The operational freeze. Written, marked not executed.** Section 4, new in this revision. Seven items are frozen. Two of them the record does not determine and are flagged rather than asserted: the volatility-control definition and the missing-data rule. A third, the provenance of the holdout, can be answered only partly from the record and is separated into what is established and what is not.

---

## Part I. The three corrections

### 1. The exact transport condition

#### 1.1 What the estimator converges to

With the holdout decomposition `theta_hat_H = alpha_H*theta_d,H + psi_H*beta_2,H` and the frozen-weight estimator `theta_d_hat = (theta_hat_H - psi_T*beta_2,T)/alpha_T`,

```
theta_d_hat -> (alpha_H/alpha_T)*theta_d,H + (psi_H*beta_2,H - psi_T*beta_2,T)/alpha_T
```

so the transport error is

```
E = (alpha_H - alpha_T)*theta_d,H + ( psi_H*beta_2,H - psi_T*beta_2,T )     over alpha_T
```

#### 1.2 The exact condition

The estimator recovers `theta_d,H` if and only if

```
(alpha_H - alpha_T)*theta_d,H  +  (psi_H*beta_2,H - psi_T*beta_2,T)  =  0
```

That is one scalar equation in the four drifting quantities. S1 (`beta_2,H = beta_2,T`), S2 (`alpha_H = alpha_T`) and S3 (`psi_H = psi_T`) each set one term of it to zero, so they are jointly sufficient. They are not necessary, because the two terms can offset: a holdout with a higher basket `R^2` lowers `alpha_H` and understates the transmission, while a holdout with a higher index autocorrelation raises the mechanical term and overstates it, and the two can cancel exactly.

#### 1.3 The counterexample

Population arithmetic on the stated structure, training window `(R^2, rho, beta_2) = (0.074, 0.05, 0.20)`, true transmission 0.02 in both windows, holdout window `(0.15, 0.0407560, 0.25)`:

| quantity | training | holdout | stability |
| --- | --- | --- | --- |
| `alpha` | 0.9545 | 0.9470 | fails, moves -0.79 per cent |
| loading | 0.20 | 0.25 | fails, moves +25 per cent |
| `rho_idx` | 0.05 | 0.0407560 | fails, moves -18.5 per cent |

All three stability conditions are violated and the transport error is `-3.5e-18`, which is zero to machine precision. The estimator returns the holdout transmission to the last digit.

The locus of zero error is not a knife edge. Holding the training window fixed and letting the holdout `R^2` rise, the compensating autocorrelation is: `R^2` 0.10 needs `rho` 0.0503, `R^2` 0.15 needs 0.0509, `R^2` 0.30 needs 0.0532, all against a training value of 0.05. These are small compensations, well inside the drift a decade of data actually shows.

#### 1.4 What follows, and it is more than a wording fix

**The wording is corrected.** The transport document said the estimator recovers the target "if and only if" S1 to S3. That sentence is wrong and this document supersedes it.

**No single-moment diagnostic is sufficient.** Because the errors offset, checking the drift in `rho` alone can clear an estimator that is wrong, and can condemn one that is right. Checking the loading alone has the same defect. Any diagnostic must evaluate the composite expression of 1.2, which requires all four quantities, not one.

**The offsetting is not a technicality.** It is a combination ordinary market changes produce. A holdout in which the basket's index `R^2` rose lowers `alpha_H` and understates the transmission; a holdout in which the loading rose, or the index became more persistent, raises the mechanical term and overstates it. In the example of 1.3 the loading rose 25 per cent and the index's persistence fell 18.5 per cent, and those two nearly cancelled inside the mechanical term, leaving a residual rise of 1.6 per cent that offsets the fall in `alpha` almost exactly. A basket whose index sensitivity rose while the index itself became less persistent is exactly the kind of pair of changes a decade contains.

**S4 is removed from the recovery conditions.** If S1 to S3 hold, the estimator recovers `theta_d,H` whatever the training transmission was, because `theta_d,T` does not enter the estimator. Transmission stability is a statement about the scope of the claim, not about the algebra, and it belongs in the section on what the design can establish, not in a list of identification conditions.

### 2. The unit error

#### 2.1 The error, conceded

Two documents said, in substance, "if the lower bound clears 4.3 the direction survives". That is a comparison between a number in coefficient units, the change in the basket's return per unit change in the index's return, and a number in standard-error units. They are not comparable. The sentence is meaningless as written, and it appeared in `beta2_audit_9dec.md` section 3.4 and in `transport_audit_9dec.md` section 6.

#### 2.2 What a valid comparison would require

The threshold in coefficient units is `4.3 * SE(theta_hat_H)`, not 4.3. So the nearest thing to a decision-relevant comparison is between a bound on the transmission and that quantity. It is still not inference, for four reasons:

- the bound's endpoints are assumed ranges for `alpha`, `psi` and the loading, not estimates, so no error rate attaches to them;
- `SE(theta_hat_H)` is itself estimated, so the requirement in coefficient units carries its own sampling error;
- the test is on the coefficient on the shifted index return, while the bound is on the transmission, which is a different parameter connected to the coefficient only through the structural model [A6];
- the bound is a statement about a parameter, and a parameter bound cannot clear a threshold that is defined on a statistic.

#### 2.3 Is a valid inferential procedure available

One could construct a conservative interval: for each point in the assumed range of `(alpha, psi, beta_2)`, take the confidence interval for the transmission implied by the holdout coefficient, and take the union. That union is a valid interval **conditional on the assumed range being correct**, which is exactly the assumption that is not verified. It would also be a new estimator, built to rescue a discarded one, and the brief excludes that.

So: **no valid inferential procedure is established here.** The bounds are classified as sign and sensitivity bounds. What they can say: whether the transmission is plausibly of one sign under a stated range, and how sensitive that statement is to the range. What they cannot say: anything about clearing 4.3, and anything with a stated confidence level.

### 3. The cross-sample covariance

#### 3.1 The influence functions

**Holdout coefficient.** With `X_i = (1, r_idx,i, B_i, v_i)` and residual `e_i`, the OLS coefficient on `r_idx` has influence function

```
IF^H_i  =  e_i * m' (E[X X'])^{-1} X_i
```

for `i` in the holdout, where `m` selects the `r_idx` component. Its variance is `Var(IF^H)/n_H` up to the usual HAC correction for serial dependence within the holdout.

**Training weights.** The quantity `psi_T*beta_2,T` is a smooth function `h` of training moments `g_j`: the residualization moments, the two covariance ratios and the auxiliary regression. Its influence function is

```
IF^T_j  =  grad(h)' M^{-1} g_j
```

for `j` in the training window, with `M` the moment Jacobian.

**The cross term, and the one step that is not allowed.** Because the two index sets are disjoint,

```
Cov(theta_hat_H, psi_T*beta_2,T)  =  (1/(n_H n_T)) * sum over i in H, j in T of E[ IF^H_i * IF^T_j ]
```

That is a definition. It is the covariance of two sums, it is exact, and it assumes nothing.

The step I took from it in revision one is not allowed. I wrote `E[IF^H_i * IF^T_j] = gamma(|i-j|)`, a function of the time distance alone. That says the joint behaviour of the two moment functions depends on how far apart they are and not on which side of the boundary they fall. It is covariance stationarity across the split, which is the assumption the chronological split exists to avoid, and it fails exactly where it matters: a change in regime at the boundary makes the scale of the moment functions differ on the two sides, and no function of distance can express that.

Under the frozen assumptions the cross term is a sum of `n_H * n_T` unknown covariances with no structure available to reduce it. It is not consistently estimable, and it is not boundable except by Cauchy-Schwarz.

#### 3.2 Why concatenated HAC does not solve it

A HAC estimator on the concatenated series does include the cross-boundary pairs, provided the kernel bandwidth exceeds the gap. But its consistency rests on covariance stationarity of the moment functions across the concatenation. That is the same assumption the chronological split exists to avoid, and it is false precisely in the case that matters: a volatility regime change at the boundary changes the scale of the moment functions on the two sides, so the kernel-weighted sum of cross products is a biased estimate of the cross covariance. The bias is of the same order as the term being estimated, because the term itself is generated by the change in scale.

**A concatenated-series HAC is therefore not a solution.** It is a computation that produces a number, under an assumption this design does not make.

#### 3.3 The boundary band and the `m/n` scaling are conditional intuition

Revision one said here that the cross term involves only pairs within the memory length `m` of the boundary, so its magnitude relative to the geometric mean of the two variances is of order `m/n`, hence a few per cent. **Withdraw that as a result.** It is what the term would look like if the cross-covariance were distance-based, and the design rejects that structure.

Where the point is made at all, it is made in this form and no other:

> *Conditional intuition, not a result under the frozen assumptions.* If the cross-covariance of the moment functions depended only on the distance across the boundary, the term would be a boundary-band sum of order `m/n` in correlation, a few per cent for a memory of weeks against a sample of about a thousand. The design does not assume that structure. This is an illustration of the scale the term could plausibly take, not a bound on the term that exists.

Three things follow, and they are the whole of what section 3.3 now says.

**It cannot be used to argue that the cross term is small.** The argument would run: the distance structure holds, therefore the term is `O(m/n)`, therefore the dependence question is minor. The first premise is the one the design refuses to grant, and it is the one the boundary makes least plausible.

**It can be used as a diagnostic about the training window.** If the cross-covariance function is estimated inside the training window and found to decay with distance, that is a description of the training window. It supports the sentence "dependence in the training window looks short-memory". It supports no sentence about the boundary term, and it must be reported with that label.

**The bracket carries the whole weight.** Nothing else in this document bounds the cross term. Section 3.4.

#### 3.4 Where this now applies, and where it does not

One consequence of D3 needs stating before the treatment, because it narrows the problem sharply. **The primary test uses no training-window quantity.** It is computed entirely inside the holdout: the coefficient, its standard error, and the t-statistic. So the cross-sample covariance does not touch the primary test at all, and neither the purge gap nor the bracket belongs in its variance.

What the cross-sample dependence does touch is the descriptive addenda: the ex-post decomposition of D6, the mechanical component of D5, and the bounds of D7, all of which combine a holdout coefficient with training-window estimates. That is a much smaller surface, and it is entirely below the evidence line.

**An assumption-free bracket.** By Cauchy-Schwarz, the correlation between the holdout coefficient and the training weight estimate lies in `[-1, 1]`. So the standard error of the calibrated quantity lies between

```
| a - b |   and   a + b,     a = SE(theta_hat_H)/alpha_T,   b = SE(psi_T*beta_2,T)/alpha_T
```

Both endpoints are computable without any stationarity assumption, because each term's own standard error is a within-window quantity. The design reports the bracket, not a point variance. If a conclusion is insensitive across the bracket, the dependence question is settled for that conclusion; if it is sensitive, the conclusion is not established.

This is the only treatment in this document that needs no assumption beyond within-window validity of each standard error, and since the demotion in section 3.3 it is no longer one component of the treatment but the whole of it. The design can no longer say the cross term is small. It can say the calibrated quantity's standard error lies in an interval of width at most `2b`, and it must check that its conclusions survive across that interval. Where a conclusion turns on the position inside the bracket, the conclusion depends on a quantity the design cannot estimate and is not established.

**The purge gap.** A gap of `g` periods removes the direct overlap of the 24-hour windows, so no pair closer than `g` enters the sum. It does not make the remaining cross-covariances distance-based, and it is not a substitute for the bracket. It applies to the descriptive decomposition and to nothing else. It cannot be justified by appeal to a rule of thumb, so it is specified as follows, and this specification is frozen before the test:

- estimate the autocorrelation of the moment functions within the training window;
- set `g` to the smallest gap at which that estimated autocorrelation falls below a stated fraction, 0.1, of its value at lag one;
- report `g` and the estimated autocorrelation profile with the result;
- report the sample cost of the gap.

That is a judgement with a stated criterion, not a theorem, and it should be labelled as one.

---

## Part II. The frozen design

### The assumptions, named once, cited where used

- **[A1] Linear conditional mean.** The basket's next-window return is linear in the two index windows and the controls.
- **[A2] Martingale-difference residual.** The basket's idiosyncratic next-window return has conditional mean zero given everything known at entry, including the shifted index window, the basket's previous window and the volatility control.
- **[A3] No other channel.** The basket's next-window return has no dependence correlated with the residualized regressor beyond the two index windows and the controls.
- **[A4] Parameter constancy within the holdout.** The holdout coefficient is a single parameter, not a path.
- **[A5] Dependence specification.** The kernel, bandwidth or block length and the purge gap are fixed and reported before the holdout is touched.
- **[A6] The structural model.** The decomposition `theta = alpha*theta_d + psi*beta_2` with the stated data-generating process, used only for the interpretation of the mechanical component.

### The nine decisions

**D1. Primary estimand.** The preregistered holdout coefficient on the shifted index return, `r_idx(t)`, in the specification as written: the basket's next-window return on `r_idx(t)`, the basket's own previous window `B(t)` and the volatility control `v_B(t)`, with an intercept. Nothing else. [A1, A2, A4]

**D2. Primary evidence threshold.** One-sided `t >= 4.3`, unchanged, applied to that coefficient. Standard errors per the frozen dependence specification. [A5]

**D3. No frozen-weight calibration as an estimator.** The frozen-weight route is withdrawn, not repaired. It does not identify the holdout transmission (section 1), and no substitute calibration is proposed.

**D4. No claim that the raw coefficient identifies delayed transmission.** The coefficient is a mixture. It is reported as the coefficient on the shifted index return, with its two components stated, and not as a transmission estimate. The words "identifies", "recovers" and "exact" do not attach to it.

**D5. The mechanical component** is reported as approximately `rho_idx * beta_2`, with the approximation's size stated (within 0.3 per cent at a basket index `R^2` below 0.1, within 1.7 per cent across the plausible range), and explicitly conditional on the structural model [A6] and on the absence of an unmeasured channel [A3].

**D6. The exact holdout decomposition**, if reported at all, is labelled an ex-post descriptive analysis: computed from holdout moments, using holdout weights, reported after the test, and not used to interpret the test's outcome. It is the only exact statement available about the decomposition, and its status as description rather than evidence is what keeps it from becoming a second test.

**D7. Bounds** are reported only as sensitivity analysis, as sign and sensitivity bounds, with their assumed ranges stated. They do not support a threshold decision (section 2), and no inferential interpretation is attached to them.

**D8. Dependence and purge methodology** are specified before the test. The within-window dependence specification, kernel and bandwidth or block length, governs the primary test and is fixed in advance. The cross-sample treatment as the Cauchy-Schwarz bracket of 3.4, and the purge gap, govern the descriptive addenda only, because the primary test uses no training-window estimate. All are reported with the result. [A5]

**D9. No alternative strategy, parameter search or specification change.** One specification, one threshold, one test. A failure is not re-examined under a different specification on the same data.

### What the design can establish

If the test passes:

- that in a sample not used to build the specification, the coefficient on the index's close-to-close return, in a regression of the basket's entry-to-entry return on that return, the basket's own previous window and its volatility, is positive at one-sided `t >= 4.3`;
- that it is not explained by linear dependence on the basket's own previous window or on its volatility, because both are in the regression. This is a statement about the controls and it is not the same as removing the mechanical overlap, which no control in the regression does;
- a descriptive decomposition of that coefficient into a component proportional to the transmission and a component proportional to the loading, computed ex post;
- a descriptive statement of the mechanical component's size, conditional on the structural model.

If the test fails, that the pre-registered relation is not present at the stated threshold in the holdout. Not that it is absent, and not that the transmission is zero.

### What the design cannot establish

- **That the coefficient is delayed transmission.** The mechanical overlap is inside the coefficient and no measurement in this design separates it from the transmission. [A2, A3]
- **The size of any transmission.** No quantity in the design is an estimate of it with a stated error, after D3.
- **That the relation is exploitable.** No costs, no execution, no position sizing, no capacity, no funding. The design is a statement about a conditional mean, not a strategy.
- **That the relation holds beyond the holdout.** One holdout is one sample.
- **That the structural model is correct.** [A1, A3] are not testable inside the sample, and A3 in particular is the premise the whole interpretation rests on.
- **Anything at leg or pair level.** The design is at the basket level and says nothing about which of the four legs carries the relation.
- **Any probability statement about the transmission.** The bounds carry no error rate (section 2).

### The pre-test checklist

To be fixed and written down before the holdout is touched:

1. The specification, exactly as D1, with no variants.
2. The estimator and the standard error computation.
3. The HAC kernel and bandwidth, or the block length, with the rule that chose them, governing the primary test. [A5]
4. The purge gap and its criterion, for the descriptive addenda. [A5]
5. The list of reported quantities, fixed in advance: the coefficient, its standard error, the t-statistic, the subsample stability diagnostics, the ex-post decomposition, and the bounds with their ranges.
6. The status labels: which numbers are evidence and which are description. D6 and D7 are description.

### The decision rule

- **Pass** (`t >= 4.3`): the coefficient is established in the pre-registered sense. The transmission question is a separate matter and would need a separate design; it is not answered by this one.
- **Fail**: the direction closes. No re-specification, no re-test on the same holdout, no promotion of the ex-post decomposition into evidence.
- **Between** (`0 < t < 4.3`): reported as not established. Not as evidence of absence, and not as a partial pass.

---

---

## Part III. Operational freeze (not executed)

**Nothing in this section has been run, loaded or estimated.** Each item is a specification to be applied if and when the design is executed. Each carries the source in the record that determines it, and a status: *frozen* where the record settles it, *needs his confirmation* where it does not. A definition the record does not contain is not frozen by my writing it down; it is a proposal, and it is labelled as one.

| # | Item | Frozen specification | Source in the record | Status |
| --- | --- | --- | --- | --- |
| O1 | Basket construction and weights | Four legs, equal weight of one quarter each, applied to 24-hour log returns, every leg long as quoted: long EURUSD, long AUDUSD, long USDJPY, long USDCHF. Two pairs are quoted in dollars per unit of foreign currency and two in foreign currency per dollar, so a uniform dollar move enters as `+x, +x, -x, -x` and the equal-weighted basket return is exactly zero. The basket is neutral to the common dollar move by construction, not approximately | round-three audit 2.3, corrected sign map | frozen |
| O2 | Notional convention | Immaterial to this estimand and therefore not frozen here. Equal weight in log returns cancels a uniform dollar move exactly whatever the notional of each leg, so no notional convention enters the coefficient. It would matter for cost and for position sizing, and this design models neither. Equal USD notional gives exactly zero net dollar notional; equal lots leaves about +0.27 units net long dollar, 7 per cent of gross notional. If the design is later extended to cost or sizing, the convention must be stated before that extension is run; it is not needed for the coefficient | round-three audit 2.3 | frozen for this estimand, with the reason stated |
| O3 | Index series | SPX500, the series used throughout the earlier rounds. One index, one series, no substitution | round-three audit 7 | frozen |
| O4 | Clock | `r_idx(t)` is the log return from the 16:00 New York close on `t-1` to the 16:00 New York close on `t`. Entry at 17:00 New York on `t`. Exit at entry plus 24 hours in UTC. The dependent variable `B(t+1)` is the basket's log return over those 24 hours | round-three audit 2.5, 6.3 | frozen |
| O5 | UTC timestamps and DST | Every timestamp stored in UTC and every reported timestamp accompanied by its UTC value. New York and London local times derived per timestamp from the tz database, never from a fixed offset. The New York to London offset is 5 hours normally and 4 hours on mismatch weekdays; the earlier label of 6 hours was wrong. On the 170 mismatch weekdays of 2,609 in 2016 to 2025 the entry is the 21:00 London row, otherwise the 22:00 row. Mismatch days flagged, and every result reported pooled and split | round-three audit 2.4, counts recomputed from the tz rules | frozen |
| O6 | Hold length on transition days | The exit is entry plus 24 hours in UTC, so on the two US transition Sundays the exit lands at 16:00 or 18:00 New York and the hold is 23 or 25 hours in New York local time while being exactly 24 in UTC. The estimand is elapsed time, so UTC governs. No entry is moved to avoid a transition | round-three audit 2.4 | frozen |
| O7 | Volatility control `v_B(t)` | **Not determined by the record.** Proposed: the 20-day sample standard deviation of the basket's 24-hour log returns ending at `t-1`, strictly before the entry, matching the repaired convention the round-three audit imposed on the index's own standardisation. The earlier documents called `v_B(t)` "the basket's volatility over the previous window" without fixing a window length or an endpoint, and those two choices change the control | the specification, not the record | **needs his confirmation** |
| O8 | Missing data | **Not determined by the record.** Proposed: a day enters only if the index and all four legs each have a usable quote at both the entry and the exit timestamp, inside a five-minute window either side, with the rule for choosing among quotes inside that window pre-declared as nearest-to-the-timestamp for all four legs and the index. A day with any gap is dropped, never filled. Drops counted by leg, by month and by year and reported. The trading calendar is the intersection of the four FX calendars and the equity calendar, and the resulting day count is reported so that 2,514 and 2,011 can be checked rather than assumed | round-three audit 6.5 and 10 item 12, which both leave this unresolved | **needs his confirmation** |
| O9 | HAC kernel and bandwidth | Bartlett kernel. Lag from the plug-in rule `floor(4*(n/100)^(2/9))`, which is 7 at `n = 2,011`. The reported statistic is the minimum t over the pre-declared set of lags 5, 10 and 20; a minimum over a set fixed before the data is seen is conservative, not a selection. A month-block bootstrap of 2,000 replications is reported as a check on the estimator, not as independent evidence | round-three audit 3.4 and 3.6 | frozen |

**Two operational facts that sit next to these and are not open.** Monday's `r_idx` runs from Friday 16:00 to Monday 16:00, so one of the four weekdays carries a 72-hour regressor against a 24-hour dependent variable. That attenuates the Monday slope by roughly `(1-g)` for a weekend share `g` of the Monday return's variance, about 7.5 per cent on the pooled slope at `g = 0.3`, and it makes the regressor's variance two to three times larger on Mondays. No criterion and no new parameter is introduced for it: the slope is reported by day of week as a descriptive split, and that split is part of the frozen output. Second, the 24-hour dependent window contains the 16:00 to 17:00 hour of `t+1`, which belongs to the next session's response; that is the mechanical overlap already quantified in the transport audit, not a defect to be fixed here.

### O10. Whether the holdout has been used in exploratory development

This one can only be answered partly from the record. The two parts are different in kind and must not be run together.

**What the record establishes.** Across this whole chain, from the first-round audit to this document, no holdout price data has been loaded, opened or estimated. Every computation in every document was algebra on the stated specification, or synthetic series generated from it. The holdout's Monday-to-Thursday days from 2016 to 2025 have never been touched in the course of this work. The only quantities in these documents drawn from the holdout period are counts of dates: 2,609 weekdays, 2,514 trading days, 2,011 Monday to Thursday days, 170 DST mismatch weekdays, and the 120 and 50 that make up the 170. Counts of dates are not observations of returns, and no quantity in the chain is an estimate computed from holdout returns: every number is a calendar count, an algebraic consequence of the stated specification, or an explicitly assumed input. That is a claim about these six documents, and it is one he can check against them.

**What the record does not establish.** Whether the design's parameters were informed by holdout outcomes before this chain began. Three of them matter, and each is checkable only against his account of how it was chosen:

- **The 4.3 bar.** It is a multiple-testing-adjusted one-sided threshold, and no derivation from this sample appears anywhere in the record. That is consistent with it being prior. It is not proof.
- **The Friday exclusion.** The round-three audit shows the exclusion is right on homogeneity grounds and that it costs 43 per cent of the 80 per cent power requirement. The justification is a property of the data-generating process rather than of an outcome, but the record does not show when the decision was taken or what it was taken against.
- **The `phi = 0.10` serial-correlation adjustment** and the 877 effective training days that follow from it. The arithmetic is recomputed and checkable; the choice of `phi` is an assumption, and the record does not show what it was calibrated on.

**What would settle it.** His own account of how the bar, the Friday exclusion and `phi` were chosen, and whether any of the three was informed by 2016-to-2025 outcomes. That is a fact about the project's history. No document in this chain can establish it, and it should not be asserted clean on the strength of this chain having been clean.

**The classification that goes into the frozen record.** The holdout is certified unused *within this chain*. It is not certified unused *before it*. The distinction is the same one the transport audit drew in the `prior_R` case, and it matters for the same reason: a threshold chosen with sight of the outcome makes a pass uninformative while leaving a fail clean, and the asymmetry would apply here exactly as it did there. If he confirms the three parameters are prior, the certification is complete. If any of them was informed by the holdout, the design's error rate is not what it claims and the holdout is spent.

### What remains open before any execution

1. **O7 and O8** need his confirmation. Both are definitions rather than measurements, and both change the sample: the window and endpoint of `v_B` change the control, and the quote rule and the calendar change the day count.
2. **O10** needs his account of the design's parameter provenance.
3. **The cross-market holdout stays untouched** until all of the above is settled and he decides to spend it.
4. **The next research task is the cable `prior_R` point-in-time retest**, which is separate, is authorised, and does not touch this design.

Nothing in this revision changes the design's decisions, its threshold, or its claims. It corrects one piece of reasoning that assumed a structure the design rejects, and it writes down in one place the operational details that until now were spread through the prose.

## Appendix. The influence functions in full

**Holdout coefficient.** `theta_hat_H = m' (X_H' X_H)^{-1} X_H' y_H` with `m` selecting the `r_idx` component. Influence function `IF^H_i = e_i * m'(E[XX'])^{-1} X_i`, `e_i` the OLS residual. Within the holdout, `Var(theta_hat_H) = (1/n_H) * sum_k Omega_H(k)` with `Omega_H` the autocovariance of `IF^H`, truncated per [A5].

**Training weight product.** `w_T = psi_T*beta_2,T = h(mu_T)` where `mu_T` are the training moments: the residualization coefficients, `Var(x~)`, `Cov(R(t),x~)`, `Cov(R(t+1),x~)` and the auxiliary regression coefficients. With `g_j` the moment functions and `M = E[d g/d mu]`, `IF^T_j = grad(h)' M^{-1} g_j`, and `Var(w_T)` follows the same HAC truncation within the training window.

**Cross term.** `Cov(theta_hat_H, w_T) = (1/(n_H n_T)) * sum over i in H, j in T of E[IF^H_i IF^T_j]`. That double sum is the definition, and under the frozen assumptions it is all that is established: `n_H * n_T` unknown covariances with no structure to reduce them.

Revision one then wrote the summand as `gamma(|i-j|)` and read off a boundary band of relative size `O(m/n)`. **That step assumes covariance stationarity across the boundary and is withdrawn.** The term is not consistently estimable without that assumption, so it is bracketed by Cauchy-Schwarz rather than estimated. The boundary-band form may appear only as conditional intuition, labelled, and never as the size of the boundary term.

**Why the bracket is the right object.** Every term in it is a within-window quantity, so it needs no assumption about the boundary. It is wider than a point estimate and it is honest about the one thing that cannot be measured. If the design's conclusion changes across the bracket, the conclusion depends on a quantity the design cannot estimate, and it is not established.
