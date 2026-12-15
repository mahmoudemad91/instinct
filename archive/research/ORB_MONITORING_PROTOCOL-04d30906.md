# Forward monitoring protocol: detecting decay of the one-day continuation edge

For the filtered ORB book (prior-day range regime, GBPUSD + GBPJPY), run weekly. Every number here
is measured, not assumed: the calibration scripts are in the bundle.

---

## 0. What this protocol is for, and what it cannot do

It protects capital. It cannot protect a 60-day challenge, and he should know that before he
relies on it.

The reason is arithmetic. The statistic needs 200 trades of history before it evaluates at all,
which is about 4.6 months. After that, at the false-alarm budget I recommend, it takes a median of
**1.0 years to detect a 25% decay and 0.8 years to detect a 50% decay**. A 60-calendar-day
challenge is 43 trading days and about 86 trades. The protocol cannot see anything inside that
window, and it cannot save an account that fails inside it.

What it does: it stops him trading a dead edge for years, which is the expensive failure, not the
$32 fee.

---

## 1. The statistic

Three numbers, all computed over the trailing **200 trades** of both pairs (about 100 trading days):

```
E1 = mean R of trades whose PRIOR-DAY range ratio was above 0.9074
   - mean R of all other trades

E2 = the same contrast using the range ratio from TWO days before the trade

Delta = E1 - E2
```

The 0.9074 cut is the frozen boundary between the "Normal" and "High" buckets, the same cut the
book itself trades. It is not refitted.

**E1 is the primary statistic, not Delta.** This was the one hypothesis in the brief that the data
overturned in his favour and then some. The D-1 minus D-2 spread (Delta) does beat a naive
trailing mean of R at matched false-alarm rates, as he expected. But E1 alone beats both, because
it already differences out the overall level (it is a difference of two groups measured in the
same window) without paying the extra noise of the D-2 subtraction. Measured detection lag at a
false-alarm rate of about 1 per 5 years, for a decay to 50% of the historical edge:

| statistic | lag |
|---|---|
| trailing mean R of the filtered book | 2.55 years |
| Delta (D-1 minus D-2) | 1.56 years |
| **E1 (D-1 effect, level differenced out)** | **1.04 years** |

So: E1 primary, Delta as the confirmation that separates "the premium is gone" from "the market
went quiet".

---

## 2. The three states and the exact thresholds

Evaluated weekly, only once 200 trades exist. Both conditions below must hold at the current check
and at each of the two previous checks (about 30 trades apart). That persistence requirement is
what stops a one-week spike from stopping a live book.

| state | condition | action |
|---|---|---|
| **CONTINUE** | E1 >= -0.03 | Trade the plan at 0.75%/sd. |
| **HALVE** | E1 < -0.03 for 3 consecutive checks | Cut to 0.375%/sd. Keep collecting evidence. Do not stop. |
| **STOP** | E1 < -0.164 AND Delta < -0.153, both for 3 consecutive checks | Stop new entries. The premium is gone, not merely quiet. |
| **PAUSE** | equity drawdown from the peak reaches 20R | Stop new entries, review everything, restart only after a full re-audit. |

Return to CONTINUE when E1 comes back above +0.10 at three consecutive checks. That hysteresis
matters: without it he will flip between states every month.

**What the middle state does.** HALVE is the cheap action, and it is calibrated to be cheap: it
fires about 0.9 times a year on real data, and each fire costs about 36R of forgone profit if he
stayed out for the full 200 trades. Halving rather than stopping means he keeps collecting the
data needed to decide, at half the risk. It also means the STOP decision is made on an account
that is still alive.

---

## 3. Measured false-alarm rates and detection lags

Calibration on 2015-2024 bootstrap streams (block 50), then measured again by replaying the rule
on the real book, which did not decay.

| | simulated null | real replay 2015-2024 | real replay 2005-2024 |
|---|---|---|---|
| HALVE fires | 0.43/yr | 0.70/yr | 0.90/yr |
| STOP fires | 0.06/yr | 0.30/yr | 0.35/yr |

**The real rate is roughly double the simulated one, and the reason is in section 5.** The block
bootstrap smooths out a seasonal structure that the real data has. Quote the real numbers.

Detection lag, median, from the moment the decay starts:

| decay to | 100% | 75% | 50% | 25% | 0% |
|---|---|---|---|---|---|
| HALVE fires after | 1.87 yr | 1.13 yr | 0.79 yr | 0.62 yr | 0.51 yr |
| STOP fires after | never | never | 2.65 yr | 1.53 yr | 1.05 yr |

**The cost of false fires on the real book.** Forgone R if he stopped for the full 200 trades at
each fire: 2015-2024 HALVE fires 7 times for a total of +252R; STOP fires 3 times for +132R. Over
2005-2024: HALVE 18 times for +646R; STOP 7 times for +319R, against a total book gain of +1,481R.
So the STOP rule as specified would have given up about **22% of the book's total twenty-year
profit** to avoid trading a decayed book. That is the honest price and it is not small.

Every one of those fires lands in **February to April**. Section 5 explains why, and it is the
single most important thing to understand before running this.

---

## 4. The equity breaker

Set from the drawdown distribution, not from intuition.

- The book's worst closed-trade drawdown over 2015-2024 is **17.5R** (-$368 at $21/R, 7.4% of the
  $5,000 account).
- At 0.75%/sd, 1R is $21.00 and the firm's 10% static floor is 23.8R = $500.
- A breaker at 20R ($420, 84% of the floor) never fired on the actual path.
- A breaker at 15R ($315) would have fired inside 25% of ordinary 150-trade windows. Too often.

So 20R is the setting: beyond anything the real path did, inside the firm's floor. But be clear
about what that means. The bootstrap says a two-year window typically reaches 25R, which is past
the floor. **At 0.75%/sd the account's own 10% floor sits inside the normal drawdown
distribution.** There is no equity breaker that is both useful and rare, because a normal path and
a dead account look the same on the way down.

The breaker's job is therefore not to detect decay. It is to force a decision before the firm
liquidates him automatically, and it should be treated as a pause, not a signal.

---

## 5. The thing that will actually trip it: seasonality

The effect is seasonal, and strongly so. Spread = mean R of High+Extreme trades minus mean R of
the rest, by the trade's own calendar month, 2005-2024:

| month | J | F | M | A | M | J | J | A | S | O | N | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| spread | -0.02 | +0.02 | +0.17 | +1.05 | +1.00 | +0.73 | +0.94 | +0.95 | +1.21 | +0.62 | +0.01 | -0.22 |
| n (high) | 361 | 257 | 342 | 266 | 302 | 327 | 309 | 263 | 319 | 267 | 270 | 311 |

**The edge does not exist from November to February.** It is concentrated from March to October,
peaks in September, and is at its weakest in April-May only relative to the rest of that window.
That has two consequences.

First, a fixed threshold on E1 produces predictable spring false alarms, because the trailing
200-trade window is naturally weakest in Feb-Apr. Every false fire in the twenty-year replay is in
that band. This is not noise, it is the calendar.

Second, and larger: **this is a new finding about the book, not just about the monitor.** A
strategy that traded only March-October would have kept 67% of the trades (120 a year against 152)
with a materially higher mean R per trade. That is a new selection surface (a twelfth one, if you
count the seven variants plus the phase allocation grid), it is in-sample, and it needs its own
out-of-sample test before anyone acts on it. I am flagging it, not recommending it.

Until that test exists, run the protocol with the seasonal guard: **a low E1 reading between
November and February triggers HALVE only, never STOP.** A decay that is real will still be there
in March.

---

## 6. The weekly checklist

Every Friday, after the last trade of the week:

1. Record the last 200 trades, both pairs, with their dates, their net R, and the prior-day range
   ratio of each.
2. Split them at 0.9074. Compute E1 = mean R above the cut minus mean R below it. Record to two
   decimals.
3. Compute the same using the range ratio from two days before each trade. E1 minus that number is
   Delta.
4. Write down E1, Delta, the current month, the equity drawdown from peak in R, and whether the
   last two checks had the same reading below the threshold.
5. Decide:

```
if drawdown >= 20R                                  -> PAUSE, stop, full review
else if E1 < -0.164 and Delta < -0.153 and 3 checks  -> STOP   (but if month in Nov-Feb: HALVE)
else if E1 < -0.03 and 3 checks                      -> HALVE  (0.375%/sd)
else                                                 -> CONTINUE (0.75%/sd)
```

6. Write the decision and the reading in one line with the date. Two people with the same data
must reach the same state, and the record is how you check that.

---

## 7. What this adds that the firm's own limits do not

The firm's limits are a survival floor. The static rule kills the account at 23.8R, the daily rule
at 3% in a day, and neither distinguishes a decaying edge from an ordinary bad stretch. They act
only once the account is nearly dead, and at that point the information is worthless: you learn
the edge is gone by losing the account.

The protocol acts on evidence, at about a year, while the account is intact. That is the whole
value. It is not a faster stop-loss; it is a slower but earlier one.

And its limits: it needs 4.6 months of history before it says anything, it takes 0.8 to 1.9 years
to detect a decay, it costs about a fifth of the book's profit in false stops, and at 0.75%/sd the
equity component cannot be both useful and rare. For a 60-day challenge it is close to useless.
For a funded account he intends to run for years, it is the difference between finding out in a
year and finding out in five.

---

## Files

`m1_prep.py`, `m2_prep.py` (data prep and the D-2 label), `m3_calib.py` (null distributions and
threshold calibration), `m4_detect.py` (mean-R and Delta detection curves), `m5_e1.py` (E1 as the
primary statistic), `m6_replay.py` (real-book replay and drawdown distribution), `m7_final.py`
(persistence-adjusted calibration, seasonality, rolling drawdown), `m8_yoy.py` (the year-over-year
variant, rejected). Data: `m_trades_d2.csv`.
