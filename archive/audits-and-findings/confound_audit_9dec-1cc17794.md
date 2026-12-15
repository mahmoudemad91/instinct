# Narrow audit: is `beta * rho` the mechanical part of the controlled coefficient?

**Subject:** the one unresolved question in the third-round audit, `round3_audit_9dec.md` section 2.5 and decision 10.2. Whether `theta_mech = beta * rho_idx` is the mechanical component of the coefficient on `r_idx(t)` in the regression as specified, once `B(t)` and the volatility term are controlled.
**Date:** 9 December 2026.
**Status:** algebra only. No price panel opened, no data loaded, no holdout run, no alternative clock searched, no model adjusted to make the confound disappear, no parameter estimated from market data. The one-sided bar stays at 4.3. The only computations performed are on the stated specification and on synthetic series generated from it, to check my own algebra; both are in Appendix A.

**Provenance.** I wrote the round-three document, so this is my own claim under audit. The objection is the user's, in Telegram 86638408, and it is correct in its first part.

---

## 1. The finding

### 1.1 The subtraction is not established. The identity is false.

`theta_mech = beta * rho_idx` is the **uncontrolled** covariance ratio, not the mechanical part of the controlled coefficient. The user's objection is right and the round-three document was wrong to state it as an identity.

The coefficient on `r_idx(t)` in the specified regression is a partial coefficient. `B(t)` and `r_idx(t)` are the same index window displaced by one hour, so they are close to collinear, and the partialling removes a large share of the covariance that the uncontrolled formula treats as mechanical. The correct statement is not an addition but a mixture:

```
plim theta_hat = alpha * theta_delayed + psi * (beta * rho_idx)
```

where `alpha` and `psi` are weights that depend on the share of the basket's variance explained by the index and on the index autocorrelation. `alpha < 1` and `psi < 1`, and neither is 1 in general. So `theta_hat - beta*rho_idx` is not the delayed transmission: it equals `alpha*theta_delayed + (psi-1)*beta*rho_idx`, which carries a downward bias of `(1-alpha)` on the transmission and `(1-psi)` on the mechanical term.

**The size of the error, which is the part that matters for the decision.** For any basket whose index `R^2` is below about a third, which is where a four-leg FX basket almost certainly sits, `alpha` is 0.93 to 0.96 and `psi` is 0.98 to 1.00. The bias in the proposed subtraction is then 4 to 7 per cent of the transmission plus at most 1.6 per cent of the mechanical term, which in basis points is under 0.2 bp against a 4.6 bp requirement. As `R^2` rises the approximation degrades quickly: at `R^2 = 0.9`, `alpha` is 0.57 and a true zero transmission returns a negative estimate. So the identity fails, the approximation is good for this basket if a measurable condition holds, and the condition is one training-window regression away.

**What survives from round three.** The claim that the overlap creates a confound of roughly `beta * rho_idx` stands, because `psi` is within 2 per cent of 1 for any plausible basket. The magnitude table in section 2.5 of the round-three document, 0.3 to 3.3 bp across the plausible range of beta and rho, stands to within that 2 per cent. What does not survive is the claim that the term can be *subtracted*, and the choice offered in decision 10.2 between `theta` and `theta - theta_mech`, which is now the wrong pair of options.

### 1.2 What replaces it

An exact decomposition, and a division rather than a subtraction:

```
theta_hat = alpha * theta_delayed + psi * beta * rho_idx
theta_delayed = (theta_hat - psi * beta * rho_idx) / alpha
```

with

```
u = (1 - R^2) / R^2
lambda = (1 - rho_idx) / 24
alpha = (1 - lambda) * u / (u + 2*lambda - lambda^2)
psi   = (u + lambda) / (u + 2*lambda - lambda^2)
```

`R^2` is the coefficient of determination of the basket's 24-hour return on the index's same 24-hour return, `rho_idx` is the index return's first-order autocorrelation, and `beta` is the basket's same-window loading on the index. All three are training-window quantities, all three are computable from prices without touching a strategy return, and none of them is the holdout.

This is not a change to the model. It is the same regression, the same coefficient, with one mapping from the coefficient to the parameter of interest. Whether to adopt the mapping, or to report `theta_hat` as "transmission plus mechanical overlap" and stop there, is a decision for the user. Section 8 lists it with the alternatives.

### 1.3 What does not change, and one thing that gets worse

The confound is real and its size is roughly what round three said. The identity behind it is not.

One thing gets worse, in the opposite direction from what the user's objection predicts. The same control that fails to remove the confound exactly also **absorbs part of the transmission**: `alpha < 1` means the delayed transmission is attenuated, and in the limit where the basket is a pure function of the index (`R^2` to 1) the regression cannot see the delayed transmission at all. That is the post-treatment problem in its purest form, and it is the more serious of the two effects, because it biases the coefficient *downward* on the parameter the design exists to measure. For this basket it costs 4 to 7 per cent of the transmission. For a basket with `R^2` above 0.7 it would cost 19 to 44 per cent, and the design would be measuring almost nothing.

---

## 2. The algebra, from the specification as written

### 2.1 The objects and the clock

The specification under audit, unchanged:

```
B(t+1) = a + theta*r_idx(t) + c*B(t) + d*v_B(t) + e(t+1)
```

Units: one day = 1, the entry is at time `t`, the index cash close is at `t - h` with `h = 1/24`. Define the windows:

| Symbol | Window | Meaning |
| --- | --- | --- |
| `r_idx(t)` | `[t-1-h, t-h]` | the regressor: the index's 24-hour return ending at the 16:00 close |
| `B(t+1)` | `[t, t+1]` | the dependent variable: the basket's 24-hour return from the 17:00 entry |
| `B(t)` | `[t-1, t]` | the control: the basket's 24-hour return ending at the entry |
| `R(t)` | `[t-1, t]` | the index's day-`t` return, for reference |
| `R(t+1)` | `[t, t+1]` | the index's next-day return |

Two overlaps matter and they are both 23 hours out of 24:

- `B(t+1)` against `R(t+1)`, which is the round-three finding.
- `r_idx(t)` against `B(t)`, which is the user's objection. `r_idx(t)` ends at `t-h`; `B(t)` ends at `t`. They share `[t-1, t-h]`, which is 23 hours.

### 2.2 A data-generating process that makes "mechanical" precise

To say what the mechanical part *is*, the confound has to be defined by a null in which it is the only thing present. The natural null is: the basket responds to the index contemporaneously over any window, and there is no delayed transmission. Then

```
B(t+1) = beta * R(t+1) + eps(t+1)
B(t)   = beta * R(t)   + eps(t)
```

with `eps` the basket's idiosyncratic component, serially uncorrelated and uncorrelated with the index. The alternative adds a delayed term:

```
B(t+1) = beta * R(t+1) + theta_d * R(t) + eps(t+1)
```

`theta_d` is the object the design wants. The mechanical part of any coefficient is what it converges to when `theta_d = 0`.

The one structural assumption needed to get a closed form is the index's covariance at the hourly scale. I use the simplest one that reproduces a given daily autocorrelation: hourly increments with a constant pairwise correlation `rho_h`, chosen so that consecutive daily returns have correlation `rho_idx`. This implies

```
Cov(R(t), R(t+1)) = rho_idx * sigma^2
Cov(one hour, the next day's return) = rho_idx * sigma^2 / 24
```

and it makes the hour-shift error between `r_idx(t)` and `R(t)` explicit. Appendix B shows what happens when this assumption is relaxed, and how much of the answer depends on it.

### 2.3 The five covariances

With `sigma^2 = Var(R(t))`, `lambda = (1 - rho_idx)/24`, and `eta = r_idx(t) - R(t)` the hour-shift error:

| Quantity | Value | Note |
| --- | --- | --- |
| `Var(r_idx(t))` | `sigma^2` | exact: the shift error and the shared part cancel |
| `Cov(R(t), r_idx(t))` | `sigma^2 (1 - lambda)` | the 23 shared hours, less the one-hour measurement error |
| `Var(eta)` | `2 * lambda * sigma^2` | two non-overlapping hours |
| `Cov(R(t), eta)` | `-lambda * sigma^2` | the shift error is negatively correlated with the window it replaces |
| `Cov(R(t+1), eta)` | `0` | exact under the stated structure: tomorrow's return is equally related to the hour before the close and the hour after it |
| `Cov(R(t+1), r_idx(t))` | `rho_idx * sigma^2` | the uncontrolled covariance the round-three formula used |

The last row is the whole of the round-three claim, and it is correct *as a covariance*. The error was to treat it as the coefficient.

### 2.4 The partial coefficient, exactly

By Frisch-Waugh-Lovell, with `v_B` set aside for the moment:

```
theta_hat = [Cov(B(t+1), r) * Var(B(t)) - Cov(B(t+1), B(t)) * Cov(r, B(t))]
            / [Var(r) * Var(B(t)) - Cov(r, B(t))^2]
```

This expression is exact and assumes nothing. It already shows the user's point: the second term in the numerator is not a correction to the first, it is a subtraction of the part of `B(t+1)` that the control explains, weighted by the overlap `Cov(r, B(t))`. Because that overlap is `beta * sigma^2 (1 - lambda)`, which is large, the second term is large, and the coefficient is not the covariance ratio.

Substituting the moments, with `Phi` the basket's same-window loading on the index (equal to `beta` when there is no within-day transmission), `s = sigma_eps^2 / sigma^2` the basket's idiosyncratic variance relative to the index's, and `v = lambda * sigma^2`:

```
numerator   = beta * rho_idx * v * Phi^2 * sigma^2 + [theta_d * sigma^2 (1 - lambda) + beta * rho_idx * sigma^2] * s * sigma^2
denominator = sigma^2 * s * sigma^2 + Phi^2 * (2 * sigma^2 * v - v^2)
```

Dividing through:

```
theta_hat = [ beta*rho_idx*lambda*Phi^2 + (theta_d*(1-lambda) + beta*rho_idx) * s ]
            / [ s + Phi^2 * (2*lambda - lambda^2) ]
```

Two limits, and they are the whole story:

- `s` large (basket dominated by its own noise): `theta_hat -> theta_d*(1-lambda) + beta*rho_idx`. The round-three formula, up to the `(1-lambda)` attenuation from the hour shift.
- `s -> 0` (basket a pure function of the index): `theta_hat -> beta*rho_idx*lambda / (2*lambda - lambda^2) = beta*rho_idx / (2 - lambda)`, which is **about half** of the round-three formula.

So the round-three formula is the correct controlled coefficient only in the limit where the basket's index `R^2` is near zero, which is the case in which the confound is least interesting.

### 2.5 The closed form in one measurable parameter

Writing `s = beta^2 (1 - R^2)/R^2` and dividing out `beta^2`, the two weights depend only on `R^2` and `rho_idx`:

```
u = (1 - R^2)/R^2
alpha = (1 - lambda) * u / (u + 2*lambda - lambda^2)
psi   = (u + lambda) / (u + 2*lambda - lambda^2)
theta_hat = alpha * theta_d + psi * beta * rho_idx
```

Note what has disappeared: `beta` itself, and with it the concern that the loading is unstable. The distortion is a function of how much of the basket the index explains, and of the index's own persistence. Nothing else.

Appendix A verifies this against an exact population computation, with no Monte Carlo noise, to twelve decimal places on the rows where `Phi = beta`. It is not an approximation in `R^2` or in `lambda`; it is the exact probability limit of the stated regression under the stated structure.

---

## 3. What the closed form says

### 3.1 The weights

At `rho_idx = 0.05`, so `lambda = 0.0396`:

| Basket's index `R^2` | `u = 1/R^2 - 1` | `alpha` (weight on the transmission) | `psi` (weight on `beta*rho`) |
| --- | --- | --- | --- |
| 0.02 | 49.0 | 0.959 | 0.999 |
| 0.05 | 19.0 | 0.957 | 0.998 |
| 0.10 | 9.0 | 0.952 | 0.996 |
| 0.20 | 4.0 | 0.942 | 0.991 |
| 0.30 | 2.3 | 0.930 | 0.984 |
| 0.50 | 1.0 | 0.891 | 0.965 |
| 0.70 | 0.43 | 0.813 | 0.925 |
| 0.90 | 0.11 | 0.566 | 0.799 |
| 0.99 | 0.01 | 0.111 | 0.567 |

Three readings.

**For `R^2` below a third**, `alpha` is 0.93 to 0.96 and `psi` is 0.98 to 1.00. The proposed subtraction is then accurate to within about 7 per cent of the transmission and 2 per cent of the mechanical term. It is a good approximation, and the round-three claim is salvageable as an approximation rather than an identity.

**Above `R^2 = 0.5`**, both weights fall away from 1 quickly, and the subtraction is not usable. At `R^2 = 0.9` a true zero transmission returns `psi*beta*rho - beta*rho = -0.20*beta*rho`, a negative estimate of a zero effect, and a true transmission is halved twice over, once by `alpha` and once by the subtraction.

**The direction of both errors is the same**: the subtraction understates the transmission. `alpha < 1` attenuates it, and `psi < 1` means too much is subtracted. So if the design uses the subtraction and still clears 4.3, the result is conservative. That is the one reassuring thing in this document. It is not reassuring enough to keep the subtraction, because a pre-registered estimator that is biased by an unknown amount, even downward, is not a pre-registered estimator.

### 3.2 The magnitude, in basis points

Bias of the proposed subtraction, `theta_hat - beta*rho_idx`, expressed per one standard deviation of the index move at `sigma_idx = 1.1` per cent, with `beta*rho_idx = 0.010` (1.1 bp):

| `R^2` | bias at `theta_d = 0` | at `theta_d = 0.02` (about 2.2 bp) | at `theta_d = 0.04` (about 4.4 bp) |
| --- | --- | --- | --- |
| 0.02 | -0.00 bp | -0.09 bp | -0.18 bp |
| 0.10 | -0.00 bp | -0.11 bp | -0.21 bp |
| 0.30 | -0.02 bp | -0.17 bp | -0.33 bp |
| 0.50 | -0.04 bp | -0.28 bp | -0.52 bp |
| 0.90 | -0.22 bp | -1.18 bp | -2.13 bp |

Against a requirement of 4.6 bp, the bias is 4 to 7 per cent in the plausible range and 26 per cent at `R^2 = 0.9`. The `R^2` at which the bias reaches 10 per cent of the requirement is about 0.6, well above anything a four-leg FX basket regressed on the S&P would show, but the number must be measured rather than assumed.

### 3.3 Where the user's objection bites hardest

The user's two-part objection was that the coefficient is a partial coefficient, and that `B(t)` may be post-treatment. The first part is right and is quantified above. The second part is right in a way that the algebra does not repair, and it deserves to be stated separately.

`B(t)` contains the basket's response to the same index move, 23 hours of it. If part of the transmission is fast, meaning it completes within the same day, then `B(t)` contains that part, and controlling for it removes it. The regression then estimates the delayed transmission *incremental to the same-day basket move*, not the total transmission. That is a different estimand, and it is narrower.

The algebra shows that this costs `(1 - alpha)` of the delayed transmission, which is small for this basket. It also shows that the fast component does not otherwise disturb the answer: `theta_f` enters only through `Phi = beta + theta_f` and only in terms multiplied by `lambda`, so a 10 per cent error in `Phi` moves the coefficient by 0.11 per cent at `beta = 0.2` and 0.74 per cent at `beta = 0.6`, both measured exactly in Appendix A. So the post-treatment problem is real but second order here, and it is bounded by a quantity that is directly measurable, namely the basket's same-window loading `Phi`, which is what a regression of `B(t)` on `R(t)` returns.

What the algebra cannot fix is the change in the estimand. The design, as specified, cannot measure the total transmission, because the control removes the fast part by construction. If the user wants the total, the control has to go, and that is a change to the specification, which the brief excludes and which I am not proposing.

### 3.4 Why the control was there, and whether it should stay

The control exists to satisfy the original hypothesis, which excludes the pair's own recent return. In the basket form that becomes the basket's own recent return. So `B(t)` is not a nuisance control added to fix a confound; it is part of the stated hypothesis. Removing it would change the hypothesis, not the model.

That is worth saying because it constrains the options. The three honest options are: keep the control and report the calibrated `theta_delayed`; keep the control and report `theta_hat` as "transmission plus mechanical overlap" with both weights stated; or keep the control and change the hypothesis to the incremental delayed component, explicitly. What is not available is to keep the control, subtract `beta*rho_idx`, and call the result transmission.

---

## 4. What the regression identifies, and what has to be measured alongside it

### 4.1 One number for two unknowns

The regression delivers one coefficient. Under the stated structure that coefficient is `alpha*theta_d + psi*beta*rho_idx`. The regression alone therefore cannot separate the delayed transmission from the mechanical overlap: it produces one equation in two unknowns.

With the weights supplied from outside, it can. `alpha` and `psi` are functions of the basket's index `R^2` and of `rho_idx` only, and both are estimated in separate auxiliary regressions that involve no strategy return and no holdout. Given those, `theta_d` is identified:

```
theta_delayed = (theta_hat - psi * beta * rho_idx) / alpha
```

So the precise answer to the objection is: **not identified by the regression as written; identified by the regression plus four training-window measurements.** That is a materially different statement from the one round three made, which implied the identification came free.

### 4.2 The four auxiliary quantities

| Quantity | Definition | How it is obtained | Cost |
| --- | --- | --- | --- |
| `R^2` | coefficient of determination of `B(t)` on `R(t)` over the same 24 hours, training window | one regression | hours |
| `beta` and `Phi` | the loading from the same regression; `Phi` includes any within-day transmission | the same regression | free |
| `rho_idx` | first-order autocorrelation of the index's daily return, training window | one autocorrelation | hours |
| `s` | the basket's residual variance over the index's daily variance | the same regression as `R^2` | free |

All four come from one regression of the basket on the index over identical windows, plus one autocorrelation. None requires the holdout, a strategy return, a position, a cost model or a clock decision. This is the cheapest item on the whole measurement list, and it is now the item on which the interpretation of the primary coefficient depends.

### 4.3 The structure-free version, for the record

The closed form in 2.5 is exact under the hourly structure of 2.2. The expression in 2.4 is exact always, and it is the one to use if the structure is doubted:

```
theta_hat = [Cov(B(t+1), r) - Cov(B(t+1), B(t)) * Cov(r, B(t)) / Var(B(t))]
            / [Var(r) - Cov(r, B(t))^2 / Var(B(t))]
```

Every term is a moment of the data. Two of them, `Cov(r, B(t))` and `Var(B(t))`, are dominated by the 23-hour overlap, and they are what turn the covariance ratio into something other than `beta*rho_idx`. If the user prefers an empirical mapping to a closed form, this expression plus the four auxiliary quantities is enough to compute the correction on the training window. What the moments alone cannot supply is the weights, because the delayed transmission cannot be varied independently inside one sample. That is the work the closed form is doing, and it is why the conditions in section 5 are load-bearing rather than decorative.

---

## 5. The conditions, named, and which are testable before the run

The inversion holds under eight conditions. Each is stated with what it is for and whether it can be checked on the training window.

| # | Condition | What it is for | Testable on the training window |
| --- | --- | --- | --- |
| C1 | The index's hourly covariance structure is the equicorrelated one of 2.2; equivalently, the index's predictive content for tomorrow's return is spread across the day rather than concentrated in one hour | it is what turns `rho_idx` into `lambda = (1-rho_idx)/24` and makes `Cov(R(t+1), eta) = 0` | **partly**: testable with hourly index data, by asking whether `Cov(R(t+1), hour of day)` is flat. The record holds M1 index panels, so the data exists |
| C2 | The basket's same-window loading is the same in the `B(t)` and `B(t+1)` windows | the mechanical term is `beta*rho_idx` with one `beta`, not two | **yes**: regress `B(t)` on `R(t)` and `B(t+1)` on `R(t+1)`, compare coefficients |
| C3 | The basket's idiosyncratic component is serially uncorrelated at lag 1 | otherwise the control `B(t)` also removes the basket's own momentum, and `Cov(B(t+1), B(t))` carries a term the algebra does not have | **yes**: autocorrelation of the residual |
| C4 | The volatility control `v_B` does not perturb the coefficient | the closed form omits it | **empirically yes**: estimate with and without on the training window. There is no closed form for the version with `v_B` |
| C5 | The clock is `h = 1/24`, entry at `t`, close at `t - h` | `lambda` is the overlap share | **structurally yes**: it is the specification |
| C6 | `theta_d` and `beta` are constant over the sample | a single coefficient is the estimand | **no**, only subsample stability |
| C7 | The relation is linear in the index return | OLS is the right estimator | **descriptively**: residual plots, a quadratic term as a diagnostic |
| C8 | No further interaction enters the primary | the closed form is for the specification as written | **yes**, by construction |

Six of the eight are checkable before the holdout, one is partly checkable, and one cannot be established from a single sample at all. That last one is an ordinary condition for a regression in economics and should be stated rather than hidden. What is not ordinary is to present a decomposition as if it needed no conditions, which is what round three did.

**The one that matters most is C1**, because it is the only one whose failure moves the answer by an amount the algebra cannot bound. Appendix B gives the direction.

---

## 6. Three concessions

The brief asks for these plainly rather than argued down. All three are correct.

### 6.1 The two-factor isolation is conditional, not implied by the signs

**Conceded, and round three overstated it.** The sentence "this is not an assumption about magnitudes; it is what the sign map itself says" was wrong.

The sign map fixes the sign of each leg's exposure to each factor. It says nothing about size. With general loadings `lambda_i^d` and `lambda_i^k` for the four legs, and the corrected signs, the basket's return is

```
B = (1/4)[ (lambda_J^d + lambda_C^d - lambda_E^d - lambda_A^d) * d
         + (lambda_E^k + lambda_A^k + lambda_J^k + lambda_C^k) * k ]
```

The coefficient on the dollar factor is zero only if the four dollar loadings are equal in magnitude. The basket equals the risk factor only if the four risk loadings are equal. Both are restrictions to be measured, not consequences of the signs.

What the signs do give unconditionally is the net notional cancellation: two legs long the dollar, two short, equal notional, net zero, so a uniform dollar move contributes exactly zero to the equal-weighted average of the four log returns. That part is arithmetic. The isolation of a single factor is not.

The practical consequence is that the estimand's name is conditional on a measured homogeneity. If the loadings are unequal, the basket is a weighted combination of the two factors, the dollar component is only partly removed, and the design's defence against the T542 failure is weaker than round three claimed.

### 6.2 The component-correlation formula needs its assumptions

**Conceded.** `corr(x_i, x_bar) = sqrt((1 + 3*rho_bar)/4)` is not exact merely because `rho_bar` is the average pairwise correlation. It needs equal variances across components and a common pairwise correlation, that is, an equicorrelation structure. The general expression is

```
corr(x_i, x_bar) = (sum_j sigma_ij) / (n * sigma_i * sigma_xbar)
```

With heterogeneous variances and heterogeneous pairwise correlations, the component-to-basket correlation depends on the individual covariances rather than on their average, and a high-variance component shows a higher correlation with the basket than the formula gives.

**This does not rescue R5.** The mechanical-inclusion argument holds under any correlation structure: a component of an equal-weighted basket is correlated with that basket by construction, and the sign of the correlation is the sign of the component's weight. The exact number moves; the conclusion does not. But the number should not have been quoted as exact, and in the round-three document it was.

### 6.3 The 80 per cent power figure is an idealisation

**Conceded.** The figure `Phi(k*sqrt(n) - 4.3)` is exact only under a list of assumptions the design does not satisfy by construction:

- the effect is a constant equal to `k` in both the training and the holdout window;
- the standard error is consistent, with no finite-sample bias in the HAC estimator;
- the score process `r_t * e_t` is approximately normal, which needs a usable effective sample rather than 2,011 draws from a dependent series;
- the dependence structure is stationary, so no volatility regime change alters the long-run variance;
- the test is the only one applied, with no other formal criterion in the way;
- the holdout's regressor distribution resembles the one that produced the estimate.

Every one of those is an idealisation. The right presentation is a **power curve with the caveats attached**, showing what the design can detect at 50, 80 and 90 per cent under stated assumptions, and never a single sentence of the form "2,011 observations gives 80 per cent power". The number is a bound on what could be achieved if everything else holds, not a design guarantee. Round three offered the correction to the 50 per cent point as if it settled the matter, and it does not: it moves the question from "the requirement was mislabelled" to "the requirement is conditional on six things".

The same caution applies to the two figures that replaced the requirement: 4.6 to 5.7 bp at 80 per cent power under the document's basket volatility, and 2.5 to 4.0 bp under a dollar-dominated structure. Both are conditional, both depend on unmeasured volatilities, and neither should reach the user as a single number.

---

## 7. Corrections to the round-three document

Four places change. Nothing else in that document depends on this.

| Location | Round three said | Corrected |
| --- | --- | --- |
| §2.5, the identity | `plim theta_hat = beta*rho_idx + theta_transmission` | `plim theta_hat = alpha*theta_delayed + psi*beta*rho_idx`, with `alpha`, `psi` as in 2.5 here |
| §2.5, the confound table | mechanical part `= beta*rho_idx` | mechanical part `= psi*beta*rho_idx`, which is within 2 per cent of `beta*rho_idx` for any basket with `R^2` below a third. The table stands to that accuracy |
| §7.5, the "quarter" heuristic | required fraction `= k*sigma_B/(sigma_idx*beta)` | divide by `alpha`: about 6 per cent higher for a plausible basket, which moves 28 per cent to 30 |
| §9.1 and §10 item 2 | report `theta_mech = beta_hat*rho_hat` and test `theta` or `theta - theta_mech` | report the decomposition with both weights, and test either `theta_hat` with its meaning stated or the calibrated `theta_delayed`. The option `theta - theta_mech` is withdrawn |

The finding in §2.5 that the overlap creates a confound is unaffected. The finding that the confound is of a size comparable to the required effect is unaffected. What changes is that the confound cannot be removed by subtraction, and that the removal costs a measurable share of the transmission.

---

## 8. Decisions this leaves with the user

None of these is mine to take. The first two determine what the 4.3 attaches to.

1. **Which quantity carries the 4.3.** `theta_hat` as estimated, described as "delayed transmission plus mechanical overlap" with both weights reported; or the calibrated `theta_delayed = (theta_hat - psi*beta*rho)/alpha`. The second is the transmission. The first is what the regression measures. The third option, `theta - beta*rho`, is withdrawn as biased.
2. **Whether the estimand is the total transmission or the incremental delayed component.** The control `B(t)` is part of the stated hypothesis, not a nuisance, so keeping it means the design measures the delayed response incremental to the basket's own same-day move. Measuring the total would mean dropping the control, which is a change to the specification and needs his authorisation, and which would also drop the hypothesis's own exclusion of the pair's recent return.
3. **Whether `v_B` stays in the primary.** It does not appear in the closed form. Keeping it means the correction has to be done empirically on the training window rather than from the formula, and C4 has to be checked.
4. **Whether the decomposition is a reported diagnostic or a formal criterion.** A diagnostic costs nothing and cannot promote or reject. A criterion needs a threshold, and this document does not invent one.
5. **Whether the four auxiliary measurements in 4.2 may be run.** They are the cheapest items on the list, they use the training window only, and they now carry the interpretation of the primary coefficient.
6. **Sequencing, unchanged.** Auxiliary measurements, then the cable `prior_R` retest, then the decision on whether this direction deserves a holdout test. Nothing here changes that order, and the reason is now stronger: the auxiliary measurements are what turn the primary coefficient from an ambiguous number into a defined one.

---

## 9. Boundaries

No price panel was opened, no market data was loaded, no holdout was run, no clock was searched, no specification was adjusted to make the confound smaller, and no parameter was estimated from returns. The bar stays at 4.3 and this document does not propose moving it. The only computations were the population moments of the specification as written, evaluated in closed form, and a Monte Carlo on synthetic series generated from that specification to check the closed form against the algebra. Both are described in Appendix A and neither uses market data of any kind.

I did not look for a specification in which the confound vanishes. The brief excludes it, and it would be the wrong move anyway: a model chosen because it makes a confound small is a model chosen on the outcome.

---

## Appendix A. Verification of the algebra

Two checks. Neither touches market data.

**Exact population computation.** The index is represented as 72 hourly increments with the covariance matrix implied by the stated structure. Each of the four windows is a linear map of those increments, so every covariance in 2.4 is computed exactly, and the Frisch-Waugh-Lovell coefficient follows from the population moments with no sampling error. `sigma_h = 1` throughout, so `beta` is in units of the index's hourly standard deviation and `s` is the basket's residual variance over the index's daily variance.

| `rho_idx` | `beta` | `theta_d` | `theta_f` | `s` | `R^2` | exact FWL | `alpha*theta_d + psi*beta*rho` | difference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.05 | 0.20 | 0.020 | 0.00 | 0.020 | 0.667 | 0.025970 | 0.025970 | 3.5e-18 |
| 0.05 | 0.20 | 0.000 | 0.00 | 0.005 | 0.889 | 0.008124 | 0.008124 | -1.0e-17 |
| 0.05 | 0.20 | 0.020 | 0.00 | 0.500 | 0.074 | 0.029060 | 0.029060 | 6.9e-18 |
| 0.10 | 0.09 | 0.020 | 0.00 | 0.040 | 0.168 | 0.027903 | 0.027903 | 0 |
| 0.00 | 0.20 | 0.020 | 0.00 | 0.100 | 0.286 | 0.018561 | 0.018561 | -3.5e-18 |
| 0.05 | 0.20 | 0.020 | 0.01 | 0.500 | 0.074 | 0.029044 | 0.029060 | 1.5e-05 |
| 0.05 | 0.60 | 0.020 | 0.01 | 0.500 | 0.419 | 0.047357 | 0.047414 | 5.7e-05 |

The first five rows have no within-day transmission, `theta_f = 0`, and the closed form reproduces the exact coefficient to machine precision. The last two add `theta_f = 0.01`, which the closed form ignores because it writes `beta^2` where the exact expression has `Phi^2 = (beta + theta_f)^2`. The resulting error is 0.05 and 0.12 per cent, which is the size of the second-order term the closed form drops. So the closed form is exact when there is no within-day transmission and accurate to about a tenth of a per cent when there is.

The same computation gives the sensitivity to `Phi` quoted in 3.3. Holding `theta_d = 0.02`, `rho = 0.05`, `s = 0.5`: raising `Phi` 10 per cent above `beta` (that is `theta_f = 0.02` at `beta = 0.20`) moves the exact coefficient from 0.029060 to 0.029029, which is 0.11 per cent; at `beta = 0.60` the same 10 per cent (`theta_f = 0.06`) moves 0.047414 to 0.047061, which is 0.74 per cent. Both are second order, and both are smaller than the sampling error of any estimate that would be used to measure them.

**Monte Carlo.** Independent synthetic draws from the same specification, at four million observations per cell, reproduce the exact coefficients within their own sampling error. Two cells, six seeds of two million draws each:

| cell | closed form | MC mean (6 seeds) | MC standard deviation | difference |
| --- | --- | --- | --- | --- |
| `rho = 0.05, beta = 0.20, theta_d = 0, s = 0.5` | 0.009970 | 0.010235 | 0.000470 (4.6 per cent) | 0.6 sd |
| `rho = 0.05, beta = 0.20, theta_d = 0.02, s = 0.02` | 0.025970 | 0.026053 | 0.000305 (1.2 per cent) | 0.3 sd |

The sampling error is large here, and the reason is worth recording: the numerator of the FWL ratio is dominated by `Cov(r, B(t+1))`, which is around 0.25 against a variance of 25, and whose sampling noise at four million draws is about 0.012. A Monte Carlo therefore cannot confirm the fourth digit of this coefficient at any sample size that fits in memory. The exact computation is the check that matters; the Monte Carlo is there to catch sign and indexing errors in the code that computes it, and it did catch one.

---

## Appendix B. The assumption the answer leans on

The closed form needs `Cov(R(t+1), eta) = 0`, where `eta` is the hour-shift error between `r_idx(t)` and `R(t)`. That holds exactly when the index's predictive content for tomorrow's return is spread evenly across the hours of today, which is what the equicorrelated structure of 2.2 imposes.

If instead the autocorrelation is concentrated in a particular hour, the term is not zero, and the numerator in 2.4 gains `beta * Cov(R(t+1), eta) * Var(B(t))`. The sign depends on which hour carries the predictive content:

- If tomorrow's return is more strongly related to the hour **just before** the close than to the hour **just after** it, then `Cov(R(t+1), eta) > 0` and the coefficient rises. The control is a worse proxy than `r_idx(t)`, so less of the confound is removed.
- If the reverse, the coefficient falls, and `alpha` is smaller than the table in 3.1 says. The post-treatment attenuation is worse.

So the numbers in 3.1 should be read as the centre of a range, and the general moment expression in 4.3 is the object to fall back on if the structure is doubted. The check is cheap and uses the training window: regress tomorrow's index return on each hour of today separately and look at the profile. If the profile is flat, C1 holds and the closed form stands. If it is concentrated, the closed form needs re-deriving for that profile, and the honest answer is that the weights then become an empirical object rather than a formula.

What does not depend on C1 is the qualitative finding. The coefficient is a partial coefficient; `beta*rho_idx` is the uncontrolled ratio; the difference is a mixture whose weights fall as the basket's index `R^2` rises. The objection holds under any intraday structure. Only the numbers move.
