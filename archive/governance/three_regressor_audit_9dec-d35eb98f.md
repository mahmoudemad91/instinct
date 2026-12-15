# Three-regressor audit: does the alpha/psi mapping survive the volatility control?

**Subject:** the one objection left open in `confound_audit_9dec.md`, raised in Telegram 86751011. The primary specification carries `v_B(t)` as well as `B(t)`, and the alpha/psi derivation set `v_B(t)` aside. Whether the mapping survives, and if not, whether an exact training-window calibration exists.
**Date:** 9 December 2026.
**Status:** algebra only. No price panel opened, no market data loaded, no coefficient estimated from market returns, no holdout run, no alternative specification searched, no change to the preregistration. The one-sided bar stays at 4.3. The computations in Appendix A are exact population moments of the stated specification, plus a Monte Carlo on synthetic series; neither uses market data.

**Provenance.** The alpha/psi mapping is my own claim, from the document the user has just accepted in principle. This document is that claim under audit again, on his objection, and the objection is correct.

---

## Verdict

**REVISE.**

Three statements, in order of importance.

**The mapping does not survive in general.** With `v_B(t)` in the regression the coefficient is still an exact two-term mixture, but the weights are no longer functions of the basket's index `R^2` and the index autocorrelation. They are functions of the fuller moment matrix, and the `(R^2, rho_idx)` formulas are valid only under one additional condition that nothing in the specification implies.

**The decomposition itself does survive, unchanged in form.** With both controls in, the coefficient is still `alpha_3*theta_delayed + psi_3*beta_2`, with the two weights defined by two simple observable covariances. So the correction is still a division, and the thing the user accepted in principle, that the coefficient is a mixture rather than a sum, is still right.

**An exact training-window calibration exists, and it needs less than the closed form did.** Both weights, and the loading, are computable from training-window moments of the index, the basket and the volatility control. No holdout, no strategy return, no parameter search, no assumption about hourly covariance structure. The price is precision, not validity: the calibration is a ratio whose denominator is a measurable first-stage coefficient, and if that coefficient is small the calibrated quantity is imprecise.

So: the calibration is approved in form, the weights must be measured rather than computed from `R^2` and `rho_idx`, and the estimator has to be re-specified as a moment ratio with its own standard error. That is a revision to the calibration, not a withdrawal of it.

---

## 1. Item one: the decomposition with both controls

### 1.1 The specification, unchanged

```
B(t+1) = a + theta*r_idx(t) + c*B(t) + d*v_B(t) + e(t+1)
```

with `r_idx(t)` the index's 24-hour return ending at the 16:00 close, `B(t+1)` the basket's return from the 17:00 entry, `B(t)` the basket's return over the previous 24 hours, and `v_B(t)` the basket's volatility over that same previous window.

### 1.2 What the coefficient is

Write `x~` for the part of `r_idx(t)` that the two controls cannot explain:

```
x~ = r_idx(t) - Proj(r_idx(t) | 1, B(t), v_B(t))
```

By Frisch-Waugh-Lovell the coefficient on `r_idx(t)` is

```
theta_hat = Cov(B(t+1), x~) / Var(x~)
```

This is an identity. It holds whatever the controls are, and it does not care whether `v_B` is linear, nonlinear, or a realized variance.

Now use the stated hypothesis about how the basket is generated:

```
B(t+1) = beta_2 * R(t+1) + theta_d * R(t) + eps(t+1)
```

with `R(t)` and `R(t+1)` the index's day-`t` and next-day returns and `eps(t+1)` the basket's idiosyncratic component. Substituting into the identity:

```
Cov(B(t+1), x~) = beta_2 * Cov(R(t+1), x~) + theta_d * Cov(R(t), x~) + Cov(eps(t+1), x~)
```

and the last term is zero whenever `eps(t+1)` has conditional mean zero given the information available at `t`, which includes `r_idx(t)`, `B(t)` and `v_B(t)`. So

```
theta_hat = alpha_3 * theta_d + psi_3 * beta_2
```

with

```
alpha_3 = Cov(R(t),   x~) / Var(x~)
psi_3   = Cov(R(t+1), x~) / Var(x~)
```

**This is the answer to item one.** The two-regressor decomposition was a special case of it: with `v_B` dropped, `x~` becomes the residual on `B(t)` alone, and the two coefficients `alpha_3` and `psi_3` become exactly the `alpha` and `psi*rho_idx` of the previous document. That is checked numerically in Appendix A, and it is worth stating because it shows the previous formula was not wrong, only a special case.

Three things follow.

- **The form is preserved.** The coefficient is still a two-term mixture, still linear in the delayed transmission and in the same-window loading, and still separable by a division.
- **The weights move.** `alpha_3` and `psi_3` are no longer functions of `(R^2, rho_idx)`. They depend on the joint behaviour of `v_B` with the index returns, which the previous document's derivation set to zero by omission.
- **The mechanical term is `psi_3*beta_2`, not `psi_3*beta*rho_idx`.** Two changes at once: the weight changes, and the loading is the same-window loading of `B(t+1)`, which is `Phi` in the earlier notation, not `beta` alone. That second change is a gain: `Phi` no longer has to be separated from the fast transmission, because the empirical route measures the total same-window loading directly.

### 1.3 The same thing as an instrumental-variable estimator

The decomposition has a compact equivalent that is useful for the identification section and for the standard error:

```
theta_delayed = Cov( B(t+1) - beta_2*R(t+1), x~ ) / Cov( R(t), x~ )
```

Read it as a just-identified instrumental-variable estimator: dependent variable `B(t+1) - beta_2*R(t+1)`, regressor `x~`, instrument `R(t)`. The instrument is relevant when `Cov(R(t), x~) != 0`, which is the same condition as `alpha_3 != 0`, and it is valid when `eps(t+1)` is uncorrelated with `R(t)`, which the hypothesis gives. So the identification of the delayed transmission rests on one exclusion and one relevance condition, both of them measurable, and neither of them requiring the hourly covariance structure.

---

## 2. Item two: the exact conditions under which the old mapping survives

### 2.1 One condition, not a family

Write `x~_1` for the residual of `r_idx(t)` on `B(t)` alone, so the two-regressor weights are `alpha = Cov(R(t), x~_1)/Var(x~_1)` and `psi*rho_idx = Cov(R(t+1), x~_1)/Var(x~_1)`. Write `delta` for the coefficient on `v_B(t)` in the projection of `r_idx(t)` on `(1, B(t), v_B(t))`, and `u` for the residual of `v_B(t)` on `(1, B(t))`. Then

```
x~ = x~_1 - delta*u
```

and the exact relation between the two sets of weights is

```
alpha_3 = [alpha*V1 - delta*Cov(R(t),   u)] / [V1 - delta^2*Vu]
psi_3   = [psi*rho*V1 - delta*Cov(R(t+1), u)] / [V1 - delta^2*Vu]
```

with `V1 = Var(x~_1)` and `Vu = Var(u)`. Both are verified to machine precision in Appendix A.

**The condition is `delta = 0`.** That is sufficient and, in the only sense that matters here, it is also the right way to state necessity: if `delta = 0` then `x~ = x~_1`, so `alpha_3 = alpha` and `psi_3 = psi*rho` exactly, whatever relation `v_B` has with `B(t+1)`. Note what this says: the volatility control does not have to be irrelevant to `B(t+1)`. It only has to be irrelevant to the *regressor*. A control that predicts the dependent variable but is orthogonal to the residualized regressor changes the fit and the standard errors, not the coefficient.

In words: **the volatility control leaves the mapping intact exactly when it adds nothing to the linear prediction of the index return once the basket's own previous return is known.**

### 2.2 Three cases where it holds exactly, and one where it does not

**Case A: `v_B(t)` is a linear function of `B(t)`.** Then `delta = 0` by construction, because `v_B` is in the span of the control. This is the trivial case, but it is the boundary of the region where the mapping is safe, and it is verified exactly in Appendix A.

**Case B: `v_B(t)` is uncorrelated with `r_idx(t)` given `B(t)`.** Same conclusion by definition. Not plausible for a volatility measure computed over the same window, but it is the clean statement of the condition.

**Case C: the increments are jointly normal.** This one matters. If the index's hourly increments and the basket's idiosyncratic increments are jointly normal, then a realized-variance control is *exactly* uncorrelated with any linear return functional, because every third central moment of a zero-mean Gaussian vector is zero. So `Cov(r_idx(t), v_B(t)) = 0` and `Cov(B(t), v_B(t)) = 0` exactly, hence `delta = 0` exactly, hence the two-regressor mapping survives the volatility control with no error at all. Under the data-generating process used in the previous document, which was Gaussian at the hourly scale, the objection the user raises has an answer of exactly zero. That is why the omission did not show up as a numerical discrepancy there: in that model there is nothing to show up.

Case C also tells us what breaks it. Nonzero skew in the increments, a nonzero drift, or any relation between the level of returns and their dispersion that operates through the same hours. Under those, `delta` is not zero, and the size of the error is first order in `delta`.

**Case D: `v_B(t)` is genuinely correlated with the residualized regressor.** Then the mapping fails, and the failure is measurable. Appendix A gives exact numbers for a family of such controls: at `delta` around 0.24 the old weights mis-calibrate the transmission by 0.09 per cent; at `delta` around 0.98 the error is 4.1 per cent; at the largest value in the family, 7.1 per cent. The mechanical term moves too, from 0.009970 to 0.009624 in the last case, so the confound's own size is not immune.

**I do not know which case the data are in.** That is the honest position, and it is the reason the next section matters more than this one. `delta` is one regression away, it is a training-window quantity, and until it is measured the mapping is a formula with an unmeasured validity condition.

### 2.3 The condition list, updated

The previous document listed eight conditions, C1 to C8. With `v_B` in the regression the list changes in two places.

- **C4 is withdrawn.** It read "the volatility control does not perturb the coefficient". That is no longer an assumption to be checked; it is the question this document answers, and the answer is a condition, C9.
- **C9 is added.** `delta = 0`: the volatility control adds nothing to the linear prediction of `r_idx(t)` given `B(t)`. Testable on the training window with one regression, and it is the only condition in the list that concerns the third regressor.

C1, C2, C3, C5, C6, C7 and C8 are unchanged. C1, the equicorrelated hourly structure, remains necessary only for the *closed-form* `(R^2, rho_idx)` version of the weights, and it is no longer necessary at all for the empirical version in section 3. That is the main thing this document gains.

---

## 3. Item three: is an exact training-window calibration possible?

**Yes, and it is exact under weaker conditions than the closed form needed.**

### 3.1 The four measurements

All four are training-window computations. None uses a strategy return, a position, a cost model, or the holdout.

1. Residualize the regressor: regress `r_idx(t)` on a constant, `B(t)` and `v_B(t)`; keep the residual `x~`.
2. `alpha_3`: regress `R(t)` on `x~` with no constant, since `x~` has mean zero. The slope is `alpha_3`.
3. `psi_3`: regress `R(t+1)` on `x~` with no constant. The slope is `psi_3`.
4. `beta_2`: regress `B(t+1)` on a constant and `R(t+1)`. The slope is the same-window loading.

Then

```
theta_delayed = (theta_hat - psi_3*beta_2) / alpha_3
```

with `theta_hat` the coefficient the primary regression already produces.

### 3.2 What it needs

Three things, and they are weaker than what the closed form needed.

- **A linear conditional mean for the basket's next-window return in `(R(t+1), R(t))`.** This is the specification's own hypothesis, not an extra assumption.
- **A martingale-difference residual:** `E[eps(t+1) | information at t] = 0`. This is the serial-uncorrelatedness condition C3, and it is what makes `Cov(eps(t+1), x~) = 0`. It survives heteroskedasticity, GARCH and leverage in the basket's own volatility, because those affect the dispersion of `eps`, not its conditional mean. They affect the standard error, not the probability limit.
- **`alpha_3 != 0`.** The relevance condition. This is the calibration's real exposure, and it is discussed in 3.4.

### 3.3 What it does not need

- No equicorrelated hourly structure. No `lambda = (1-rho_idx)/24`. No Gaussianity. No assumption that `v_B` is exogenous, linear, or correctly specified, beyond its role as a control.
- No separation of the same-window loading into a contemporaneous part and a fast transmission part, because `beta_2` measures the total.
- No holdout, no strategy return, no parameter search. The four measurements are moments of series the design already holds.

This is a strict improvement on the previous document's position, and it is worth being explicit about why. The previous document needed the hourly structure because it derived the weights analytically. The weights do not have to be derived analytically. They can be measured, and measurement needs only the two conditions in 3.2.

### 3.4 What it costs, and the one way it fails

The calibration is a ratio, and its precision is governed by the denominator. Three consequences.

**Sampling error propagates and is larger than the regression's own.** `theta_delayed` is a smooth function of four estimated quantities, so its standard error comes from the delta method, and the dominant term carries a factor `1/alpha_3`. If `alpha_3` is 0.9 the inflation is modest; if it is 0.2 the calibrated quantity is unusable no matter how precise the regression is. The standard error has to be reported with the calibrated estimate, and it has to include the auxiliary estimation, not just the primary regression's own variance.

**The IV reading makes the failure mode standard.** `alpha_3` is the first-stage coefficient in 1.3, so a small `alpha_3` is a weak instrument, with everything that implies: wide intervals, and a point estimate that can sit far from the truth even when the sample is large. The design should pre-commit to a relevance threshold for `alpha_3` before it looks at the holdout, in the same way it has a threshold for the main test. I am not proposing a number.

**It is exact only under the hypothesis it is testing.** The split attributes the whole of `Cov(B(t+1), x~)` to two channels: the same-window loading on `R(t+1)` and the delayed loading on `R(t)`. If the basket's next-window return also depends on something else correlated with `x~`, for example a delayed response at a different lag, a nonlinear term in the index return, or a second factor that `v_B` only partly controls, then the split is wrong and nothing in the training window reveals it. This is not a defect of the calibration; it is the identification limit of the whole design, and it was already true of the closed form. What changes is that the limit is now visible as a statement about the residual, rather than hidden inside a structural assumption about hours.

---

## 4. Item four: a sensitivity comparison is not a justification

The user asked for this distinction to be held rather than blurred, and it should be held in both directions.

**A comparison of the regression with and without `v_B(t)` is a statement about the sample.** It answers "did the estimate move when I added a control", and it cannot answer "is the correction mathematically valid". Three reasons.

- Both estimates are contaminated by the same confound. Their difference mixes the change in the confound's weight with the change in everything else, and the confound is the larger object in both.
- The comparison is one draw. A small difference is consistent with a large `delta` that happens to offset, and a large difference is consistent with `delta` near zero but a noisy sample.
- It has no null. There is no value of the difference that the mapping predicts, so there is nothing to compare the observed difference against.

**A small difference therefore does not license the old weights, and a large one does not condemn the new ones.** That is the trap the user is guarding against, and it is a real one: it would be easy to run both regressions, see the coefficient move by a tenth of a basis point, and declare the objection settled. It would not be settled; it would be untested.

**The mathematical justification is a different object.** It is the FWL identity of 1.2 plus the two measured weights of 3.1. Those give an exact decomposition of the coefficient the regression actually produces, under the conditions of 3.2, and they are what makes the calibration a correction rather than a guess. The justification stands or falls on `delta` and on the residual condition, not on how much the estimate moved.

**Where the sensitivity comparison is legitimately useful.** Two places, both diagnostic. First, it is a cheap check that `v_B` is doing anything at all: if the coefficient is identical to five decimal places, `delta` is probably near zero, and C9 is probably satisfied, which is worth knowing. Second, it is a stability check on the calibration: the calibrated quantity should be close under both specifications if the calibration is doing its job, and a large discrepancy is a signal that `alpha_3` is small or that the controls are collinear. Neither of these is a justification, and neither should be reported as one.

---

## 5. Item five: identification restated

Three lists, kept separate.

### 5.1 Identified by the regression alone

- `theta_hat`, the coefficient on `r_idx(t)`. One number.
- `c` and `d`, the coefficients on `B(t)` and `v_B(t)`. Estimated, not of interest, and not interpretable as transmission for the same post-treatment reason as `theta_hat`.
- Nothing else. In particular the regression alone cannot separate `theta_delayed` from the mechanical term, because it delivers one equation in two unknowns.

### 5.2 Supplied by auxiliary measurements

- `alpha_3`, `psi_3`, `beta_2`, from the four training-window regressions of 3.1. With them, `theta_delayed` is identified, exactly, under the conditions of 3.2.
- `delta` and `V1`, `Vu`, `Cov(R(t),u)`, `Cov(R(t+1),u)`, if the question is instead whether the `(R^2, rho_idx)` formulas can be used. With them the two sets of weights are related exactly, by the formula in 2.1.

The distinction between these two routes matters. The first identifies the estimand and needs no structural assumption about hours. The second identifies only the *error* in the closed-form shortcut, and is worth computing solely to know whether the shortcut was ever safe.

### 5.3 Conditional on the data-generating assumptions

- **The split itself.** That the basket's next-window return has no channel correlated with `x~` other than `R(t+1)` and `R(t)`. This is the design's hypothesis, and it is not testable inside the sample.
- **Constancy of `theta_delayed` and `beta_2` over the window** (C6). Untestable from one sample, checkable only by subsample stability.
- **That `v_B(t)` is a control and not a channel.** It is a function of the basket's path over `[t-1, t]`, so if part of the transmission is fast, `v_B` contains it, exactly as `B(t)` does. The estimand remains the delayed component incremental to the same-window response and to the same-window volatility. This is the post-treatment problem in a second guise, and it does not go away.
- **Linearity in the index return** (C7), and no further interaction (C8).
- **The equicorrelated hourly structure (C1), for the closed form only.** Not for the calibration of 3.1.

One thing that is *not* conditional: the sign and approximate size of the confound. Both versions of the weights put the mechanical term near `beta*rho_idx`, and both put the transmission's attenuation below one. That conclusion has now survived two rounds of correction.

---

## 6. What changes elsewhere

| Document | Place | Change |
| --- | --- | --- |
| `confound_audit_9dec.md` | §2.5, the closed form | valid only with `v_B` absent, or with `delta = 0`. It is the special case `delta = 0` of the decomposition in 1.2 |
| `confound_audit_9dec.md` | §3.1, the weights table | unchanged as a statement about the two-regressor model; it is not the primary specification's weights |
| `confound_audit_9dec.md` | §5, condition C4 | withdrawn, replaced by C9 |
| `confound_audit_9dec.md` | §8, decision 5 | the four auxiliary measurements become six: the four in 3.1 plus `delta` and the relevance check on `alpha_3` |
| `round3_audit_9dec.md` | §2.5 | the mechanical part is `psi_3*beta_2`, and with `v_B` in the model neither factor is the one named there |

Nothing in this document changes the round-three findings on the 23-hour overlap, the 15:00 placebo, R5, the power correction or the DST correction.

---

## 7. Decisions

1. **Whether the calibration is adopted in the empirical form of 3.1.** This is now the only form in which it is exact for the primary specification. The closed-form `(R^2, rho_idx)` version should be reported, if at all, as an approximation whose error is measured by `delta`.
2. **Whether `delta` is measured before or after the holdout.** I recommend before, for the same reason as the other auxiliary measurements: it is a training-window regression, it decides whether the previous document's tables apply at all, and it costs nothing.
3. **Whether a relevance threshold for `alpha_3` is pre-registered.** Without one, a small `alpha_3` produces a calibrated estimate with a wide interval and no rule for what to do about it. I do not propose the number.
4. **Whether the standard error for the calibrated quantity is required at all.** If the 4.3 is applied to `theta_delayed` rather than `theta_hat`, the auxiliary estimation error belongs in the test statistic. If it is applied to `theta_hat`, the calibration is descriptive and the standard error is optional.
5. **Unchanged from before:** which quantity carries the 4.3; whether the estimand is total or incremental transmission; whether the decomposition is a diagnostic or a formal criterion; sequencing.

---

## Appendix A. Exact population verification

All numbers are exact population moments of the specification, computed from the implied covariance matrix of a 72-hour index path, so there is no sampling error in any of them. Parameters: `rho_idx = 0.05`, `beta_1 = beta_2 = 0.20`, `s = 0.5` (basket residual variance over index daily variance), `theta_d = 0.02`, so `R^2 = 0.0741` and the closed-form weights are `alpha = 0.9545`, `psi*rho_idx = 0.04985`.

`v_B` is a linear proxy, `m*x + w` with `w` independent noise, so that every moment is exact. `m` is a vector of loadings on the 72 hourly increments. The row "in the span" takes `v_B = 0.5*B(t) + w`, which is the boundary case of 2.2.

| `v_B` | `delta` | `alpha_2` | `alpha_3` | `psi_2` | `psi_3` | `theta_hat` | old-weight calibration error |
| --- | --- | --- | --- | --- | --- | --- | --- |
| absent | 0 | 0.9545 | 0.9545 | 0.04985 | 0.04985 | 0.029060 | 0.00% |
| in the span of `B(t)` | 0.0000 | 0.9545 | 0.9545 | 0.04985 | 0.04985 | 0.029060 | 0.00% |
| `0.05` x last 6 hours | 0.2392 | 0.9545 | 0.9539 | 0.04985 | 0.04982 | 0.029042 | -0.09% |
| `0.10` x last 6 hours | 0.4583 | 0.9545 | 0.9521 | 0.04985 | 0.04975 | 0.028993 | -0.35% |
| `0.20` x last 6 hours | 0.7845 | 0.9545 | 0.9462 | 0.04985 | 0.04951 | 0.028825 | -1.23% |
| `0.50` x last 6 hours | 0.9761 | 0.9545 | 0.9267 | 0.04985 | 0.04870 | 0.028275 | -4.11% |
| `1.00` x last 6 hours | 0.6988 | 0.9545 | 0.9127 | 0.04985 | 0.04812 | 0.027879 | -6.18% |
| `2.00` x last 6 hours | 0.3917 | 0.9545 | 0.9067 | 0.04985 | 0.04787 | 0.027709 | -7.08% |
| `s = 0.02`, `1.00` x last 6 hours | 0.2110 | 0.8314 | 0.8080 | 0.04671 | 0.04569 | 0.025298 | -4.04% |

Read across any row: `alpha_3*theta_d + psi_3*beta_2` reproduces `theta_hat` to within 1.7e-17 in every case, including the rows where `v_B` is present and strongly correlated. That is the decomposition of 1.2, checked.

Read down the `delta` column: `alpha_3` departs from `alpha_2` monotonically in `delta` at small `delta`, and the departure is what the calibration error measures. The last two rows of the `m` family show `delta` falling again as the control becomes large, because a large `m` on the last six hours makes `v_B` look more like `B(t)` and pushes it back towards the span case. That is the condition of 2.1 visible in the numbers: the closer the control is to the control already in the model, the less it can do.

The sensitivity formula of 2.1 was checked against every row: predicted `alpha_3` and `psi_3` agree with the computed values to within 5.6e-16.

**A limitation worth recording.** The Monte Carlo cannot verify any of this. At 150,000 synthetic draws the coefficient itself moves between 0.0281 and 0.0333 across seeds, because the numerator is dominated by a covariance near 0.25 against a variance of 25. What the Monte Carlo can do is confirm the *direction* of the `delta` question: with a realized-variance control built from Gaussian increments, `delta` came back at -0.0004 and +0.0009 on two seeds, indistinguishable from the exact zero that Case C of 2.2 predicts, and it stayed there when a leverage effect was introduced into the volatility process. The exact population computation is the check that matters; the Monte Carlo is there to catch coding errors, and it caught one in the previous document.

## Appendix B. The sensitivity formula

With `x~_1` the residual of `r` on `B(t)`, `u` the residual of `v_B` on `B(t)`, and `delta = Cov(x~_1, u)/Var(u)`:

```
x~ = x~_1 - delta*u
Var(x~)      = V1 - delta^2*Vu
Cov(R(t), x~)   = Cov(R(t), x~_1)   - delta*Cov(R(t), u)
Cov(R(t+1), x~) = Cov(R(t+1), x~_1) - delta*Cov(R(t+1), u)
```

Dividing gives the two expressions in 2.1. Since `Cov(R(t), x~_1) = alpha*V1` and `Cov(R(t+1), x~_1) = psi*rho_idx*V1`, the departure from the old weights is first order in `delta` for small `delta`, with a second-order correction from the denominator. The four quantities that appear, `delta`, `Vu`, `Cov(R(t),u)` and `Cov(R(t+1),u)`, are all training-window moments of observed series, so the size of the error in the closed-form shortcut is measurable without estimating anything from a strategy return.
