# Independent reproduction of the 11.6% sixty-day pass probability

> **Correction, 8 December 2026, 16:53.** Two things below were wrong and are fixed here.
>
> **(1) The book is the same book.** My 2015-2024 filtered book is 1,519 trades, 151.9 a year,
> which is the builder's 151.9 exactly. My "180 a year" is the 2005-2024 annualisation. Section 6c
> compared a twenty-year annualisation against a ten-year one and called it a threshold mismatch.
> **Section 6c is withdrawn.** Same book, same 0.9074 cut.
>
> **(2) My headline was mis-sized.** The 9.6% below applied the record's sd constant (1.690) to a
> book whose own daily sd is 1.7784, which sizes every position 5.2% larger than the book's own
> volatility allows. Sized consistently, on the book's own sd, the number is **7.5% (18 of 239,
> 95% CI 4.2-11.3)**. The builder's independent two-phase harness gives **7.6% (250 starts, CI
> 4.0-11.5)**. The two builds therefore agree to 0.1 points, and the two-point gap between 9.6% and
> 7.6% was entirely my mis-sizing. **The defensible figure is 7.5%, and the honest bracket is
> 7.5-9.6%, which is the spread between two sizing conventions rather than uncertainty about the
> model.**
>
> One item remains open and it is a risk point, not a probability point: on the same 1,519 trades
> over the same window I get a daily sd of 1.786 and the builder gets 1.690. If the live plan sizes
> on 1.690 while the book's real sd is 1.786, every position runs 5.7% above the 0.75%-per-sd rule.

Built from the trade list, not from anyone else's simulation code.

---

## 1. Verdict

**11.6% is not an underestimate, but it is not the number to quote either. Sized consistently my
rebuild gives 7.5% (95% CI 4.2-11.3), which matches the builder's independent two-phase harness at
7.6% (4.0-11.5).** The 9.6% in the body of this report came from applying the record's sd constant
to a book with a larger sd, and is superseded.

I built the simulation from scratch. On 239 monthly start dates over 2005-2024, with both phases
inside one 60-calendar-day window and Phase 2 as a fresh account, my rebuild passes **9.6%** of
starts. 11.6% is inside that confidence interval, so it is not refuted, but it is roughly half a
standard error above my point estimate and every assumption I can vary moves the number down, not
up. The one variation that lands on 11.6% is restricting the starts to 2015-2024, which gives
**11.8%**. That is the sharpest single statement I can make about this number: **11.6% is what the
last decade gives, not what twenty years give.**

I found no coding, mathematical or assumption error that materially understates the achievable
probability. I looked for them specifically, in the places the brief names. Two things would raise
the number materially, and both require the firm to work differently from how its own rules page
says it works. Section 7 has them.

---

## 2. What I actually simulated, and from what

**The attached trade list is the unfiltered book, not the filtered one.** This matters for
reproducing anything, so I state it first. It has 5,159 rows, 2015-01-02 to 2024-12-31, mean net R
**+0.0674**. The filtered book's mean is about +0.4. Row for row, those 5,159 rows are identical
(max |diff| 4e-16) to the unfiltered book in the earlier trade file. So the list is the raw
Strategy A book, and the filter has to be applied by me.

The filter is the prior day's range divided by its 20-day average, above 0.9074. The attached files
do not contain that series for 2025, so **my reproduction covers 2005-2024 and cannot reach 2025**.
The earlier daily file (2004-2024, with range and ATR per pair) does contain it, and that is what I
used.

| | my filtered book | the record's filtered book |
|---|---|---|
| sample | 2005-2024 | 2005-2025 |
| trades | 3,596 (180/yr) | 3,314 (152/yr) |
| daily mean | +0.284 R | +0.243 R |
| daily sd | 1.778 R | 1.690 R |
| worst day | -4.023 R (15 Jul 2014) | -5.625 R (5 Aug 2014, claimed) |

The two books are close but not identical. **I could not reconstruct the record's exact book**, and
section 6 explains why that is itself a finding. Where the record's own sd constant (1.690) is used,
I use it, so the sizing is comparable even though the book is not.

**Mechanics, spelled out.** All of these are my own implementation:

- 1R = the entry-to-stop distance. net_R is after costs, so costs are already inside every number.
- Size: dollar risk per 1R = 0.75% × current equity ÷ sd, with sd = 1.690. One R is 0.444% of
  equity. This scales with equity, so it compounds.
- Phase 1: equity from 0, target +8%, static floor −10%, daily rule 3%.
- Phase 2: **a fresh account**, equity from 0 again, target +5%, its own −10% floor. This is the
  reading the record uses and the one the firm's rules support (section 6).
- Daily rule: a breach if the day's loss reaches 3% of the day's opening equity. The firm measures
  from the higher of opening balance and opening equity; the book closes everything by 16:00 London,
  so there are no overnight positions and the two are always equal.
- Target checkpoints are **end of day, with all trades closed**. The firm's rule is explicit:
  "To pass either phase, the profit target must be reached with all open trades closed." So checking
  the close is correct, not a simplification. I tested the alternative (running peak of realised
  P&L within the day) and it would add nothing legitimate: it exceeds the close by more than 0.5R on
  14% of days, but those moments always have a trade still open, so they do not count.
- Window: 60 calendar days from the start date, both phases inside it. I also ran the brief's
  literal 43 business days, which gives a slightly lower number (below).

**Result.**

| | value |
|---|---|
| starts | 239 monthly (first business day of each month, 2005-01 to 2024-11) |
| passed both phases inside 60 calendar days | **9.6%** (23 of 239) |
| 95% CI, year-block bootstrap | **5.8% to 13.4%** |
| static-floor breaches | 0.0% |
| daily-rule breaches | 0.0% |
| still open at day 60 | 90.4% |
| median day when it passes | 32 (record: 36) |

The median passing day is the strongest evidence that my mechanics match theirs. A model that gave
Phase 2 its own window, or that carried Phase 1's balance forward, would produce a very different
number and a very different median. Mine lands within four days of theirs.

---

## 3. Every difference between my build and 11.6%

Each row changes one thing from my primary. Nothing here is an optimisation; these are the eight
checks in the brief.

| change | pass | static | daily |
|---|---|---|---|
| **primary: 60 calendar days, sd 1.690, fresh Phase 2** | **9.6%** | 0.0% | 0.0% |
| 43 business days instead of the calendar window | 9.2% | 0.0% | 0.0% |
| sd from my own book (1.778) instead of 1.690 | 7.5% | 0.0% | 0.0% |
| sd from 2005-2014 only, no look-ahead | 7.5% | 0.0% | 0.0% |
| Phase 2 continuous, keeping Phase 1's balance | 16.3% | 0.0% | 0.0% |
| Phase 2 given a fresh 43-day window | 28.5% | 0.0% | 0.0% |
| 60 trading days instead of 60 calendar days | 26.9% | 0.0% | 0.0% |
| **starts 2015-2024 only** | **11.8%** | 0.0% | 0.0% |
| starts 2015-2024, sd from 2015-2024 | 8.4% | 0.0% | 0.0% |
| starts 2005-2014 only | 7.5% | 0.0% | 0.0% |

Two observations. First, **the two variants that would inflate the answer are both ruled out by the
firm's rules**, and the record correctly did not use them. Second, **the honest uncertainty in this
number is bigger than the gap between 9.6% and 11.6%**: the sd constant alone is worth 2.1 points,
and the decade is worth 4.3.

The decomposition, which shows where the difficulty actually sits:

- Phase 1 alone, inside the window: **38.9%** of starts.
- Both phases: **9.6%**.
- Median day Phase 1 completes: 27. Median day both complete: 32.

So the account clears 8% nearly four times in ten, and then has about fifteen days left to make 5%
more. That is the whole challenge, and it is a clock problem, not a risk problem.

---

## 4. The risk rules cannot bind at this size

This is the one part of the 11.6% that I can verify analytically rather than by simulation, and it
is solid.

| rule | fires at | closest the book came |
|---|---|---|
| daily 3% | 6.76 R of loss in one day | worst day 4.02 R |
| static 10% | 22.53 R of cumulative loss | never approached in any window |

The book holds at most two positions at once, and a single position is capped at 1R of risk, so the
worst a day can do from stops alone is −2R = 0.89% of equity. Getting to 6.76R needs both legs to
gap through their stops by more than 3R each. The worst single trade in twenty years is −3.31R. So
a daily breach requires a day worse than anything in the record, on both pairs at once.

**This means the 0.0% breach rates in the record are structural, not luck, and the exact treatment
of the risk rules in the simulation does not affect the answer.** That is a genuine robustness
result in favour of 11.6%, and it also means the user's 3% daily setting is doing no work in this
model. The 10% floor does slightly more work: it needs 22.53R of cumulative loss, which is about
2 standard deviations of a 43-day window, and it never fired in 239 starts.

---

## 5. Starting-month effects

The 11.6% average is a blend of very different windows, and the spread is the largest single source
of uncertainty in what any individual attempt will experience.

| start month | starts | passed within 60 days |
|---|---|---|
| January | 20 | 0% |
| February | 20 | 5% |
| March | 20 | 0% |
| April | 20 | 10% |
| May | 20 | 10% |
| June | 20 | 25% |
| July | 20 | 15% |
| August | 20 | 25% |
| September | 20 | 25% |
| October | 20 | 0% |
| November | 20 | 0% |
| December | 19 | 0% |

Twenty starts per month is a small sample, so no single cell should be read as precise. The shape
replicates what the seasonality work already established on a much larger sample: April to September
carries the drift, October to March does not. A December start is 0 in 19 attempts here and 0 in 270
windows on the larger test. **The average of 11.6% is not what a December start faces.**

---

## 6. Errors I did find

None of these understate the probability. Two of them matter for how the number is quoted.

**a. The attached trade list is unfiltered, and the brief says it is filtered.** 5,159 rows at
+0.0674R per trade is the raw book. Anyone re-running this from the attachment without applying the
filter will get a much worse result and think the number is wrong.

**b. The record's worst-day figure belongs to a different book.** It says the filtered book's worst
day is −5.625R on 5 August 2014. Both trades on that date are *below* the filter (prior-day ratios
0.835 and 0.586), so that day is the **unfiltered** book's worst day. The filtered book's worst day
is −4.023R on 15 July 2014. A related claim, that the worst day is "1.6 sigma, which is 1.2% of
equity", matches no book I can build: the filtered book's worst day is 2.38 sigma and 1.79% of
equity. These are documentation errors in the risk narrative. They do not change the probability,
because the daily rule is four sigma away either way, but the risk paragraph should not be quoted as
written.

**c. Withdrawn.** I originally reported that the stated threshold did not produce the stated book.
That was a window comparison error on my side: 180 trades a year is my 2005-2024 annualisation and
151.9 is the 2015-2024 annualisation of the same 3,596/1,519-trade book. Same book, same cut. The
real remaining discrepancy is the sd (1.786 mine against 1.690 theirs on the identical 1,519
trades), which is a sizing question rather than an identification question and is flagged at the
top of this document.

**d. 43 business days is correct.** A 60-calendar-day window starting on a month's first business
day contains 43.4 business days on average, ranging 42 to 44. Using exactly 43 is right, and it is
marginally conservative (9.2% against 9.6%).

**e. The 11.6% is decade-dependent and is quoted as a twenty-one-year average.** My rebuild gives
7.5% for 2005-2014 starts and 11.8% for 2015-2024 starts. Whatever the exact book, that split is
large enough that a single headline number conceals it.

---

## 7. What would make the true number higher, and why neither applies

The brief asks specifically about the phase transition. It is the right question, and it is the
single assumption that drives the largest difference.

**If Phase 2 carried Phase 1's balance** (one continuous account, target 13% in total, floor still
10% below the original start), the number is **16.3%**, because after +8% the account is 18% above
its floor and only needs 5% more. If **Phase 2 were given its own fresh window**, the number is
**28.5%**.

Both would be large understatements of nothing, because both are wrong on the firm's own terms:

- "Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login
  details appear on the dashboard under Credentials." A new account with new credentials does not
  contain Phase 1's profit.
- "If a Phase 2 or Master Account is reset, it restarts from Phase 1." Phase 2 is a separate
  evaluation with its own start.
- The record's own reading is that the firm's worked example computes Phase 2's target on the
  purchased size, not on a balance that already contains Phase 1's profit.

So the model in the record takes the conservative reading of the one assumption that matters most,
and I could not find a legitimate mechanism that pushes the probability up. The only remaining
candidate is a restart: a breached account can be re-bought, and a second attempt inside the same 60
days would add probability. That is moot here, because nothing breaches.

---

## 8. What I would quote, and how

**Defensible number: 7.5%, 95% CI 4.2% to 11.3%, on 239 monthly starts 2005-2024 at 0.75%/sd with
the book sized on its own daily volatility, both phases inside 60 calendar days.** The builder's
7.6% on 250 starts 2005-2025 is the same answer. 11.6% should not be quoted: it is above both
builds and it belongs to an earlier, more generous convention.

Either way it should never be quoted without the start-month table, because the average is a blend
of 0% and 25% and the user will experience one cell, not the blend.

**On whether 11.6% is an underestimate: no.** I could not construct a legitimate variation of the
model that exceeds it. Every error I found either leaves it unchanged or makes it smaller, and the
two assumptions that would raise it are contradicted by the firm's published mechanics.

---

## Files

`v2_repro.py` (data identification, mechanics, primary reproduction, variant grid),
`v2_analysis.py` (decade and month breakdown, bootstrap CI, assumption ledger, risk-rule reach,
intraday marking test), outputs `out_v2_variants.csv`, `out_v2_ledger.csv`.
