# Can the 60-calendar-day target be reached without unacceptable risk?

$5,000 FundingPips 2-Step Standard, 3% daily-loss configuration, $32 fee, filtered ORB book
(prior-day range regime, GBPUSD + GBPJPY).

## The answer, first line

**No.** Passing both phases within 60 calendar days is not realistically achievable with this
strategy at any size that survives the daily-loss stress test. At 0.75%/sd it is 7.4%. The three
levers he named do not move it: phase reallocation is worth less than the simulation noise, the
restart option never triggers because the binding failure mode is the clock and not a rule
breach, and every thinner trade-selection variant is slower than the book he already has. Getting
to 25% needs 1.2%/sd, where one same-day gap on both pairs costs 148% of the entire daily
allowance. Getting to 36% needs 1.5%/sd, where it costs 185%.

The rest of this report is the arithmetic behind that.

---

## 1. The gap, in one line

At 0.75%/sd the book's mean daily drift is 0.122% of the account. Forty-three trading days is
60 calendar days. The mean path therefore reaches **+5.25%** in the window. Both phases need
**+13%**. Closing that gap on the mean path needs **2.48x the drift**, which is 1.86%/sd. A
same-day gap through the stop on both pairs at 1.86%/sd costs $344, or 229% of the $150 daily
limit.

That is the whole problem. Everything below is a test of whether some other combination gets
there without that.

---

## 2. The sizes he asked for, gated by the stress test

Two simultaneous gaps through the stop at the worst single trade in 1,519 (-3.308R, GBPUSD,
2023-07-27), against a $150 daily limit on $5,000:

| size %/sd | two gap stops | % of balance | headroom | verdict |
|---|---|---|---|---|
| 0.750 | $138.93 | 2.78% | $11.07 (7.4% of the limit) | pass, thin |
| 0.775 | $143.56 | 2.87% | $6.44 (4.3%) | inside, but not a margin |
| 0.800 | $148.20 | 2.96% | $1.80 (1.2%) | **reject** |

**0.80 is rejected**, as he instructed. $1.80 of headroom against a hard 3% rule, where the
-3.308R magnitude is itself a single historical observation and the true worst gap is unknown, is
not a margin. Any slippage at all on that day breaches. 0.775 is technically inside with $6.44
and I would not call that safe either. 0.75 is the only one of the three I would defend, and its
margin is only 7%.

---

## 3. The horizons, at each size

6,000 bootstrap paths, block length 21, both phases to funded, restart allowed after any breach
(the clock does not reset).

| size | 30 cal (21 td) | 45 cal (32 td) | 60 cal (43 td) |
|---|---|---|---|
| 0.750 | 1.0% | 3.6% | **7.4%** |
| 0.775 | 1.3% | 4.1% | 8.7% |
| 0.800 | 1.4% | 4.6% | 9.7% |

Violation probabilities at every cell in that table: **P(ever daily breach) 0.00%, P(ever overall
breach) 0.00%.** Not one path in 6,000 at any of the three sizes breached either limit inside 60
calendar days. That is not a claim that breaching is impossible, it is the observation that at
these sizes the rules do not bind before the clock does, which is the key to section 5.

Days to funded, conditional on funding, at 0.75/60 days: p10 = 20 trading days, p90 = 42. So when
it works it works in the back half of the window, which is what a fat right tail looks like.

Expected fee per funded account: $3,097 at 30 days, $885 at 45 days, **$433 at 60 days** at
0.75%/sd.

---

## 4. Lever 1: phase-specific risk allocation. Does not work.

Fifteen combinations of Phase 1 and Phase 2 size, 6,000 paths each, 43 trading days:

| P1 size | P2 = 0.60 | 0.65 | 0.70 | 0.75 | 0.80 |
|---|---|---|---|---|---|
| 0.750 | 4.95% | 5.73% | 6.55% | 7.38% | 8.52% |
| 0.775 | 5.30% | 6.07% | 6.93% | 7.85% | 9.17% |
| 0.800 | 5.73% | 6.50% | 7.35% | 8.32% | 9.68% |

The direction is the **opposite** of his hypothesis. Lowering Phase 2 size hurts a lot; raising it
helps more than raising Phase 1. The reason is that Phase 2 is the last leg and the remaining
constraint is time, not capital, so finishing it faster beats protecting it. The asymmetry he
identified is real in the cost of failure, but it is swamped by the fact that a Phase 2 failure
restarts the clock at Phase 1 with the same 60-day budget, so the cost is $32 and the days
remaining, not the account.

**The allocation shape is worth nothing at a fixed average size.** Holding the mean of the two
sizes at 0.75:

| P1 / P2 | 0.75/0.75 | 0.70/0.80 | 0.80/0.70 | 0.65/0.85 | 0.85/0.65 |
|---|---|---|---|---|---|
| P(funded) | 7.38% | 7.20% | 7.35% | 6.50% | 7.72% |

The spread is 6.50% to 7.72% around a flat 7.38%, and the Monte Carlo standard error on these
cells is 0.34 points. Nothing there is a signal. The only way to gain from this lever is to raise
both sizes, which is the thing he ruled out and the stress test rejects.

---

## 5. Lever 2: the restart option. Never triggers.

This was the right thing to look for and it is the cleanest negative result in the report.

**0.0% of paths ever restart at any of the three sizes.** Mean attempts per path: 1.000 at 0.75,
0.775 and 0.800. There is no second attempt because there is no first failure. Inside 43 trading
days the account does not breach the static floor and does not breach the daily limit; it simply
does not reach the target. Round 3 measured the same thing from the other direction: 92% of paths
are alive and unfinished at the deadline, sitting at a median of +$82.

A restart option has value only if the thing restarts. Here the failure mode is the clock, and the
clock does not restart with it. So the fee accounting is unchanged: one $32 payment per window,
$433 per funded account at 0.75.

This also means the restart lever is not merely small, it is structurally unavailable at any size
the daily-loss test permits. It only becomes live at sizes where breaches happen, which are the
sizes the co-gap test rules out.

---

## 6. Lever 3: trade selection inside the book. Every variant is slower.

Same challenge simulation, same size, 43 trading days:

| variant | trades/yr | mean/sd of the daily series | Sharpe | P(funded by 60 cal) |
|---|---|---|---|---|
| **high+extreme (the book he has)** | 108 | **+0.1626** | 2.58 | **7.38%** |
| extreme only | 51 | +0.1157 | 1.84 | 5.47% |
| GBPJPY only | 76 | +0.1384 | 2.20 | 5.67% |
| both pairs same day | 44 | +0.1304 | 2.07 | 5.33% |
| GBPUSD only | 76 | +0.1220 | 1.94 | 3.98% |

The metric that governs speed to a target is the mean divided by the standard deviation of the
daily series, because size is set per unit of that standard deviation. On that metric the book he
already has is the best of the five, and every thinner book is worse. Concentration raises the
average R per trade but it removes more drift than it adds, and the challenge pays for drift per
calendar day, not per trade. Extreme-only, which looks most attractive on R per trade (+0.591
against +0.499), is 36% slower in calendar time.

On multiple comparisons: the original report tested four variants and this adds three, so seven
selection surfaces in total. The best of the seven is the one that was already chosen, so there
is no selection effect to discount. Had one of the new variants won by a point or two, it would
have been noise.

---

## 7. What it would actually take

| size %/sd | P(funded by 60 cal) | P(ever daily breach) | P(ever overall breach) | co-gap cost | % of the $150 daily limit |
|---|---|---|---|---|---|
| 0.75 | 7.4% | 0.00% | 0.00% | $138.93 | 93% |
| 0.80 | 9.7% | 0.00% | 0.00% | $148.20 | 99% |
| 0.85 | 11.8% | 0.00% | 0.02% | $157.46 | 105% |
| 1.00 | 17.2% | 0.00% | 0.10% | $185.24 | 124% |
| 1.20 | 25.5% | 0.00% | 0.42% | $222.29 | 148% |
| 1.50 | 36.2% | 0.00% | 1.78% | $277.87 | 185% |
| 2.00 | 46.3% | 2.40% | 6.67% | $370.49 | 247% |
| 2.50 | 54.8% | 30.35% | 5.28% | $463.11 | 309% |

Read the last column against the second. The pass probability only becomes interesting at sizes
where a single bad day costs more than the account's entire daily allowance, and the co-gap column
is the *certain* breach, not a probability. Even setting that aside and reading only the
simulated breach rates, 2.5%/sd buys 55% at the cost of a 30% chance of a daily breach.

Note the thin simulated daily-breach rates at 1.2-1.5%. Those are an artefact of the sample, not
evidence of safety: the worst day in 1,079 traded days is -3.31R and resampling cannot invent a
worse one. That is exactly why the co-gap test, not the simulation, is the gate.

**The horizon, not the size, is what is doing the work.** At 0.75%/sd:

| trading days | 21 | 32 | 43 | 65 | 86 | 107 |
|---|---|---|---|---|---|---|
| calendar days | 30 | 45 | 60 | 91 | 120 | 150 |
| P(funded) | 1.0% | 3.4% | 8.0% | 20.8% | 35.4% | 48.3% |

The same book, at the same size, at the same risk, reaches a coin flip at about seven months.

---

## 8. Verdict

**Is passing within 60 calendar days realistically achievable with this strategy, or would it
require unacceptable risk?**

It would require unacceptable risk, and even then it would not be reliable. At the largest size
the daily-loss stress test permits, the chance is 7.4% to 9.7%. Reaching 25% requires 1.2%/sd,
where a same-day gap on both pairs costs 1.48 times the daily allowance. Reaching 36% requires
1.5%/sd, where it costs 1.85 times. There is no point on that curve where the pass probability is
respectable and the rule risk is not.

Recommended: **0.75%/sd, flat across both phases, no restarts, the book as it stands, one $32
payment, and the deadline moved from 60 calendar days to something the distribution supports.**
At 0.75 the book funds on 100% of start dates in 2015-2024 with a median of 112 trading days; the
60-day goal is the only thing standing between him and that.

**Main unresolved risk, unchanged:** every probability here is conditional on the historical
drift. Halve the edge and the 60-calendar-day figure falls from 7.4% to about 4.4%, and the
150-trading-day figure from 48% to something well under 30%. No lever in this report changes
that, and none of them should be used to argue around it.

---

## Files

`v1_variants.py` (variant daily series and the co-gap test), `v2_grid.py` (horizon grid, phase
allocation, frontier), `v3_sel.py` (trade selection through the challenge sim, equal-average
splits, restart counts, horizon curve). Outputs `out_v_horizon.csv`, `out_v_alloc.csv`.
