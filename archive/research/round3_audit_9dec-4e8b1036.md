# Third-round audit: the revised slope methodology

**Subject:** an independent audit of `round2_audit_9dec.md` (the second-round audit of the revised slope methodology), against the brief of 9 December 2026.
**Date:** 9 December 2026.
**Status:** audit only. No backtest, no price panel opened, no data loaded, modified or analysed, no pre-registration, no search over threshold, hour, pair, sign, stop, exit, coefficient or specification. The one-sided bar stays at 4.3 and nothing here recommends moving it. RSI(2), ORB and every previously rejected candidate stay closed. No new signal, no alternative model invented to rescue the idea.

**Provenance.** I wrote none of the three documents in front of me. `next_direction_9dec.md` is the original proposal, `prereg_audit_9dec.md` is the first-round audit, `round2_audit_9dec.md` is the document under audit. Every claim below that is arithmetic was recomputed here from the text, not taken from it.

Tags: **[M]** mathematical error, **[W]** methodological weakness, **[S]** missing specification, **[D]** genuine limitation of the available data.
Verdicts on the round-two document's own corrections: **VALID**, **PARTLY VALID**, **WRONG**.

---

## 1. Overall verdict

### 1.1 Verdict

**REVISE AGAIN. Not approve for measurement, not abandon.**

Four of the eight corrections in the round-two document are right and one of them is important: the standardised-return coefficient does not estimate transmission, and the single-slope basket regression is the right repair. That finding stands on its own algebra and it is confirmed here independently.

But the round-two document is wrong in four places of its own, and two of those are in the corrections it offers as improvements:

- The claim that `theta` is unidentified in the panel form is **wrong**, and it is inconsistent with the document's own preceding derivation. The real defect is severe near-collinearity plus a broken estimand, not non-identification. Section 2.1.
- The claim that zero net dollar notional is "false in general, and unmeasured" is **wrong**. With equal notional per leg the net dollar notional is exactly zero, and a uniform dollar move contributes exactly zero to the basket return. Section 2.3.
- The autumn daylight-saving window is given as a 6-hour offset landing on the most expensive spread row. The window exists, the counts are right, and the offset in it is **4 hours**, not 6. The 23:00 London row is never used by a 17:00 New York entry, and the "misprices the worst of it by a factor of two" consequence does not exist. Section 2.4.
- `(4.3/k)^2` is presented as the required sample size. It is the sample size at which the expected t equals 4.3, which is **50 percent power**, not a requirement in any usable sense. At the design's own 2,011 Monday to Thursday days, an effect exactly at the quoted requirement is detected about half the time. Section 3.1.

Three defects that neither round has raised are material enough to change the decision:

- The dependent variable spans 23 of the 24 hours of the **next** index window, so the measured slope contains a mechanical term equal to the contemporaneous basket-index beta times the index return's own autocorrelation. That term is not transmission, it is not controlled by `B(t)`, and it is quantified in section 2.5 at 7 to 72 percent of the required effect depending on two unmeasured quantities.
- The standardisation window `s(t)` includes the return it standardises, which makes `z` a compressed function of `r` by construction. Section 2.2.
- R6's 15:00 New York entry is placed **one hour before the signal that drives it exists**, and it therefore holds the position through the 16:00 close and manufactures a large positive coefficient. Section 2.6.

None of this is fatal to the hypothesis. The design is repairable, the repairs are corrections rather than searches, and the economic object turns out to be better defined than the document says (section 5). What cannot be approved is a test whose power at its own requirement is a coin flip, whose confound is unquantified, and whose formal criteria include one that fires half the time against the alternative it was built to catch.

The next step is not a fourth audit. It is the six descriptive measurements, of which three are cheap and two can close the direction. Section 7.

### 1.2 Flaw register

| # | Finding | Tag | Status |
| --- | --- | --- | --- |
| F1 | `z_idx` beside `r_idx` is an interaction with inverse index volatility, not a main effect, so the coefficient on `z` does not estimate transmission. | **[M]** | round-two finding, **correct** |
| F2 | The claim that `theta` is unidentified in the panel form because the four corrected signs are equal. | **[M]** | round-two finding, **WRONG** (2.1) |
| F3 | The claim that zero net dollar notional is false and unmeasured. | **[M]** | round-two finding, **WRONG** (2.3) |
| F4 | The autumn DST window given as a 6-hour offset, 23:00 London, the 1.39-pip row. | **[M]** | round-two finding, **WRONG**; counts right, offset wrong (2.4) |
| F5 | `s(t) = sd20(r)` includes `r_t`, so `z_t` is standardised by a window containing its own numerator. | **[M]** | new (2.2) |
| F6 | The 24-hour dependent window contains 23 hours of the next index return window, so `plim theta_hat = beta * rho_idx + transmission`. | **[M]** | new (2.5) |
| F7 | R6's 15:00 New York entry precedes its own 16:00 signal by one hour. | **[M]** | new (2.6, 4.6) |
| F8 | `(4.3/k)^2` presented as the required sample size; it is the 50 percent power point. | **[M]** | new (3.1) |
| F9 | R4 rejects a slow common trend with probability 0.5 and has no stated level. | **[M]** | new (4.4) |
| F10 | R5 fires mechanically when a banked leg is one of the four basket pairs. | **[M]** | new (4.5) |
| F11 | `(1+phi)/(1-phi)` applied to the return series when the estimator is a slope whose long-run variance depends on the score process. | **[W]** | new (3.3) |
| F12 | Newey-West lag 5 with no derivation; the standard plug-in rule gives 7 at n = 2,011. | **[W]** | new (3.4) |
| F13 | The `B(t)` control spans 23 of the 24 hours of the regressor window, so it is near-collinear with `r_idx` and it changes the estimand to a residualised slope. | **[W]** | new (2.5, 9) |
| F14 | The basket is exactly the risk factor under the natural two-factor decomposition, so the dollar-transmission component is discarded by construction, not by choice. | **[W]** | new (5.3) |
| F15 | Time-varying risk loadings scale `theta`; if the loadings correlate with the index return the slope is biased, not just noisy. | **[W]** | new (5.4) |
| F16 | The assumed basket sd of 40 to 50 bp implies a dollar factor less volatile than the risk factor, which is the reverse of the usual FX structure. | **[W]** | new (3.7) |
| F17 | A month-block bootstrap of the t-statistic and a Newey-West variance estimate the same quantity, so agreement is a check on the estimator and not independent evidence. | **[W]** | new (3.6) |
| F18 | Training-window counts given as 1,290 / 1,030 / 980; the correct counts are 1,339 / 1,072 / 877. | **[S]** | new (3.5) |
| F19 | R2's 0.1 percent false-rejection rate holds only for an effect exactly at the bar; at half the bar it is 6.9 percent. | **[S]** | new (4.2) |
| F20 | The 250-day median used to build `v_B` is not stated to be trailing. | **[S]** | new (2.7) |
| F21 | "Equal notional" is not defined as lots, base-currency notional or USD notional, and the three differ. | **[S]** | new (5.2) |
| F22 | R5 does not say whether the correlation is signed or absolute. | **[S]** | new (4.5) |
| F23 | The sample over which R5's correlation is computed is not specified, and the record's own figure for the banked book's active days implies a standard error near 0.16. | **[S]** | new (4.5) |
| F24 | The bootstrap's resampling unit and whether the regressor is held fixed are not stated. | **[S]** | new (3.6) |
| F25 | Seven decisions are left open, and at least two of them change the parameter being tested, so the family is not yet one test. | **[S]** | new (4.1) |
| F26 | No measured spread exists for AUDUSD or USDCHF at any hour, so a basket-level cost floor cannot be computed. | **[D]** | round-two, **correct** |
| F27 | The effect size is unmeasured, and it is the question. | **[D]** | round-two, **correct** |
| F28 | The variances of the dollar factor and the risk factor are unmeasured, and the required effect in basis points depends on their ratio. | **[D]** | new (3.7) |

### 1.3 What survives from round two

Marked as I find them, not as the document claims them.

| Round-two correction | My verdict | Where |
| --- | --- | --- |
| `z` beside `r` is an interaction | **VALID**, and the algebra is confirmed independently | 2.1 |
| `theta` unidentified in the panel form | **WRONG**, and self-contradictory with the line above | 2.1 |
| Single slope on the basket as the repair | **VALID** as a specification, for different reasons than given, and it inherits two problems | 2.5, 9 |
| Centred interaction with `k0` from the training window | **PARTLY VALID**: right in form, but `k0 = 1/s_ref` and `theta` becomes a conditional slope | 2.7 |
| The stop argument | **VALID**, and correctly withdrawn | 2.8 |
| DST: constant five hours is false | **VALID** on the conclusion, **WRONG** on the mechanism it gives | 2.4 |
| Friday holds 49 hours, not 24 | **VALID**, arithmetic checks | 6.3 |
| Effective-n relabelled as a scenario | **VALID** on the labelling, and the power point is worse than stated | 3.1, 3.3 |
| Dollar neutrality: sign only | **PARTLY VALID**, and one of its two claims is backwards | 2.3, 5 |
| R4, R5, R6 replaced or demoted | **PARTLY VALID**: the diagnosis is right, the replacements are not yet valid | 4.4 to 4.6 |

---

## 2. Critical mathematical errors

### 2.1 Objection A. The claimed panel non-identification is wrong

**The round-two claim, verbatim in substance:** with `b(p)` free for each pair, the pair slope `b(p) + theta*s(p)/s(t)` can be reproduced by any `theta` together with a compensating `b(p)`; since all four corrected signs are `+1`, `s(p)` is a constant, so `theta` and `b(p)` are perfectly collinear and any `theta` is consistent with the observed slopes.

**Verdict: WRONG.**

The model as written in round two section 3.1 is

```
y(p,t+1) = a(p) + b(p)*r_t + c(p)*r_p,t + d(p)*v_p,t + theta*s_p*z_t + e
z_t = r_t / s_t ,  s_t = sd20(r)
```

Collecting on `r_t`:

```
y(p,t+1) = a(p) + [ b(p) + theta*s_p/s_t ] * r_t + c(p)*r_p,t + d(p)*v_p,t + e
```

For a single pair the regressors in that equation are `(1, r_t, r_p,t, v_p,t, r_t/s_t)`. The coefficient on `r_t/s_t` is `theta*s_p`. It is recoverable from the joint distribution whenever `r_t/s_t` is not in the linear span of the other four regressors. That requires

```
r_t / s_t = alpha + beta*r_t + gamma*r_p,t + delta*v_p,t   for all t
```

which is an identity in the data and holds only if `s_t` carries no variation, that is only if `s_t` is constant over the estimation sample. `s_t` is a 20-day rolling standard deviation of the index return. It varies.

`s_p` is the sign. It is constant across `t` by construction. A constant multiplier rescales a parameter; it cannot create collinearity. With `s_p = 1` for all four pairs the four pair-level estimates of `theta` are restricted to be equal, which is an **overidentifying restriction with three degrees of freedom**. That is testable, and its rejection would be informative. It is the opposite of unidentified.

The document also contradicts itself. Section 3.1 derives that the response to a unit index return is `b(p) + theta*s_p/s_t`, which varies with `t`. That statement is true only if `s_t` varies. The very next paragraph says `s_p` is a constant and therefore `theta` is absorbed. Both cannot hold: if `s_t` varied enough to make the response time-varying, `theta` is identified; if `s_t` were constant, the interaction claim would be false. The root of the error is a notation collision. The document uses `s(t)` for the volatility denominator in one paragraph and `s(p)` for the pair sign in the next, then treats the second as if it were the first.

**Where identification actually fails, and what the real defect is.**

Identification fails exactly when `s_t` has no within-sample variation. That happens if the volatility window is as long as the sample, if the standardisation uses a single full-sample standard deviation, or if the estimation is done on a subsample shorter than the window. None of those is the proposal, so none applies.

What does fail is weaker and still serious. Write `u_t = 1/s_t`. If `u` were independent of `r`, then

```
corr(r, r*u) = E[u] / sqrt(E[u^2]) = 1 / sqrt(1 + CV(u)^2)
```

with `CV` the coefficient of variation of inverse index volatility. At `CV(u) = 0.3` the correlation is 0.958 and the variance inflation factor on `theta` is 12. At `CV(u) = 0.5` the correlation is 0.894 and the factor is 5. So the panel form is estimable, and `theta` would carry a standard error five to twelve times larger than in a model with one index regressor. That is a power problem dressed as an identification problem, and it is worth saying plainly because it is the reason to drop the panel form: not that `theta` cannot be recovered, but that it cannot be recovered with usable precision, and it does not estimate what the brief asks for.

**Consequence for the document.** The conclusion (drop the free pair slope, or drop the panel) survives. The justification does not, and must be withdrawn. The correct justification is three-fold: the estimand is a volatility interaction rather than a main effect (F1, which is the fatal one); `theta` is weakly identified in the panel form because of the near-collinearity above; and the basket form removes the cross-sectional dependence rather than modelling it. Withdrawing F2 does not rescue the panel form, because F1 alone condemns it. But an audit that has been wrong three times cannot afford a fourth error presented as a correction, and this one would have gone into the pre-registration as a stated property of the model.

### 2.2 The standardisation window includes the observation being standardised

**New. [M].**

The document defines `s(t)` as the standard deviation of the 20 index returns ending at `t`, and `z_t = r_t / s_t`. Then `s_t^2` contains `r_t^2/19`. A large move inflates its own denominator, so `|z_t|` grows sublinearly in `|r_t|` and `dz/dr` is not constant. Three consequences, all of which bite on the parts of the design that use `z`:

- The threshold model `1{|z_t| >= c}` fires less often for genuinely large moves than a correctly standardised version, so the descriptive comparison of H-threshold against H-linear is biased against H-threshold in exactly the tail where H-threshold claims its effect.
- The interaction term `r_t*(1/s_t - k0)` carries a built-in nonlinearity that is a function of `r_t^2`, which is a volatility proxy. Part of what `lambda` would measure is this artefact.
- Any statement of the form "the slope is different in high and low volatility states" is contaminated, because the state variable is computed from the same observation.

The repair is a one-line correction and involves no choice: compute `s_t` from the 20 returns ending at `t-1`. Then `z_t` is a function of the observation and of strictly prior data, and `dz/dr` is constant within each observation. This is a correction, not a search, and it costs nothing.

### 2.3 The dollar-notional claim is backwards

**New verdict on a round-two claim. [M].**

Round two section 5.1 states: "Zero net dollar notional: false in general, and unmeasured."

The first part is wrong. Take one unit of notional per leg, sized in USD, with the corrected signs: long EURUSD, long AUDUSD, long USDJPY, long USDCHF. In currency terms:

| Leg | Long | Short |
| --- | --- | --- |
| EURUSD | EUR 1 | USD 1 |
| AUDUSD | AUD 1 | USD 1 |
| USDJPY | USD 1 | JPY 1 |
| USDCHF | USD 1 | CHF 1 |

Net USD notional is `-1 -1 +1 +1 = 0`, exactly, for equal USD notional per leg. The same cancellation holds in return space without any assumption about betas: a uniform dollar move of `x` per cent gives `+x, +x, -x, -x` on the four legs, and the equal-weighted basket return is `(x + x - x - x)/4 = 0`. So the basket is neutral to a common dollar move **exactly and by construction**, not approximately and not conditionally on measurement.

Two things are true and the document has them in the wrong place:

- Notional neutrality is not factor neutrality. The basket is neutral to a *uniform* dollar move and fully exposed to the *differential* between high-beta currencies and funding currencies. That differential is the object the design actually measures, and section 5 shows it is exactly the risk factor.
- "Equal notional" is not defined. Equal lots is not equal notional: one lot of EURUSD is about USD 108,000 of EUR, one lot of AUDUSD about USD 65,000, one lot of USDJPY and one of USDCHF exactly USD 100,000. On equal lots the net long-dollar notional is about `-1.08 -0.65 +1 +1 = +0.27` units, which is 7 per cent of gross notional. For the log-return estimand this is immaterial, because the uniform-move cancellation is exact in log space regardless of the levels. For position sizing, cost and the execution exercise it is material. The pre-registration must say which convention it uses. **[S]**

So the correct three-part statement is: neutral to the common dollar move, exactly, by construction; not neutral to any externally weighted dollar index, which requires measurement; and the notional convention is undefined and must be stated.

### 2.4 The autumn DST window is real, its offset is not 6 hours, and the cost consequence does not exist

**PARTLY VALID. [M] on the mechanism.**

Round two is right that "New York is always five hours behind London" is false, and right about the spring window. It is wrong about the autumn one. The claim is:

| Window | Period | NY to London | 17:00 NY is |
| --- | --- | --- | --- |
| A | second Sunday of March to last Sunday of March | 4 hours | 21:00 London |
| B | last Sunday of October to first Sunday of November | 6 hours | 23:00 London |

A 6-hour offset requires London on BST (UTC+1) and New York on EST (UTC-5) at the same time. London is on BST from the last Sunday of March to the **last Sunday of October**. New York is on EST from the first Sunday of **November**. The intersection is empty. Since 2007, when the United States moved its autumn transition to November, there is no moment at which the UK is on summer time and New York is on standard time. In the autumn window the UK has already gone back and the US has not, so the offset is 4 hours, the same as in spring, and 17:00 New York is 21:00 London in both.

I recomputed the counts from the tz rules for 2016 to 2025. They match the document exactly: 120 weekdays in the spring window, 50 in the autumn window, 170 of 2,609 weekdays, 6.52 per cent, or 6.76 per cent of the 2,514 trading days. **The counts are right and the label is wrong.**

The consequence the document draws is therefore false. The 23:00 London row is never used by a 17:00 New York entry. The entry lands on the 21:00 London row in the 170 mismatch weekdays and on the 22:00 London row otherwise. If the cost model uses the 22:00 row for all days, it **overstates** cost on the mismatch days rather than understating it, and the "misprices the worst of it by a factor of two" claim has no referent. That matters because the document uses the 1.39-pip figure to argue that a constant offset is dangerous. The danger is real but it is a quarter of the size claimed, in the opposite direction.

What stands: store UTC, compute both local times from the tz database per timestamp, take the spread row for the actual London hour, flag the mismatch days, report pooled and split. That recommendation is right and should go in unchanged. Only the justification needs replacing.

One further point the document misses. The exit is `entry + 24h` in UTC, so on the two US transition Sundays the exit lands at 16:00 or 18:00 New York, which is a different London hour and therefore a different spread row and a different liquidity point. The document flags those days but does not say that the *exit* cost moves with them, or that the hold on those days is 23 or 25 hours in New York time while being exactly 24 in UTC. Since the estimand is a fixed 24-hour return, the UTC convention is the coherent one, and the document's recommendation is right. It should say why in one line: the dependent variable is defined in elapsed time, so the clock that defines it must be the one that has no gaps.

### 2.5 The dependent window contains 23 hours of the next index window

**New. [M], and it is the most consequential finding in this audit.**

The clock is: index return `r_t` from 16:00 on `t-1` to 16:00 on `t`; entry at 17:00 on `t`; exit at 17:00 on `t+1`; dependent variable `B_{t+1}` over that 24 hours.

The next index return, `R_{t+1}`, runs from 16:00 on `t` to 16:00 on `t+1`. Its window overlaps the dependent window for 23 of its 24 hours. So the dependent variable is, to a very good approximation,

```
B_{t+1} = beta * R_{t+1} + noise
```

where `beta` is the contemporaneous basket-on-index slope, the same object the document proposes to measure as its "yardstick" in measurement item 6. Substituting:

```
Cov(B_{t+1}, r_t) = beta * Cov(R_{t+1}, r_t) = beta * rho_idx * Var(r_t)
```

so

```
plim theta_hat = beta * rho_idx + theta_transmission
```

This is algebra, not a hypothesis. It says the measured slope is the transmission slope **plus** the contemporaneous beta times the index return's own autocorrelation. A world with no transmission at all, a contemporaneous FX-index beta of 0.15 and index autocorrelation of 0.05 produces a slope of 0.0075, which in the design's units is 0.0075 times 1.1 per cent times 10,000 = **0.8 basis points of basket return per standard deviation of the index move**. That is 18 per cent of a 4.6 bp requirement. The table below is the same arithmetic across a plausible range.

| Contemporaneous beta | rho_idx = 0 | 0.03 | 0.05 | 0.10 |
| --- | --- | --- | --- | --- |
| 0.05 | 0.00 bp | 0.16 | 0.28 | 0.55 |
| 0.10 | 0.00 | 0.33 | 0.55 | 1.10 |
| 0.15 | 0.00 | 0.49 | 0.82 | 1.65 |
| 0.20 | 0.00 | 0.66 | 1.10 | 2.20 |
| 0.30 | 0.00 | 0.99 | 1.65 | 3.30 |

At beta 0.20 and rho 0.10 the confound is 2.2 bp, which is 48 per cent of the requirement. None of these numbers is measured; they are the arithmetic of the confound across the range the two quantities could plausibly take, and both belong on the measurement list.

**Why the document's defences do not cover it.** Round two says the one-hour gap between the 16:00 close and the 17:00 entry is what makes this a prediction test rather than a correlation test. That is right about the *first* hour: the response between 16:00 and 17:00 is excluded. It is wrong about the other 23: hours the dependent variable is co-extensive with the next index window. The gap removes one hour of contemporaneous response and leaves a day of it, lagged by one day. The design is a test of whether today's index return predicts tomorrow's contemporaneous co-movement, which is transmission only if the FX move is caused by the index move.

R4, the placebo lag, is aimed at exactly this object: a persistent common factor would show a lag-1 slope of about `rho_f` times the current one, and R4 rejects if the lag-1 slope is at least as large. So R4 is not irrelevant here. But R4 has 50 per cent power against that alternative (section 4.4), so half the time the confound walks through. A 50 per cent detector is not a control.

**The repair, which is a diagnostic and not a new model.** The confound is computable from the training window with two numbers the document already wants: the contemporaneous beta (item 6) and the index return's lag-1 autocorrelation. Report `theta_mech = beta_hat * rho_hat` alongside `theta_hat`, and report `theta_hat - theta_mech` as the transmission estimate. Both inputs are price data, both are computable on the training window alone, neither touches strategy returns, and neither changes the hypothesis. Whether the user wants `theta - theta_mech` to be the tested parameter, or wants `theta_mech` reported as a descriptive decomposition, is his decision and is listed in section 10. What is not acceptable is to leave the term unstated, because the document currently claims a slope that does not contain it.

There is a second-order version of the same problem. Because the dependent window ends one hour after the next index close, it contains the 16:00 to 17:00 window of day `t+1`, which is the first hour of the next session's response. That hour is not a problem for identification, but it means the dependent variable contains a small piece of the next day's news, and it makes the 24-hour return not quite a return on a position that is closed before the next index event.

### 2.6 R6's 15:00 entry precedes its own signal

**New. [M].**

R6 in the round-two document: "Re-estimate `theta` with entry at 15:00 and at 19:00 New York, everything else identical. Rule: reject if the slope has the opposite sign at both."

Everything else identical includes the signal, which is the 16:00 New York index close on day `t`. An entry at 15:00 on day `t` is one hour **before** the signal exists. Two consequences, and the second is worse:

- The 15:00 leg uses information that is not available at the entry timestamp. That is look-ahead, and it is the sixth clock defect this record would have produced.
- The position is held through the 16:00 close, so it captures the full contemporaneous response of the basket to the index move over that hour and the following 24. The 15:00 slope will therefore be **large and positive almost mechanically**, which means R6's low-side leg will almost never fire. R6 is a veto that has been built so that one of its two triggers cannot fire.

The original proposal (section 4.6 item 3) had the same construction, so this is inherited rather than invented in round two. It is still wrong. If the intent is a negative-lag placebo, the 15:00 entry must be paired with the 16:00 close of day `t-1`, which is a genuinely different and legitimate test: it asks whether the effect appears before the signal. If the intent is a same-signal different-hour test, only hours after 16:00 are admissible, which leaves 17:00, 19:00 and later, and no negative side at all.

### 2.7 The centred interaction is right in form and conditional in meaning

**PARTLY VALID.**

The specification

```
B_{t+1} = a + theta*r_t + lambda*r_t*(1/s_t - k0) + c*B_t + d*v_B,t + e
```

does what the document says: `theta` is the slope at `1/s_t = k0`. Three conditions have to be stated for that to be a usable sentence.

- **Units.** `k0` is the reciprocal of a reference volatility: `k0 = 1/s_ref`. The document says `k0` is fixed from the training window without saying that it is a reciprocal or which average it is. If `k0` is the training-window mean of `1/s_t`, the reference volatility is the **harmonic** mean of `s_t`, not the arithmetic mean. That difference is small but it is a stated quantity in a pre-registration and it should be exact.
- **Precision, not fit.** The fitted model is identical for every `k0`; only the parameterisation changes, with `theta(k0') = theta(k0) + lambda*(k0 - k0')`. So `k0` does not affect the fit, the `R^2` or the residual diagnostics. It affects the **value and the standard error of `theta`**, and the variance of `theta_hat` is minimised at the `r^2`-weighted mean of `1/s_t`. Choosing `k0` anywhere else costs power on the one parameter that is tested. This is a design parameter disguised as a normalisation, and it must be declared with that in mind.
- **Estimand.** With `lambda` in the model, `theta` is not the average transmission slope. The average over the sample is `theta + lambda*(mean(1/s) - k0)`. If the user wants "the average slope", that combination is the estimand and testing `theta` alone tests something else. The document's section 17 item 5 offers the user the choice of including the interaction "as a nuisance parameter", which changes the estimand to "transmission at reference volatility". That is a fair description and it should be stated in the model line, not only in the decisions list.

**Leakage.** Fixing `k0` from the training window is sufficient to prevent leakage into the holdout, provided two other windows are trailing. `s_t` must be computed from data up to `t` and, per section 2.2, up to `t-1`. The 250-day median that builds `v_B` must be a trailing median; if it is the full-sample median, every observation in the holdout carries information from the end of the sample and the whole test is contaminated. The document does not say which. **[S]** This is a one-word omission with a fatal consequence, and it belongs in the pre-registration verbatim.

### 2.8 What is correct in the round-two mathematics

For the avoidance of doubt, these are confirmed independently and need no change.

- The derivation in section 3.1 that the response to a unit index return is `b(p) + theta*s_p/s_t` is correct.
- The conclusion that the coefficient on `z` estimates an interaction with inverse volatility is correct.
- The statement that a stop changes the mean, the variance, the standard error and therefore the t, in indeterminate directions, is correct. The three effects on the mean are correctly enumerated, and the conclusion that the justification for unstopped returns must be the estimand is correct.
- The Friday arithmetic is correct: a Friday 17:00 New York entry exits at the Sunday reopen, 49 hours later, not 24.
- The conclusion that the event design cannot reach the bar in any scenario within the plausible range is consistent with the arithmetic I can check: at 896 effective units the required per-trade ratio is `4.3/sqrt(896) = 0.144` against the record's best 0.136.
- The statement that `(4.3/k)^2` is exact arithmetic is correct. What it is the arithmetic **of** is the subject of section 3.

---

## 3. Statistical and power errors

### 3.1 `(4.3/k)^2` is the 50 percent point, not a requirement

**This is the second sharpest finding in the audit, and it is exact arithmetic.**

Let `k` be the effect per observation divided by the standard deviation of the dependent variable, so the estimator has `E[t] = k*sqrt(n)` and, with a consistent standard error and approximately normal errors, `t = k*sqrt(n) + Z` with `Z ~ N(0,1)`. Under a true effect of size `k`,

```
P(t >= 4.3) = P(Z >= 4.3 - k*sqrt(n)) = Phi(k*sqrt(n) - 4.3)
```

Setting `n = (4.3/k)^2` makes `k*sqrt(n) = 4.3` and the probability `Phi(0) = 0.5`.

So the quantity the record calls "observations needed for t 4.3" is the number at which a true effect of exactly that size is detected **half the time**. It is the median of the detection distribution. A design sized this way is a coin flip on its own requirement, which is not what "the count required" means to anyone reading a pre-registration.

For power `1 - beta` the count is

```
n = ( (4.3 + z_{1-beta}) / k )^2
```

which is **1.43 times** the quoted figure at 80 per cent power and **1.68 times** at 90 per cent.

The table below is the design's own arithmetic, recomputed at the 2,011 Monday to Thursday days the document proposes, with `E[t] = k*sqrt(2011)` and `sqrt(2011) = 44.84`.

| k | n = (4.3/k)^2 | E[t] at n = 2,011 | Power at n = 2,011 | n for 80 per cent | n for 90 per cent |
| --- | --- | --- | --- | --- | --- |
| 0.086 | 2,500 | 3.86 | **0.329** | 3,574 | 4,212 |
| 0.090 | 2,283 | 4.04 | **0.396** | 3,264 | 3,846 |
| 0.096 | 2,006 | 4.31 | **0.502** | 2,868 | 3,380 |
| 0.100 | 1,849 | 4.48 | **0.573** | 2,644 | 3,115 |
| 0.106 | 1,646 | 4.75 | **0.675** | 2,353 | 2,773 |
| 0.1147 | 1,405 | 5.14 | **0.801** | 2,009 | 2,368 |
| 0.1245 | 1,193 | 5.58 | **0.900** | 1,706 | 2,010 |
| 0.136 | 1,000 | 6.10 | **0.964** | 1,429 | 1,684 |

Three things follow, and they are not opinions.

1. **At the document's own quoted requirement the design has 50 per cent power.** The document's section 9.2 row for Monday to Thursday with `phi = 0` gives 2,011 effective units and a required ratio of 0.096. That row is the 50 per cent point. It is presented as a requirement.
2. **The Friday exclusion, which is right on homogeneity grounds, is what put the design here.** On all 2,514 days the 50 per cent point is 0.086 and the 80 per cent point is 0.102, which 2,514 days can just about meet. Excluding Fridays takes the 80 per cent requirement to 2,868 days against 2,011 available, a shortfall of 43 per cent. The document computed the cost of the Friday exclusion as "raises the required ratio from about 0.090 to about 0.101" and stopped there, without converting it into power.
3. **The requirement in basis points is therefore higher than stated.** At 80 per cent power and `n = 2,011` the effect must be `k = 0.1147`. Multiplying by the basket's standard deviation gives the requirement per standard deviation of the index move:

| Basket sd | 50 per cent power | 80 per cent power | 90 per cent power |
| --- | --- | --- | --- |
| 40 bp | 3.8 bp | 4.6 bp | 5.0 bp |
| 44 bp | 4.2 bp | 5.0 bp | 5.5 bp |
| 50 bp | 4.8 bp | 5.7 bp | 6.2 bp |

The document's headline range of 3.6 to 5.1 bp is the 50 per cent column, and its upper end combines a 50 per cent power point with the highest assumed basket volatility. The honest headline, at the conventional 80 per cent standard, is **4.6 to 5.7 bp under the document's own volatility assumption**, or lower if the assumption is too high (section 3.7).

**What a probability statement needs beyond this.** The calculation above assumes: the effect is a constant equal to `k` in both windows; the standard error is consistent, with no HAC small-sample bias; the estimator is approximately normal, which needs a usable effective sample rather than 2,011 independent draws from a dependent series; the holdout's regressor distribution resembles the one that produced the estimate; the predicted direction is right; and every other formal criterion passes. None of these is established and two of them are known to be shaky (sections 3.3 and 4). So even the 80 per cent figure is a best case, and it should be labelled as one.

**Joint power across the six criteria.** Promotion requires all six. If each of R2, R4, R5 and R6 passes with probability `p_j` given a true effect at the bar, joint power is `power(R1) * prod p_j`. From section 4: `p_R2` about 0.998, `p_R4` about 0.997, `p_R5` unknown and possibly low if a banked leg is a basket component, `p_R6` unknown. Even with optimistic values the joint power at a 50 per cent R1 is below 0.5, and at the 80 per cent R1 it is around 0.79. A pre-registration that quotes a single-test power for a six-criterion promotion rule overstates its power.

### 3.2 What the design actually has, stated plainly

At 2,011 Monday to Thursday days, with a one-sided bar of 4.3 and a single test, the design detects an effect of 4.6 bp per standard deviation of the index move 80 per cent of the time, 3.8 bp half the time, and 3.0 bp 33 per cent of the time. It has essentially no power below about 2.5 bp. Whether any of those is plausible is unknown, and the two measurements that would tell us are the contemporaneous beta and the basket's own volatility.

This is not an argument for moving the bar. It is an argument for stating the power curve in the pre-registration instead of a single count, so that the reader can see what the test can and cannot find.

### 3.3 The `(1+phi)/(1-phi)` adjustment is applied to the wrong series

**PARTLY VALID. [W].**

The factor `(1+phi)/(1-phi)` is the variance inflation of the **sample mean** of a stationary series with first-order autocorrelation `phi`. The document applies it to the effective number of days, using `phi` as the autocorrelation of the basket's return series, and then uses the result to inflate the required ratio.

The estimator here is a regression slope. Its long-run variance is the spectral density at zero of the score process `u_t = r_t * e_t`, not of `e_t`. Under a regressor that is independent of the errors, the autocorrelation of the score is approximately `rho_r(1) * rho_e(1)`, the product of the regressor's and the error's first-order autocorrelations, which is much smaller in magnitude than `phi` alone. So the adjustment the document applies answers a different question: it is the right correction for the mean of the basket's returns, not for the slope on the index return.

Two consequences. First, the effective-n table is not a bound in either direction: it can overstate or understate the inflation, depending on the sign of the regressor's autocorrelation, which for a daily equity index is typically small and often negative. Second, the second-moment channel matters more than the first: the dependent variable is a non-overlapping 24-hour return, so its own serial correlation comes mainly from volatility clustering, which inflates the variance of a mean of returns far less than a level autocorrelation of the same size would.

Round two concedes that the clustered or HAC estimate is the operative instrument and that the formula is an order-of-magnitude device. That is the correct position and the table should be labelled that way, in the table header, not in the surrounding prose. As written, section 9.2's table reads as a set of requirements.

### 3.4 Newey-West lag 5 has no derivation

**PARTIALLY SPECIFIED. [W].**

The document pre-declares "Newey-West with a pre-declared lag of 5" and justifies it by the practice in T759. Practice is not a derivation. The standard plug-in rule `floor(4*(n/100)^(2/9))` gives **7** at `n = 2,011` and 7 at 1,645. With daily data and volatility clustering whose memory runs to weeks, a five-day lag (one week) is at the short end for a series whose heteroskedasticity is the main source of dependence.

Two defensible fixes, neither of which is a search:

- Pre-declare the lag by the plug-in rule, and report the statistic at lags 5, 10 and 20 with the **smallest** t as the reported value. A minimum over a pre-declared set is a conservative statistic, not a selection, because the rule fixes which value is reported before the data is seen.
- Or pre-declare a fixed-b critical value with a stated bandwidth, which is the better-founded option when `n` is large enough.

What must not happen is a lag chosen after seeing which one clears 4.3. The document's current wording ("pre-declared lag of 5") is compatible with either fix as long as the rule is in the pre-registration.

### 3.5 R2's false-rejection rate and the training-window counts

**The conclusion survives; three of the inputs are wrong. [S].**

Round two section 4 states: the training window is "about 1,290 weekdays, about 1,030 after removing Fridays, and about 980 after the serial adjustment", giving a training t of about 3.1 at a required ratio of 0.10 and a false-rejection probability of about 0.1 per cent.

Recomputed on the calendar for 2010-11-15 to 2015-12-31:

| Quantity | Round two | Recomputed |
| --- | --- | --- |
| Weekdays | about 1,290 | **1,339** |
| Monday to Thursday | about 1,030 | **1,072** |
| After the `phi = 0.10` adjustment | about 980 | **877** |
| Training t at `k = 0.10` | about 3.1 | **2.96** |
| `P(theta_train < 0)` | about 0.1 per cent | **0.15 per cent** |

The conclusion is unaffected: 0.15 per cent is still a fair criterion and still an order of magnitude better than the event design's 7.6 per cent. But the number in the pre-registration must be the corrected one, and the counts must be the actual ones rather than round figures, because this is a document whose whole purpose is that a reader can check it.

There is a further point the document does not make. The 0.1 (or 0.15) per cent figure is conditional on the true effect being **exactly at the bar**. At half the bar, `k = 0.05`, the training t is 1.48 and `P(theta_train < 0)` is **6.9 per cent**. So R2's cost is not a fixed 0.1 per cent; it is a function of the unknown effect size, and it rises steeply as the effect falls. A design that quotes the favourable value and not the unfavourable one is doing the thing this record keeps catching itself doing.

### 3.6 A block bootstrap is not an independent cross-check of a HAC variance

**PARTLY VALID. [W].**

A Newey-West variance and a month-block bootstrap of the t-statistic are two estimators of the same long-run variance. They rest on different approximations, so agreement is evidence that neither has broken, which is worth having. They are not independent evidence: if both are biased in the same direction by the same dependence the HAC misses, both will agree and both will be wrong. The document calls the bootstrap a "cross-check", which is right; it should not be described as an independent confirmation.

Three things are unspecified. Whether the bootstrap resamples `(B, r)` pairs jointly or holds the regressor fixed, which changes the null being simulated. The block length, where a 21-day month may be shorter than a volatility regime. And the number of replications relative to the quantile being examined: 2,000 replications gives a usable 5 per cent quantile and a poor 1 per cent one, and the bar of 4.3 sits far beyond either. **[S]**

### 3.7 The assumed basket volatility is at the top of the feasible range

**New. [W] on the assumption, [D] on the data.**

The document assumes a basket daily standard deviation of 40 to 50 bp and treats it as a scenario. It can be bounded, not measured, from the structure of the basket, and the bound is informative.

Write the natural two-factor decomposition for these four pairs, with `d` the dollar factor (positive when the dollar strengthens) and `k` the risk-appetite factor (positive on risk-on):

```
EURUSD = -d + k     AUDUSD = -d + k
USDJPY = +d + k     USDCHF = +d + k
```

This is not an assumption about magnitudes; it is what the sign map itself says. Then

```
B = (EUR + AUD + JPY + CHF)/4 = k
F = (-EUR - AUD + JPY + CHF)/4 = d
```

So under this structure the basket **is** the risk factor, exactly, and the document's proposed dollar factor **is** the dollar factor, exactly. That is a virtue of the construction and the document does not state it (section 5 develops it). It also gives the variance identity

```
sigma_B = sigma_k ,   sigma_leg = sqrt(sigma_d^2 + sigma_k^2)
sigma_B / sigma_leg = 1 / sqrt(1 + (sigma_d/sigma_k)^2)
```

With `sigma_d/sigma_k` between 0.5 and 2, which is the plausible range for FX, `sigma_B` is between 0.45 and 0.89 of a leg's standard deviation. With per-leg daily volatility of 45 to 55 bp, that is **20 to 49 bp**, and the whole upper half of the document's 40 to 50 bp range requires the dollar factor to be no more volatile than half the risk factor. For a leg standard deviation of 45 bp, a basket standard deviation of 50 bp is not merely unlikely, it is infeasible under this structure.

The direction matters. A lower `sigma_B` **lowers** the required effect in basis points, because the requirement is `k * sigma_B` with `k` fixed by the sample size. At 80 per cent power, `sigma_B` of 22 to 35 bp gives a requirement of **2.5 to 4.0 bp**, against the document's 4.6 to 5.7. So the document's assumption is conservative, and its headline overstates the requirement by perhaps 40 per cent. That is worth correcting in the user's favour: it is the one place where the revised design looks better than the audit says, and a reader who finds it will wonder what else was assumed upward.

The related claim that the basket has "1.2 to 2.5 effective legs" is arithmetically fine as a function of the average signed pairwise correlation (it corresponds to correlations of 0.78 down to 0.20) but it is not the operative quantity in the basket form, where the unit count is the number of days. In the two-factor structure the average signed correlation is `(3*sigma_k^2 - sigma_d^2) / (3*(sigma_d^2 + sigma_k^2))`, which is **negative** whenever `sigma_d > sqrt(3)*sigma_k`. For a dollar-dominated panel the effective leg count is therefore above four, not below two, and the argument that the basket is "close to one factor" is about the risk factor being common, not about the legs being redundant.

### 3.8 Exact, approximate and conditional

The brief asks for the separation, so here it is in one place.

**Exact arithmetic, no data needed.**

- `n = (4.3/k)^2` sets `E[t] = 4.3` and gives power 0.5. The 80 per cent multiplier is 1.43 and the 90 per cent multiplier is 1.68.
- Power at `n = 2,011` is `Phi(k*44.84 - 4.3)`, tabulated in 3.1.
- Row count is not unit count when rows share a date.
- `1 + (m-1)*rho` is the variance inflation for the mean of equicorrelated clusters, exactly under equicorrelation.
- `(1+phi)/(1-phi)` is the variance inflation for the mean of an AR(1) series, and it is the wrong factor for a slope (3.3).
- The four-leg sign map gives zero net USD notional and zero response to a uniform dollar move (2.3).
- `B = k` and `F = d` under the two-factor structure, and `sigma_B/sigma_leg = 1/sqrt(1+(sigma_d/sigma_k)^2)` (3.7).
- The 170 DST mismatch weekdays, all at a 4-hour offset (2.4).
- `plim theta_hat = beta*rho_idx + theta_transmission` (2.5).
- A common trend makes R4 fire with probability 0.5 (4.4).
- The component-basket correlation is `sqrt((1+3*rho_bar))/2` (4.5).
- Training window: 1,339 weekdays, 1,072 Monday to Thursday, 877 after the `phi = 0.10` adjustment (3.5).

**Approximations with stated error.**

- The normal approximation to the noncentral t, which is good at `n` in the thousands and poor once the effective sample falls below a few hundred.
- The variance-inflation formula as a stand-in for the HAC estimate, which is exact only under equicorrelation and equal clusters.
- The month-block bootstrap as an estimator of the long-run variance.
- The two-factor decomposition as a description, which is exact only if the four legs have equal loadings on `d` and on `k`.

**Conditional on measurement, and therefore not requirements.**

- Every correlation, autocorrelation, basket volatility, leg volatility, dollar beta, spread and effective sample size.
- The effect itself, which is the question.
- `beta` and `rho_idx`, which set the size of the mechanical confound in 2.5.
- The dollar and risk factor variances, which set `sigma_B` and therefore the requirement in basis points.

---

## 4. The six rejection criteria, audited one at a time

The brief asks six questions of each: does it test the stated hypothesis; is it statistically valid; is it independently capable of rejecting; does it introduce an additional hypothesis or an unstated multiple-testing problem; is its calculation fully specified; could it reject a genuine transmission effect for an unrelated reason.

| | Tests the estimand | Statistically valid | Independently able to reject | Adds a hypothesis or family | Fully specified | Can reject a genuine effect | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **R1** t on `theta` at 4.3, NW lag 5 | yes | yes, if the lag rule is pre-declared | it is the primary | no | partly (lag, missing-quote handling) | only through a mis-sized SE | **keep, formal** |
| **R2** `theta < 0` in training | same estimand, other window | yes | yes | yes: imposes stationarity of the effect across 2010 to 2025 | partly (rate quoted at the bar only) | yes, if the effect is post-2016 | **keep, formal, with both rates stated** |
| **R3** implied gross edge below twice the round turn | only after a translation that cannot be completed | yes as a floor | no, non-binding by the document's own arithmetic | no | no: the basket's round turn is undefined for two of four legs | no | **demote to descriptive** |
| **R4** lag-1 slope at least as large as the current slope | yes, in form | **no**: no stated level, and it catches a common trend only half the time | yes, and it will fire wrongly about half the time | no | no: joint or separate estimation unspecified | rarely, 0.1 to 0.3 per cent | **demote, or restate as a requirement of significance** |
| **R5** correlation with a banked leg at 0.3 | not the estimand; a portfolio question | no, as specified | yes, mechanically | yes: a portfolio-diversification criterion | no: signed or absolute, and on what sample | **yes, mechanically** | **replace with an incremental-variance test, or demote** |
| **R6** opposite sign at 15:00 and 19:00 | yes in intent | **no**: the 15:00 leg is look-ahead | yes | a veto, so it cannot inflate promotion size | no level | yes, if the effect is hour-specific | **redefine the 15:00 leg or drop it** |

### 4.1 R1, the bar

R1 tests the estimand once the specification is the single slope on the basket. It is the cleanest application of 4.3 this record has had, because it is one coefficient on one regressor with no pair dimension.

Two gaps. The lag rule (3.4). And the handling of missing quotes: "observation dropped, counted and reported per pair" is not enough when the drops are concentrated in holiday-adjacent sessions, which are exactly the days when an index-to-FX transmission would behave differently. Dropping them is a selection on the dependent variable's calendar, and the count and the dates must be reported so a reader can see whether the drop is random.

The larger issue is that the family is **not yet one test**. Seven decisions are open (section 10) and at least three of them change the parameter being tested: which hypothesis is primary, whether the volatility interaction is in the model, and whether the tested quantity is `theta` or `theta - theta_mech`. Until those are fixed and recorded, R1's 4.3 applies to a parameter that has not been defined, and any subsequent choice among them made after seeing a number is a specification search with the bar's authority attached to it.

### 4.2 R2, decade dependence

R2 applies the same estimand to the training window, so it tests the same object and it is not redundant with R1.

It does impose an auxiliary hypothesis the document does not name: that the effect exists in 2010 to 2015 as well as in the holdout. If the mechanism is real but emerged after 2015, R2 rejects a true effect with probability 1. That is a defensible design choice, since the record's dominant failure mode is a holdout result that reverses in training (T722), but it means the joint hypothesis being tested is "stationary transmission across 2010 to 2025", not "transmission". The pre-registration should say so, and should state both rates: 0.15 per cent at the bar, 6.9 per cent at half the bar.

### 4.3 R3, the cost floor

The floor cannot be computed as specified, for two independent reasons.

**It is the wrong round turn.** The translation is `theta * E|r_idx|` compared with twice the round turn in basis points, using 1.15 bp for EURUSD. But the position is a four-leg basket. Its round turn is the cost of four round turns, or of four legs weighted by notional, not the cost of one EURUSD round turn. Using the cheapest leg's cost understates the basket's cost by a factor of roughly four, or by two if the legs are netted in some way that the document does not define.

**Two legs have no measured spread.** AUDUSD and USDCHF have no recorded spread at any hour anywhere in the record (F26, which round two correctly identifies). So two of the four legs cannot be costed at all, and the basket's round turn is undefined rather than merely uncertain. This is not a floor that cannot bind; it is a floor that cannot be evaluated.

There is a third, smaller point. The floor uses the training window's mean absolute index return to convert `theta` into basis points and compares it with a cost measured on the holdout's fill hour. The two windows have different volatility. The screen should be evaluated on the window it applies to.

Disposition: descriptive, with a line saying plainly that the cost screen is incomplete until the two missing spread series exist. That is a data limitation, not a design flaw, and it should be stated as one.

### 4.4 R4, the placebo lag

**Verdict on the replacement: PARTLY VALID in intent, WRONG as a criterion.**

The rule is: reject if the slope on `r_{t-1}` is at least as large as the slope on `r_t`. Two estimates, compared by size, with no stated level.

**Against the alternative it exists to catch.** Under a slow common trend, both true coefficients are equal, and by symmetry `P(beta_hat_{t-1} >= beta_hat_t) = 0.5` exactly, whatever the correlation between the regressors. So R4 detects a common trend **half the time**. A criterion with 50 per cent power against its own target alternative is not a criterion.

**Against a genuine effect.** With a true current slope at the bar (`theta/se = 4.3`) and a zero lag slope, the probability of a false rejection depends on whether the two slopes are estimated jointly or separately, and on the index return's autocorrelation. If they are estimated jointly, the two coefficient estimates are correlated at approximately `-rho_x`, so the variance of their difference is `2*se^2*(1+rho_x)` and

```
P(fire) = Phi( -4.3 / sqrt(2*(1+rho_x)) )
```

which is 0.0012 at `rho_x = 0`, 0.0015 at 0.05, 0.0028 at 0.20 and 0.0009 at -0.05. So it almost never rejects a genuine effect, which is the good news, and it is a coin flip against the bad case, which is the bad news. If the two slopes are estimated **separately**, each single-regressor slope is biased toward the other's effect whenever the regressors are correlated, which is the same defect the first-round audit found in the event design. The document does not say which.

**A valid version, and its price.** The criterion's purpose is to fire when the effect is a slow trend, so it has to be written as a **requirement of significance in the other direction**: estimate the two lags jointly and reject the design unless `(beta_hat_t - beta_hat_{t-1}) / se_diff` clears a pre-declared one-sided level, for example 1.645 at 5 per cent. Then the behaviour is: against a common trend, where the true difference is zero, the design is rejected about 95 per cent of the time, which is the job; against a genuine effect at the bar with a zero lag slope, the difference is 4.3 standard errors before the correlation adjustment, so its t is `4.3/sqrt(2*(1+rho_x))`, which is 3.04 at `rho_x = 0` and 2.78 at 0.2, and the design passes with probability 0.92 to 0.87. So the price of the stated level is **8 to 13 per cent of genuine effects at the bar**. That is a large price for a check whose target is already partly handled by the confound decomposition in section 2.5.

My recommendation: make R4 descriptive, and let the reported `theta_mech = beta*rho_idx` carry the mechanical control, because it addresses the overlap directly instead of inferring it from a lag profile. If the user wants a formal decay criterion, the version above is the one to use, with the 8 to 13 per cent false-rejection cost stated in the pre-registration.

### 4.5 R5, correlation with the banked legs

**Verdict: WRONG as a formal criterion on a basket whose components are in the book.**

Three separate problems.

**It fires mechanically.** Let the basket be the equal-weighted average of four legs and let one banked leg be one of those legs. The correlation between a component and the equal-weighted basket is

```
corr(x_i, x_bar) = sqrt( (1 + 3*rho_bar) / 4 )
```

with `rho_bar` the average signed pairwise correlation. At `rho_bar = 0` that is 0.50, at 0.2 it is 0.63, at 0.4 it is 0.74, and it only falls below 0.30 when `rho_bar` is below about -0.21. The record's own banked fade leg is EURUSD (T726), and EURUSD is one of the four basket legs. So for almost any correlation structure the basket will show a correlation above 0.3 with a banked EURUSD leg **because it contains it**, not because it duplicates the book. The criterion would reject the design for a property the design creates.

**The threshold's provenance is a different question.** The 0.3 comes from T625, which reports that 4.9 per cent of the theoretical diversification benefit survives at that correlation. That is a statement about portfolio benefit, and it is the right basis for a decision about *adding a leg to the book*. It is not a statement about whether the transmission hypothesis is true, so as a rejection criterion on a hypothesis test it is testing the wrong object. R1 already decides whether the effect is real; R5 would decide whether it is worth having, which is a separate question the user can answer after R1, and which does not belong in the rejection set of a pre-registered test.

**The statistic is under-specified and probably too noisy.** The document does not say whether the correlation is signed or absolute. If signed, a banked leg that is short EURUSD gives a correlation near -0.6, which "at or above 0.3" does not catch, so the criterion misses the redundancy it targets. If absolute, it fires mechanically as above. And the sample is unspecified: if the correlation is computed over the days the banked leg holds a position, T646's figure of 41 days out of 2,508 implies a standard error near `1/sqrt(41) = 0.16`, which puts 0.3 inside two standard errors of zero. A threshold that a noise-level estimate can cross is not a threshold.

**A defensible replacement, if the user wants the question answered.** Regress the basket's daily return on the banked book's daily return and report the incremental `R^2` and the residual's variance, which is the object T625's 4.9 per cent is actually about. That is a descriptive statistic, it uses no fitted weight on the basket, and it does not require a new threshold. If the user wants it formal, the rule would be "reject if the incremental `R^2` exceeds the value at which the diversification benefit falls below the record's stated minimum", which is a computable number from T625 and not an invented constant.

### 4.6 R6, the shifted hours

**Verdict: PARTLY VALID.**

R6 is a veto, not a promotion, so it cannot inflate the type I error of the overall rule: making promotion harder never increases false promotions. It is therefore **not** a second test family in the multiplicity sense, and the brief's concern on that point is answerable in the design's favour. The problems are elsewhere.

- **The 15:00 leg is invalid.** Section 2.6: the entry precedes its own signal by an hour and holds through the close, so it manufactures a large positive coefficient and the trigger cannot fire.
- **No stated level.** "Opposite sign at both shifted hours" fires with probability about 0.25 under the null if the two shifted estimates are independent (each negative with probability 0.5). It is a description of two point estimates, not a test.
- **It can reject a genuine effect** if the transmission is genuinely concentrated in one hour, which is the liquidity-artifact case but also the case of a real intraday effect. There is no way to distinguish the two from this criterion alone, and the document does not claim otherwise.
- **The 19:00 leg lands outside the London spread table on some days.** In the normal case 19:00 New York is 00:00 London, the next calendar day, and in the 170 mismatch days it is 23:00 London. Whether the T638 table has a row for 00:00 London is not stated. If it does not, the 19:00 leg cannot be costed. **[D]**

A defensible version: keep the 19:00 leg with the same signal, cost it from the row for the actual London hour and report the days on which that row is missing; replace the 15:00 leg with an entry at 15:00 on day `t` driven by the 16:00 close of day `t-1`, which is a genuine negative lag; and state the rule as "reject if the slope at either shifted hour is negative and its t exceeds the same 4.3", which is a level rather than a sign comparison. That last change makes R6 harder to pass, which is the right direction for a veto.

---

## 5. Economic interpretation and basket construction

### 5.1 Four different claims, separated

The brief asks for four claims to be distinguished. Here they are, with what each requires.

| Claim | Status | What it needs |
| --- | --- | --- |
| Zero net directional signs | **true by construction** | nothing |
| Zero dollar notional | **true by construction** for equal USD notional per leg; **false** for equal lots | the notional convention to be stated |
| Zero dollar-factor beta | **true for a uniform dollar move, exactly**; **unknown** for any externally weighted dollar index | an external factor, and four betas |
| Zero dollar-factor contribution to variance | **false in general**, and not the right question | the two-factor decomposition, and the ratio of the two factor variances |

Round two gets the first right, the second backwards (section 2.3), and the fourth right for the wrong reason. The fourth is worth a sentence because the document says the residual dollar exposure is "a difference of two correlated sums" whose variance is not zero. True but misleading: the correct statement is that under the natural two-factor structure the basket has **no dollar exposure at all**, because the dollar legs cancel exactly, and its variance is entirely the risk factor's variance. The residual the document worries about appears only when the four legs' dollar loadings are unequal, which is a measurable property of the panel and not a property of the equal weights.

### 5.2 Equal weighting, quote currencies, volatilities and sensitivities

Equal weight on four log returns is equal notional in percentage-return terms, which is the only weighting that is not chosen by looking at the data. That is the right default and the document is right to keep it.

Three caveats, all of which belong in the pre-registration as disclosures rather than repairs. Note also that "equal lots" and "equal base-currency notional" are the same convention, so there are two distinct baskets to choose between, not three.

- **The quote currencies differ and the averaging is first order.** A long EURUSD position earns its return in USD; a long USDJPY position earns in JPY and is translated to USD. To first order both are dollar-notional returns and the average is interpretable. The second-order difference grows with the level of USDJPY over a decade. No correction is possible without a weighting scheme, so it must be disclosed as an approximation.
- **Equal notional is not equal risk.** The four legs' volatilities differ, so the basket is dominated by the most volatile legs. Under the two-factor structure this does not distort the *factor* interpretation, because the risk factor is common and the equal weights average its loadings. It does mean that `theta` is a loading-weighted average of the four legs' transmission, and that if the loadings differ the estimate is not "the average pair response".
- **The notional convention is undefined (F21).** Equal lots, which is the same as equal base-currency notional, leaves a net long-dollar notional of about +0.27 units per leg, because one lot of EURUSD is about USD 108,000 of EUR and one lot of AUDUSD about USD 65,000, while the two USD-base legs are exactly USD 100,000 each. Equal USD notional gives exactly zero. For the log-return estimand the difference is immaterial, because the uniform-move cancellation is exact in log space regardless of the levels. For sizing, cost and the execution exercise it is material. State which convention, and state it in lots as well as in notional, because the execution exercise works in lots.

### 5.3 What the basket actually estimates, and what it discards

This is the most useful thing I can add to the document, and it is favourable to the design.

Take the two-factor decomposition implied by the sign map itself:

```
EURUSD = -d + k     AUDUSD = -d + k
USDJPY = +d + k     USDCHF = +d + k
```

where `d` is the dollar factor and `k` is the risk-appetite factor. Then

```
B = (EUR + AUD + JPY + CHF)/4 = k
F = (-EUR - AUD + JPY + CHF)/4 = d
```

The equal-weighted, sign-corrected basket **is** the risk factor, exactly. The document's proposed dollar factor, which it defines as the equal-weighted average of the four legs' dollar-direction returns, **is** the dollar factor, exactly. Neither is circular, because neither is defined as a residual of the other: both are fixed linear combinations of the four legs, and the decomposition reproduces the two structural factors when the loadings are homogeneous.

So the estimand is well defined and it is narrower than the document says. It is:

> the response of the risk-appetite factor, measured as the equal-weighted risk-direction return of four pairs, to the previous session's index return, over the next 24 hours.

Two consequences follow, and they pull in opposite directions.

**It is a virtue.** The basket discards the dollar-direction component of any transmission. If the index move carries information about the dollar, that information produces a response in `d`, and the basket is blind to it by construction. That means a positive result cannot be a disguised dollar call, which is the cleanest answer available to the T542 failure mode ("beta in disguise"). It is a stronger defence than the document's, which relies on sign neutrality as an empirical property rather than an algebraic one.

**It is a power cost that the document understates.** The mechanism described in the proposal is that a large index move contains information about "the dollar and risk state". The dollar part of that is annihilated by the construction. If the transmission is mostly a dollar response, the design cannot see it, and the measured `theta` would be near zero while the mechanism is true. The document says the basket "discards whatever dollar component the transmission has" and calls it a defect for power. That is right, and it should be quantified in one line: the estimand is the risk-factor transmission, and the dollar-factor transmission is unmeasured by this design and would need a separate test.

**A third consequence, on basket versus best pair.** The basket's `theta` is the average of the four legs' transmission loadings. The best single pair's `theta` is the largest of them. If all four legs respond equally, the basket keeps the signal and divides the noise by roughly two, which is a large gain. If only one leg responds, the basket divides the signal by four and the noise by two, which is a loss. The document chooses the basket for parsimony and identification, which is a legitimate non-result reason. It should also disclose that the basket estimates the *average* response, and that this is the price of not having a pair-slope question. That is a hypothesis choice, not a power optimisation, and it belongs with the other decisions in section 10.

### 5.4 Time-varying loadings bias the slope, not just the noise

Under the two-factor structure with heterogeneous loadings, `B = lambda_bar * k` with `lambda_bar` the average risk loading. The regression is then

```
B_{t+1} = lambda_bar * k_{t+1} = theta * r_t + ...
```

so the estimated `theta` is an average of `lambda_bar_t * theta_k` over the sample, weighted by the regressor. If the average risk loading is correlated with the index return, which is plausible because risk betas rise in stress and stress coincides with large index moves, the estimated slope is a weighted average with weights correlated with the regressor. That is a bias, not an inefficiency, and no standard error fixes it.

The measurement that would bound it is a rolling estimate of the four legs' loadings on the risk factor over the training window, and a check of whether `lambda_bar` correlates with `r_idx`. Both are price data, both are descriptive, and neither touches the hypothesis. If the correlation is material, the honest response is to report the slope in two loading regimes as a descriptive split, not to fit weights.

### 5.5 Is the decomposition well defined? Yes, with one condition

The brief asks whether defining the factor as the equal-weighted average of the four legs creates a circular or mechanical relationship with the basket. The answer is no, and the derivation in 5.3 is why: the two linear combinations are `B = k` and `F = d`, and they are distinct objects that happen to be the structural factors. The relationship is exact rather than circular.

The condition is homogeneity of loadings. With unequal loadings, `F` becomes a weighted combination of `d` and `k` rather than `d` alone, and `B` becomes a weighted combination of `k` and `d` rather than `k` alone. Then the measured "dollar beta" of the basket is a statement about the loading structure, and it can be zero while the true dollar exposure is not. The check is external and cheap: compute the four legs' betas to an independent dollar index (DXY or a trade-weighted measure) and report them next to the internal decomposition. If the two agree, the decomposition is validated. If they disagree, the internal factor is a fitted object and should be labelled as one.

---

## 6. Timing and execution defects

### 6.1 The specification as it stands, and what is wrong with each line

| Item | Round two | Finding |
| --- | --- | --- |
| Signal | 16:00 New York, index cash close on day `t` | correct, and it is the only clock that matters for the regressor |
| Regressor | log return from the 16:00 close on `t-1` to the 16:00 close on `t` | correct for Tuesday to Friday; on **Monday** it spans the weekend gap, which the dependent variable does not contain (6.4) |
| Entry | 17:00 New York, day `t` | correct for the primary; the **15:00 shifted entry in R6 is before the signal** (2.6) |
| Exit | entry plus exactly 24 hours in UTC | correct and preferable to New York to New York; the exit hour moves on the two US transition days and so does the spread row (6.3) |
| Hold | 24 hours, homogeneous, Monday to Thursday | correct |
| Friday | excluded from the primary, estimated separately | correct on structure; the exclusion costs 43 per cent of the 80 per cent power requirement (3.1) |
| Quote tolerance | five minutes either side | under-specified: what happens if the first quote inside the tolerance is 4 minutes late and the market has moved (6.5) |
| Missing quote | dropped, counted and reported per pair | dropping is a selection on the calendar and the drops will cluster on holiday-adjacent days (6.6) |
| DST | New York anchor, London hour from the tz database, 170 mismatch days flagged | correct recommendation; the **170 days are all at a 4-hour offset**, not 120 at 4 and 50 at 6 (2.4) |
| Spread mapping | the T638 row for the actual London hour | correct; the 19:00 leg maps to 00:00 London on normal days, where the table may have no row (4.6) |
| Stop | none in the statistical test | correct, and the justification is the estimand (2.8) |

### 6.2 "Next 24 hours" versus "next session"

The two are used interchangeably in the documents and they are not the same thing. A session is a liquidity period; 24 hours is elapsed time. On a normal day the FX session runs continuously, so the two coincide closely enough. On the four days a year with a US daylight-saving transition they differ by an hour, on the days around holidays they differ by more, and on Friday they differ by a day and a half.

The estimand as written in the model line is a fixed 24-hour return, which is the coherent choice because it makes the dependent variable homogeneous in elapsed time. The prose should use "24 hours" everywhere and never "session", because "session" is the word that produced the Friday defect in the first place.

### 6.3 The exit on the two transition days

If the exit is `entry + 24h` in UTC and the entry is at 17:00 New York, then on the two days a year when the US clock changes between the entry and the exit, the exit lands at 16:00 or 18:00 New York. The document flags this. It does not say that the exit therefore lands on a different London hour, and hence a different spread row, and a different point in the FX liquidity cycle. Two days a year is too few to matter for the estimate and exactly the kind of thing that produces a spurious outlier. Flag them, report the primary both with and without them as a descriptive split, and do not make the exclusion a criterion.

There is a cleaner alternative the document does not consider: run the primary on `entry + 24h` in UTC and report the four transition days' contribution. That is what "flagged" should mean in practice.

### 6.4 Monday's regressor contains the weekend, Monday's dependent variable does not

**New. [W].**

For a Monday observation, `r_idx` runs from Friday 16:00 to Monday 16:00, which includes the weekend news gap and Monday's session. The dependent variable runs from Monday 17:00 to Tuesday 17:00, which contains neither the weekend gap nor the FX response to it, because that response happened at the Sunday or Monday open, before the entry.

So on Mondays a share of the regressor's variation has no counterpart in the dependent variable. If the weekend gap is a fraction `g` of the Monday index return's variance, the Monday slope is attenuated by roughly `(1-g)`, and with Mondays at a quarter of the sample the pooled slope is attenuated by about `1 - g/4`. For `g = 0.3` that is a 7.5 per cent attenuation of `theta`, which is small against the effect sizes at issue but is a bias in the conservative direction and is stated for free.

It also makes the regressor heteroskedastic by day of week: Monday's index return has roughly two to three times the variance of a Tuesday to Friday return, because it spans three calendar days. OLS is unbiased under that, and the HAC standard error handles the variance, but the *interpretation* of `theta` as "per unit index return" is unaffected while its precision is dominated by Mondays. Report the slope by day of week as a descriptive split. No criterion, no new parameter.

### 6.5 The five-minute tolerance

The rule is a five-minute window either side of the entry and exit timestamps. Two things are unspecified. Whether the *nearest* quote inside the window is used, or the first, or the mean, and whether the choice is allowed to depend on the quote's timestamp. And whether the tolerance is symmetric in a way that lets a Friday-excluded Monday entry use a quote from 17:04 while a Thursday entry uses 16:58, which would put a small, systematic, day-of-week-dependent error into the dependent variable.

The rule should be: the quote whose timestamp is closest to the target, ties broken by the earlier quote, and the absolute offset recorded on every observation and reported as a distribution. That is one extra column and it makes the tolerance auditable.

### 6.6 Dropped observations are a selection, not a nuisance

Holiday-adjacent sessions are where an index-to-FX transmission should be weakest, because the index itself is thin and the FX market is thin. Dropping them therefore drops the observations most likely to be uninformative, which is benign, but it also drops them non-randomly, which means the reported `theta` is conditional on "the quote existed", a condition that correlates with the state of the market. The document's "dropped, counted and reported per pair" is the minimum. It should also report the drop rate by month and by day of week, and it should state the drop rate at which the design would be considered not run. A pre-registered threshold on the drop rate is a deterministic count, not a parameter, and it is the kind of gate that can actually fire.

---

## 7. Essential measurements before registration

Four buckets, as the brief asks. Nothing here requires a strategy return, a backtest or a parameter choice. Items marked (cheap) are computable in hours from series the record already holds.

### 7.1 Essential for the coefficient to mean what it says

1. **The contemporaneous basket-on-index slope, `beta`**, on the same 24-hour windows, on the training window. (cheap)
2. **The index return's lag-1 autocorrelation, `rho_idx`**, on the training window. (cheap)
   Items 1 and 2 together give `theta_mech = beta * rho_idx`, the size of the confound in section 2.5. Without them, `theta` has no interpretation. These two are the highest-value measurements in the list and they are the two cheapest.
3. **The four legs' loadings on the dollar and risk factors**, to confirm that `B = k` and `F = d` hold to a usable approximation, and to size the residual dollar exposure. (cheap)
4. **Confirmation that `s_t` excludes `r_t` and that the 250-day median is trailing.** Not a measurement, a code check. It belongs first because if either is wrong the rest is worthless.

### 7.2 Essential for inference and power

5. **The basket's daily standard deviation `sigma_B`** on the training window. This converts every ratio into basis points and it is the single number that moves the headline requirement (3.7).
6. **The basket's return autocorrelation at lags 1 to 5, and the score `r_t * e_t` autocorrelation at the same lags.** The second is what the HAC estimator actually needs; the first is what the document uses.
7. **The index's daily standard deviation `sigma_idx`**, for the basis-point conversion.
8. **The four legs' correlation matrix and the ratio `sigma_d / sigma_k`.** This sets `sigma_B` from the structure and checks the two-factor approximation.
9. **The usable-quote count per pair per year**, and the drop rate by month.

### 7.3 Essential for the cost model to be valid

10. **The p75 and p90 fill-instant spread at 17:00 New York for all four pairs**, split by the two DST seasons. For AUDUSD and USDCHF this data does not exist in the record at any hour (F26), so this item is a data acquisition, not a computation, and it is the largest piece of work on the list.
11. **The 00:00 London row of the spread table**, for the 19:00 leg of R6, or a statement that R6's high-side leg is uncostable.
12. **The holiday calendar actually used**, and the count of trading days it implies, so that 2,514 and 2,011 can be checked rather than assumed.

### 7.4 Descriptive only

13. The SPX500 and NDX100 event overlap.
14. The Friday weekend-return variance ratio.
15. The 2 ATR20 stop distances, for the separate execution exercise.
16. The volatility-tercile slopes and the day-of-week slopes.
17. The rolling risk loadings and their correlation with the index return (5.4).

### 7.5 The contemporaneous slope: does it settle anything?

The document calls item 6 "the one number that can close the direction without a test". The brief asks whether that is true. The answer is: **not as statistical evidence, but yes as an arithmetic bound, and the document has the right instinct for the wrong reason.**

A contemporaneous slope measures same-day co-movement. Converting it into a statement about the next day's residual requires assumptions about how much of the repricing is delayed, how much is arbitraged, and how stable the ratio is. None of those is testable without the holdout, so a plausibility argument built on the ratio is a prior, not evidence, and the document is right to call it a plausibility argument.

But there are two uses that are pure algebra and that the document does not make.

**First, the confound.** `theta_mech = beta * rho_idx` is exact given the two inputs, and it is a floor on what any measured `theta` contains. That is not a plausibility argument; it is a decomposition. If `theta_mech` is a large share of the requirement, the design cannot distinguish transmission from a mechanical overlap no matter how large the sample.

**Second, the attenuation from the one-hour gap.** The gap removes the first hour of the response from the dependent variable. The size of that removal is the basket's response between 16:00 and 17:00 New York, which is a separate measurement from the 24-hour contemporaneous beta. If that first hour carries most of the response, the estimand is "the residue after the first hour", which may be small by construction. That measurement is cheap and it is missing from the list.

**The "quarter" heuristic, derived.** The document says that if the required next-day residual exceeds about a quarter of the same-day response, the hypothesis is not credible. That can be turned into arithmetic. The required `theta` at 80 per cent power is `k * sigma_B / sigma_idx`, so the required fraction of the contemporaneous response is

```
fraction = k * sigma_B / (sigma_idx * beta)
```

With `k = 0.1147`, `sigma_B = 40 bp`, `sigma_idx = 1.1 per cent` and `beta = 0.15`, that is **28 per cent**. At 50 per cent power it is 23 per cent. At `beta = 0.30` it is 14 per cent; at `beta = 0.10` it is 42 per cent. So the "about a quarter" heuristic is exactly right for a beta near 0.15 and a basket volatility near 40 bp, and it moves by a factor of three across the plausible range of beta. It is a useful way to state the hurdle and it is not evidence about whether the hurdle is cleared.

---

## 8. Sequencing: the cable `prior_R` retest against this direction

The brief asks for a comparison on five axes and warns against both defaults, the newer and the smaller. Here is the comparison.

| Axis | Cable `prior_R` retest | Cross-market transmission |
| --- | --- | --- |
| **Existing evidence** | The highest return-to-drawdown this programme has measured, 17.3, on a series that carried look-ahead, with 24 rows withdrawn (T575, T576-T599). No valid test exists in either direction. The status is unknown, not dead. | No row in 759 conditions an FX position on a non-FX price, so nothing tests it. The nearest analogue, T542, is the record's classic false positive: the index overnight effect is a subset of the equity risk premium and the market-neutral version nets negative before two round turns. |
| **Unresolved data defects** | One: rebuild `prior_R` point-in-time from the patched M1 panel. Bounded, known, and the panel is already patched. | Several: no spread data for two of four pairs at any hour, a spread table indexed by London hour with an unverified 00:00 row, an index panel whose clock handling is known but whose holiday calendar is not stated, and a dependent variable with a mechanical overlap nobody has quantified. |
| **Scope of the work** | One series, one frozen cut at 0.9074, four checks that already exist. | New panel assembly, a new cost table for four pairs of which two have no data, a new model, six criteria, and a measurement list of seventeen items before registration. |
| **Expected information** | Resolves whether the record's best result is real. A fail is clean and closes the item. A pass is informative but not decisive (below). | Resolves whether a mechanism exists, at 50 to 80 per cent power for an effect nobody has measured, with a confound that could be a quarter to a half of the requirement. A null result would be ambiguous between "no transmission" and "no power". |
| **Risk of another misleading result** | Moderate, and asymmetric (below). | High, and symmetric: the record's dominant failure mode is a holdout result that reverses in training (T722), and the second is beta in disguise (T542). Both are live here. |

**The asymmetry the round-one and round-two documents both miss.** The cut at 0.9074 was frozen on the look-ahead series. If it was chosen by looking at the outcome on that series, and the record does not say otherwise, then the retest is a re-use of a selected parameter on a corrected series. In that case a **fail** is clean evidence that the gate does not work, and a **pass** is not clean evidence that it does, because the parameter was selected on contaminated data. That does not overturn the recommendation, and it strengthens the case for running the retest, because a fail is the more likely and the more informative outcome. It does mean the user should not expect a pass to be the end of the matter, and the pre-registration for the retest should state the cut's provenance. If the cut was fixed by a rule that did not use the outcome, that should be stated, and the asymmetry disappears. **[S]**

**My recommendation, unchanged and for a slightly different reason than round two gives.** The cable retest first. Not because it is smaller, and not because the gate is likely to survive, but because it has a defined object, a bounded defect, and an informative fail. The cross-market direction has none of those until items 1, 2, 5 and 10 of the measurement list exist.

**But there is a cheaper step than either.** Items 1, 2, 3 and 5 of section 7.1 and 7.2 are training-window computations on series the record already holds. They take hours, they touch no holdout, they involve no strategy return, and between them they settle the size of the confound and the size of the requirement. If `theta_mech` comes back at a third of the requirement, the direction closes without a test. If `sigma_B` comes back near 25 bp, the requirement drops to about 2.9 bp and the design looks materially better than either audit has said. Either answer is worth more than a fourth audit, and both are cheaper than the cable retest.

The order I would put to the user: measurements 1, 2, 3 and 5, then the cable retest, then decide about this direction.

---

## 9. Minimal corrected specification

The brief allows this only if the existing design can be repaired without searching and without changing the hypothesis. It can, in the sense that every change below is either a correction of an error or a disclosure. Two of them, marked as such, are hypothesis changes that need the user's word.

### 9.1 The model

```
B(t+1) = a + theta*r_idx(t) + c*B(t) + d*v_B(t) + e(t)
```

| Symbol | Definition | Change from round two |
| --- | --- | --- |
| `B(t+1)` | equal-weighted, sign-corrected basket log return, 17:00 New York on `t` to the same instant plus 24 hours in UTC | none |
| `r_idx(t)` | index log return, 16:00 New York on `t-1` to 16:00 New York on `t` | none; disclose that Monday spans the weekend gap (6.4) |
| `B(t)` | the basket's own return over the 24 hours ending at the entry timestamp, 17:00 `t-1` to 17:00 `t` | **state the window**; it overlaps the regressor for 23 of 24 hours, which is a conditioning choice, not a neutral control (F13) |
| `v_B(t)` | log of trailing 20-day realised basket volatility divided by its **trailing** 250-day median | **"trailing" added** (F20); note that `v_B = 0` at the median by construction, so `theta` is the slope at median basket volatility |
| `theta` | the tested parameter, basket return per unit index log return | none |
| Sample | Monday to Thursday entries, 2,011 days | none |
| Inference | Newey-West with the plug-in lag (7 at this `n`), reporting the minimum t over lags 5, 10 and 20; month-block bootstrap of 2,000 replications as a diagnostic | **lag rule stated** (3.4); the bootstrap relabelled as a check on the estimator (3.6) |
| Bar | one-sided t on `theta` at 4.3 | none |
| Reported alongside | `theta_mech = beta_hat * rho_hat`, and `theta_hat - theta_mech` | **new, and required** (2.5) |
| Standardisation | any `s_t` used in a descriptive model is built from the 20 returns ending at `t-1` | **corrected** (2.2) |

### 9.2 The criteria, minimally repaired

| # | Rule | Change |
| --- | --- | --- |
| R1 | one-sided t on `theta` at 4.3, HAC with the pre-declared lag rule | lag rule added; drop rate reported by month and day of week (6.6) |
| R2 | `theta < 0` in the training window | keep; state both rates, 0.15 per cent at the bar and 6.9 per cent at half the bar (3.5) |
| R3 | the basket's implied gross edge against the basket's own round turn | **demote to descriptive** until the AUDUSD and USDCHF spreads exist (4.3) |
| R4 | the lag-1 slope at least as large as the current slope | **demote to descriptive**, with `theta_mech` carrying the mechanical control; if kept formal, restate as "reject unless the decay is significant at a pre-declared level" and disclose the 8 to 13 per cent false-rejection cost (4.4) |
| R5 | correlation with a banked leg at 0.3 | **replace** with the incremental `R^2` of the basket on the banked book, descriptive (4.5) |
| R6 | opposite sign at 15:00 and 19:00 | **redefine** the 15:00 leg as a true negative lag (signal from the 16:00 close of `t-1`); state a level rather than a sign comparison; report whether the 00:00 London spread row exists (4.6) |

### 9.3 What is a hypothesis change and needs the user's word

Two, and they are the reason this cannot be signed off as a pure correction.

1. **The estimand's name.** Under the two-factor structure the basket is the risk factor, so the hypothesis being tested is "the risk-appetite factor responds to the previous session's index return". That is narrower than "cross-market transmission". Naming it correctly changes what the user is approving, and it changes what a null result means: it would not rule out dollar-direction transmission. Renaming is a correction of description, but the change in scope is real and it is his to accept.
2. **Whether the tested parameter is `theta` or `theta - theta_mech`.** The first tests "whatever predicts the basket", the second tests "transmission net of the mechanical overlap". They are different hypotheses and the second is the one the proposal's mechanism implies. The audit can require the decomposition to be reported; it cannot choose which one carries the 4.3.

### 9.4 What this specification can and cannot deliver

It can deliver a clean test of a well-defined parameter, with a stated power curve, a stated confound, a homogeneous dependent variable, a cost model that is honest about its two missing series, and a criteria set in which each member can fire.

It cannot deliver a decisive answer if the effect is below about 2.5 bp per standard deviation of the index move, and it cannot distinguish transmission from a persistent common factor if `beta * rho_idx` turns out to be a large share of `theta`. Those are properties of the design and the data, not of the wording, and no further audit will change them.

---

## 10. Decisions that require the user's approval

I am not making any of these. The first two change the parameter that carries the 4.3.

1. **Which hypothesis is primary.** Linear in the move (recommended, on mechanism grounds: information is measured in price units), volatility-normalised (a claim about behaviour under uncertainty), or threshold (forced repositioning). The threshold version cannot reach the bar in any scenario, so choosing it means accepting that the answer will be a power failure.
2. **Whether the tested parameter is `theta` or `theta - theta_mech`.** The decomposition will be reported either way. Which one carries the 4.3 is a choice about what "transmission" means.
3. **The notional convention.** Equal lots, equal base-currency notional, or equal USD notional. The log-return estimand is unaffected; the execution exercise is not.
4. **The Friday convention.** Exclude from the primary and report separately (recommended on homogeneity grounds), or include with its own interacted coefficient. The exclusion costs 43 per cent of the 80 per cent power requirement, which is the price of homogeneity and should be accepted knowingly.
5. **The exit convention.** 24 hours in UTC (recommended) or 17:00 to 17:00 New York. They differ on two days a year and the UTC one is the one that makes the dependent variable homogeneous.
6. **Whether a volatility interaction enters the primary.** If it does, `k0` must be the training-window mean of `1/s_t`, and `theta` becomes "transmission at reference volatility", which is a different estimand from the average slope.
7. **Whether R4, R5 and R6 are formal or descriptive.** My recommendation: R4 with a stated level or descriptive, R5 descriptive, R6 redefined and formal. The document's current set has one criterion that fires half the time against its own target and one that fires mechanically.
8. **Whether the seventeen measurements may be run, and in what order.** Items 1, 2, 3, 4, 5 and 6 need only the training window, involve no strategy return and no holdout, and are the cheapest informative step available. Item 10 is a data acquisition and is the largest.
9. **Sequencing.** Measurements 1, 2, 3 and 5, then the cable `prior_R` retest, then a decision on this direction. Or the retest first, if he prefers a single clean item before any measurement work.
10. **Whether the estimand is renamed to the risk-factor transmission, and whether a null result is to be reported as a null for that narrower claim.** This is the scope decision that a null result will force anyway, and it is better taken now.

---

## Appendix A. Arithmetic recomputed here

Every figure below was computed from the calendar or from the document's own definitions. None was taken from a price series.

| Quantity | Value | Method |
| --- | --- | --- |
| Weekdays 2016 to 2025 | 2,609 | calendar |
| Monday to Thursday weekdays | 2,087 | calendar |
| Friday weekdays | 522 | calendar |
| Trading days implied by 2,514 | 95 holidays in 10 years | 2,609 minus 2,514 |
| Monday to Thursday trading days | 2,011 | 2,514 minus 503, consistent with a proportional holiday split |
| DST mismatch weekdays, spring window | 120 | tz rules, 2016 to 2025 |
| DST mismatch weekdays, autumn window | 50 | tz rules, 2016 to 2025 |
| Total, all at a 4-hour offset | 170 | 6.52 per cent of 2,609; 6.76 per cent of 2,514 |
| Weekdays at a 6-hour offset | **0** | the intersection is empty since 2007 |
| Training weekdays, 2010-11-15 to 2015-12-31 | 1,339 | calendar |
| Training Monday to Thursday | 1,072 | calendar |
| Training after the `phi = 0.10` adjustment | 877 | 1,072 / 1.222 |
| Training t at `k = 0.10` | 2.96 | `0.10 * sqrt(877)` |
| `P(theta_train < 0)` at the bar | 0.15 per cent | `Phi(-2.96)` |
| `P(theta_train < 0)` at half the bar | 6.9 per cent | `Phi(-1.48)` |
| `(4.3/k)^2` at `k = 0.10` | 1,849 | exact |
| `(4.3/k)^2` at `k = 0.136` | 1,000 | exact |
| Power multiplier at 80 per cent | 1.43 | `((4.3+0.8416)/4.3)^2` |
| Power multiplier at 90 per cent | 1.68 | `((4.3+1.2816)/4.3)^2` |
| Power at `n = 2,011`, `k = 0.096` | 0.502 | `Phi(0.096*44.84 - 4.3)` |
| `k` for 80 per cent power at `n = 2,011` | 0.1147 | `5.1416 / 44.84` |
| Required effect at 80 per cent, `sigma_B = 40 bp` | 4.6 bp | `0.1147 * 40` |
| Required effect at 80 per cent, `sigma_B = 25 bp` | 2.9 bp | `0.1147 * 25` |
| `sigma_B / sigma_leg` at `sigma_d = 2*sigma_k` | 0.45 | `1/sqrt(5)` |
| `sigma_B / sigma_leg` at `sigma_d = sigma_k` | 0.71 | `1/sqrt(2)` |
| Component-basket correlation at `rho_bar = 0` | 0.50 | `sqrt(1/4)` |
| Component-basket correlation at `rho_bar = 0.2` | 0.63 | `sqrt(1.6)/2` |
| R4 false rejection at the bar, `rho_x = 0` | 0.12 per cent | `Phi(-4.3/sqrt(2))` |
| R4 fire rate against a common trend | 0.50 | symmetry |
| Required fraction of the contemporaneous response, `beta = 0.15`, `sigma_B = 40 bp` | 28 per cent | `k*sigma_B/(sigma_idx*beta)` |
| `theta_mech` at `beta = 0.15`, `rho_idx = 0.05` | 0.8 bp | `0.15*0.05*0.011*10^4` |
| `theta_mech` at `beta = 0.20`, `rho_idx = 0.10` | 2.2 bp | same |

## Appendix B. Boundaries and what I did not do

No panel was opened. No price series was loaded, inspected or summarised. No backtest was run. No threshold, hour, pair, sign, stop, exit, coefficient or specification was tested against returns. Nothing was pre-registered. The bar of 4.3 was not moved, reinterpreted or replaced, and nothing in this document recommends moving it. No new signal, no alternative model, no rescue.

The only inputs were the three documents, the brief, and the calendar. Every number in Appendix A is reproducible from those in a few lines of arithmetic, and the reader should reproduce them rather than trust them, which is the point of an audit.

Where I could not settle something I have said so and marked it conditional. The list is short and it is the same list every round has produced: the correlations, the volatilities, the betas, the spreads, and the effect. Two rounds of audit have removed errors. Neither has added a measurement, and no further round will.

## Appendix C. What would change this verdict

For the record, and so the user can see what a fourth round would be worth.

- **Approve** if measurements 1, 2 and 5 return `theta_mech` below about 10 per cent of the requirement, `sigma_B` near 25 to 30 bp, and a contemporaneous beta above about 0.12. Then the design is a 2.5 to 3 bp test with a small confound, and the specification in 9.1 is worth running.
- **Abandon** if `theta_mech` comes back above about 40 per cent of the requirement, or if `beta * rho_idx` cannot be separated from the holdout slope by any of the diagnostics in this document. Then the design cannot answer its own question at any sample size.
- **Revise again** if the measurements land in between, which on the current evidence is the most likely outcome, and in that case the revision is the one in section 9, not another audit.
