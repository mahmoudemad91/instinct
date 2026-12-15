# The extended clock, and evaluation sizing under the ceiling

8 December 2026, 21:10 EET. Items 1 and 2 of the work he asked for on the evening of 8 December:
the pass-by-day curve on a single total clock at five horizons, and whether any evaluation-only
sizing rule raises the 60-day pass probability inside the 0.75% ceiling.

**Nothing here changes Strategy A, its filter, the ceiling or the challenge configuration.** No new
strategy is introduced. The sizing list was written and dated at 21:05 before any of it was run, and
it is attached separately as `16_evaluation_sizing_spec.md`.

**Provenance.** Every number is on the current book: 2025 rebuilt from the minute panel, 3,740
filtered trades over 5,478 days, daily standard deviation 1.7666R, one R at 0.4245% of equity,
244 monthly starts with a 179-business-day runway, the stated bootstrap (start years, 10,000 reps,
seed 7). The 60-day row reproduces the record exactly at 7.4% [4.0, 11.1]. The 180- and 250-day rows
move down by 0.4 and 0.5 points against the curve document because of the inactivity rule in
section 2, which is new.

---

## 1. The clock is unlimited, and it is now verified rather than assumed

The firm's current published rules impose **no maximum time limit on either phase**. He asked for
that to be checked rather than assumed, and it was checked against the firm's own pages on
8 December 2026 rather than taken from our notes. So all five horizons are real: none of the numbers
below describes a window the rules disallow.

## 2. A constraint nobody had counted: inactivity

The same rules breach an account for inactivity when there is **no completed trade in 30 consecutive
calendar days**, and an open position does not stop that clock. It only starts on a completed trade.

**What the book does over 2005-2025.** On the filtered book the longest gap between completed trades
is **69 calendar days, 15 July to 22 September 2009**, and the second longest is **32 days,
25 September to 27 October 2009**. Both sit in the same autumn, a stretch of compressed ranges in
which the filter stopped firing. Twelve gaps reach 20 days, five reach 25, two reach 30, one reaches
40. The gap from account opening to the first trade is 2 days, so the start is not a problem.

A live account running this book through 2009 would have been closed for inactivity twice. That is
not a defect in the replay and it has not been patched: the book, the filter and the sizing are
exactly as they were, and the rule is applied to them.

**Two measures, and they are not the same thing.** The counts below are two different questions and
neither contradicts the other:

- **Runs that ended on inactivity** are the share of the 244 starts whose first terminal event was a
  30-day gap. That is the failure line in the tables.
- **Runs containing a 30-day gap anywhere in the runway** are the share of starts in which such a gap
  appears at any point, whether or not the run had already passed or failed before it. That share is
  larger, because a run that passes on day 20 and then sits out October is counted here and not
  there.

| horizon | runs containing a 30-day gap | runs that ended on inactivity |
|---|---|---|
| 60 d | 1.2% | 0.8% |
| 90 d | 1.6% | 1.6% |
| 120 d | 2.0% | 2.0% |
| 180 d | 2.9% | 2.5% |
| 250 d | 3.7% | 2.5% |

The gap share rises monotonically with the clock, as it must: a longer window contains more
opportunities to go quiet. The failure share rises more slowly and then flattens, because by 250 days
most runs have already finished one way or the other before their quiet stretch arrives.

**What it costs.** Two rows of the curve document move: **180 days 59.0% to 58.6%** and
**250 days 81.6% to 81.1%**. The 60, 90 and 120 rows are unchanged to one decimal. The whole effect
at the short end, growing to half a point at the long end.

## 3. The curve on one total clock, with all four failure members

One clock covering both phases, the firm's phase structure, 244 monthly starts. The failure
decomposition now has four members and all four are shown at every horizon, so the columns sum to
100%: pass, timeout, inactivity, and the two risk-rule failures.

| calendar days | business days | pass | 95% CI | phase-1 | phase-2 given 1 | timeout | inactivity | daily | static |
|---|---|---|---|---|---|---|---|---|---|
| 60 | 43 | 7.4% | [4.0, 11.1] | 36.1% | 20.5% | 91.8% | 0.8% | 0.0% | 0.0% |
| 90 | 64 | 23.8% | [18.0, 29.8] | 48.0% | 49.6% | 74.6% | 1.6% | 0.0% | 0.0% |
| 120 | 86 | 36.5% | [29.1, 43.9] | 61.1% | 59.7% | 61.5% | 2.0% | 0.0% | 0.0% |
| 180 | 129 | 58.6% | [52.0, 64.8] | 77.0% | 76.1% | 38.9% | 2.5% | 0.0% | 0.0% |
| 250 | 179 | 81.1% | [72.5, 88.9] | 92.2% | 88.0% | 16.4% | 2.5% | 0.0% | 0.0% |

Median business days to a pass: 34, 50, 56, 73, 95.

The same table on 2005-2024 (232 starts, daily sd 1.7784R, cap 0.4217%) gives 6.9%, 23.7%, 36.6%,
58.6% and 81.5%, with the same shape in every other column.

**The risk rules never bind, at any horizon.** Daily-limit breaches and static-floor breaches are
**0.0% at 60, 90, 120, 180 and 250 days**. That is the direct answer to his question: lengthening the
clock does not start to make the risk rules bite, because at 0.75% per daily standard deviation this
book's worst day is 2.28 sigma and its deepest drawdown from a phase start is 5.4% against a 10%
floor. Every failure at every horizon is a timeout or an inactivity breach.

**And that is why the long horizon is not simply good news.** At 81% the 250-day number stops being
a statement about the strategy's edge and becomes a question about fit: a book that can sit out an
entire quarter without a completed trade, twice in twenty-one years, is running against a firm that
closes accounts for sitting out a month. The 81% assumes the account survives to day 250. On this
record, in 2.5% of starts it would not have.

**The comparison he is not asking for, and the only lever that is bigger than the book.** Giving each
phase its own 43-business-day clock gives **26.2% [19.8, 32.9]** against 7.4% on one 60-day clock,
with phase 1 at 36.1% and phase 2 given phase 1 at 72.7%. It is also 10.3 points better than a single
120-day window (36.5%), because a fast phase 1 buys a fresh full clock. If he ever wants to raise the
pass probability by changing a term rather than the book, that is where it is, and it is a product
decision rather than a strategy one.

---

## 4. Evaluation sizing: the answer is no, and the mechanism matters more than the answer

**The question.** Can any evaluation-only sizing rule raise the 60-day two-phase pass probability
while staying inside the 0.75% ceiling.

**The frozen list**, written before anything ran, eight rules each a multiplier on baseline size:
V0 baseline; V1 time-linear de-risking (full, then 0.75, then 0.50 across the window); V2 size down
when ahead of pace; V3 profit-lock step-down at +4% and +6%; V4 brake as the floor approaches;
V5 half size when both pairs trade; V6 uniform 0.75x control; V7 trailing 20-day volatility target
capped at full size.

**The prior, stated before the runs.** At 0.4245% per R the daily limit is never touched and the
floor is never approached, so the baseline already sits at the ceiling on every day of the window. If
that holds, the only direction a sizing rule can move is down, and a barrier that is never reached
cannot be made less likely.

**Result A, ceiling read pointwise: no variant may size above the baseline at any time.** One R is
0.4245% of equity for every row, so every multiplier is at most 1.00. The baseline's realised daily
standard deviation in this table is 0.7514% rather than 0.7500%, because the realised figure is
measured over the account-days that exist across all 244 runs and some runs end early, which trims
the tail; calibrating the size to hit exactly 0.7500% gives one R at 0.4238% and the same 7.4%. The
0.19% difference is a measurement artefact, not a breach, and it is stated rather than rounded
away.

| id | realised daily sd | pass | 95% CI | phase-1 | timeout | inactivity | worst day | deepest drawdown |
|---|---|---|---|---|---|---|---|---|
| V0 baseline | 0.7514% | **7.4%** | [4.0, 11.1] | 36.1% | 91.4% | 1.2% | -1.71% | -8.39% |
| V1 time de-risking | 0.6126% | 4.9% | [2.0, 8.2] | 21.7% | 93.9% | 1.2% | -1.71% | -7.74% |
| V2 size down when ahead | 0.7448% | 7.0% | [3.7, 10.6] | 35.7% | 91.8% | 1.2% | -1.71% | -8.33% |
| V3 profit lock | 0.6475% | 2.5% | [0.8, 4.7] | 12.3% | 96.3% | 1.2% | -1.71% | -8.39% |
| V4 floor brake | 0.7514% | 7.4% | [4.0, 11.1] | 36.1% | 91.4% | 1.2% | -1.71% | -8.39% |
| V5 half when both trade | 0.5297% | 1.6% | [0.0, 3.7] | 18.9% | 97.1% | 1.2% | -1.40% | -4.88% |
| V6 uniform 0.75x | 0.5635% | 2.0% | [0.4, 4.1] | 20.9% | 96.7% | 1.2% | -1.28% | -6.29% |
| V7 vol target | 0.6836% | 2.9% | [0.8, 5.7] | 32.0% | 95.9% | 1.2% | -1.71% | -8.09% |

**Nothing improves. Every rule that respects the ceiling is at or below the baseline**, and the two
that match it exactly (V0 and V4) do so because V4's brake never triggers: the account is never
within half a floor-width of the floor, so the rule is a no-op. The largest losses are where the most
risk is withheld: profit-locking (V3, 2.5%), uniform de-risking (V6, 2.0%) and half size on
double-trade days (V5, 1.6%).

Daily-limit breaches and static-floor breaches are **0.0% in every row**. The floor never binds, so
no variant is buying survival, and each one is paying for insurance it does not need.

**Result B, and the reason this needed care.** The convention the optimisation document uses sizes
each variant at 0.75% divided by *its own* realised daily sd, so a rule that de-risks somewhere gets
a larger per-R cap to bring the average back to 0.75%. Run that way:

| id | one R becomes | vs baseline | realised sd | pass | 95% CI |
|---|---|---|---|---|---|
| V0 baseline | 0.4238% | 1.00x | 0.7500% | 7.4% | [4.0, 11.1] |
| V1 time de-risking | 0.5145% | **1.21x** | 0.7500% | **10.2%** | [6.8, 13.9] |
| V5 half when both trade | 0.6006% | **1.42x** | 0.7502% | **8.6%** | [5.1, 12.7] |
| V3 profit lock | 0.5000% | 1.18x | 0.7500% | 5.7% | [2.9, 9.0] |
| V7 vol target | 0.4659% | 1.10x | 0.7500% | 4.9% | [2.4, 8.1] |
| V6 uniform 0.75x | 0.5650% | 1.33x | 0.7500% | 7.4% | [4.0, 11.1] |
| V2 size down when ahead | 0.4276% | 1.01x | 0.7500% | 7.0% | [3.7, 10.6] |

**The gains in this table are bought by exceeding the ceiling, not by sizing better.** V1 shows
10.2%, but it does so at 0.5145% of equity per R in the first third of the window, which is 1.21
times the baseline size and 0.91% of equity per day on this book's 1.77R daily standard deviation.
That is a breach of a 0.75% daily ceiling in the window where the breach is most likely to matter.
V5 is worse in the same way at 1.42x, V6 at 1.33x, V3 at 1.18x, V7 at 1.10x. V6 is the proof: a rule
that uniformly scales everything by 0.75 and is then scaled back up returns **exactly** the baseline,
7.4%, which shows the calibration is shape-neutral and that every difference in this table is a
difference in how much risk is deployed early.

**So there are two readings of the ceiling, and they give opposite answers.** If the ceiling means
"the daily standard deviation of the account's return, averaged over the evaluation", then V1 at
10.2% is compliant and it is a real improvement. If it means "no more than 0.75% of equity per daily
standard deviation at any point", then V1 is out, and so is every other row that beats baseline, and
the answer is no.

I have run it both ways rather than choosing. My reading is the second: the ceiling is a risk limit,
a limit that binds on the average and not on the peak is not a limit, and the first reading is
exactly the mechanism by which the buffer-sizing rows he rejected in the last round produced their
apparent 13.5% to 24.6% gain. The rows that looked good there were also the rows that were carrying
more risk in some window than the ceiling allows. **On the reading he stated, the answer to Task 2 is
no: no evaluation-only sizing rule improves the 60-day pass probability inside the ceiling.**

---

## 5. What I would put in front of him

1. **The clock is the constraint and the risk rules are not.** 0.0% breaches at every horizon from
   60 to 250 days, and every failure is a timeout or an inactivity breach.
2. **Inactivity is a live constraint on this strategy, not a technicality.** Two breaches in
   twenty-one years, both in 2009, the worst 69 days long. It removes 0.4 to 0.5 points at the long
   horizons and it is the reason the 250-day number is 81% and not 82%.
3. **Sizing cannot help inside the ceiling.** The baseline is already at the ceiling every day, the
   floor never binds, and every rule that stays inside the ceiling is at or below 7.4%.
4. **If he wants a bigger number, the term to change is the clock per phase.** One clock per phase is
   26.2% against 7.4%, and it is the only lever found so far that is worth more than ten points
   without touching the strategy.
