# Addendum: parts 3 and 4 as originally specified

Follows the main audit report. Covers the two parts whose text did not reach me, plus a direct
answer on the placebo.

---

## 0. What was already covered, under what name

So the record is clear about what is new:

| his named item | status |
|---|---|
| Part 3, phase targets, max daily loss, max overall loss, static or trailing, floating treatment, minimum trading days, phase transition | **already covered** in section 1.4 and 6.8 of the main report |
| Part 3, daily reset timezone | **new**, settled below |
| Part 3, whether the 60-day clock applies to both phases | **new**, settled below, and the answer is that there is no clock at all |
| Part 4, "the existing block bootstrap" | **already covered**, block 21 in the main report |
| Part 4, block-length sensitivity | **new** |
| Part 4, losing-streak-preserving resample | **new** |
| Part 4, historical rolling-start simulation | **new**, and it is the most informative test in the whole audit |
| Part 4, confidence intervals around the pass probability | **new** |
| Part 4, whether the bootstrap represents the worst historical losing stretches | **new**, and the answer is not the one the previous report assumed |
| Part 4, original book as control | **new** in this form |

---

## 1. Part 3: challenge-rule fidelity

Read live from the FundingPips 2-Step Standard help page on 8 December 2026.

| rule | what their documentation says | status | effect on the results |
|---|---|---|---|
| Phase 1 target | 8% | confirmed | as modelled |
| Phase 2 target | 5% | confirmed | as modelled |
| Minimum trading days | 3 per phase, **waived entirely when the 3% daily-loss add-on is selected** | confirmed | none, the research uses the 3% configuration |
| Max daily loss | 3% or 5% of the **higher of the day's opening balance or opening equity**, floating and closed both count | confirmed | tighter than my closed-P&L simulation; not binding at these sizes (worst day 1.85% of equity at 1.018%/sd) |
| Max overall loss | 10% of the starting size, **static, never moves**, across all phases, equity or balance, including floating | confirmed | this is the binding rule |
| Daily reset | 00:00 Platform Time. Summer UTC+3, that is 21:00 UTC; winter UTC+2, that is 22:00 UTC | confirmed | no effect, see below |
| Time limit | "There is no time limit on either phase. Any pace works" | confirmed, their FAQ | the 60-day horizon is the user's assumption, not a rule |
| Inactivity | 30 consecutive days without a completed trade breaches the account | confirmed | longest historical run for this book is 19 days |
| Between phases | phase 2 arrives as a separate account with its own credentials, target computed on the purchased size | from the cost agent's reading; the balance reset is an inference, not a quoted rule | see sensitivity below |
| 10% profit target | withdrawn 24 July 2026 | confirmed | the research uses 8%/5%, which is current |

### The daily reset timezone does not affect this book, and that is a property of the book, not luck

The platform day starts at 21:00 UTC in summer and 22:00 UTC in winter. Every trade in the record
is opened between 08:00 and 15:08 and closed by 17:00 (London time, so 07:00-17:00 UTC depending
on the season), with a median hold of 303 minutes. No trade is open across the boundary. My
simulations aggregate P&L by UTC calendar date, which for this book produces exactly the same
grouping as the platform day. If the book ever held a position past 21:00 UTC, or if a third
instrument traded a later session, the reset timezone would start to matter and the daily-loss
series would have to be rebuilt on platform days.

### Sensitivity where something is an inference rather than a rule

The only genuinely unconfirmed item is what happens between phases. Two readings:

| at 1.018%/sd | 60-day pass | eventual pass | eventual static | median days |
|---|---|---|---|---|
| phase 2 continues on one balance, cumulative +13% (the previous report's model) | 39.4% | 98.9% | 1.1% | 74 |
| phase 2 is a fresh account at the purchased size (the reading I use) | 30.0% | 97.6% | 2.4% | 87 |

The difference is about 9 percentage points on the 60-day question and about 1 point on eventual
funding. It does not change any sizing conclusion. At 0.75%/sd the same comparison is 23.2% against
15.6% on 60 days, and 99.9% against 99.7% with no clock.

### One practical consequence

Choose the 3% daily-loss configuration. It is cheaper at every size ($59 against $72 at $10,000),
it waives the minimum-trading-day requirement, and its tighter daily limit never binds for this
book, whose worst day at 1.018%/sd is 1.85% of equity. The 5% configuration costs more and buys
nothing here.

---

## 2. Part 4: the four named tests

All at 3% daily, 10% static, phase 2 as a fresh account, 2,000 paths per resampling cell, 4,000
for the rolling start's block interval.

### 2.1 Block-length sensitivity

Filtered book, pass probability in percent:

| method | 60d at 0.75 | 60d at 0.90 | no clock at 0.75 | no clock at 0.90 |
|---|---|---|---|---|
| CBB block 1 | 14.4 | 24.8 | 99.6 | 98.8 |
| CBB block 5 | 13.7 | 23.3 | 99.7 | 99.1 |
| CBB block 10 | 16.3 | 25.5 | 99.5 | 98.7 |
| CBB block 21 (as shipped) | 19.2 | 28.6 | 99.7 | 99.0 |
| CBB block 42 | 19.8 | 29.8 | 99.1 | 98.2 |
| CBB block 63 | 24.8 | 35.4 | 99.5 | 99.1 |
| CBB block 126 | 24.9 | 36.4 | 100.0 | 99.8 |
| CBB block 252 | 21.8 | 32.6 | 100.0 | 100.0 |
| run-stationary, mean 5 runs | 18.6 | 27.8 | 99.9 | 99.6 |
| run-stationary, mean 21 runs | 20.5 | 31.0 | 100.0 | 99.6 |
| **historical rolling start** | **23.7** | **34.6** | **100.0** | **100.0** |

Static-failure probability never exceeds 1.4% at any size tested in any resampling scheme, and the rolling start records zero at every size.

The 60-day number is genuinely sensitive to block length, from 14% to 25% at 0.75%/sd. The
mechanism is not subtle: daily returns are close to serially independent (lag-1 autocorrelation
+0.037 for the filtered book), so the mean and variance of a 60-day sum are the same under every
scheme. What changes is the *ordering*. Independent-day resampling lets extreme days land
back to back, which the real series never does, and that costs pass probability through the daily
and static rules. Long blocks preserve the real ordering, so they give the higher number.

The shipped choice, block 21, sits in the middle and is slightly below the actual history. It is
not the flattering end of the range.

### 2.2 Losing-streak-preserving resample

I built this two ways. A naive run resample, drawing maximal same-sign runs with replacement,
over-produces streaks, because two losing runs can end up adjacent and a 5-day historical streak
becomes a 9-day one at the 95th percentile. That is a stress test, not a model, so I discarded it.

The version I report is a stationary bootstrap over runs that keeps sign alternation exact: it
follows the next run in the original sequence most of the time and jumps to a random run of the
opposite sign otherwise. That reproduces the empirical streak distribution exactly (longest
losing streak 5 days, same as history, against a historical maximum of 5).

It gives 18.6% to 20.5% on 60 days at 0.75%/sd and 99.9% to 100% with no clock. Preserving the
streak structure changes the answer by about 2 percentage points against block 21. It does not
change any conclusion.

### 2.3 Historical rolling-start simulation

Every possible start date in the sample, run forward on the actual tape, no resampling:

| book | size | horizon | starts | pass | interval | static | median days |
|---|---|---|---|---|---|---|---|
| filtered | 0.75 | 60d | 2,549 | 23.7% | 16.0-33.1 | 0.0% | 48 |
| filtered | 0.90 | 60d | 2,549 | 34.6% | 25.3-45.7 | 0.0% | 44 |
| filtered | 1.018 | 60d | 2,549 | 38.7% | 28.7-50.4 | 0.0% | 40 |
| filtered | 0.75 | no clock | 2,109 | 100.0% | unanimous | 0.0% | 104 |
| filtered | 0.90 | no clock | 2,109 | 100.0% | unanimous | 0.0% | 85 |
| original | 0.75 | 60d | 2,549 | 2.9% | 0.6-6.1 | 1.8% | 47 |
| original | 0.75 | no clock | 2,109 | 60.5% | 48.0-72.9 | 28.5% | 255 |
| original | 0.90 | no clock | 2,109 | 63.9% | 51.0-76.4 | 32.5% | 187 |

Intervals on the rolling start are a block bootstrap over start dates, 60 starts per block, which
accounts for the overlap between neighbouring starts. The no-clock row has no interval because
every start passes.

**This is the most important table in the audit.** On every one of 2,109 start dates in the
decade, the filtered book funded, at both 0.75 and 0.90, with no static breach and a median of
85-104 trading days. The original book, on the same start dates, funded 60% of the time and lost
the account 28-32% of the time.

Two limits. It is one realised history, so it cannot tell you about paths that did not happen. And
the starts overlap heavily, which is why the 60-day interval is 9 points wide on either side of a
23.7% point estimate.

### 2.4 Does the bootstrap represent the worst historical losing stretches?

The previous report asserts that a block bootstrap "rarely rebuilds the exact losing stretch" and
therefore runs optimistic. I tested it directly, on 250-day windows.

| | worst 250-day drawdown | median 250-day drawdown | longest losing streak |
|---|---|---|---|
| **actual history, filtered** | **9.82 sd** | **5.64 sd** | **5 days** |
| CBB block 21 | p95 10.91, p99 13.71, max 18.38 | p50 6.06 | p95 5, max 9 |
| CBB block 126 | p95 9.82, p99 11.99, max 18.00 | p50 5.43 | p95 5, max 6 |
| run-stationary, exact alternation | p95 9.38, p99 12.48, max 19.38 | p50 5.35 | p95 5, max 5 |
| **actual history, original** | **24.70 sd** | **11.30 sd** | **12 days** |
| CBB block 21, original | p95 24.47, p99 30.44, max 40.26 | p50 12.38 | p95 13, max 22 |

The bootstrap is not flattering. Its median drawdown is deeper than the historical median window,
and its 95th percentile exceeds the worst drawdown that actually occurred. Resampling here is
mildly conservative on the tail, not optimistic.

That means the previous report's explanation for the 0.2% static-failure figure was wrong, and so
was my own first reading of it. The right explanation is simpler and less flattering to the
strategy: **at 1.018%/sd you are sizing to the 95th percentile of your own drawdown
distribution.** The 2015-2024 path used 99.998% of the 10% budget. The bootstrap's 0.3% is the
probability that a random attempt is that bad, and the one attempt we actually observed was that
bad. A 1-in-300 event already happened once. That is not a safety margin, it is the definition of
sizing at the edge of the observed distribution.

### 2.5 Control

The original book behaves exactly as a control should. Its 60-day pass rate is 3-5% at 0.75%/sd
against the filtered book's 14-25%, and its eventual static-failure rate is 26-32% against 0-0.4%.
The filter is doing the work, not the resampling scheme.

---

## 3. What this changes in the main report

Nothing in the verdict. Two numbers move:

- The 60-day pass probability at 0.75%/sd is **14-25% depending on the resampling scheme**, with
  the actual history at 23.7%. My earlier 15.6% was one cell of that range. The honest statement
  is a range, not a point.
- The eventual pass probability is confirmed at 99.7-100%, and the actual history is unanimous at
  100% across all 2,109 start dates.

---

## 4. The placebo, answered directly

**Does it change what I would recommend? Yes. Does it change which size is right? Yes, by one
notch, and downward.**

The sharpest version of the anomaly is not the one I gave you. It is this: the regime variable
itself persists. Daily R has a lag-2 autocorrelation of +0.178 on GBPJPY and +0.104 on GBPUSD,
which is 70 to 85% of its lag-1 autocorrelation. If the effect were a volatility state, the D-2
label would carry most of the signal, because the state has not gone away. Instead the return
effect at D-2 is 12% of the effect at D-1. The signal persists and the effect does not follow it.

So the honest description is not "high prior-day range regimes suit breakouts". It is "a wide
session immediately followed by a trading session produces more follow-through". That is a
one-day continuation, and it is a thinner claim than a regime.

Why that matters for sizing:

1. It does not change the drawdown evidence, which is what sets the size. The historical path,
   the floating bound and the rolling start all stand.
2. It lowers the confidence in the edge, and confidence enters through the pass probability and
   through the chance the edge decays. Lower confidence argues for less size, never more.
3. A one-day effect is closer to short-horizon momentum or positioning than to a structural
   premium. Those are more easily arbitraged, more likely to be instrument-specific, and less
   likely to survive on a third pair. It also means the effective evidence is one lag, not a
   persistent state, so ten years of data supports a narrower claim than it appears to.
4. On your specific point about execution fragility: less than you would think, because the entry
   time is fixed by the rule and the label is known at the prior close, so there is no timing
   compromise. The fragility is in the claim, not in the fill.

**On the size.** I am moving the ceiling from 0.90 to **0.85**, and keeping 0.75 as the
provisional size.

The reason is arithmetic before it is judgement. At 0.90%/sd the historical closed-trade drawdown
is 8.84% and the floating bound is 9.89%, which uses 98.9% of the 10% budget on a measure that is
already an upper bound. There was never a margin there. At 0.85 it is 8.35% and 9.34%, which
leaves about 7% of the budget unused on the pessimistic measure. The placebo removes the reason to
spend the last of it on a claim we now understand less well than we thought.

| | provisional | ceiling |
|---|---|---|
| size %/sd | **0.75** | **0.85** |
| historical DD, closed / floating bound | 7.37% / 8.24% | 8.35% / 9.34% |
| 60-day pass, bootstrap range across block lengths | 14-25% | 20-34% |
| 60-day pass on the actual history | 23.7% | 32.2% |
| pass with no clock, bootstrap range | 99.5-100% | 98.6-100% |
| pass with no clock on the actual history | 100% | 100% |
| median days to fund, bootstrap / history | 101-112 / 104 | 88-101 / 92 |
| expected fees, $10k / $25k / $50k | $59 / $160 / $289 | $59 / $161 / $290 |

**One more live test, and it is cheap.** If the mechanism is a one-day continuation, then the
thing to watch is the contrast, not the level. Over the first 50 live trades, compute the mean R
of trades whose D-1 label is in the top two buckets and the mean R of the same trades under the
D-2 label. If the edge is real, the first should be around +0.4R and the second around zero. If
both come in near zero, the effect is gone. If both come in near +0.4R, the mechanism is a
volatility state after all and the book is more robust than this audit assumes.

