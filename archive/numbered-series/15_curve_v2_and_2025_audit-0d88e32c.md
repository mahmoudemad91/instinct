# The pass-by-day curve, re-issued with 2025 rebuilt, and what 2025 touched

**Reissued 8 December 2026, 21:15 EET.** The failure decomposition now carries all four members at
every horizon, because the firm's inactivity rule was verified today and it changes two rows:
180 days from 59.0% to 58.6% and 250 days from 81.6% to 81.1%. The completion-time section is
recomputed with the rule enforced, and it now says the book does not fund every attempt even with
unlimited time. Nothing else moved: the 60, 90 and 120 rows, the start count, the sd, the cap and
the 2025 audit are unchanged.

8 December 2026. Supersedes the curve in `13_curve_and_coverage.md`. Section 1 is the rebuild and
the corrected numbers. Section 2 is the audit of every statement in the record that rests on 2025.
Section 3 answers whether the 2025 holdout still exists. Section 4 is the completion-time
distribution, which was in the first version of `13_curve_and_coverage.md` and has been moved here
and recomputed on the current book.

---

## 1. The curve, corrected

**The problem, stated plainly.** The challenge simulation built its daily series from the filtered
trade list, and that list ended 2024-12-31. Every 2025 day in the series was therefore a zero. That
did three things: it made ten monthly start cohorts in 2025 look like flat failures rather than
unknowns, it diluted the daily standard deviation from 1.7784R to 1.7366R, and it made the
"2025 blind year" statements in the record unreproducible. A year excluded honestly is worth more
than a year included as zeros, so 2025 is now rebuilt rather than zero-filled.

**The rebuild.** 2025 pair-days reconstructed from the minute panel, which does hold 2025 for both
pairs (186,495 GBPUSD bars and 186,431 GBPJPY bars in 2025). The replay was validated before use:
run on 2024 it reproduces the live trade list exactly, 258 of 258 GBPUSD and 259 of 259 GBPJPY, with
direction, entry price and exit reason agreeing 100%. The prior-day range was rebuilt from a fresh
daily pull and checked against the stored 2024 series: correlation 0.99924 on GBPUSD and 0.99923 on
GBPJPY, mean absolute difference 0.007 in R.

Result for 2025: 514 pair-days, of which **144 pass the filter (28.0%)**, mean +0.2815R per trade,
+40.5R in total over 111 traded days. Unfiltered 2025 was +0.0203R. The keep rate is lower than the
long-run 34.7% because 2025 simply had fewer wide prior days, which is the filter behaving as
designed rather than a defect.

**The curve.** Monthly starts restricted to those with a full 179-business-day runway, so every
horizon uses the same starts.

With 2025 rebuilt, 3,740 filtered trades over 5,478 days, daily sd 1.7666R, 244 starts:

| calendar days | business days | per-phase pass | 95% CI | timeout | inactivity | daily | static | continuous floor | 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| 60 | 43 | 7.4% | [4.0, 11.1] | 91.8% | 0.8% | 0.0% | 0.0% | 11.5% | [7.5, 15.5] |
| 90 | 64 | 23.8% | [18.0, 29.8] | 74.6% | 1.6% | 0.0% | 0.0% | 31.6% | [25.4, 37.7] |
| 120 | 86 | 36.5% | [29.1, 43.9] | 61.5% | 2.0% | 0.0% | 0.0% | 42.2% | [35.7, 48.8] |
| 180 | 129 | 58.6% | [52.0, 64.8] | 38.9% | 2.5% | 0.0% | 0.0% | 61.9% | [56.1, 67.5] |
| 250 | 179 | 81.1% | [72.5, 88.9] | 16.4% | 2.5% | 0.0% | 0.0% | 82.8% | [74.6, 90.3] |

The five failure members sum to 100% at every horizon. **Inactivity is the firm's rule that breaches
an account with no completed trade in 30 consecutive calendar days**, and it was added on
8 December after the rule was verified from the firm's own pages. It is why the 180- and 250-day rows
read 58.6% and 81.1% here rather than the 59.0% and 81.6% first published: the rule removes 0.4 and
0.5 points at the long end and nothing measurable below 120 days. The filtered book's longest gap
between completed trades is 69 calendar days, 15 July to 22 September 2009, with a second of
32 days that autumn, so a live account running this book through 2009 would have been closed twice.
The daily-limit and static-floor columns are 0.0% at every horizon: lengthening the clock does not
make the risk rules bite, because the deepest drawdown from a phase start is 5.4% against a 10%
floor. Every failure at every horizon is a timeout or an inactivity breach.

Excluding 2025 entirely, 3,596 filtered trades over 5,217 days, daily sd 1.7784R, 232 starts:

| calendar days | business days | per-phase pass | 95% CI | timeout | inactivity | daily | static | continuous floor | 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| 60 | 43 | 6.9% | [3.4, 10.7] | 92.2% | 0.9% | 0.0% | 0.0% | 10.8% | [6.9, 14.7] |
| 90 | 64 | 23.7% | [17.9, 29.9] | 74.6% | 1.7% | 0.0% | 0.0% | 31.0% | [24.6, 37.5] |
| 120 | 86 | 36.6% | [28.9, 44.4] | 61.2% | 2.2% | 0.0% | 0.0% | 41.8% | [35.0, 48.8] |
| 180 | 129 | 58.6% | [52.1, 65.5] | 38.8% | 2.6% | 0.0% | 0.0% | 62.5% | [56.5, 68.8] |
| 250 | 179 | 81.5% | [72.4, 89.2] | 15.9% | 2.6% | 0.0% | 0.0% | 83.6% | [75.0, 91.5] |

**The interval method, stated so a third party can reproduce it.** Every interval above is a
95% bootstrap over start years: the unit is the calendar year of the start date, resampled with
replacement 10,000 times, seed 7. The intervals published in the first version of this document
came from a run of that bootstrap whose configuration was not recorded. They are not
reproducible and have been replaced. Every point estimate in both tables reproduces exactly
under the stated method, and the two series give the same interval for the same horizon wherever
the underlying data are the same, which is the check that the method is being applied
consistently.

**How 2025 was built, first pass and second.** The 2025 trades were rebuilt from the minute panel
without the book's gap convention on the first pass: all 247 of the year's stop exits were booked
at exactly -1.0000R, where the 2005-2024 book fills at the stop or at the crossing bar's open
when the market gapped through it, whichever is worse. Rebuilt with the convention, one of the
247 changes, by -0.0054R on 15 July 2025, and the year moves from +0.2815R to +0.2814R per trade
and from +40.5335R to +40.5282R in total. The daily sd stays 1.7666R, one R stays 0.4245% of
equity, and no figure in either table above moves at the precision it is quoted. The corrected
trade file is `orb_trades_2025_gapfix.csv`.

**What changed and what did not.** The 60-day number moves from 7.8% to **7.4%** with 2025 rebuilt
and 6.9% without it. The earlier 7.6% was the zero-filled series. The shape is unchanged: the
deadline still sits below the tenth percentile of completion time, the curve is still steepest in
the first thirty days after it, and the two conventions are still furthest apart at short horizons
(4.1 points at 60 days, 1.2 at 250). The per-phase figure remains the headline; the continuous
floor stays as a labelled upper bound.

**One number to carry forward.** The book's own daily sd over 2005-2025 with 2025 real is
**1.7666R**, not 1.7366R. That raises the size slightly and is still above both harnesses' 1.58 to
1.66, so the ceiling arithmetic does not move.

---

## 2. Everything in the record that rests on 2025

| statement | where | reproducible from a file that exists? | does the conclusion survive without it? |
|---|---|---|---|
| Exit study: 2025 row of 221 trades at +0.158R, and the same in the independent-confirmation column | `08_findings.md`, exit study tables | **No.** No 2025 trade-level file was saved. The numbers cannot be re-derived from disk, though a 2025 book can now be rebuilt | **Yes.** The exit study's verdict was that no exit variant moved the challenge number, and that was measured on 2005-2024 across every period. 2025 was confirmatory, and the rebuilt 2025 book is positive (+0.2815R filtered), so it does not contradict the verdict |
| Candidate 1: 2025 block of 402 pooled trades at -0.225R and 29 selected-cell trades at -0.423R | `10_candidate1_sweep.md`, sections 9 to 15 | **No**, same reason, and the rebuilt 2025 count is 514 pair-days against its 402, so the two panels are not the same object | **Yes.** The rejection rested on the cost exclusion of 57% and on failing dev, val and frozen independently. Removing 2025 leaves every one of those grounds intact |
| "2025 is the only independent confirmation in the record" | `09_new_strategy_audit.md`, section on data limits | The claim about the design is reproducible; the numbers behind it were not saved | **Yes**, and it is now stronger, because 2025 can be rebuilt from the minute panel |
| "2025 contributes ten starts, all pass 0%" | my own curve, yesterday | **No.** It was an artefact of zero-filling | **Retracted.** Replaced by section 1 above |
| "The trail and the time exit were negative in every period including 2025" | `11_final_record.md` | **No** | The conclusion (no exit variant adopted) survives on 2005-2024 alone. The 2025 clause should be struck, and I have struck it |

**The one thing that does not survive is the wording, not the finding.** Every 2025 clause in those
documents is now marked as resting on a panel that was not saved. Neither the exit study's verdict
nor candidate 1's rejection changes, which matches the reasoning he was given. If he wants the 2025
columns restored rather than retracted, the rebuilt 2025 book in section 1 is the replacement and
the two affected tables can be recomputed on it.

---

## 3. Does the 2025 holdout still exist?

**Yes for the bars, no for the trade record.** The minute panel on disk carries 2025 in full for both
pairs: 186,495 GBPUSD bars and 186,431 GBPJPY bars in `m1_`, and 263,926 and 263,808 in the wider
`m1w_` panel, through 2025-12-31. What was never saved is the 2025 *trade list* that the exit study
and candidate 1 were run on. That list can be rebuilt, and has been, to the standard in section 1.

So the holdout is **restorable but not pristine**. It has been seen: the exit study and candidate 1
both looked at 2025, and I have now looked at it again while rebuilding. For the replication that
means 2025 cannot serve as a virgin confirmation year. The honest options are to hold back a
different period for the new instruments, or to treat the three crosses as the out-of-sample test
and state that 2025 was already used on the incumbent book. I will put that choice in the
preregistration rather than assume it.

---

## 4. How long a pass actually takes

The curve above measures fixed windows. This measures the other end: the same book with no deadline
at all, so every start eventually finishes, and the distribution of how many business days that
takes. 244 monthly starts, per-phase convention, current book, 0.75% per sd.

| convention | starts | pass with no deadline | ended on inactivity | median | 10th | 25th | 75th | 90th | longest |
|---|---|---|---|---|---|---|---|---|---|
| fresh account, Phase 2 at purchased size | 244 | 97.5% | 2.5% | **108** | 49 | 65 | 162 | 204 | 288 |
| continuous floor, cumulative target | 244 | 98.0% | 2.0% | **101** | 41 | 57 | 157 | 196 | 287 |

In calendar days at this book's 261 trading days a year the medians are 150 and 141, and the 90th
percentiles are 285 and 274. Given unlimited time the book does not fund every attempt: 2.5% of
starts still end on inactivity, because no deadline removes the 30-day rule.

**Where the deadline actually sits.** 7.4% of the fresh-account starts finish inside 43 business
days, and 11.5% of the continuous-floor starts do. So the 60-day deadline is at roughly the seventh
percentile of completion time under the firm's phase structure, and the twelfth under a continuous
floor. The first version of this analysis said "below the 10th percentile in both conventions",
which was wrong for the continuous case, and it used 229 starts rather than 244. The shape of the
finding is unchanged and it is stronger stated exactly: a 60-day window catches the fastest run in
thirteen, not the fastest tenth.

**The curve is steep immediately after the deadline and flat after about six months.** 7.4% at 60
days, 23.8% at 90, 36.5% at 120, 58.6% at 180, 81.1% at 250. The first extra 30 days are worth more
than any three of the improvements in the optimisation list, and they cost nothing: the deadline is
a term of the product, not a property of the book.

**The two conventions diverge most at the short horizon**, which is the horizon in question: 4.1
points apart at 60 days, 7.8 at 90, 5.7 at 120, 2.9 at 180, 1.2 at 250. The phase structure matters
most for fast runs, because a fresh Phase 2 floor is what stops a fast Phase 1 from carrying through.

**What this does not say.** It does not say the objective should move. It describes the shape of the
time constraint the objective sits on and stops there. The 60-day objective is his, and the number
above is the cost of it, not an argument against it.
