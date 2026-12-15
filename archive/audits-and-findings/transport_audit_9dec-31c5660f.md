# The transport audit: can a training-window calibration identify a holdout coefficient?

**Subject:** the objection in Telegram 87086616. The frozen-weight calibration applies training-window weights to a holdout decomposition, and nothing established that the holdout's weights are the training's. Constant structural coefficients do not imply constant projection weights.
**Date:** 9 December 2026.
**Status:** algebra and synthetic arithmetic only. No market data, no coefficient estimated from returns, no holdout inspected, no backtest, no specification search, no preregistration change. The bar stays at 4.3. Every number below is population arithmetic on the stated structure, not evidence about any market.

**Provenance.** The frozen-weight calibration is mine. The objection is the user's, and it is correct.

---

## Verdict

**NOT IDENTIFIED.**

The frozen-weight calibration does not identify the holdout transmission. It is a transported approximation: a fixed affine transformation of the holdout coefficient, which recovers the transmission only if the holdout's projection weights equal the training's. Nothing implies that, and the assumption that would imply it, stationarity of the joint distribution across the split, is the very assumption the split exists to avoid relying on.

Three findings, in order of how much they cost.

**The failure is asymptotic, not sampling.** When the weights differ the transported estimator converges to the wrong number, and it converges there faster as either window grows. More data in either sample makes the error sharper, not smaller. This is the difference between an estimator that is noisy and one that is biased, and no variance calculation repairs it.

**The error is large at plausible drift.** Under the stated structure the mechanical weight is `psi*rho_idx`, which equals `rho_idx` to within 2 per cent across the plausible range of basket loadings, so the confound is essentially the index's own autocorrelation times the basket's loading. A drift of one percentage point in that autocorrelation moves the calibrated transmission by about 10 per cent at a loading of 0.2, and a drift from 0.05 to 0.10 moves it by 52 per cent. Loading drift is comparable: 0.20 to 0.25 gives 13 per cent.

**The precision cost alone probably decides the design.** Item four asked whether training and holdout errors are independent. They are not, but the larger problem is that they need not be independent to be fatal: the training-window estimate of the index autocorrelation enters the calibration multiplied by the loading, and its sampling variance is of the same order as, or larger than, the holdout coefficient's. On the design's own numbers that inflates the standard error of the calibrated quantity by 1.2 to 2.8 times at a loading between 0.2 and 0.4, and by four times at 0.6, which raises the effect needed to clear 4.3 by the same factor. The calibration is least precise exactly where the design needs it most, at small transmissions.

What survives: the within-window decomposition, which is an identity and is unaffected. The bounds route, provided it is widened to cover weight drift. And the preregistered test on `theta_hat`, unchanged, with both weights stated.

---

## 1. Item one: the holdout decomposition, and what transporting it requires

### 1.1 The holdout identity

Within the holdout, with everything computed from holdout moments,

```
x~_H      = residual of r_idx(t) on (1, B(t), v_B(t))      holdout
alpha_H   = Cov_H(R(t),   x~_H) / Var_H(x~_H)
psi_H     = Cov_H(R(t+1), x~_H) / Var_H(x~_H)
theta_hat_H = Cov_H(B(t+1), x~_H) / Var_H(x~_H)
```

and the decomposition of the previous document holds with holdout weights:

```
theta_hat_H = alpha_H * theta_d,H + psi_H * beta_2,H
```

This is exact. It is the same identity as before, applied to the holdout's own moments and the holdout's own structural parameters.

### 1.2 The estimator under audit

```
theta_d_hat = (theta_hat_H - psi_T * beta_2,T) / alpha_T
```

Substituting the holdout identity gives the exact expression for what this estimator converges to:

```
theta_d_hat -> (alpha_H / alpha_T) * theta_d,H  +  ( psi_H*beta_2,H - psi_T*beta_2,T ) / alpha_T
```

### 1.3 The stability conditions, named

The estimator recovers `theta_d,H` if and only if all three of the following hold:

- **S1, loading stability:** `beta_2,H = beta_2,T`.
- **S2, first weight stability:** `alpha_H = alpha_T`.
- **S3, second weight stability:** `psi_H = psi_T`.

and, for the target to be well defined at all,

- **S4, transmission stability:** `theta_d,H = theta_d,T`, otherwise the design has two different parameters and the question of which one the 4.3 applies to is unresolved.

S1 is a statement about a structural coefficient. S2 and S3 are statements about projection weights, which are functions of the joint second moments of `(r_idx, B(t), v_B, R(t), R(t+1))`. That distinction is the subject of item three, and it is where the objection bites: S1 can hold while S2 and S3 fail, because a constant structural model with a changing joint distribution has constant parameters and changing weights.

**What would imply S2 and S3.** Stationarity of that joint distribution across the split. Not stationarity of the parameters, stationarity of the second moments: the basket's index `R^2`, the index's autocorrelation, the volatility control's covariance with the regressor set, and the variances that normalise them. Under the equicorrelated structure of the earlier documents these collapse to `R^2` and `rho_idx`, which is why those two quantities are the ones to watch, and why the drift table in Appendix B is a table in `(R^2, rho_idx)`.

**The honest form of the conclusion.** The only assumption that delivers S2 and S3 exactly is that the joint distribution did not change between the two windows. A design that splits its sample chronologically precisely because it does not trust that assumption cannot then assume it to justify its estimator.

---

## 2. Item two: would freezing the residualization coefficients solve it?

**No, and it changes the estimand without saying so.**

The proposal would be to residualize the holdout regressor using the training regression coefficients rather than holdout ones:

```
x~_frozen = r_idx - b_T' Z,      Z = (B(t), v_B(t))
```

with `b_T` the training-window coefficients. Then `x~_frozen = c' Z_full` with `Z_full = (r_idx, B(t), v_B)` and `c = (1, -b_T)`, a fixed vector. Regressing `B(t+1)` on `x~_frozen` gives

```
c' Cov_H(Z_full, Z_full) beta_H  /  c' Cov_H(Z_full, Z_full) c
```

where `beta_H` is the vector of holdout coefficients on `(r_idx, B(t), v_B)`. That is a **weighted average of the holdout coefficients on the regressor and on its controls**, not the coefficient on the regressor.

So freezing the residualization does not reproduce the preregistered estimator. It replaces it with a linear combination that silently includes the coefficient on `B(t)`, which in the truth is the basket's own momentum `gamma`, a number that has nothing to do with the transmission and is not small. The preregistered estimand would be replaced by another one, and the replacement would be invisible in the reported figure.

**The consequence is structural.** For the preregistered estimand, the residualization must be done inside the holdout, because the preregistered coefficient is defined by holdout partialling. That forces holdout weights in the decomposition, which forces the transport problem of item one. There is no version of this that both keeps the preregistered estimand and uses training weights. The choice is between a correctly specified estimator with holdout weights and an approximation with training weights.

**The one thing freezing would buy.** If the weights were frozen and the residualization also frozen, the transformation of the holdout data would be a fixed linear map, and the test statistic would remain a monotone transform of a fixed linear functional of the holdout sample. That preserves a pre-registered null distribution in a way that holdout weights do not. It is a real property, and it is the property that the design should care about if it wants the 4.3 to mean what it says. But it is a property of the *test*, not of the estimand, and the estimand has changed.

---

## 3. Item three: structural stability against projection-weight stability

### 3.1 The two objects

**Structural parameters:** `theta_d`, `beta_2`, `gamma`. These are coefficients of the conditional mean. A model can have all three constant forever.

**Projection weights:** `alpha`, `psi`. These are ratios of second moments of the observed variables. They are not parameters of the model at all; they are properties of the sample's joint distribution. They can move with no structural change whatsoever: if the basket's idiosyncratic variance rises, `R^2` falls, and `alpha` moves, with `theta_d` and `beta_2` untouched.

### 3.2 Which moments must be stable

Under the equicorrelated structure, and to the accuracy that matters, the weights are functions of two numbers:

```
alpha  = (1 - lambda) * u / (u + 2*lambda - lambda^2)
psi*rho = rho * (u + lambda) / (u + 2*lambda - lambda^2)
```

with `u = (1 - R^2)/R^2` and `lambda = (1 - rho)/24`. So the moments that must be stable are:

- the basket's index `R^2`, which carries the basket's idiosyncratic variance relative to the index's;
- the index's daily autocorrelation `rho_idx`;
- and, outside the equicorrelated case, the volatility control's covariances with the regressor set, which is the `delta` of the previous audit.

### 3.3 The first-order facts, which are simple and were not stated before

Two regularities in the tables of Appendix B are worth isolating because they determine everything.

**`psi*rho` is essentially `rho`.** At `R^2 = 0.074`: 0.04985 against 0.05, 0.09971 against 0.10, 0.19949 against 0.20, all within 0.3 per cent. Across the whole table, up to `R^2 = 0.30`, the worst departure is 1.7 per cent. So the mechanical term is, to any accuracy the design can use,

```
mechanical term  =  rho_idx * beta_2
```

which is a much simpler statement than the previous documents made: **the confound is the index's own autocorrelation multiplied by the basket's index loading.** That is also the most portable sentence in this whole series, because both factors are quantities a reader can picture.

**`alpha` is nearly flat.** Across `R^2` from 0.03 to 0.30 and `rho` from 0 to 0.20, `alpha` moves only between 0.926 and 0.965. So the transmission weight is robust to distributional drift in a way the mechanical weight is not.

The consequence for transport: **the error is dominated by the drift in `rho*beta_2`, not by the drift in `alpha`.** That is the opposite of what one would guess from the formula, where `alpha` sits in the denominator.

### 3.4 The size of the transport error

Population arithmetic on the stated structure, with a true transmission of 0.02 in both windows and a loading of 0.20 unless stated. Full table in Appendix B.

| what changes between the windows | calibrated transmission | error |
| --- | --- | --- |
| nothing | 0.020000 | 0.00% |
| `R^2` 0.074 to 0.15 | 0.019814 | -0.93% |
| `R^2` 0.074 to 0.30 | 0.019343 | -3.29% |
| `rho` 0.05 to 0.06 | 0.022099 | +10.50% |
| `rho` 0.05 to 0.10 | 0.030498 | +52.49% |
| `rho` 0.05 to 0.03 | 0.015802 | -20.99% |
| loading 0.20 to 0.25 | 0.022611 | +13.06% |
| loading 0.20 to 0.30 | 0.025223 | +26.11% |
| `R^2` 0.15, `rho` 0.06, loading 0.25 | 0.025031 | +25.15% |

A one percentage point drift in the index's autocorrelation is not an exotic scenario. It is smaller than the sampling error of that autocorrelation over a decade of daily data, and it is far smaller than the regime changes a decade contains. The same is true of a 0.05 drift in a four-leg basket's index loading.

### 3.5 What can be tested, and when

**On the training window only:** the stability of `alpha` and `psi` within the training window, by subsample; the sampling error of the training estimates; and the sensitivity of the calibration to plausible ranges of `R^2`, `rho` and the loading, which is arithmetic and needs no data.

**Only after the holdout, and only descriptively:** the holdout's `alpha_H`, `psi_H` and `beta_2,H`. These are computable on holdout data **without touching a strategy return**, because they involve index returns, basket returns and the volatility control, and never the trading rule. So the transport error is measurable after the fact.

That is worth stating carefully, because it is the one piece of good news and it does not go where one would want. The drift can be measured, so the approximation can be reported with its own error. But measuring the holdout weights and loading also delivers `theta_d,H` directly:

```
theta_d,H = (theta_hat_H - psi_H*beta_2,H) / alpha_H
```

So the moment the transport error becomes measurable, the exact holdout decomposition becomes available. The transported estimator is therefore either unnecessary, because the exact one is computable from the same data, or unjustified, because the exact one is not admissible under the preregistration. Those are the only two positions, and neither is "the transport identifies the holdout transmission".

---

## 4. Item four: independence, withdrawn, and a larger problem in the same place

### 4.1 The claim was wrong

The previous document said the training and holdout estimation errors are independent because the windows are disjoint. **Withdrawn.** Disjoint chronological samples do not give independence when:

- the regressors are 24-hour windows that overlap by 23 hours, so observations adjacent to the boundary share increments;
- the index return is serially correlated, so the moment functions are serially correlated;
- volatility is persistent, so the moment functions share a common scale factor across the boundary even where the returns themselves are uncorrelated.

The correct variance retains the cross-sample covariance:

```
Var(theta_d_hat) = Var(theta_hat_H)/alpha_T^2
                 + Var(psi_T*beta_2,T)/alpha_T^2
                 - 2*Cov(theta_hat_H, psi_T*beta_2,T)/alpha_T^2
```

The cross term is estimable, because both windows are in hand: a HAC estimator run over the concatenated series with a kernel spanning the boundary delivers it directly. It is not zero, and its sign is not known in advance.

### 4.2 The purge gap

A purge gap reduces the cross-boundary covariance but does not eliminate it. Its length should be set by the estimated autocorrelation of the moment functions, and the criterion should be written down: for example, that the estimated cross-boundary covariance is below some stated fraction of the within-sample variance. That is a judgement, and it should be reported as one, not presented as a theorem. Any gap shorter than a few trading days leaves direct overlap in the 24-hour windows, so a one-day gap is not a gap.

### 4.3 The larger problem, which the independence question was standing in front of

Retaining the cross term is a correction to the variance. The dominant term is a different one, and it does not involve the cross-sample covariance at all.

The mechanical weight is `rho*beta_2` to within 2 per cent, and `rho_idx` is a small number estimated with a large relative error. Its sampling variance is approximately `(1 - rho^2)/n_T`, which for a training window of about a thousand weekday observations is around 0.03 in standard deviation against a value of 0.05. So the mechanical term's standard error is roughly `beta_2 * 0.03`, and after dividing by `alpha` it is the dominant contribution to the calibrated quantity's variance whenever the loading is not tiny.

Writing `t` for the t-statistic the design would achieve on the holdout coefficient at its bar, so `SE(theta_hat_H) = theta/t`, the variance ratio is

```
training contribution / holdout contribution  =  beta_2^2 * t^2 / (n_T * theta^2)
```

and the standard error of the calibrated quantity is inflated by the square root of one plus that ratio. At `t = 4.3` and `n_T = 1,072` weekday observations:

| loading | transmission | variance ratio | SE inflation |
| --- | --- | --- | --- |
| 0.20 | 0.010 | 6.9 | 2.81 |
| 0.20 | 0.020 | 1.7 | 1.65 |
| 0.20 | 0.040 | 0.4 | 1.20 |
| 0.40 | 0.020 | 6.9 | 2.81 |
| 0.40 | 0.040 | 1.7 | 1.65 |
| 0.60 | 0.020 | 15.5 | 4.06 |

If the autocorrelation's sampling variance is twice the independent value, which is what volatility clustering and overlapping windows would produce, every figure in the last column rises: 2.11 instead of 1.65 in the second row, 3.85 instead of 2.81 in the first.

**Read the direction of that table.** The inflation is worse for a smaller transmission, worse for a larger loading, and worse for a noisier index. It is largest exactly where the design would need the calibration most. A design that would clear 4.3 on the raw coefficient can fail to clear it on the calibrated one, and the failure would be a property of the calibration rather than of the idea.

These are arithmetic on assumed standard errors, not estimates. The point is the scaling, which does not depend on the particular numbers: the calibration divides by `alpha`, near one, and subtracts a term whose relative error is the relative error of a small autocorrelation. Nothing about the design's parameters makes that term small.

---

## 5. Item five: what the estimator is, and what it must stop being called

Three candidates, and only one is true.

**Not an algebraic structural decomposition.** The algebra gives the holdout identity with holdout weights. The frozen-weight expression is not that identity; it is that identity with three of its arguments replaced by numbers from a different sample.

**Not an IV estimator.** The IV form of the earlier document, `theta_d = Cov(B(t+1) - beta_2*R(t+1), x~)/Cov(R(t), x~)`, is exact within a window using that window's moments. Transporting the weights does not make it an IV estimator, and if it is presented as one, the relevance condition must hold in the holdout, which is precisely what S2 asserts and what is not established.

**It is a transported approximation.** A fixed affine transformation of the holdout coefficient, using training-window weights, which recovers the holdout transmission only under S1 to S3.

**Terminology to remove.** From the previous two documents: "exact" and "identified" when describing the calibration; "recovers the transmission"; "the calibration" as a noun for something that is a transformation. The defensible description is "the frozen-weight approximation to the holdout transmission", and the number it produces should be labelled as an approximation wherever it appears. The one place "exact" was justified, the within-window identity, should be described as within-window so the qualifier travels with the word.

**What can still be said without qualification.** That the holdout coefficient is a mixture, `alpha_H*theta_d,H + psi_H*beta_2,H`, and that its mechanical part is approximately `rho_idx,H * beta_2,H`. Those are properties of the holdout regression and do not depend on any transport.

---

## 6. Item six: is the bounds route safer?

**Safer on one axis, not on the other, and it must be widened.**

The bounds route replaces the point estimate with

```
theta_d in [ (theta_hat - psi*beta_hi)/alpha , (theta_hat - psi*beta_lo)/alpha ]
```

**What it avoids.** The measurement of the loading from a regression involving the basket's next-window return, and therefore the auxiliary-regression admissibility question of the previous audit. It needs no auxiliary regression at all: `alpha` and `psi` are functions of index returns, the basket's previous window and the volatility control.

**What it still needs.** The same weight stability. `alpha_T` and `psi_T` are training quantities applied to a holdout coefficient, so the bounds inherit S2 and S3 in full. A bounds interval computed with training weights is a transported bounds interval, and it is wrong in the same way and for the same reason as the point estimate.

**To be transport-robust it must be widened** to a range over the joint plausible set of `(alpha, psi, beta_2)`, not just over the loading. Since `psi*rho` is essentially `rho`, the interval becomes a range over `rho`, `beta_2` and `alpha` jointly, which is much wider than the earlier interval over the loading alone.

**And the widening can destroy it.** Worked on the model's numbers, with `theta_hat = 0.029060` held fixed because it is the observed quantity, `rho` between 0.02 and 0.10, the loading between 0.10 and 0.40, and `alpha` between 0.93 and 0.96, the mechanical term ranges from 0.002 to 0.040. Since the upper end exceeds `theta_hat`, the interval for the transmission runs from a negative number to 0.028, and **it includes zero**: the direction is not resolved. Tightening the ranges to `rho` between 0.02 and 0.06 and the loading between 0.10 and 0.30 gives 0.0119 to 0.0282, a factor of 2.4, which does exclude zero and does resolve the direction.

So the bounds route is informative exactly when the joint range of the autocorrelation and the loading is tight enough that `rho*beta_2` stays below `theta_hat` at the top of the range. That is a real requirement and it should be stated with the interval, not discovered after it.

**Is it still interpretable?** Yes, and this is the argument for it. A range that is honest about the drift is more informative than a point estimate that assumes it away, and the decision it supports is the same: if the lower bound clears 4.3 the direction survives without any transport assumption, and if the upper bound misses 4.3 it closes. It is not identification, and it should never be presented as such. It is a bounds argument whose width is an explicit statement of ignorance.

---

## 7. Item seven: the decision table

| regime | condition | what the frozen-weight calibration means |
| --- | --- | --- |
| **Valid** | S1 to S3 hold exactly, that is, the joint second moments of `(r_idx, B, v_B, R(t), R(t+1))` are identical in the two windows | the transported number is the holdout transmission. This cannot be verified before the holdout, and it is false for any sample where volatility or the index's persistence changed. Treat as a limiting case, not a design assumption |
| **Approximation** | the drift is small and is measured after the holdout from index and basket data alone, and reported with the number | the transported number is an approximation whose error is bounded by the measured drift. Report it as such, with the drift table, and never as the estimand |
| **Must be withdrawn** | the measured drift in `rho*beta_2` is material relative to the answer; or the weights are revised using the holdout coefficient; or the holdout weights cannot be measured; or the design needs the 4.3 to attach to the transmission rather than to the coefficient | the calibration stops being a calibration. The fallback is the preregistered coefficient with both weights stated |
| **Bounds** | any of the above, provided the range covers `(alpha, psi, beta_2)` jointly | interpretable as a range, never as a point. It avoids the loading measurement and inherits the transport condition, so it must be widened rather than transported |

One row deserves a note. The third row's last clause is the one that applies here: the 4.3 has to attach to something, and if it attaches to the calibrated quantity it inherits a standard error inflated by the factors in 4.3, which changes what the threshold means. If it attaches to `theta_hat`, it means what the preregistration said it means, and the calibration becomes a descriptive addendum. That is the coherent choice, and it is the one the previous four rounds have been converging on without saying so.

---

## 8. What this leaves

1. **The 4.3 attaches to `theta_hat`.** Unchanged, preregistered, and interpretable: the coefficient on the index return, with its mechanical component stated as approximately `rho_idx*beta_2` and its transmission weight `alpha`.
2. **The calibration becomes descriptive.** Reported as a frozen-weight approximation, with the drift measured after the holdout from index and basket data, and labelled as an approximation in every place it appears.
3. **The bounds route is the honest quantitative statement** about the transmission, widened to cover weight drift, and reported as a range.
4. **The purge gap and the cross-sample covariance are written into the variance**, rather than assumed away.
5. **Sequencing unchanged.** The cheap training-window measurements, then the cable retest, then the decision about a holdout.

The pattern across five documents is now clear enough to state plainly. Each round has found a defect in the previous round's repair, and each defect has been in the same place: the attempt to convert a coefficient into a transmission. The coefficient is well defined, its mechanical component is now known to be approximately `rho_idx*beta_2`, and its transmission weight is `alpha`. The conversion across a sample split does not work without stationarity, and the design cannot assume stationarity because that is what the split is for.

The idea has still not been measured. Everything that would settle it is a training-window computation on series already held.

---

## Appendix A. The transport error, derived

With the holdout identity `theta_hat_H = alpha_H*theta_d,H + psi_H*beta_2,H` and the frozen-weight estimator `theta_d_hat = (theta_hat_H - psi_T*beta_2,T)/alpha_T`:

```
theta_d_hat = (alpha_H/alpha_T)*theta_d,H + (psi_H*beta_2,H - psi_T*beta_2,T)/alpha_T
```

So

```
theta_d_hat - theta_d,H = (alpha_H/alpha_T - 1)*theta_d,H + (psi_H*beta_2,H - psi_T*beta_2,T)/alpha_T
```

The first term is multiplicative in the transmission: a one per cent drift in `alpha` is a one per cent error in the answer. The second is the drift in the mechanical weight times the loading, divided by `alpha`.

Since `psi*rho` is within 1.7 per cent of `rho` across the plausible range and within 0.3 per cent at a basket index `R^2` below 0.1, the second term is approximately `(rho_H*beta_2,H - rho_T*beta_2,T)/alpha_T`, and to first order in the drifts it is

```
( beta_2 * d rho  +  rho * d beta_2 ) / alpha_T
```

which is why a one percentage point drift in `rho` at a loading of 0.2 gives about `0.2*0.01/0.95 = 0.0021`, that is 10.5 per cent of a transmission of 0.02. The table in 3.4 is that expression evaluated exactly.

## Appendix B. The drift tables

**Weights by `R^2` and `rho_idx`.** `alpha` is the transmission weight; `psi*rho` is the mechanical weight, which tracks `rho` almost exactly.

| `R^2` | `rho = 0.00` | `rho = 0.05` | `rho = 0.10` | `rho = 0.20` |
| --- | --- | --- | --- | --- |
| 0.030 | 0.9559 / 0.00000 | 0.9581 / 0.04994 | 0.9603 / 0.09989 | 0.9647 / 0.19980 |
| 0.050 | 0.9542 / 0.00000 | 0.9565 / 0.04990 | 0.9588 / 0.09981 | 0.9633 / 0.19966 |
| 0.074 | 0.9521 / 0.00000 | 0.9545 / 0.04985 | 0.9569 / 0.09971 | 0.9616 / 0.19949 |
| 0.100 | 0.9497 / 0.00000 | 0.9522 / 0.04979 | 0.9547 / 0.09960 | 0.9597 / 0.19929 |
| 0.200 | 0.9392 / 0.00000 | 0.9421 / 0.04953 | 0.9451 / 0.09911 | 0.9511 / 0.19841 |
| 0.300 | 0.9260 / 0.00000 | 0.9295 / 0.04921 | 0.9331 / 0.09850 | 0.9403 / 0.19731 |

**Transport error**, true transmission 0.02, loading 0.20 unless stated, training window `(R^2, rho, beta) = (0.074, 0.05, 0.20)`.

| holdout window | `theta_hat_H` | calibrated | error |
| --- | --- | --- | --- |
| identical to training | 0.029060 | 0.020000 | 0.00% |
| `R^2` 0.15 | 0.028883 | 0.019814 | -0.93% |
| `R^2` 0.30 | 0.028432 | 0.019343 | -3.29% |
| `rho` 0.06 | 0.031064 | 0.022099 | +10.50% |
| `rho` 0.10 | 0.039080 | 0.030498 | +52.49% |
| `rho` 0.03 | 0.025052 | 0.015802 | -20.99% |
| loading 0.25 | 0.031552 | 0.022611 | +13.06% |
| loading 0.30 | 0.034045 | 0.025223 | +26.11% |
| `R^2` 0.15, `rho` 0.06, loading 0.25 | 0.033861 | 0.025031 | +25.15% |
| `R^2` 0.15, `rho` 0.03, loading 0.15 | 0.023397 | 0.014067 | -29.66% |

**A limitation, stated so it is not mistaken for evidence.** These are population moments of a stated structure. They show how the error scales and what drives it. They say nothing about the size of the drift in any actual sample, and the user's instruction that synthetic verification is not empirical evidence applies in full. The drift is an empirical object and it has not been measured.
