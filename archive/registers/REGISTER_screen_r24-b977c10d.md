# Register: low-turnover, non-beta screen. Candidates R24 to R27.

Frozen 2026-12-11 06:38 EET, BEFORE any return in this screen was computed. Four candidates, one
run, no variants. Adds four cells to the trial count, taking it from 6,674 to 6,678.

## 1. Why this screen exists, and the constraint it is built to

Everything that traded often tonight died on cost: the opening-range book, the reclaim book, the
close book. Everything that survived cost turned out to be index beta: the overnight drift, and the
pre-FOMC window once the unconditional 48-hour drift was subtracted. So this screen is constrained to
the only region where neither failure is automatic: **few decisions a year, and a result judged
against an unconditional control of the same holding period rather than against zero.**

Low turnover here means few decisions per year. It does not mean few parameters; it means the rule
fires a handful of times a year and the cost line is a rounding error rather than the main term.

## 2. Tape and sample

**NASDAQ-100 daily close, FRED series `NASDAQ100`, 1994-01-03 to 2025-12-31.** 8,056 sessions, the
holiday rows dropped. This is the only tape used for all four candidates. It has closes and no opens,
so **every entry and exit is the daily close of a named session**, and that is the whole of the
execution assumption.

Rejected as out of scope by the parent's rule and not carried: anything needing an intraday bar, and
anything with a holding period under one day.

## 3. The bar, and why it is 4.5 and not 3.3

Tonight's bar of 3.3 was set for a single candidate cell. This screen is a different question: it is
a search over four new candidates on a programme that has already spent **6,674 trials**. A bar that
ignores the accumulated count would be the same mistake that produces every false discovery in this
literature.

**Bar: |t| >= 4.5 on the net excess.** Derived: with 6,678 trials, a 5% family-wise error rate allows
a per-trial two-sided p of 0.05/6,678 = 7.49e-6, which is |t| = 4.48; rounded up to 4.5. The
expected-maximum approximation sqrt(2 ln 6,678) gives 4.20, so 4.5 is the stricter of the two
standard routes and the one used. Every candidate is judged on the Welch t of its net returns against
its control, and nothing else.

**A null result is the expected outcome and is a valid finding.** Four candidates at this bar, on
this programme, should fail. If one passes, the write-up says why it might still be noise.

## 4. The four candidates

Each is one line of mechanism, one holding period, and a fixed entry and exit bar. None of them is a
book that has already failed, and none is a variant of one.

**R24. Turn of the month.**
Mechanism: scheduled month-end cash flows (payroll-funded retirement contributions, index-fund
inflows, window dressing) hit the tape at a predictable time.
Rule: buy at the close of the **last session of the month**, sell at the close of the **third session
of the following month**. Holding: three sessions. Decisions: **12 a year**, 384 in the sample.

**R25. The pre-holiday session.**
Mechanism: supply thins and shorts cover into a market closure, and the session that ends the day
before a closure carries a risk premium for holding through it.
Rule: let C be the first weekday with no session. Buy at the close of the session **before the last
session before C**, sell at the close of the **last session before C**. Holding: one session.
Decisions: **about nine a year**, roughly 290 in the sample.

**R26. Twelve-month time-series momentum, monthly rebalance.**
Mechanism: information diffuses slowly, so an index that has risen over a year tends to keep rising
over the next month; the same rule also removes exposure in sustained declines.
Rule: at the close of the **last session of each month**, if that close is above the close of the
**same month one year earlier**, hold from that close to the close of the **last session of the next
month**. Otherwise hold nothing. Holding: one month when long. Decisions: **12 a year**.

**R27. New 52-week high at month end.**
Mechanism: anchoring on the previous high and underreaction to good news keeps prices drifting after
a new high is set; the disposition effect supplies the selling pressure that the drift then absorbs.
Rule: at the close of the **last session of each month**, if that close is the **highest close of the
trailing 252 sessions including itself**, hold from that close to the close of the **last session of
the next month**. Otherwise hold nothing. Holding: one month when long. Decisions: **12 a year**.

No thresholds were tuned. R26 uses a zero line, R27 uses the trailing maximum, R24 and R25 use the
calendar as published. There is no parameter in any of the four that a reasonable person would set
differently.

## 5. Cost, his, not the tester's

- **Spread: 1.00 index point per fill, both fills.** In basis points of the entry price:
  `2 x 1.00 / index level x 10,000`, which is 50bp a round trip on an index at 400 in 1994 and 6bp on
  an index at 17,000 in 2025.
- **Swap: 7.33% annual on the long side**, `7.33 / 365 x nights held x 100` bp, which is 2.008bp a
  night. Charged on every night held, including weekends.
- No commission, no slippage. Both lines are charged to the event and to the control identically, so
  they cannot flatter one side.

## 6. The control, and method 9.1

Each candidate is judged against an unconditional control of the **same holding period, same cost,
same swap**:

| Candidate | Control selection rule | n |
|---|---|---|
| R24 | every session, three-session hold, stepping three sessions so windows do not overlap | ~2,685 |
| R25 | every session, one-session hold, which cannot overlap | 8,055 |
| R26, R27 | every month, month-end to month-end hold, which cannot overlap | ~383 |

**Method 9.1 is implemented as: the selection rule is stated in this table, and the entry-weekday
mix of the control is printed beside its mean, and beside the candidate's own entry-weekday mix.** I
do not hold the method document itself, so that is the whole of the implementation and it is stated
here rather than assumed.

The excess is `candidate net mean - control net mean`, and the headline t is **Welch's unequal
variance t** between the candidate's per-trade returns and the control's per-window returns. The
candidate's own plain t is printed beside it.

## 7. What is reported

For each candidate: decisions per year, number of trades, gross mean, cost, net mean, plain t,
control mean and its weekday mix, excess, Welch t, and a verdict in the register-row format:
`R## | rule | tape | n | gross | cost | net | t | excess | Welch t | verdict and rejection reason`.

Nothing is re-run on another window. If a candidate fails, the rejection reason is stated as the
number that killed it, not as a narrative.

## 8. Forbidden

No varying the holding period, the entry bar or the thresholds. No re-running a candidate on a
sub-window after seeing its result. No adding a fifth candidate. No promoting a control or a
decomposition into a candidate. No dropping the 1990s. If the screen produces nothing, the write-up
says so in its first line.

---
Frozen 2026-12-11 06:38 EET. SHA-256 in `REGISTER_screen_r24.sha256`.
