# Round 3: the seven checks, in USD, at $5,000

Audit of the filtered ORB book (prior-day range regime, GBPUSD + GBPJPY) against FundingPips
2-Step Standard, 3% daily-loss configuration, $5,000 account, $32 fee.

Every number below is from `sim_lib.py` plus the `c*.py` scripts in the bundle. All of them read
the same 1,519 filtered trades and the same 2,609-day calendar.

---

## Answers, in his order

1. **USD mechanics.** At 0.75%/sd on $5,000: 1 sd of the daily series is $37.50, 1R is $21.00,
   two simultaneous stop-outs cost $41.99 (0.84% of balance). The daily limit needs a -7.14R day
   to breach. The one scenario that does breach is a same-day gap through the stop on both pairs:
   $138.93 (2.78%) at 0.75, $148.20 (2.96%) at 0.80, $157.46 (3.15%) at 0.85. Full table below.
2. **Both phases?** Yes. The 23.7% figure is Phase 1 (8%) then a reset to zero then Phase 2 (5%)
   then funded. It was never Phase 1 only, and it never assumed a carried-over balance. That
   number was, however, 60 **trading** days, not 60 calendar days.
3. **The 60-day grid.** 0.75/0.80/0.85 at base, half and quarter edge, for both horizons. At 60
   calendar days (43 trading) 0.75 gives 8.0%, at 60 trading days 18.2%. Table in section 3.
4. **Violation probability.** Zero breaches in 2,566 overlapping windows and in 4,000 bootstrap
   paths at every size tested, but the honest 95% upper bound is 5% at a 43-day horizon and 7% at
   60 days once the dependence is accounted for. The historical path touched 46% of the daily
   budget at 0.75. Section 4.
5. **Fees at $32.** $390 per funded account if he abandons accounts at 60 calendar days, $182 at
   60 trading days, $32 if he keeps the account alive. Retries do not exist in the way he thinks:
   within the deadline the account almost never breaches, it times out. Section 5.
6. **Rolling-start limits.** 2,566 start dates are worth about 60 independent trials at 43 days
   and 43 at 60 days. The 8.5% figure has a real interval of 3.6-18.1%, not 7.4-9.5%. Section 6.
7. **Decay.** No decay. The effect is stable and mildly improving: +0.011R of spread per year
   (SE 0.0066), half-decade spreads 0.484 / 0.470 / 0.552 / 0.670, and a strict out-of-sample
   refit is positive in all 13 years tested. Section 7.

---

## 1. The account in dollars

The model: size is a fixed fraction of the balance per 1 standard deviation of the daily P&L
series. The filtered book's daily series over 2015-2024 has sd 1.786R and mean +0.290R, so 1R is
0.75/1.786 = 0.42% of the account at the 0.75 setting. This is fixed-fractional, so the dollar
and percentage views are the same thing scaled.

| size %/sd | daily sd | 1R | 2 normal stops | % of balance | 2 gap stops at the worst observed -3.308R each | % of balance | day that breaches 3% | worst actual day | % of daily limit |
|---|---|---|---|---|---|---|---|---|---|
| 0.75 | $37.50 | $21.00 | $41.99 | 0.84% | **$138.93** | **2.78%** | -7.14R | -$69.47 | 46% |
| 0.80 | $40.00 | $22.40 | $44.79 | 0.90% | **$148.20** | **2.96%** | -6.70R | -$74.10 | 49% |
| 0.85 | $42.50 | $23.80 | $47.59 | 0.95% | **$157.46** | **3.15%** | -6.30R | -$78.73 | 52% |
| 1.018 | $50.90 | $28.50 | $57.00 | 1.14% | $188.58 | 3.77% | -5.26R | -$94.29 | 63% |

Targets and limits in dollars: Phase 1 +8% = $400, Phase 2 +5% = $250, max overall loss 10% =
$500 static, daily loss 3% = $150.

Three things this table settles.

**The ordinary case is not close.** Two positions both stopped on the same day, which happened on
440 of the 1,079 traded days, costs $42 at 0.75. The daily limit is $150. The daily rule needs a
-7.14R day and the worst day in ten years was -3.31R, so it was never close.

**The gap case is close, and it is what sets the ceiling.** The worst single trade in 1,519 is
-3.308R, a stop-out on 2023-07-27 GBPUSD where price went through the stop. Only 3 of 1,519
trades lost more than 1.5R, so this is a genuine outlier, not a modelling artefact. If both pairs
gap through their stops on the same day at that magnitude, the loss is $138.93 at 0.75, which is
93% of the $150 daily limit, $11 of headroom. At 0.80 it is $148.20, $1.80 of headroom. At 0.85
it is $157.46, a rule breach.

**So the daily-loss rule alone caps this book at about 0.80, and 0.75 is the only setting with
real margin.** That is a structural argument, not a probability argument, and it does not depend
on the edge being real.

Position granularity is not a constraint: 1R of $21 against a 17.9-22.9bp stop is roughly 0.08-0.09
lots on GBPUSD and GBPJPY, well above the 0.01 minimum.

One modelling point that matters for reading every probability in this report. The sizing
denominator keeps the historical drift, because the book is traded, not demeaned: the simulated
daily P&L is (daily R / sd) x size x balance, so the mean gain of +0.1626 sd per day is inside the
simulation. Every pass probability below is therefore conditional on the edge persisting at its
historical level. That is what the half-edge and quarter-edge rows are for.

---

## 2. Both phases: yes

The simulation is Phase 1 at +8%, then the balance resets to zero and the account becomes Phase 2
at the purchased size, then Phase 2 at +5%, then funded. A 23.7% result means 23.7% of paths
reached funded status, both phases complete. It never assumed a continuation balance.

Two things about that figure. It is 60 **trading** days, and it is the rolling-start estimate on
the actual history. The block bootstrap on the same horizon gives 18.2%. Both are in section 3.

---

## 3. The 60-day grid, both horizons

Method, stated because the three ways of doing this are not the same thing.

The edge haircut is applied by **shifting every trade's R down by (1-k) x mean R**, which halves or
quarters the expectancy while leaving the sequence, the dates and the dispersion intact. Scaling
every R by k is not an honest haircut: it scales the sd by k as well, the sizing denominator
scales with it, and the pass probability is mathematically unchanged. I verified that: k=1.00,
0.50 and 0.25 all give 7.8% on the same seed. Re-drawing the sequence would be a different test
and a worse one, because it destroys the clustering that drives the outcome. So: shift, not scale,
not redraw.

Horizon. 60 calendar days is 43 trading days (60 x 5/7 = 42.9, plus or minus a holiday). The
sensitivity is in the second table. This is not a substitution: both are reported.

Block bootstrap, 4,000 paths, circular block length 21 as the central scheme, with the range
across block lengths 1 to 252 as the interval.

| size | edge | 60 calendar days (43 trading) | 60 trading days |
|---|---|---|---|
| 0.75 | base | **8.0%** (block range 4.9-10.0) | **18.2%** (14.7-24.3) |
| 0.75 | 50% | 4.4% | 9.1% |
| 0.75 | 25% | 2.8% | 6.1% |
| 0.80 | base | 9.9% (6.4-13.1) | 21.3% (17.3-30.0) |
| 0.80 | 50% | 5.5% | 10.8% |
| 0.80 | 25% | 4.0% | 7.8% |
| 0.85 | base | 12.0% (8.1-16.3) | 24.7% (20.5-34.0) |
| 0.85 | 50% | 6.9% | 13.1% |
| 0.85 | 25% | 5.1% | 9.7% |

Rolling start on the actual history, same cells:

| size | edge | 60 calendar days | 60 trading days |
|---|---|---|---|
| 0.75 | base | 8.5% | 23.7% |
| 0.75 | 50% | 4.9% | 9.7% |
| 0.75 | 25% | 3.6% | 6.9% |
| 0.80 | base | 11.2% | 29.2% |
| 0.85 | base | 14.5% | 32.2% |

Horizon sensitivity at 0.75, base case:

| trading days | 38 | 40 | 41 | 42 | 43 | 45 | 48 | 52 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| pass | 5.2% | 6.3% | 6.9% | 7.4% | 7.8% | 9.1% | 10.5% | 12.6% | 17.7% |

**Does the calendar reading change which size he should run? No.** At 0.75 he gets 8%, at 0.85 he
gets 12%. Four points of extra chance does not buy back a rule breach in the co-gap scenario, and
it does not change the fee arithmetic in section 5 in a way that matters. The size is set by the
daily-loss structure, and the horizon is a separate problem.

What the horizon does change is the shape of the whole exercise. At 60 trading days the median
funded path takes 45-48 days, so the target and the horizon are roughly matched. At 60 calendar
days the median funded path takes 32-35 trading days, and the book needs 107 trading days to
reach +13% at its mean. The calendar target is therefore not a slowed-down version of the same
race, it is a bet on catching several large days inside a six-week window. The top 5% of days
produce 60% of the book's total R, which is why the outcome is so horizon-sensitive.

---

## 4. Rule violation, with honest bounds

| horizon | size | breaches in 2,566 overlapping windows | breaches in the non-overlapping sample | 95% upper bound on the violation rate |
|---|---|---|---|---|
| 43td | 0.75 / 0.80 / 0.85 | 0 | 0 of 60 | 5.0% |
| 60td | 0.75 / 0.80 / 0.85 | 0 | 0 of 43 | 7.0% |

The bootstrap agrees: static-breach rates of 0.00% at 43 days and 0.00-0.07% at 60 days.

He is right that this is not proof. The correct reading is:

- The simulation's point estimate is zero because the book has never breached in this history at
  these sizes. Zero from 4,000 paths means less than 0.08%, and zero from 60 independent windows
  means less than 5%.
- **Quote the 5%.** That is the highest defensible number and it is the one that matters.
- What the history actually touched: the worst day used 46% of the daily budget at 0.75, 49% at
  0.80, 52% at 0.85. The worst closed-trade drawdown used 73.7% of the 10% budget at 0.75.
- The one path to a breach that the resampling cannot produce, because it has never happened, is
  two same-day gaps through the stop. That is the scenario in section 1, and it is the reason the
  ceiling is 0.80 rather than 0.85 or higher. A resample can only recombine what occurred.

---

## 5. Fees at $32, and the thing that actually costs him money

The expected fee per funded account is the fee divided by the chance of funding, and the divisor
is where the money goes.

| objective | P(funded) | $32 payments per funded account | expected fee per funded account |
|---|---|---|---|
| 60 calendar days, abandon and rebuy | 8.2% | 12.2 | **$390** |
| 60 trading days, abandon and rebuy | 17.6% | 5.7 | **$182** |
| no deadline, keep the same account | 100% | 1.0 | **$32** |

**Retries do not work the way the question assumes.** I modelled a 43-trading-day budget split
across consecutive attempts, restarting the balance the day after any failure. The mean number of
attempts per path is 1.00 at every size. The reason is in the outcome split: at the 60-calendar-day
deadline, 92.0% of paths are neither funded nor breached. They are alive, unfinished, and sitting
at a median balance of +$82 (p10 -$97, p90 +$290). The account does not fail, it times out. There
is nothing to retry, which means every $32 buys one 60-day window and then expires.

That reframes the economics completely, and it points the other way from the size question.

**The 60-day deadline is the expensive part, not the fee and not the size.** FundingPips has no
time limit. If he keeps the account alive, the rolling start funds on 100% of the 2,566 start
dates with a median of 112 trading days (about 5.3 months), p10 44 days, p90 209 days, and zero
breaches at 0.75. That is one $32 payment. If he abandons at 60 calendar days and rebuys, he needs
12.2 windows on average, which is 2 years of calendar time and $390. Insisting on the deadline is
worse in money and worse in elapsed time, because each restart throws away an account that was
typically already up $82.

The honest framing for him: measure progress at 60 days, do not restart at 60 days. If he will
restart regardless, then the deadline costs about 12x the fee and about 4.5x the elapsed time, and
that is the number to decide against.

For completeness, the funded account's own expectation at the same size: $6.10 per trading day,
about $128 a month gross, $102 at the 80% split. So $390 of expected fees is roughly four months
of expected payout, and $32 is about ten days.

The $467 figure from the original report still has no surviving source. This rebuild replaces it.
It was never verified against anything.

---

## 6. What the 2,566 start dates are worth

He asked for this directly and he is right to. The answer is: about 60 independent trials, not
2,566.

- Consecutive start dates share 42 of 43 days. The autocorrelation of the funded indicator is 0.91
  at lag 1, 0.84 at lag 2, 0.55 at lag 10, and 0.09 at lag 30. Neighbouring windows are almost the
  same window.
- **Effective independent count: 2,609 / 43 = 60 windows at the calendar horizon, 2,609 / 60 = 43
  at 60 trading days.** That is the right divisor for an interval.
- On the non-overlapping sample: 43td gives 5 of 60 funded = 8.3%, Wilson 95% CI **3.6-18.1%**.
  60td gives 11 of 43 = 25.6%, Wilson 95% CI **14.9-40.2%**. Against a naive binomial interval of
  7.4-9.5% and 22.0-25.3%.
- **So the interval is roughly 3x wider than the naive one.** The 60-calendar-day figure should be
  quoted as "about 8%, plausibly anywhere from 4% to 18%", and the 60-trading-day figure as "about
  24%, plausibly 15% to 40%".
- A block bootstrap over start dates is not usable here: with only 43 blocks available, resampling
  them produces intervals of 0-100%. That is not an interval, it is a demonstration of how few
  independent observations there are. I report it because it is the honest picture and because it
  is the single biggest weakness in every rolling-start number in this audit.
- The deeper problem is not overlap, it is that all the windows describe the same ten years. The
  rolling start tells you how the book would have done from any entry point in that history. It
  cannot tell you the chance that the next ten years resemble it. No sample can.

The bootstrap numbers do not have this problem in the same way, because resampling blocks creates
new paths rather than re-reading the old ones. That is why I quote both and why the bootstrap
central estimates (8.0% and 18.2%) sit below the rolling-start figures (8.5% and 23.7%): the
bootstrap is the more conservative of the two, and it is the one I would put in front of him.

---

## 7. Is the edge decaying?

No. This is the one question in the list where the answer is clean, and it is the question that
would have changed the recommendation.

Effect measured as mean R of the High+Extreme bucket minus mean R of the rest, per year, 2005-2024:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 |
|---|---|---|---|---|---|---|---|---|---|
| +0.64 | +0.77 | +0.43 | +0.38 | +0.19 | +0.34 | +0.53 | +0.64 | +0.33 | +0.55 |

| 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|
| +0.61 | +0.37 | +0.52 | +0.57 | +0.65 | +0.58 | +0.81 | +0.38 | +0.88 | +0.72 |

- **Trend: +0.0111R of spread per year, SE 0.0066, t = 1.67.** Positive but not significant. The
  fitted level rises from 0.440 in 2005 to 0.650 in 2024. If anything the effect is getting
  stronger, and the improvement is not statistically distinguishable from flat.
- Half-decade blocks: 2005-09 **0.484**, 2010-14 **0.470**, 2015-19 **0.552**, 2020-24 **0.670**.
- Rolling 3-year windows are positive in all 18 windows, range 0.308 (2008-10) to 0.688
  (2021-23). The weakest stretch is the GFC aftermath, not the present.
- **Strict out-of-sample**, threshold refit on prior years only, one year held out at a time: the
  spread is positive in all 13 years 2012-2024, range +0.358 (2016) to +0.736 (2012), and the
  refit cut point drifts only from 0.958 to 0.859. The recent five years: +0.474, +0.705, +0.363,
  +0.685, +0.621. No deterioration.
- The book's own recent record: mean +0.518R on 779 trades in 2020-2024 against +0.499R on all
  1,519 in 2015-2024. 2022 was the weak year at +0.344R, and 2023 the strongest at +0.668R.

**What that implies for the expected life of the book: there is no measured decay to extrapolate
from, so I cannot give him a decay rate or a half-life.** A slope of +0.011R/year with a standard
error of 0.007 is indistinguishable from zero, and zero decay means the effect has no observed
shelf life. The honest statement is that this effect has survived 20 years, two decades of
declining volatility in GBP crosses, the 2008 dislocation and the 2022 rate shock, and shows no
sign of weakening. That is a better answer than a half-life, and it is the only one the data
supports.

The caveat that goes with it: this tests the labelled effect, not the mechanism. The mechanism is
a one-day continuation, which round 2 established decays to 12% of its size by D-2. A stable
one-day effect is still a thin effect. Nothing in this section contradicts the size ceiling in
section 1.

---

## 8. Recommendation

**0.75%/sd. No higher.**

- Provisional and maximum are now the same number. The daily-loss structure caps the book at
  about 0.80, and 0.75 is the only setting with real margin against a same-day double gap
  ($138.93 against a $150 limit, versus $148.20 at 0.80 and a breach at 0.85).
- Raising the size buys 4 points of pass probability at the 60-calendar-day horizon (8.0% to
  12.0%) and costs the one structural protection that survives a bad day. That is not a trade
  worth making, and the burden of proof sits on the higher size, as he said it should.
- 1.018%/sd remains a NO-GO. It is the size at which the realised drawdown equals exactly 10%,
  it needs only a -5.26R day to breach the daily rule, and a co-gap would breach it.
- Expected fee spend per funded account: **$390** if he abandons accounts at 60 calendar days,
  **$182** at 60 trading days, **$32** if he keeps the account alive.
- Pass probability at 0.75: **8.0% within 60 calendar days** (honest interval 3.6-18.1%),
  **18.2% within 60 trading days** (14.9-40.2%), and **100% eventually** with a median of 112
  trading days if he does not impose a deadline.
- The one change I would make to his plan is not the size. It is the deadline. The 60-day
  objective costs 12x the fee and 4.5x the elapsed time compared with keeping the same account
  running, because 92% of the time the account is alive and slightly profitable at the deadline
  and restarting throws that away.

**Main unresolved risk.** The pass probabilities are conditional on the historical drift. If the
edge halves, the 60-calendar-day chance falls from 8.0% to 4.4% and the 60-trading-day chance from
18.2% to 9.1%. The decay work in section 7 gives no reason to expect that, but it cannot rule it
out, and no sample can. The second risk is the co-gap: the daily-loss scenario in section 1 has
never occurred, so it has no measured probability, and at 0.80 it would leave $1.80 of headroom.

---

## Files

`sim_lib.py` (shared model), `c1_usd.py` (dollar mechanics), `c2_scen.py` (the grid, horizons,
block range, rolling start), `c3_dep.py` (dependence, effective n, violation bounds),
`c4_decay.py` (year-by-year, rolling 3-year, strict OOS), `c5_fees.py` (fees and retries),
`c6_bookyear.py` (book by year), `c7_noclock.py` (no-deadline case, terminal balance).
Outputs: `out_c2_grid.csv`, `out_c2.txt`, `out_c4_yearly.csv`.
