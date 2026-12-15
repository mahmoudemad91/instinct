# Method: how a rule gets tested here

Written 2026-12-11. This is the procedure that actually produced tonight's results, written so
someone else could run it without the person who wrote it. It is deliberately mechanical. The parts
that are judgement are marked as judgement.

The rule underneath all of it: **a number is only worth what the test around it is worth.** A t of 3
on a rule chosen after seeing the data is worth less than a t of 1.5 on a rule frozen before it. Most
of this document is about protecting the second number.

---

## 0. The order of operations

Nothing below may be reordered. The order is the method.

1. Write the rule down, exactly, including what it does at every branch.
2. Write the pass bar and the forbidden variants down.
3. Hash both files. Record the hash and the time.
4. Recover or write the code, then reproduce a number that is already known.
5. Run the decision cell.
6. Run the sensitivities that were written down in step 2.
7. Report gross and net separately, with the sample's limits stated.
8. Record the result in the register and the ledger, pass or fail.

Steps 1-3 are the ones people skip, and skipping them is what makes a later result unreadable.

---

## 1. Write the rule down before anything else

A rule is written down when a second person could implement it and get the same trades. If any of
these is unanswered, the rule is not written down:

- Instrument, feed, and the exact session the timestamps live in.
- Entry trigger, and the exact price a fill is assumed at (bar open, bar close, the extreme, the
  next bar's open).
- Stop placement, and what happens when the bar opens beyond the stop.
- Target, and what happens when a bar touches both target and stop.
- Time exit, and which bar that is when the session's last bar is missing.
- Filters: minimum bars in the window, one trade per day or not, what happens on a bar that breaks
  both sides.
- Cost: what is charged, on how many fills, at what price.

**The test for "written down":** the document must contain the sentence that decides each branch.
Tonight's close book did; tonight's reclaim did not, and it is the one book this programme could not
reproduce independently (see the audit report, section 4).

---

## 2. Write the bar down, and make it arithmetic

A bar that is not a number is a wish. Three forms, in order of preference:

1. **A t-statistic threshold set by the number of trials.** For one pre-registered cell, |t| 3.3. For
   the best of N cells, the Bonferroni-style threshold: N=126 gives 4.3. Write the N down before the
   run; if the grid size is not known in advance, the bar is the family-wide one.
2. **A mean-size bar in the rule's own units.** The programme's is +0.0678R, the FX book's own
   per-trade edge. It stops a rule passing on a t produced by a huge sample of a trivial edge.
3. **Tail and sign items**, because a mean is not a distribution: median above zero, mean positive
   after removing the best 1%, and beating a direction shuffle at the 95th percentile of 200
   replicates.

A rule passes only if it clears the substantive items. The reporting items (frequency, cost per R)
are reported and never gated.

**A threshold has to come from the distribution it filters.** F3 froze a compression cut at 0.5 before
the ratio's distribution had been measured. The first percentile of that ratio is 0.53 at 21 sessions and
0.63 at 63, so a cut at 0.5 selects 0.44% of sessions: the family produced four trades in twenty-six
years and tested nothing. A filter stricter than the data's own first percentile is not a strict filter,
it is a definition that was broken before it was strict. Measure the distribution, take the cut from a
stated percentile, and print the fraction of sessions the filter keeps.

**A clause added after the table is seen is declared with the table and can only tighten.** The 200-window
qualification floor arrived after the producer had seen the numbers. That is acceptable for one reason
only: it can reject and never promote, and it was declared in the same breath as the table. A clause that
could promote is a new search and needs its own cells.

**Write the forbidden variants down in the same file.** They are the rescues you will want when the
number comes back flat: a weekday filter, a regime filter, "only when the prior day fell", a
neighbouring parameter, a different exit. Naming them before the run is what makes it possible to
say later that they were not chosen. Tonight's overnight register did this, and it is why the
Tuesday number is recorded as forbidden rather than as a finding.

---

## 3. Hash it

The hash is the timestamp. Without it, "pre-registered" is a claim.

    sha256sum REGISTER_<rule>_<date>.md > REGISTER_<rule>_<date>.sha256
    date -u +%Y-%m-%dT%H:%M:%SZ

Put both in the report and in the ledger row. If the register is amended after a number exists, say
so in the document and re-freeze with a new hash: the QQQ register was corrected and re-frozen at
05:47 tonight, and the document says exactly that. An amended register that says it was amended is
worth more than a clean one that quietly changed.

**The hash recorded is the hash of the bytes the run used, and every superseded issue is kept.** A hash
that names bytes nobody can produce is the same failure as an artefact that never existed, one step along:
it looks like a timestamp and certifies nothing. So record the hash of the file the run actually read, and
when an issue is superseded keep it, label it, and state its role: frozen, draft, or superseded-by-what.
Deleting a superseded issue destroys the only means of telling the two apart, and a programme that cannot
show which of its own files was in force has no pre-registration at all. This was tested on the first wave
the rule governed: the register held a hash for the pre-amendment copy while the frozen hash belonged to the
re-issue, and the mismatch was caught only because both files still existed.

**The file on disk is the artefact. A design approved in conversation is not a pre-registration.**
The carry wave ran with the design frozen in a chat message and the register file written afterwards;
the file says so in its own section 10, which is the right way to handle it and the wrong way to have
started. Nothing about the numbers looks wrong when this happens, which is why it is invisible unless
someone asks where the artefact is. So: **no run starts until a hashed file exists on disk.** If the
design is settled in conversation, the first action afterwards is to write it down and hash it, before
any data is touched.

---

## 4. Reproduce a known number before trusting a new one

Before any new result, the code must reproduce a number that already exists and was not produced by
this code path. Tonight's QQQ run did this first: the recovered code reproduced 1,589 / +0.0214 /
t 1.13, 455 / -0.1081 / -2.66 and 1,723 / -0.0120 / -1.75 to four decimals before a single QQQ
number was computed.

Read that list again, because one of those numbers was wrong. The 455 / -0.1081 was reproduced
exactly, and it was an inverted result (section 4.1). Reproducing the author's own figure certifies
that the code path is the same one that produced it. It certifies nothing about the arithmetic
inside it. Both checks are needed, and they are not the same check.

If it does not reproduce, fix the copy, not the target. If it still does not reproduce, the honest
report is "does not reproduce under stated conventions", followed by the size of the gap. That is
what the USDJPY ORB rebuild said, and it is why R01 in the register carries two contradictory
numbers instead of one.

**For an independent auditor the rule is the opposite and stronger:** write your own implementation
from the rule text. Sharing the author's code cannot catch the author's bug. Tonight's audit was
built that way and agrees with the producer to four decimals on three of six books, which is
evidence about both implementations.

### 4.1 The one-line inversion, and the test that catches it

The reclaim book reported -0.1081R a trade on 455 trades, a loss, negative in six of seven years.
The true figure is +0.0349R, a small positive that cannot be separated from zero. The trades were
right. The prices were right. The cost line was right. One line was wrong:

    gross = (entry - exit_p) / risk * side          # negation of the truth
    gross = side * (exit_p - entry) / risk          # correct

For a long and for a short alike, the first is the exact negative of the second, so every stop was
booked +1.000R and every target -1.000R. The defect had come in with recovered code, which is why
nobody had questioned it: the trade count, the dates, the exit reasons and the cost per trade were
all correct, and the mean was a plausible size.

**Why it is invisible in aggregate.** It preserves every absolute value. The trade count is right,
the distribution of |R| is right, the cost is right, the drawdown is nearly right. It only swaps the
sign of each trade, so a book that wins 51% of the time reads as a book that wins 49%, and the two
are not far apart in a table of eight books. Nothing about the headline looks impossible, which is
exactly why it survived.

**The test, which takes one second and needs no data:**

    python3 audit/trade_list_sign.py <trade list>.csv

It recomputes R from each row's own entry, stop and exit and compares the sign with the published
`gross_R`. Two signatures: mean gross R on stops positive and on targets negative is an inversion;
sign agreement below 0.05 is an inversion. Run it on every trade list before quoting any mean from
it, including your own. The counterpart defect, a swapped target and stop test, shows up as a win
rate near 1.0 and is caught by printing the win rate beside the target and stop hit rates.

**The mirror case, and it hides in a column label.** A side flag that never negates produces a long
series wearing a short label. Nothing in the output looks wrong: the numbers are the right size, the cost
is charged, the wall is plausible, and only the label is false. The test is to derive the short wall
independently from a raw tape and check that it differs from the long one, which for a trending instrument
it almost always will: on the tapes here, WTI's short side has no positive net at any horizon against a
long wall of 21 sessions, and UST10's short side likewise against 63. If the two agree, the flag is not
being applied. Check it before any file carrying a side column is used, not after.

The same one-line test distinguishes the third failure, which is a sign applied to the whole expression
rather than to the price return. For a cell with gross and carry already side-signed:

    short = -long - 2 * cost        correct
    short = -long                   sign applied to the whole net
    short =  long                   sign not applied

The wave-five FX tables failed the first form and passed the second: the short side was credited the carry
and credited the cost, so modern USDJPY at five sessions printed -3.26 where the correct value is -8.92. The
deviation is exactly twice the cost, which in those tables is 60 to 9,000bp, so the test separates the cases
with no reference to what anyone remembers the code doing. It holds on 210 short rows in each wave-three
table, on seven fx5 return tables and on 48 rows in wave6_insample. **Print it as a check, not as a
diagnosis after a suspicion.**

**The rule underneath both.** A mean is not evidence that the arithmetic that produced it is right.
Recompute the smallest unit, one trade, from prices the author did not hand you.

### 4.2 A mean of a ratio is not a level

Same family of error, one step further in. A cost per trade charged as a fraction of price is a ratio,
and when it is charged as spread over price the ratio's mean is a **harmonic** mean of prices, not a
price. Recovering a "constant price per venue" from the fact that net is linear in spread therefore
gives a number that is arithmetically real and economically meaningless: the linearity holds because
the spread enters linearly, not because the price is fixed.

The episode: net was exactly linear in spread on all thirty venue-level rows, the implied per-venue
constants were stable and plausible, and they read as a fixed price in the cost model. The cost model
was floating all along, charging 2 x spread / entry price x 1e4 per window. The tell was in the
distribution and not in the mean: per-window cost at one spread ran 5.51 to 78.05bp, median 32.27, on
6,216 windows. A constant cannot produce a fourteen-fold range.

**The test.** Before naming a number recovered from an aggregate as a level, plot or tabulate the
underlying per-item values and check that the recovered number sits inside their range and near their
centre. If the aggregate is a ratio of two varying quantities, say which mean it is. Then check the
recovered constant against the data it is supposed to describe at more than one horizon: a genuine
level reproduces at every horizon, a mean of a ratio moves when the sample of ratios moves.

**Why it matters even when nothing moves.** Here no wall moved, because a wall is a test on a mean net
and the mean cost is the same under either convention. The error was in the reading, not in the result,
and it still cost a hand-off: a false defect report went out against the producer's tool. A wrong
explanation of a right number is a defect in the audit.

### 4.3 Print the tape beside the number, every time

A recompute against a raw tape prints four things on the face of the table, not in a note: **the tape's
own row count, the tape's first date, the tape's last date, and the file's sample window.** If the file's
window is a prefix of the tape, that is visible in the table instead of being found three hand-offs later.

The episode that bought this rule: two venue recomputes reproduced the producer's file to the hundredth
at all five horizons, and the file's samples turned out to be the first 6,217 rows of a 9,326-row tape and
the first 10,656 of 15,984. The numbers were right and the coverage was not what the table implied. A
matching number is evidence about the arithmetic; it is silent about which rows the arithmetic ran on.

When the window is short, test the missing years rather than assuming they agree. On both venues here the
one-session result held on the excluded years, which converted a question into a fact and cost two lines
to run.

Then ask the second question, which is not about arithmetic at all: **is this number a claim about the
sample or about the instrument?** A wall, a drift or a hit rate measured on the segment where the cells
were found is a claim about that segment. Report it as one, or rerun it on full history before it flags
anything. The case: every one of thirty venue walls was computed on that venue's search window, the 2/3
split segment, and reported without saying so. Rerun on full tapes, seven of the thirty move and one
disappears entirely, sterling going from a 63-session wall to no positive net at any horizon because its
post-2007 drift is negative and the search window stopped in 2007. The arithmetic was right on every row.
**A right number about the wrong window is an artifact, not a correction,** and the two belong in
different places in a register.

---

## 5. Count every trial, including the ones already spent

A t of 3.3 means nothing if 6,000 cells were tried first. The programme's count is about 6,672
cells, and the bar follows from the count, not from the day's mood.

- Count cells, not rules. A grid of 3 widths x 3 exits is nine.
- Count the sensitivities as cells unless they were written down as sensitivities in advance.
- Count the descriptive tables that could have produced a candidate. Tonight's weekday table could
  have; it counts as one cell even though nothing was traded on it.
- Keep the count in one place (the ledger) and quote the total in every register.
- **Quote the count with the bar, every time.** They are one number in two forms: 8,274 cells gives
  0.05/8,274 = 6.043e-6 a trial, which is |t| 4.5249, carried **up** to 4.53. Round up, never to nearest:
  the moment the count moves the derived bar moves with it, and rounding down hands the difference back
  as leniency. Quoted apart they drift, and a bar that outlives its count is how a 3.3 ends up applied
  to an 8,274-cell programme.

---

## 6. Charge cost as the instrument charges it

This is where most of tonight's corrections came from. Four traps, each with the instance that
caught it.

### 6.1 A fixed spread is a constant number of points, not a constant fraction

His broker's spread is a constant **1.00 index point**. As a fraction of price that is 0.0277% at an
86-dollar ETF in 2014 and 0.00597% at a 400-dollar ETF in 2024. A model that applies today's fraction
to 2014 undercharges by 5.4x, and the bias is toward a false positive.

The fix: transfer the constant, not the fraction. On QQQ the transfer is 1.00 index point x the
median QQQ/NDX ratio 0.023955 = **$0.02395 per share per fill**, constant in dollars at every date.

Check it level-matched, not pooled: the pooled fraction sits at a 19,733 index level, so comparing
it to 2024's 16,500 level gives a 16% error that is arithmetic, not a defect. Level-matched they
agree to 1.4%.

### 6.2 Carry is charged per calendar day, not per trading day

`swap_long -7.33` with `swap_mode 5` means 7.33% a year on notional, which is **0.02008% per calendar
day**. A Friday-to-Monday night pays three days for one night's drift. Take the day count from the
date difference, never from an assumption. Tonight that produced 1.388 days per night on average,
which is 39% more carry than a naive one-day charge.

**And carry is not independent of the signal, so it does not cancel.** A one-sided cell was approved on
the premise that adding carry cancels exactly in the excess. It does not: on 28 of 307 cells the excess
changed sign when carry was added, and it moved by up to 113bp. The reason is structural rather than
noisy: trend and breakout entries cluster exactly when the rate differential is at an extreme, so the
carry series is correlated with the entry timing, and a one-sided cell is precisely where that
correlation has nothing to cancel against. Charge carry as a dated series per calendar day, then report
the excess with and without it, and never as one constant per pair. When a cell is described, say which
side it is on: a price bet with a carry tailwind is not a carry trade, and on the cells that mattered
here carry was 6% to 36% of the return.

### 6.2b A generated-tick run charges the spread in its bar history, not his live spread

The MT5 tester does not invent a spread. It takes the one recorded in the symbol's history, and his
history is thinner than the live market by a factor of two to four: the USDJPY cell paid a mean 0.44
pips, a median 0.30, and **0.12 in 2021**, against a retail account that quotes something near 1.0
to 1.6. So the run is not free and it is still flattered, which is the harder case to spot: a zero
spread is obvious, a 0.44 pip spread looks like a real cost.

What that does to a result. The same cell is +0.0523R at the spread its history charged, +0.0213R
floored at 1.0 pip, +0.0052R at 1.3, and -0.0109R at 1.6. Break-even at 1.40 pips round trip. Any
MT5 number from him carries this bias until the symbol's spread is set to a realistic constant, and a
result quoted before that is an upper bound, not an estimate.

Two mechanics that decide whether the adjustment is right:

- **Read what the export actually charges.** In his file, `gross_R_fills` equals the raw fill-to-fill
  price move and `net_R_money` is gross minus commission and nothing else. The spread is not
  itemised; it is already inside the fill prices.
- **A round trip pays one spread, not two.** Entry at one side of the bid-ask and exit at the other
  pays the spread once. Adding it per side doubles every sensitivity row and moves the break-even
  from 1.40 pips to 2.8. Get this wrong in the flattering direction and a dead cell reads as
  break-even.

### 6.2c Ask which side of the cost wall the holding period sits on, before running the cell

The measured answer for a long NASDAQ-100 position at this broker, 1994-2025: a random single session
is **-7.43bp net at t -3.85**, a random three-session hold is **-0.46bp net** because +19.45bp of drift
meets 19.91bp of charge, and a random month is **+58.98bp net**. The wall sits between three sessions
and a month, so any candidate whose holding period is below it is dead on arrival whatever its signal.

State that in the pre-registration, in one line: "this rule holds N sessions, the wall on this venue
sits between three sessions and a month, so it is on the losing side unless the signal covers X bp." A
cell that cannot clear the wall has one honest outcome, and saying so before the run is worth more than
the run.

The wall is a property of the venue and the instrument. A lower cost per unit of notional moves it, and
conclusions from this tape must not be carried to another venue by analogy.

### 6.2d A constant that moves between two issues is a snapshot, not a parameter

The five-minute line sized GBPJPY positions at a single USD conversion rate. That rate was the last close of a
one-minute JPY series read at build time, so the same code produced **161.473 at 08:21 and 161.462 at 08:27**,
and each was applied backwards over 59 sessions. No table moved, because R is in risk units and cost enters as
basis points of notional, so every R in the file was right while the lot sizes were wrong by up to about 3% in
the months where the rate had travelled furthest. **A 0.007% move in a conversion rate was a 2.4% move in lot
size.**

The tell is that the change looks small, undeclared and directionless until you check what it multiplies. So
the rule is: **a number that changes between two issues of the same file is a snapshot, not a parameter.** A
parameter has a declared source and per-row provenance, and the test is reproducibility, not care: build the
file twice on different days and diff it. If anything moves, the number needs a source on the row rather than
a value in the code.

---

**Never import a cost from a retail source.** A candidate that reached the programme on 11 December put
retail cost at 2 to 3 pips on cable; the measured figure here is 0.44. That gap is the size of the error
carried by any cost assumption taken from a forum, a broker's marketing page or a rule of thumb rather than
from the tape being traded. A cost imported from a retail source is not conservative, it is a different
question.

---

### 6.3 Do not charge a cost the trade does not pay, and do not skip one it does

- The ETF pays no swap. Charging it makes the ETF look worse than it is; skipping it makes the CFD
  comparison dishonest. Print both and label the inapplicable one.
- Commission exists on the FX book: 0.6 pips round turn. Leaving it out flattered the cable leg by
  0.019R a trade and the yen leg by 0.035R, which was 31-35% of each leg's result.
- Where the feed carries a measured spread, use it at the fill bar. Where it does not (before
  2023-07-17 on his CFD, everywhere on QQQ), write "modelled" in the same sentence as the number.

### 6.4 Cost sensitivity is part of the result, not an appendix

Run every book at 2x and 4x the modelled cost, and report the slippage crossing point in the
instrument's own units. The ORB's headline +0.0214R crosses zero at **1.03 index points per fill**
against a 1.0-point spread: that single number decides whether the rule is tradeable, and it belongs
next to the mean, not on page nine.

**And a condition applied identically to a cell and its control cannot change an excess.** Gold's register
made qualification conditional on a 10bp-per-fill conservative panel, and the condition was vacuous: the
spread is charged to the cell and to its control alike, so raising it moved both means by the same amount
and left the excess and its t exactly as they were. It printed, it passed, and it meant nothing.

So a cost-robustness condition has to change the cell's own net, or it has to be a breakeven cost. Before
registering one, write down which of the two means it moves; if the answer is both, the condition is
decoration and the register is claiming a test it does not perform. And when a registered condition turns
out to be empty, disclose it rather than patch it: replacing it after the run is forbidden, and an empty
condition is a fact about the registration, not a licence to edit it.

### 6.5 A flag belongs to the basis where it can vary

The tick line carries `price_ok` and `cost_ok`, and the five-minute line does not. That is not an omission to
be repaired: on the tick basis the cost is either observed or the row is unmeasured, so the flag varies and
carries information. On the five-minute basis the cost is modelled on every row by construction, so `cost_ok`
would be 0 on all 767 rows and `price_ok` 1 on all of them, and neither would tell a reader anything the feed
column does not already say. Adding two constant columns would be a schema change under the data, which the
register forbids, in exchange for nothing.

**A field missing because it does not apply is a fact about the basis; a field missing because nobody wrote it
is a defect.** Say which one it is whenever a column is absent, or the next reader will add an empty column and
call it a fix.

---

## 7. Report gross and net separately, always

Gross tells you whether the effect exists. Net tells you whether it is yours. Tonight produced all
three cases and they mean different things:

- **Positive gross, killed by cost**: the ORB on NDX100 (+0.0422R gross, +0.0214R net) and the
  overnight drift (+5.457bp gross, +1.143bp net, cost 4.31bp). These are cost problems.
- **Negative gross**: the same books on QQQ, and the close book (-0.0029R gross with the spread at
  307% of it). These are not cost problems, and no cost model can rescue them.
- **A gross effect that is entirely beta**: overnight drift's +125.4% cumulative against buy-and-
  hold's +246.1% over the same window. The test that catches it is whether the leg earns more per
  unit of exposure than the intraday leg; on the ETF the margin is 5%, which is not a margin.

---

## 8. Cross-check against a second feed

One feed cannot validate itself. The second feed answers two questions: does the effect exist
elsewhere, and does my data agree with an independent record of the same instrument.

- Fix the tolerances **before** the run. Tonight: 10% on trade count, 5pp on win rate, 0.05R on mean.
- Report each metric separately. Nine of nine inside tolerance is a stronger statement than "the
  feeds agree".
- Expect the differences you predicted and say so in advance. The reclaim's 8.8% count gap was
  written into the register before the run because the CFD's prior range includes the overnight and
  the ETF's does not.
- A disagreement in **sign** inside tolerance is still worth naming. Tonight the ORB was +0.0272R on
  the CFD and -0.0008R on QQQ over the same sessions, inside tolerance, and the write-up says it
  cannot attribute the gap.
- **Admit a new tape on same-series routes and one independent instrument, and score the second one in a
  form that can fail.** Gold's tape was checked three ways against copies of the same series (12,315
  overlapping sessions with the FRED mirror, identical on 12,058 and half a cent at worst; 354 days against
  the WGC copy, identical; 14,066 rows against a 2023 capture of the same LBMA file, identical) and then
  against a different instrument, GC=F. The same-day return correlation is only **0.4182**, which reads as
  a bad series until the shift test and the horizon ladder are applied: shift -1 gives **0.6047**, and the
  correlation climbs to **0.8796 weekly, 0.9654 monthly, 0.9863 quarterly** with a level ratio median of
  **1.00062**. A series that correlates at 0.99 quarterly and sits at a level ratio of 1.0006 is the same
  market seen at a different hour: 10:30 London against a 13:30 New York close. **The shift test plus the
  horizon ladder is what separates a timing offset from a bad series**, and it is why a low same-day
  correlation is not by itself a rejection.
- **Say how a family handles undefined values before it runs.** Gold carries 242 runs of identical
  consecutive values covering 534 rows, mostly before 1980, the longest 22 sessions at 35.20 in March 1968
  while the Gold Pool held the price. History rather than a defect, and it makes long zero-return stretches
  where a z-score is undefined. A family that needs one states in its register how it treats them, and a
  zero is never substituted for an undefined value.
- **Construct the series you cannot get rather than assuming it.** Dividends for the S&P 500 were built
  as the total-return index minus the price index, which is arithmetic on two published series. A
  constant yield would have been the constant-price mistake again, a level standing in for a
  distribution, and it would have been invisible in the result.

---

## 9. State what the sample cannot support

Every result ships with three sentences:

1. **What it can support.** "The reclaim is positive in six of seven years, which is not a
   sample-size problem: the years agree."
2. **What it cannot.** "Seven years is 1,600 trades and the standard error on the mean is 0.019R, so
   the interval on +0.0214R runs from -0.016 to +0.059. Sixteen trades carry it."
3. **Whether there is a holdout.** "There is no holdout inside this panel; every number is out of
   sample against the FX work and in sample against nothing else." Say which one you got.
4. **How many times that holdout has been read, and by which panels.** A holdout is evidence only while
   it is unread, so the reads are part of the result rather than bookkeeping: the NDX tape has been read
   43 times and a pass from it is worth less than a pass from a tape nobody has touched. Count reads per
   panel, never as one programme total, and open a row for every fresh tape at zero so the spending is
   visible from the first look.

### 9.1 A long-only result in a rising index needs its unconditional control

A long position held for a fixed period in an index that went up over the sample is paid partly for
the calendar and partly for nothing. The pre-FOMC work states its control explicitly: the
unconditional 48-hour return over the same window, entry at the same hour, exit 48 hours later, on
non-overlapping pairs. On the NAS100 leg that control is **+15.47bp at t 1.83**, against an event
mean of +63.98bp, so a quarter of the gross is drift and the event excess is +42.95bp. Without that
line the row would read as a +64bp edge when it is a +43bp one, and the difference is the whole
argument about whether anything is there.

Three things to get right when running it.

- **Non-overlapping matters.** 48-hour holds taken every day overlap by half, which inflates the count
  and deflates the standard error.
- **State the selection rule, because it decides the answer.** Two conventions on the same QQQ tape:
  every second session with the exit exactly two calendar days later gives n 736 at +12.92bp, while
  a greedy skip after each pair gives n 523 at +28.86bp. The difference is not noise. The greedy skip
  locks the sample onto Monday entries (466 of 523), and the drift is weekday-dependent: Monday
  +24.1bp, Tuesday +13.6bp, Wednesday +2.0bp in the balanced sample. Print the entry-weekday mix
  beside the control mean before quoting it.
- **The pair count is part of the result.** The registered +13.33bp at t 2.12 over 736 pairs and my
  +12.92bp at t 2.05 over the same 736 agree on n exactly and on the mean to 0.4bp, which is the
  level of agreement that says two implementations are measuring the same object. An earlier 40%
  gap in n between us was two conventions, not an error, and the convention is the thing to compare
  first.

Also state the data's own defects. The March 2020 misalignment in the 8-year overnight file, the
2014-2017 provenance of the QQQ file, the pre-2019 corruption in Yahoo FX daily data that manufactured
a fake Parabolic SAR edge: each is a fact about the evidence, not a footnote.

### 9.3 A control is matched, or it is not a control

An excess is a difference of two means, so both means have to be of the same thing. Two requirements, and
the second is the one that catches the error:

- **The control draws its side from the same distribution as the cell.** For a both-side cell that means
  the same long/short mix, not an even split. A cell that is 73% long differenced against a 50/50 control
  measures the mix, not the rule.
- **The mix is printed beside every excess number.** This is a rule, not a note, because it is the part
  that would have caught the defect on sight. A number with no mix beside it cannot be checked by a reader
  who was not in the room.

The case: four both-side cells were reported positive at +72.37, +17.38, +71.64 and +0.08bp against a
pooled control, and called the first consistent sign in the programme. Against a control matched to each
cell's own mix they are +55.94 at t 1.99, +66.36 at t 1.55, -22.95 at t -0.90 and -6.26 at t -0.14: two up,
two down, nothing near the bar. The cells were 59% to 84% long in an index that rose many-fold.

**Write the bias as a formula, because the shorthand gets the sign wrong.** `bias = (w - 0.5) x (L - S)`,
with w the cell's long share and L and S the unconditional long and short control means over the segment.
The second factor is the sign of L - S, **not the direction of the market**; the two come apart as soon as
carry is in the arithmetic. On EURUSD on the modern panel, w - 0.5 is minus a half and L - S is negative, so
the bias is positive and the printed excess was the flattering one, in a segment where the carry-adjusted
long side lost money. "More long in a market that rose" is a shorthand for the case where L - S happens to
be positive, and it produces the wrong sign wherever it does not.

Positive bias means the excess is overstated and the null is conservative; negative means understated and
the null less safe. Say which case a wave is in rather than letting a general sentence cover both, and put
the number that bounds it in the same sentence. A reassuring direction with no ceiling is a comfort, not a
finding: here the closest any cell comes to the bar on a matched control is 2.13, then 2.08, so the
zero-qualifier verdicts stand on a margin a reader can check.

**Where a control value cannot be computed, it stays nan.** A cell whose control is nan carries no bias
until it can be computed from the tape; a zero is never substituted for an unknown, and a number is never
taken from a side the cell does not have. The case: three wave-six F3 cells printed nan controls and were
left as nan rather than silently scored as zero bias, and the one all-short cell whose bias was
undeterminable was sent back for L and S to be computed unconditionally rather than estimated. Nan is
invisible while it works and fatal when it does not, because a substituted zero reads as a measured zero.

### 9.2 A wall past 21 sessions carries its window count in the same cell

Horizons are measured on non-overlapping windows stepping by the horizon, because overlapping windows
inflate the count and deflate the standard error. The cost of that choice is that the count collapses at
the long end: on a 6,217-session tape the 63-session column is 98 windows and the 252-session column is 24.

So any wall, t or mean quoted beyond 21 sessions puts its window count in the same cell as the number:
`63s (98 windows)`, not `63s`, or it does not print at all. A reader who sees 63 sessions and no count
assumes the thousands of sessions above it. **Under 200 windows is weak and is labelled weak.** Seven of
thirty venue walls failed that test, and three of those seven moved most when rerun on full history, so
the flag earns its keep.

Where the wall itself sits on that column, the cell says the claim is weak in the same breath: UST10 has
its mid-spread wall at 63 sessions on 169 windows, and sterling had one at 63 sessions on 145 windows
until the full tape removed it.

**A large excess on a few windows is the number a reader will quote, so the window count goes in the same
sentence as the number, not beside it.** The case: a four-window NDX cell whose corrected excess is
486.11bp, under both the 50-window floor and the 200-window flag. Quoted alone it reads as the best result
in the programme. Quoted with "four windows" it reads as what it is.

### 9.4 Test a guard against the worst input it is meant to refuse

**A guard that cannot fire is worse than no guard, because its presence is read as protection.** So every
guard in this register names the worst input it exists to refuse, and carries one test showing that input
refused by that guard rather than by something upstream. A guard with no such test is recorded as
**untested**, which is a different and honest state from working.

**The case that produced the rule.** The recorder added a guard refusing any feed with more than 15% flat
bars, then wrote a test to prove the guard refuses a flat feed. The 100%-flat feed was refused, but for the
wrong reason and with the wrong row: the cap was applied after the range had formed, so a feed flat from its
first bar returned "zero-width range" before reaching the guard, wrote a row with no flat measure on it, and
named the range rather than the feed. **The worst input took a path around the guard; only a merely bad one
reached it.**

**This programme's guards are exactly that kind.** The window floor can be bypassed by a cell that fails
earlier for another reason and never reaches it. The nan rule can be bypassed by a cell that errors before
the control is computed. The hashed-artefact-first rule can be bypassed by a run that starts from a file that
exists but is stale. In each case **the failure looks like a pass**, because the guard is never consulted and
nothing reports that it was not consulted.

The test is not "does the guard exist" and not "does a bad input get refused". It is: **feed the worst input,
and check that the row says the guard refused it**, by name. A refusal that arrives from upstream is a
different refusal, and it is the one that hides the hole.

---

## 10. The mapping problem, or how a transposition becomes a new parameter

Moving a rule from one instrument or session to another is where a test quietly turns into a fit.

- **Write one principle, apply it to every rule.** Tonight: "the London cash session 08:00-16:00 is
  replaced by the US cash session 09:30-16:00 ET, and every clock anchor is an offset from the
  session open or close." One principle applied three times is a mapping. A decision per rule is a
  search.
- **Do not scale a parameter to compensate for the new session.** The reclaim's prior range is 6.5
  hours on the index against 8 in London, which makes sweeps easier to clear. Scaling the depth
  threshold would have been a new parameter; it was not scaled, and the write-up names the
  consequence.
- **Do not truncate an exit the data cannot represent.** The close book's block is 15:00-17:00 ET and
  its exit is the 17:00 roll. The feed has no 17:00 bars. Truncating to the last available bar would
  silently change the trade; instead the block moved to the last two hours of the cash day and the
  document says the rule is weakened and why. **If the mechanism cannot be represented, say so and
  label the result as a weakened test, not as a test of the original.**
- **A second application of the same mapping is a second weakening.** The close book took the
  mapping again on QQQ. That is recorded in the QQQ register as a named difference before the run,
  not discovered afterwards.
- **Fitted parameters do not travel.** Strategy A's 0.9074 threshold is the 60th percentile of a
  2005-2014 GBPUSD/GBPJPY distribution. Importing it onto an index is a fit looking for a home. The
  correct action is to leave the rule untested and say why.

---

## 11. The three questions that catch most of the errors

Ask these of any result before it is reported, in this order:

1. **What would this number be if the rule had no edge?** If the answer is "about the same", the
   result is a cost or beta artefact. Tonight: the USDJPY ORB's placebo at -0.492R against the rule's
   -0.523R, and the 15-minute NAS100 box at the 53rd percentile of a random-box null.
2. **What happens if I remove the best 1% of trades?** If the sign flips, the result is a tail, not an
   edge. Tonight: ORB +0.0214R to -0.0128R; QQQ ORB -0.0592R to -0.0865R.
3. **How many times has this been tried?** If the answer is more than a handful, the bar is not 2.

A result that survives all three is worth writing up. A result that fails any of them is still worth
writing up, with the failure named, because the next person will otherwise run it again.

---

## 12. What to do when the answer is "nothing works"

Say it once, plainly, with the number, and then say what would change the answer. Tonight's honest
version: the binding constraint is the wrapper, not the idea. A 1.0-point spread and 7.33% carry are
priced for someone trading a few times a week, and the edges that survive publication are smaller
than that. The shape that survives is a specific entry, a specific exit, and a few trades a month,
not a family.

Do not fill the gap with a new family that has not been registered. The register exists so that the
next idea starts from what is already known rather than from zero.

---

## Appendix: the pre-registration template

    # Register: <rule name>
    Frozen <date time> <tz>, BEFORE any number. SHA-256 <hash>.

    ## 0. The rule, exactly
    <every branch from section 1>

    ## 1. Data and session
    <feed, file, timezone, session, completeness filters>

    ## 2. Cost, itemised
    <spread: measured or modelled, per fill; commission; swap per calendar day; slippage>

    ## 3. What is reported
    <n, win rate, mean, median, t plain and Newey-West, total R, cost R, drawdown, per-year>

    ## 4. The bar, fixed now
    1. <t threshold and its justification by trial count>
    2. <mean-size bar>
    3. <survives 2x cost>
    4. <tail: best 1% removed>
    5. <replicates on the second feed, with tolerances>

    ## 5. Forbidden after the fact
    <the list of rescues that will not be run>

    ## 6. What this cannot support
    <holdout status, panel limits, data defects>

---

Written 2026-12-11. Applies to every future test in this programme.
