# Within the 0.75% ceiling: what can and cannot be bought

8 December 2026. Items 2, 3 and 4 of the brief. Item 1, the independent reproduction, is
answered first because it outranks the optimisation work and because it changes the baseline
everything else stands on. **Every probability here is provisional until the audit's phase
reconciliation is settled**, and the two harnesses currently bracket the answer rather than
agreeing on it.

---

## 1. Three things to reconcile, answered first

### 1.1 The threshold does reproduce the book. It is the same book, compared over different windows.

**How prior-day range is normalised in my harness, exactly.** For each pair and each calendar
date:

    prior_R(day) = (prior day's high - prior day's low) / prior day's ATR20

- Bars are Yahoo daily FX bars for GBPUSD and GBPJPY, each covering 00:00-24:00 UTC of its date.
- ATR20 is the **simple mean of true range over the 20 bars ending on the prior day**, with
  true range = max(H-L, |H-Cprev|, |L-Cprev|). No Wilder smoothing.
- The last bar that closed strictly before the trade date is used, so the value is known when
  the London range opens.
- The cut of 0.9074 is the **60th percentile** of the pooled 2005-2014 distribution (the
  report's own boundary table gives q60 = 0.9075, hence the 0.9074 cut). It keeps the top two
  of five quintiles, which is 40% of pair-days, not 40% excluded.

**The distribution on that scale**, over the 10,375 pair-days that produced a trade,
2005-2025: mean 0.8435, sd 0.4142, p25 0.5814, p50 0.7704, p60 0.8582, p75 1.0204,
p90 1.3240. In the calibration window 2005-2014: mean 0.8851, sd 0.4525, p60 0.9068.

**Counts and daily standard deviation at the cut, by sample:**

| sample | trades | trades per calendar year | days | daily sd (R) | daily mean (R) | daily Sharpe |
|---|---|---|---|---|---|---|
| 2005-2025 | 3,596 | 171.2 | 5,478 | 1.7366 | 0.2704 | 2.47 |
| 2005-2024 | 3,596 | 179.8 | 5,217 | 1.7784 | 0.2840 | 2.53 |
| 2015-2024 | 1,519 | 151.9 | 2,609 | 1.7860 | 0.2904 | 2.58 |
| 2005-2014 | 2,077 | 207.7 | 2,608 | 1.7712 | 0.2775 | 2.49 |

**Sizing basis, stated explicitly.** The 0.75% ceiling is divided by that window's own daily
standard deviation, computed over every trading day in the window including the days the book
did not trade: 1.7366R for 2005-2025, a cap of **0.4319% of equity per R**; 1.7784R for
2005-2024 (0.4217%); 1.7860R for 2015-2024 (0.4199%); 1.7712R for 2005-2014 (0.4234%). On that
basis the 60-day pass probability is 7.6% [4.0, 11.5] on 2005-2025, 7.6% [4.2, 11.7] on
2005-2024, 8.5% [4.2, 12.7] on 2015-2024 and 6.8% [1.7, 13.3] on 2005-2014. Variant rows are
sized on the variant's own daily sd over 2005-2025, so each variant carries 0.75% per sd of its
own series: a variant that reshapes the return distribution changes its size as well as its
edge, which is deliberate, and it is why the pass probability is the comparable number across
variants and the R-denominated ones are not.

**The reconciliation.** The auditor's figure of 180 trades a year with daily sd 1.778 on
2005-2024 is my 179.8 a year with sd **1.7784**. That is the same book at the same cut, to
four decimals on the standard deviation and to one trade a year on the count. The "152 trades
a year with sd 1.690" it was comparing against is my **2015-2024** annualisation of the trade
count: 1,519 trades over ten calendar years is 151.9. The 1.690 was an earlier build's daily sd
for that sample and is not a current figure anywhere: the same 2015-2024 book on this build has
a daily sd of **1.7860R** over 2,609 days, and the full 2005-2025 book has **1.7366R** over
5,478 days. Every probability in this document divides 0.75% by one of those, never by 1.690.

The inference that "a cut nearer 0.95 reproduces yours" follows from that window mismatch. On
my scale a cut at 0.95 gives 151.1 trades a year and sd 1.650, which is close to the 2015-2024
annualisation of the 0.9074 book, so the two numbers coincide for a reason that has nothing to
do with the threshold.

| cut on my scale | trades | per year | daily sd (R) | Sharpe |
|---|---|---|---|---|
| 0.9074 | 3,596 | 171.2 | 1.7366 | 2.47 |
| 0.9500 | 3,174 | 151.1 | 1.6502 | 2.40 |
| 1.0000 | 2,749 | 130.9 | 1.5793 | 2.41 |

**Which book produced the 11.6%:** this one. The 11.6% series is the 0.9074 cut on 2005-2025,
3,596 trades, 5,478 trading days, daily sd 1.7366R, and my harness reproduces 11.6% exactly
when it is run on that series under the old phase convention. No optimisation in this document
was measured on any other book.

What I cannot rule out from here is a genuine scale difference in the *auditor's* own
normalisation, because I do not have its formula. If its R is a different quantity, the numbers
above are what mine produces and the fix is to state both definitions side by side rather than
to move the cut.

### 1.2 The worst-day figure was the wrong book. Corrected.

The filtered book's worst day is **-4.023R on 15 July 2014**, which is **2.32 sigma** on the
2005-2025 sd of 1.7366R (2.25 on the 2015-2024 sd of 1.7860R) and **1.74% of equity** at 0.75% per
sd. Both trades that day sat in the Extreme prior-range bucket (GBPJPY 1.35, GBPUSD 1.79),
which is the uncomfortable part: the worst day comes from the bucket the book deliberately
overweights.

The -5.625R day on 5 August 2014 belongs to the **unfiltered** book. On that date GBPJPY traded
with prior_R 0.835 and GBPUSD with 0.586, both below the cut, so the filtered book did not trade
at all. The record has been corrected in place.

### 1.3 The start count, confirmed and corrected

| basis | calendar days | monthly starts | every-day starts |
|---|---|---|---|
| 2005-2025 (my series, includes 2025) | 5,478 | 250 | 5,435 |
| 2005-2024 (the auditor's basis) | 5,217 | 238 | 5,174 |
| 2015-2024 | 2,609 | 118 | 2,566 |

So: 2025 **is** in my 250, contributing 10 starts, all of which pass 0%. The record's "251" was
one too many and is corrected to 250. On the auditor's basis I get 238 against its 239; the
difference is the calendar edge, not the data.

**And the level, on one basis.** Monthly starts throughout, firm's fresh-account structure,
0.75% per sd:

| harness | sample | starts | pass within 60 days | 95% interval |
|---|---|---|---|---|
| old convention (single floor, cumulative Phase 2 target) | 2005-2025 | 250 | 11.6% | [7.6, 15.9] |
| this harness, firm's structure | 2005-2025 | 250 | 7.6% | [4.0, 11.5] |
| this harness, firm's structure | 2005-2024 | 238 | 7.6% | - |
| independent rebuild, firm's structure | 2005-2024 | 239 | 9.6% | [5.8, 13.4] |

The defensible statement is that this book passes **about 8%** of 60-day windows at the
ceiling, bracketed at 7.6% to 9.6% by two harnesses on the same trade list. The 11.6% is
exactly the old single-floor convention and is superseded. The auditor's point about the
recent-regime match also stands and is visible in my own period split: 2005-2014 6.7%,
2015-2019 11.7%, 2020-2024 6.7%, 2025 0.0% (start cohorts inside the 2005-2025 run, all sized
on the same 1.7366R; the standalone 2005-2014 window, sized on its own 1.7712R, gives 6.8%). There is no twenty-year average that is also a
recent-regime number.

---

## 2. Why the objective is hard, in one number

At the ceiling, with no time limit, the same book passes **100%** of the 250 starts within 504
business days, at a **median of 111 business days**, about five months.

The window is 43 business days. Phase 1 alone takes a median 33 of them, which leaves Phase 2
about ten days to make 5% against a requirement of 0.45% a day at this size. P(pass Phase 1) is
about a third and P(pass Phase 2 given Phase 1) is about a quarter, and their product is the
whole number.

The clock is the binding constraint. Any change that does not raise the book's drift per unit
of risk cannot move the probability, because the probability is the chance of covering 13.4%
inside 39% of the time the book actually needs.

---

## 3. The ranked list, classified

All rows: monthly starts, 2005-2025, firm's structure, 0.75% per sd, 43 business days, his real
cost. Baseline **7.6% [4.0, 11.5]**, daily Sharpe 2.472.

### 3.1 The challenge configuration: +8.0 points, proven by existing data

| configuration | targets | static floor | daily limit | pass within 60 days | 95% CI |
|---|---|---|---|---|---|
| 2 Step Standard (current) | 8% then 5% | 10% per account | 3% | 7.6% | [4.0, 11.5] |
| 1 Step Flex | 12% | 12% | 2% or 3% | 15.6% | [10.9, 19.8] |
| 2 Step Flex | 10% then 8% | 12% per account | 4% | 1.6% | [0.0, 3.6] |

All three read from the firm's own help pages on 8 December 2026. The 1 Step Flex doubles the
probability because it is one hurdle of 12% against a 12% floor instead of two hurdles inside
the same 43 days, where the second gets only what the first leaves. On it, 84.4% of starts are
still open at day 60, nothing breaches, and the deepest account drawdown is -8.54% against a
12% floor.

This is arithmetic about the product, not a claim about the market, which is why it is in the
proven bucket. What keeps it from being my recommendation: it changes the product, the Flex
fees are unverified here (the Standard's are $39 at $5,000 and $72 at $10,000, from the live
checkout), and the reward terms differ. The 2 Step Flex is strictly worse for this book and
should not be bought.

### 3.2 Allocation between the two pairs: no headroom, proven by existing data

| allocation | daily Sharpe |
|---|---|
| GBPJPY only | 1.841 |
| GBPUSD only | 1.995 |
| equal 1R per trade (current) | 2.472 |
| full-sample optimum (GBPUSD 51%) | 2.472 |
| inverse-volatility, calibrated 2005-2014 | 2.465 |
| tangency weights, calibrated 2005-2014 | 2.461 |

At the ceiling: inverse-vol 8.0% [4.4, 11.9], tangency 7.6% [4.0, 11.9], both indistinguishable
from the baseline. The current allocation **is** the optimum to three decimals. The per-period
optima wander (GBPUSD share 0.57 development, 0.51 validation, 0.36 frozen) with no stable sign.

### 3.3 Simultaneous positions: no effect worth taking, proven by existing data

Both pairs trade on 1,073 of 2,502 trading days, 43%.

| rule | pass | 95% CI | daily Sharpe | worst day |
|---|---|---|---|---|
| both at 1R when both open (current) | 7.6% | [4.0, 11.5] | 2.472 | -1.74% |
| half each when both pairs trade | 8.8% | [5.2, 12.3] | 2.348 | -2.03% |
| half each when both trade the same direction | 8.8% | [4.9, 12.4] | 2.320 | -2.00% |

The +1.2 points is inside the interval, the Sharpe falls by 0.12 to 0.15, and the worst day
gets 0.3 points worse. That is the signature of noise on a metric that depends on path shape,
not of an improvement, and I would not adopt a rule on it. I did not test "first signal only",
because dropping the second trade changes which trades the book takes.

### 3.4 Daily risk normalisation: nothing better, proven by existing data

| normalisation | pass | 95% CI | daily Sharpe | verdict |
|---|---|---|---|---|
| constant 1R per trade (current) | 7.6% | [4.0, 11.5] | 2.472 | baseline |
| size proportional to prior-day range^0.5 | 9.2% | [5.2, 12.7] | 2.476 | best of the set, not robust |
| double size in the Extreme bucket | 8.0% | [4.1, 11.6] | 2.413 | worse |
| trailing 20-day vol target, capped at the ceiling | 2.8% | [0.4, 5.7] | 2.472 | clearly worse |
| buffer sizing, exponent 0.25 to 1.0 | 7.2% each | [3.6, 10.8] | 2.472 | worse, monotone |

**Volatility targeting is a trap under a hard ceiling.** A trailing-vol overlay can only
de-lever here, since sizing up in quiet periods would breach the ceiling. Sharpe is unchanged,
the drift over a fixed window falls, and the pass probability drops from 7.6% to 2.8%.

**Buffer sizing is rejected.** It is at or below baseline at every exponent, and the mechanism
is structural rather than statistical: at 0.75% per sd this book never breaches (0.00% daily,
0.00% static across 250 starts and 10,750 account-days), so there is no death to avoid, and
sizing down when behind only reduces the chance of covering the target before the window shuts.
It buys survival that is already free and pays in the only currency that matters. The earlier
13.5% to 24.6% result was measured at 1R of 1.07% to 2.07% of equity, 2.5 to 4.8 times the
ceiling, on the unfiltered series, at a 10% death budget. Re-solved inside the ceiling on the
filtered book it does not survive, as he instructed.

**Sizing by prior-day range is the only variant that raised both Sharpe and pass, and the
period split kills it:** development 9.2%, validation 13.3%, frozen 6.7%. It is a fit to the
development period and is recorded as hypothetical.

### 3.5 Execution and costs: small, real, and mostly a downside risk

| change | pass | 95% CI | daily Sharpe |
|---|---|---|---|
| baseline, $5 per lot round turn | 7.6% | [4.0, 11.5] | 2.472 |
| commission at $3.5 per lot | 7.6% | [4.0, 11.5] | 2.498 |
| 0.5bp of stop-entry slippage | 7.2% | [3.6, 10.8] | 2.364 |
| 1.0bp of stop-entry slippage | 7.2% | [3.6, 10.8] | 2.256 |

The commission saving is 0.12bp a round turn, 0.0045R a trade against an average risk of
26.9bp, and it moves the probability by nothing measurable. The slippage rows are the useful
information: nobody has measured this book's live slippage, and the estimate carries an
execution assumption that has never been checked against fills.

### 3.6 Filter implementation: no material gain

- 218 of 3,596 trades (6.1%) sit within 0.01 of the 0.9074 boundary. Moving the cut that far
  changes the count by about 200 and the Sharpe from 2.472 to 2.441 or 2.447. Noise, and the
  cut is frozen.
- The regime variable comes from Yahoo daily bars. Rebuilt from minute data, Yahoo's range runs
  about 2bp narrow on a 66bp median day (high -0.5bp, low +1.6bp, correlation 0.998), roughly a
  3% error in the ratio against a boundary band 1.1% wide. It can reassign a few per cent of
  trades at the margin and cannot move the Sharpe beyond the threshold test above.
- 2023 contributes 145 trades of 3,596 because the source is 55% complete that year. Recovering
  them is a data fix, not an implementation gain.

---

## 4. Performance across starting months

| start month | 2 Step Standard | 1 Step Flex |
|---|---|---|
| January | 0.0% | 4.8% |
| February | 0.0% | 4.8% |
| March | 0.0% | 4.8% |
| April | 9.5% | 19.0% |
| May | 9.5% | 14.3% |
| June | 14.3% | 28.6% |
| July | 14.3% | 33.3% |
| August | 23.8% | 38.1% |
| September | 19.0% | 38.1% |
| October | 0.0% | 0.0% |
| November | 0.0% | 0.0% |
| December | 0.0% | 0.0% |

This is not a reason to start in August. It is why the interval is seven points wide and it is
the honest shape of the answer: a single attempt is much closer to a coin weighted by the month
than to an 8% chance.

---

## 5. Limits

- **Provisional.** Two harnesses on the same trade list give 7.6% and 9.6% on the firm's
  structure. The gap is in the phase and sizing conventions, not the trade list, and the audit
  settles it.
- **250 monthly starts.** The differences between the improvements here are 0.4 to 1.6 points
  on a metric whose interval is 3.7 points wide. That is the finding, not a gap in the work.
- **The pass probability is sensitive to the sd estimate** the ceiling is applied to: 1.7366R
  over 2005-2025 gives 7.6%, and the 1.7784R of 2005-2024 also gives 7.6%, but the same harness
  on every-day starts gives 8.6%. A 2% change in the estimated sd moves the level by about a
  point, which is larger than most of the "improvements" above.
- **2025 contributes nothing.** Ten starts, all 0%.
- **Allocation and threshold results are in-sample** on the full series and on each sub-period;
  the sub-period optima disagree, which is why the conclusion is "no stable tilt".
- **Overlap is counted by day, not by the minute**, because the trade list stores no exit times.
- **Execution is assumed, not measured.**

---

## 6. Proposed implementation plan, for approval

Nothing here is executed and nothing changes an account or a risk setting.

1. **Keep the ceiling at 0.75% per sd.** Nothing in this analysis argues for more risk.
2. **Do not adopt buffer sizing, volatility targeting, pair reweighting, concurrency capping
   or prior-range sizing.** Each is measured above and each is neutral or negative under the
   ceiling. Item 3 closes as rejected.
3. **Decide the configuration.** On this book at this ceiling the 1 Step Flex geometry is worth
   about eight points against the Standard, and the 2 Step Flex is worse than both. I can price
   the Flex fees and reward terms before anything is purchased.
4. **Decide the clock.** With no time limit the same book funds at a median of about 111
   business days. The 60-day goal costs roughly 92% of the attempts. That is a decision about
   the objective, not the strategy.
5. **Measure execution on the first live attempt** at the smallest size the firm offers, because
   half a basis point of stop-entry slippage is worth more than every sizing lever in this
   document.

---

## 7. The bottom line

On the Standard 2-Step at 0.75% per sd, with the firm's own phase structure, the book passes
**7.6%** of 60-day windows (95% CI 4.0 to 11.5), or 9.6% in the independent rebuild on
2005-2024. **No legitimate improvement in items 2, 3 or 4 moves that beyond noise.** Buffer
sizing is rejected under the ceiling. Volatility targeting is rejected outright. Pair
allocation has no headroom because the book already sits at its own optimum. The commission
tier is real and worth nothing measurable.

The one material difference is the challenge geometry: the 1 Step Flex configuration is worth
about eight points on the same book at the same risk. That is a product decision, not an
improvement in the strategy.

The constraint is the clock. The book needs a median 111 business days and the objective gives
it 43.
