# The beta_2 audit: is the loading measurable, and is the calibration still doing work?

**Subject:** the identification defect in `three_regressor_audit_9dec.md` section 3.1, raised in Telegram 86799988. The calibration needs the structural same-window loading `beta_2`, and the document proposed measuring it with a univariate regression of `B(t+1)` on `R(t+1)`. That does not recover `beta_2` if the two index windows are correlated.
**Date:** 9 December 2026.
**Status:** algebra only. No market data loaded, no coefficient estimated from returns, no holdout, no alternative specification searched, no preregistration change. Bar stays at 4.3. Appendix A is exact population arithmetic.

**Provenance.** The estimator under audit is mine, from the document accepted in form this evening. The defect is the user's catch, and it is correct.

---

## Verdict

**REVISE.**

**The defect is real.** The univariate estimator converges to `beta_2 + (theta_d + gamma*beta_1)*rho_idx`, not to `beta_2`. The contamination is the delayed transmission passed through the index's own autocorrelation, plus a second term if the basket has own-momentum in the truth, which the primary specification's inclusion of `B(t)` implicitly allows.

**The fix is the conditional coefficient, and it works exactly.** Measured as the coefficient on `R(t+1)` given `R(t)`, `B(t)` and `v_B(t)`, the loading is recovered exactly, together with the transmission and the momentum coefficient.

**On the question that decides this document's future: the calibration is not circular, and it is not redundant, but only because the weights are frozen on the training window.** Within a single window the calibration is a restatement: the auxiliary regression that measures `beta_2` correctly also delivers `theta_d` on that same window, and the calibration reproduces its coefficient to 1e-17. Across the design's split it is not a restatement, because a training-window auxiliary regression cannot estimate the holdout transmission, which is what the 4.3 tests. So the calibration survives on one condition, and it is a sequencing condition: **the weights are estimated on the training window and frozen before the holdout is touched.** If they are ever re-estimated on the holdout, the calibration collapses into the auxiliary regression and should be withdrawn. That is now a stated requirement, not an implementation detail.

---

## 1. Item one: the probability limit of the univariate estimator

### 1.1 The derivation

Let the true relation be the one the specification allows, with the basket's own momentum included because the primary regression carries `B(t)`:

```
B(t+1) = beta_2*R(t+1) + theta_d*R(t) + gamma*B(t) + eps(t+1)
```

with `B(t) = beta_1*R(t) + eps(t)` and `eps` serially uncorrelated and uncorrelated with the index. Regressing `B(t+1)` on a constant and `R(t+1)` alone gives

```
plim b_uni = beta_2 + (theta_d + gamma*beta_1) * rho_idx
```

because `Cov(R(t), R(t+1)) = Cov(B(t), R(t+1)) / beta_1 = rho_idx * Var(R(t+1))`. Two channels contaminate: the delayed transmission, and the basket's own momentum transmitted through the same index autocorrelation. Both arrive multiplied by `rho_idx`, so the defect vanishes only if the index is serially uncorrelated, which is the one thing an index return is known not to be.

### 1.2 The numbers, exactly

Population values, `beta_1 = beta_2 = 0.20`, `theta_d = 0.02`, `Var(R) = 1`:

| `rho_idx` | `gamma` | univariate estimate | `beta_2 + (theta_d + gamma*beta_1)*rho` | true `beta_2` |
| --- | --- | --- | --- | --- |
| 0.05 | 0.0 | 0.201000 | 0.201000 | 0.200 |
| 0.20 | 0.0 | 0.204000 | 0.204000 | 0.200 |
| 0.05 | 0.5 | 0.206000 | 0.206000 | 0.200 |
| 0.20 | 0.5 | 0.224000 | 0.224000 | 0.200 |

At `rho_idx = 0.05` with no momentum the loading is overstated by half a per cent. At `rho_idx = 0.20` with momentum 0.5 it is overstated by twelve per cent. The formula matches the computed values to every printed digit.

### 1.3 What the defect does to the calibration

The loading enters the calibration as `theta_delayed = (theta_hat - psi_3*beta_2)/alpha_3`, so an error `db` in `beta_2` produces an error

```
d theta_delayed = - (psi_3 / alpha_3) * db
```

and since `psi_3` is close to `rho_idx`, the proportional error in the calibrated transmission is approximately

```
-(rho_idx^2 / alpha_3) * (1 + gamma*beta_1/theta_d)
```

which is second order in `rho_idx` but first order in the momentum ratio. Exact numbers, from Appendix A:

| case | calibration error from the univariate loading |
| --- | --- |
| `rho = 0.05`, `gamma = 0`, `theta_d = 0.02` | -0.26 per cent |
| `rho = 0.20`, `gamma = 0`, `theta_d = 0.02` | -4.15 per cent |
| `rho = 0.05`, `gamma = 0.5`, `theta_d = 0.02` | -1.57 per cent |
| `rho = 0.20`, `gamma = 0.5`, `theta_d = 0.02` | -24.89 per cent |
| `rho = 0.05`, `gamma = 0`, `theta_d = 0.04` | -0.26 per cent |

So the defect is small where the index is nearly a random walk and the basket has no own-momentum, and large where it has both. The user's framing is right: a document claiming exactness cannot carry a biased input, whatever the bias turns out to be. But the size is worth recording, because it says the defect is a reason to fix the measurement, not a reason to abandon the calibration.

**One point in the document's defence, offered without weight.** The bias has a factor of `theta_d` in it, so the loading's error shrinks as the transmission shrinks, and under the joint null of no transmission and no own-momentum the univariate estimator is unbiased. It cannot manufacture a positive transmission out of nothing, and its error on a real one is downward, because the loading is overstated and the loading enters the calibration negatively. That is a real property, but it is not a justification, and it does not rescue the estimator: with `gamma` nonzero the bias survives the null entirely.

---

## 2. Item two: measuring the loading conditionally

**Yes, and it must include `B(t)` as well as `R(t)`.**

The minimal clean measurement is the coefficient on `R(t+1)` in

```
B(t+1) = c_0 + beta_2*R(t+1) + theta_d*R(t) + gamma*B(t) + d_v*v_B(t) + u(t+1)
```

estimated on the training window. Under the exclusion condition of section 5, all four coefficients are recovered consistently. Verified exactly in Appendix A: `beta_2 = 0.200000`, `theta_d = 0.020000`, `gamma = 0.500000` on the case where the truth has all three.

**`R(t)` alone is not enough if the basket has own-momentum.** This is the part worth flagging, because it is a second defect in the same place and it is larger than the first. On the `gamma = 0.5` case, conditioning on `R(t)` only, and not on `B(t)`, gives

```
coefficient on R(t) = 0.120
```

against a true `theta_d` of `0.020`. A six-fold error, and in the direction that manufactures a result. The reason is that `B(t)` carries `R(t)` plus noise, so omitting it leaves the basket's own return loading on `R(t)` and the omission lands on the `R(t)` coefficient. So the auxiliary regression needs the same controls as the primary, with the index windows entered separately. The loading and the momentum are jointly identified or not at all.

This matters for the sequencing requirement in the verdict. If the auxiliary regression is run without `B(t)`, the resulting `theta_d` is not a valid benchmark for the calibration either, and a discrepancy between the two would be read as a calibration failure when it is an auxiliary-specification failure.

---

## 3. Item three: circular, redundant, or still useful

This is the item that decides whether the document has a future, so it gets answered before anything is re-derived.

### 3.1 Not circular

Circular would mean using the holdout outcome to construct the estimator, or defining the weights by the quantity they are supposed to recover. Neither happens. `alpha_3` and `psi_3` are ratios of index-return moments against the residualized regressor; they involve no basket next-window return. `beta_2` is a loading of the basket on the index. The calibration is a deterministic function of the holdout coefficient and four training-window quantities, and none of those four is a function of the holdout coefficient.

### 3.2 Redundant within one window, and this is the real finding

The clean measurement of `beta_2` is the regression of 2. If that regression is run, its coefficient on `R(t)` is `theta_d` on the same window. So within one window the calibration computes

```
theta_delayed = (theta_hat - psi_3*beta_2)/alpha_3
```

where `beta_2` comes from a regression that has already produced `theta_d`. Checked exactly: on every case in Appendix A the calibration reproduces that regression's `R(t)` coefficient to within 3e-17. It is an identity, not an independent estimator.

Within one window the calibration therefore adds no identifying content. Worse, any check of the calibration against that regression is vacuous: it is comparing an identity to itself, and it will always agree.

### 3.3 Not redundant across the design's split, which is what saves it

The design does not estimate everything on one window. The primary coefficient comes from the holdout; the weights come from the training window. A training-window auxiliary regression estimates the training-window transmission. It says nothing about the holdout transmission, which is the quantity the 4.3 tests. So the calibration is the only route from the pre-registered holdout coefficient to a holdout transmission, because the alternative route, running the auxiliary regression on the holdout, would put `R(t+1)` in the regression as a regressor, and `R(t+1)` is realized after the entry at `t`. That is not a predictive specification and it is not the pre-registered one.

So the calibration is independently useful on exactly one condition: **the weights are estimated once, on the training window, and frozen before the holdout coefficient is computed.** Under that condition the calibration is a bridge between two disjoint samples and cannot be a restatement. Without it, the calibration is decoration.

This should be written into the design as a sequencing rule alongside the `prior_R` freeze, not left as an implementation detail. And it has a testable consequence: if the frozen training-window weights are later revised using holdout data, the calibration must be withdrawn, not adjusted.

### 3.4 What is still available if the calibration is not adopted

The loading is the only input that cannot be measured without touching the basket's next-window return. It enters the calibration linearly, multiplied by `psi_3`, which is close to `rho_idx` and therefore small. That means a **bounds** route is available that never estimates `beta_2` at all:

```
theta_delayed in [ (theta_hat - psi_3*beta_hi)/alpha_3 , (theta_hat - psi_3*beta_lo)/alpha_3 ]
```

for any range `[beta_lo, beta_hi]` the user is willing to defend for a four-leg FX basket's loading on the index. Every other input is a training-window moment that involves the index, the basket's previous window and the volatility control, but never the basket's next-window return.

Worked on the model's own numbers, `theta_hat = 0.029060`, `psi_3 = 0.04985`, `alpha_3 = 0.9545`, with the loading between 0.10 and 0.40:

```
theta_delayed in [0.00956, 0.02522],  true value 0.020000
```

a factor of four in the loading gives a factor of 2.6 in the transmission, and the true value sits inside. In the units of the requirement, at an index volatility of 1.1 per cent, that is 1.05 to 2.77 bp against a true 2.2 bp.

This is not identification, and it should not be presented as such. It is a bounds argument, and its range is an assumption. But it is decision-relevant in a way the point estimate is not: if the lower bound clears 4.3 the direction survives without measuring the loading, and if the upper bound misses 4.3 it closes. It is the fallback I would recommend if the user prefers not to adopt the calibration at all.

---

## 4. Item four: the calibration re-derived with the correct loading

### 4.1 The estimator

```
theta_delayed = (theta_hat - psi_3*beta_2) / alpha_3
```

with

```
x~      = residual of r_idx(t) on (1, B(t), v_B(t))         training window
alpha_3 = Cov(R(t),   x~) / Var(x~)                          training window
psi_3   = Cov(R(t+1), x~) / Var(x~)                          training window
beta_2  = coefficient on R(t+1) in the auxiliary regression  training window
theta_hat = coefficient on r_idx(t) in the primary regression holdout
```

`beta_2` is now the conditional coefficient of section 2, not the univariate one. `alpha_3` and `psi_3` are unchanged and still involve no basket next-window return, which is why only the loading needed repair.

### 4.2 The estimation error, and why the two samples make it tractable

The weights and the coefficient come from disjoint windows, so their estimation errors are independent, and the variance of the calibrated quantity is

```
Var(theta_delayed) = (1/alpha_3)^2 * Var(theta_hat)  +  Var( (psi_3*beta_2)/alpha_3 )
```

The first term is the holdout coefficient's variance inflated by `1/alpha_3^2`, which is about 1.2 for a plausible basket. The second is the training-window contribution, obtained by the delta method applied to the three weights jointly. With `g = (theta_hat - psi_3*beta_2)/alpha_3`, the gradient with respect to `(alpha_3, psi_3, beta_2)` is

```
(-theta_delayed/alpha_3 ,  -beta_2/alpha_3 ,  -psi_3/alpha_3)
```

so the training-window term is `G' Omega G` with `G` that gradient and `Omega` the joint asymptotic covariance of the three weights, taken from the stacked moment conditions of 4.3.

**The independence of the two windows is what makes this clean**, and it is a direct consequence of the freeze in 3.3. If the weights were estimated on the same window as the coefficient, the two error terms would be correlated and the covariance would have to be carried through the whole stacked system. The design's split does that work for free.

### 4.3 Whether the standard error can carry the auxiliary uncertainty

**Yes.** All the estimators are smooth functions of sample moments over the same observations within each window, so a stacked GMM with a HAC kernel gives the joint covariance of `(alpha_3, psi_3, beta_2)` directly, and the delta method converts it into the calibrated quantity's variance. The steps are:

1. Write the moment conditions for the auxiliary regression of 2 (four coefficients plus the intercept), the residualization, and the two covariance ratios.
2. Stack them; estimate the long-run covariance with a HAC kernel, since the windows overlap and the regressors are serially dependent.
3. Apply the delta method with the gradient of 4.2.
4. Add the holdout term, scaled by `1/alpha_3^2`, using the holdout coefficient's own HAC variance.

Two honest qualifications. The auxiliary contribution is likely to be small relative to the holdout term, because `psi_3` is small and `alpha_3` is near one, so the practical difference between including and excluding it may be a few per cent of the interval. And the HAC kernel choice matters more than usual here, because the regressors are overlapping windows by construction; the design's existing treatment of overlapping observations applies unchanged.

---

## 5. Item five: identities and assumptions, kept apart

### 5.1 What is an identity

- **Frisch-Waugh-Lovell.** `theta_hat = Cov(B(t+1), x~)/Var(x~)` for any controls. Pure algebra.
- **The definitions.** `alpha_3` and `psi_3` as the two covariances against `x~`. Definitions, not assumptions.
- **The decomposition, given the structural model.** `theta_hat = alpha_3*theta_d + psi_3*beta_2` follows from FWL plus the structural model plus the exclusion condition. It is an identity conditional on those, not an empirical finding.

Nothing else in this document is an identity.

### 5.2 What is a structural assumption

**A1, linear conditional mean.** `E[B(t+1) | R(t+1), R(t), B(t), v_B(t)] = beta_2*R(t+1) + theta_d*R(t) + gamma*B(t)`. This is the specification's own hypothesis. It is not testable in full; departures show up as residual structure.

**A2, the exclusion condition.** `E[eps(t+1) | R(t+1), R(t), r_idx(t), B(t), v_B(t)] = 0`. This is the load-bearing assumption and it should be stated in exactly this form, because it is stronger than "no serial correlation". It requires the basket's idiosyncratic next-window return to be unpredictable from the index's current and next windows, from the shifted index window that is the primary regressor, from the basket's own previous window, and from the volatility control. Partly testable: the residual can be checked against lagged index returns and against the volatility control. Not fully testable, because the test would need the counterfactual.

**A3, no other channel.** That the basket's next-window return has no dependence correlated with `x~` beyond the two index windows and the controls. This is A2 restated in the regressor's own terms, and it is the assumption that the whole design rests on. It is not testable inside the sample at all.

**A4, parameter constancy.** `theta_d`, `beta_2` and `gamma` constant over the sample. Testable only as subsample stability.

**The distinction the user asked for.** A1 to A4 are assumptions about the world; the decomposition is algebra conditional on them. So the calibrated transmission is exact arithmetic applied to an assumed model, and its validity is exactly the validity of A1 to A4. Nothing in the calibration can repair a failure of A2 or A3, and no measurement in the training window can detect one.

One consequence worth stating: the calibration converts a coefficient that is biased by a known mechanical channel into one that is not, but it does not make the result assumption-free. It moves the problem from a measured confound to an unmeasured exclusion restriction. That trade is worth making, because the confound is large and measurable while the exclusion restriction is the design's premise, but it should be described as a trade rather than as a repair.

### 5.3 A framing that makes the calibration's job clearer

`r_idx(t)` is `R(t)` observed with an hour-shift error. Part of what `alpha_3` corrects is ordinary attenuation from that measurement error, and the `(1 - lambda)` factor in the closed form is exactly the attenuation. So the calibration is doing two jobs at once: it removes the mechanical overlap, and it corrects the errors-in-variables attenuation in the pre-registered regressor. That is worth knowing, because the second job would exist even if the overlap did not.

---

## 6. Item six: the standard error

Answered in 4.2 and 4.3. In one line: yes, it can be computed with the auxiliary uncertainty included, by a stacked GMM with a HAC kernel on the training window and a delta method that carries the gradient `(-theta_delayed/alpha_3, -beta_2/alpha_3, -psi_3/alpha_3)`; the holdout term enters separately because the windows are disjoint, scaled by `1/alpha_3^2`.

What cannot be done is a closed-form expression for that variance. It depends on the long-run covariance of the auxiliary moments, which is an empirical object. Any claim that the calibrated quantity's standard error is `SE(theta_hat)/alpha_3` alone would be an understatement, because it would omit the training-window estimation of the weights.

---

## 7. What this changes

| Document | Place | Change |
| --- | --- | --- |
| `three_regressor_audit_9dec.md` | §3.1, step 4 | the loading is the conditional coefficient on `R(t+1)` given `R(t)`, `B(t)` and `v_B(t)`, not the univariate one |
| `three_regressor_audit_9dec.md` | §3.1, the four measurements | becomes five, and the fourth needs the auxiliary regression of section 2 |
| `three_regressor_audit_9dec.md` | §3.4, the cost | the standard error now carries two independent error sources, not one |
| `three_regressor_audit_9dec.md` | §7, decisions | a new first decision: whether the weight freeze is written into the design as a sequencing rule |
| `confound_audit_9dec.md` | §4.2 | the loading is a conditional quantity; the table there is otherwise unaffected, since it does not estimate anything |

The decomposition, the conditions C1 to C9, the three concessions and the identification lists are unaffected. The defect was in one measurement, not in the algebra.

---

## 8. Decisions

1. **Whether the weight freeze becomes a written sequencing rule.** This is now the condition on which the calibration's usefulness rests, and it should sit beside the `prior_R` freeze. Without it the calibration should be withdrawn.
2. **Whether the calibration is adopted at all, or the bounds route of 3.4.** The bounds route needs no auxiliary regression on the basket's next-window return, states its assumption as a range for the loading, and is decision-relevant in the same way. It is the weaker instrument, and it is the one I would choose if the user wants the holdout untouched by any auxiliary regression involving `B(t+1)`.
3. **Whether the auxiliary regression's momentum coefficient `gamma` is reported.** It is estimated in the same regression and it tells the user whether the basket has own-momentum, which is the assumption the loading's measurement depends on.
4. **Whether the auxiliary estimation error enters the test statistic**, which follows from whether the 4.3 is applied to the calibrated quantity or to `theta_hat`.
5. **Unchanged:** which quantity carries the 4.3; whether the estimand is total or incremental transmission; whether the decomposition is a diagnostic or a formal criterion; the `prior_R` sequencing.

---

## Appendix A. Exact population verification

Parameters `beta_1 = beta_2 = 0.20`, `s = 0.5` (basket residual variance over index daily variance), and where `gamma` is nonzero the truth contains `gamma*B(t)`. All values are population moments, so there is no sampling error.

| case | univariate loading | formula | conditional loading | conditional `theta` | full regression `(beta_2, theta_d, gamma)` | calibration with correct loading | error from univariate loading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `rho = 0.05`, `gamma = 0`, `theta_d = 0.02` | 0.201000 | 0.201000 | 0.200000 | 0.020000 | (0.200000, 0.020000, 0.000000) | 0.02000000 | -0.261% |
| `rho = 0.20`, `gamma = 0`, `theta_d = 0.02` | 0.204000 | 0.204000 | 0.200000 | 0.020000 | (0.200000, 0.020000, 0.000000) | 0.02000000 | -4.149% |
| `rho = 0.05`, `gamma = 0.5`, `theta_d = 0.02` | 0.206000 | 0.206000 | 0.200000 | 0.120000 | (0.200000, 0.020000, 0.500000) | 0.02000000 | -1.567% |
| `rho = 0.20`, `gamma = 0.5`, `theta_d = 0.02` | 0.224000 | 0.224000 | 0.200000 | 0.120000 | (0.200000, 0.020000, 0.500000) | 0.02000000 | -24.894% |
| `rho = 0.05`, `gamma = 0`, `theta_d = 0.04` | 0.202000 | 0.202000 | 0.200000 | 0.040000 | (0.200000, 0.040000, 0.000000) | 0.04000000 | -0.261% |

Three readings.

**The univariate column matches the formula exactly**, including the momentum term, which is what confirms the derivation of 1.1 rather than merely illustrating it.

**The conditional column recovers the loading exactly in every row**, and the full regression recovers the transmission and the momentum as well. That is the fix, verified.

**The calibration column reproduces the full regression's `theta_d` to 3e-17 in every row**, including the rows where the two-regressor auxiliary regression is six times wrong. That is the redundancy of 3.2 stated numerically: with the loading measured correctly on the same window, the calibration and the auxiliary regression are the same number.

The error column matches the analytic prediction `-psi_3*(theta_d + gamma*beta_1)*rho/(alpha_3*theta_d)` to three decimal places in every row, which is the check that the propagation formula of 1.3 is the right one.

## Appendix B. Why the momentum term appears in the univariate limit

`Cov(B(t), R(t+1)) = beta_1*Cov(R(t), R(t+1)) = beta_1*rho_idx*Var(R)`, and `Var(R(t+1)) = Var(R)`, so the `gamma*B(t)` term contributes `gamma*beta_1*rho_idx` to the univariate coefficient. The two contaminating channels, the delayed transmission and the basket's own momentum, are therefore both proportional to `rho_idx`, and they cannot be separated by any univariate regression on the next window. Separating them requires `R(t)` and `B(t)` in the same regression, which is exactly the auxiliary specification of section 2, and which is also the regression that yields the transmission directly.
