# Independent audit of the filtered ORB book against FundingPips 2-Step Standard

**Verdict: CONDITIONAL GO, at a size below the one the previous report recommends.**
The research result survives an independent rebuild. The recommended size does not: 1.018%/sd is
the exact size at which the book's own 2015-2024 equity path touches the 10% static floor, so it
fails on the only path that actually happened. Nothing above 0.90%/sd is defensible, and 0.75%/sd
is the provisional size.

Three separate answers, as asked:

| | Answer |
|---|---|
| **A. Research validity** | Supported, with material caveats. The filter is validated out of sample; the strategy it filters is not. |
| **B. Operational viability** | Yes at or below 0.90%/sd, no at 1.018%/sd. The firm imposes no clock, so the 60-day target is a preference, not a constraint. |
| **C. Economic viability** | Positive at any plausible fraction of the backtest edge. The fee is 0.5-0.6% of the account and break-even needs a 0.6% payout. It is not the binding constraint. |

This audit was run by an agent that built none of the work. Every number below was recomputed from
the trade-level file, the daily regime file and the shipped code. Where I could not check
something, it says so.

---

## 0. Scope, inputs, and what could not be checked

Inputs used: `orb_regime_trades.csv` (10,375 rows, 2005-2024), `orb_regime_daily.csv` (10,665
daily bars), `orb_regime_all.py` (all six analysis stages), the eight output CSVs, the
FundingPips 2-Step Standard help page and Trading Mechanics page (read live today), the fee
ladder read from checkout today, and the trading-cost model supplied by the cost agent.

Could not be checked, and this matters:

- **The M1 tape and the M15 file.** The trade list cannot be replayed against prices. I accept
  the trade-level file as given and test its internal consistency only.
- **`orb_hist_daily.csv`, the 2005-2014 "rebuilt 21-year series".** Not shipped. The report's
  claim that it matches the trade list to 0.00000R on 2,572 overlapping pair-days is therefore
  unverified. It is also a claim that the fit period was produced by the same code as the
  validation period, which is not the same thing as independent data.
- **The 2bp M15 alignment check.** The M15 file is not shipped. The substitution question in
  part 6 is answered below from the shipped daily file instead, and the answer is not reassuring
  (section 6.2).

---

## 1. Contradictions in the previous report

### 1.1 The p-value was wrong, and the correction does not change the conclusion

The code runs `B=3000` label shuffles and computes `p = mean(null >= observed)`. With 3,000
shuffles the smallest non-zero p expressible is 1/3,001 = 0.00033, and the smallest value the
code can print is 0.0. The report states "p < 0.0001 in all four windows", which is arithmetically
impossible for that permutation count.

I re-ran the same max-statistic test with 50,000 permutations, plus a second version that
permutes whole trading days rather than individual trades (the two pairs trade together, so
trade-level shuffling overstates the independent sample):

| window | n | observed max pairwise gap | exceedances in 50,000 | honest p | day-clustered p (20,000) |
|---|---|---|---|---|---|
| fit 2005-2014 | 5,216 | 0.726R | 0 | 0.00002 | 0.00005 |
| validation 2015-2019 | 2,580 | 0.846R | 0 | 0.00002 | 0.00005 |
| scoring 2020-2024 | 2,579 | 0.761R | 0 | 0.00002 | 0.00005 |
| 2015-2024 | 5,159 | 0.802R | 0 | 0.00002 | 0.00005 |

Not one of 50,000 shuffles reaches the observed gap in any window. The correct statement is
**p = 0.00002 (1/50,001), and p = 0.00005 under day-clustered permutation**. The conclusion
survives; the number in the report was wrong and had to be replaced.

The same error appears a second time and was not flagged: the block bootstrap in section 5 reports
`P(mean <= 0) = 0.000` for the filtered book. With 4,000 replications that value has a floor of
1/4,001 = 0.00025. It should read "≤ 0.00025", not "0.000".

### 1.2 Section 7 against section 7b: not two books, one stale sentence

The user's reading is right that the two figures describe different books, but that does not
rescue the sentence. Section 7 says:

> "On a strict 60-day horizon the probability of +8% before -10% is 0.0-0.9% for every variant at
> every size inside the daily rule, so 60 days cannot distinguish anything here."

From the shipped size ladder, the 60-day pass probability is:

| size %/sd | original book | filtered book |
|---|---|---|
| 0.25 | 0.0% | 0.0% |
| 0.50 | 0.5% | 4.5% |
| 0.75 | 5.6% | 22.0% |
| 1.018 | 16.6% | 39.2% |

"0.0-0.9%" describes the unfiltered book at sizes at or below 0.50%/sd. It is false for the
unfiltered book at 0.75 and above, and false for the filtered book at every size above 0.50. So it
is not a statement about a different book that happens to look contradictory; it is a sentence
carried over from an earlier run at two small sizes and generalised to "every variant at every
size inside the daily rule".

**Was the earlier 60-day finding ever valid for the filtered book?** No. Not at any size it would
be run at. It was valid for the unfiltered book at 0.25-0.50%/sd and was never re-measured after
the filter was introduced. Section 7b, not section 7, is the correct measurement.

### 1.3 Which horizon the reported probabilities use

- Section 5 bootstrap intervals: the whole period, not 60 days.
- Section 7 pass probabilities (100.0%, 98.9%, median 151 days): **full horizon, unbounded days**.
  The median of 151 trading days at 0.50%/sd is the giveaway.
- Section 7b: both, correctly labelled.

So the "P(pass) 100%" figure means "eventually, given unlimited time", not "within 60 days". It
was presented next to a 60-day claim without that distinction.

### 1.4 The phase structure is modelled the wrong way round

The code models phase 2 as a continuation on one balance: phase 1 at +8%, then phase 2 at a
cumulative +13%, with a single -10% floor that never resets.

FundingPips' own page confirms the 8% and 5% targets, and a separate agent confirmed to the
originating thread that phase 2 arrives as a separate account with its own credentials and a
target computed on the purchased size. If the phase-2 balance resets to the purchased size (an
inference from their two passages, not a quoted rule), then the correct model is two independent
accounts, each starting at the purchased size with its own 10% floor. I ran both. The reset model
is the more realistic one and is slightly worse on both metrics:

| at 1.018%/sd | 60-day pass | 60-day static | 60-day median | eventual pass | eventual static | eventual median |
|---|---|---|---|---|---|---|
| report's cumulative model | 39.4% | 0.3% | 38 days | 98.9% | 1.1% | 74 days |
| separate phase-2 account | 30.0% | 0.3% | 42 days | 97.6% | 2.4% | 87 days |

My rebuild reproduces the report's own harness to within RNG noise (39.4 against 39.2 pass, 0.3
against 0.2 static, median 38 both), so the difference between the rows is the phase model, not
the simulator.

### 1.5 The headline Sharpe is an active-day figure

The report's "Sharpe 4.09" is computed on the 1,079 days the filtered book actually trades.
Annualised over the calendar, with flat days included, it is **2.58**. The original book's 0.78
happens to be almost the same either way because it trades on 2,587 of 2,609 days, which is why
the error only shows up on the book that matters. The bootstrap Sharpe intervals in section 5
(3.24 to 4.89) are on the same inflated basis.

2.58 is still a very good number. It should be quoted correctly.

### 1.6 The stated daily standard deviation is not the one used for sizing

Section 7's table prints "sd (R) = 2.725" for the filtered book. The sizing in the code uses the
standard deviation of the daily series with flat days included, which is **1.786R**. The 2.725 is
the active-day standard deviation. Every drawdown and pass number in the report is consistent with
1.786; only the printed label is wrong. Anyone reproducing "1.018%/sd" from the printed figure
would size 34% smaller than the code did.

The practical consequence is worth stating plainly: at 1.018%/sd, **one R of loss costs 0.570% of
equity**, not the 0.374% the printed sd implies.

### 1.7 "-10.00%" is exact because it was solved for

`k_dd = 10 / 9.8218 = 1.0181`. The number 1.018 was not found by testing sizes; it is the size
defined by "make the historical drawdown equal 10%". That makes the table entry "-10.00%" a
tautology, and it means the recommended size sits exactly on the floor rather than safely inside
it. See section 2.6.

### 1.8 Smaller items

- The 13 variants are logged as 13 trials in the ledger, and the report says the permutation test
  covers the five-bucket structure but not the variant choice. That is correct and was stated.
- Section 3's t-statistics (6.87, 6.71) treat trades as independent. Day-clustered, the filtered
  book's 2015-2024 t is 8.53 rather than 9.58. The bucket-level t values are overstated by a
  similar margin. The block-bootstrap interval is the clustered measure and is unaffected.
- Section 7 says "the daily loss limit never binds". It is measured on closed daily P&L only. See
  section 2.3.

---

## 2. The 1.018%/sd calculation rebuilt

### 2.1 What the number means

"k % per standard deviation" means: on a day whose net result is z standard deviations of the
daily distribution, equity moves k·z percent. One R of profit or loss moves equity by k / sd(R)
percent. Everything else follows from that.

### 2.2 The arithmetic, from the trade file

Daily net R is summed by date for the filtered book, laid on all 2,609 business days from
2015-01-01 to 2024-12-31 with zero on days it does not trade.

| quantity | filtered book | original book |
|---|---|---|
| trades | 1,519 | 5,159 |
| active days | 1,079 | 2,587 |
| calendar days | 2,609 | 2,609 |
| mean per trade | +0.499R | +0.067R |
| mean per day | +0.290R | +0.133R |
| sd per day (flat days included) | 1.786R | 2.726R |
| sd per active day | 2.725R | 2.737R |
| calendar Sharpe | 2.58 | 0.78 |
| worst day | -3.308R (-1.85 sd) | -4.361R (-1.60 sd) |
| closed-trade max drawdown | 17.54R (9.82 sd) | 67.32R (24.70 sd) |
| worst-case floating drawdown | 19.62R (10.99 sd) | 69.02R (25.32 sd) |
| max simultaneous open positions | 2 | 2 |
| longest run of days with no trade | 19 | 1 |
| worst single trade | -3.31R | -1.91R |
| share of trades worse than -1R | 48.3% | 56.1% |

Sizes that matter:

- **k = 1.0181** puts the closed-trade drawdown at exactly 10.00%.
- **k = 0.9102** puts the floating drawdown bound at 10.00%.
- **k = 1.6195** puts the worst historical day at exactly 3.00%.

The daily rule therefore binds later than the static floor. That reverses the report's statement
that "the daily rule binds first for the filtered book".

### 2.3 Conventions: what is measured and what is assumed

**Drawdown is closed-trade only.** The daily series is realised P&L summed at the day's close.
There is no intraday mark-to-market anywhere in the analysis. FundingPips computes both the 10%
static floor and the 3% daily limit on equity *including floating P&L*, from the higher of the
day's opening balance or opening equity. Neither rule can be evaluated from a closed-trade series.

I built a bound for the floating case. The book holds at most two positions at once, each risking
1R, so at any moment the floating equity can be at most 2R below the realised path. Adding that
2R to the closed-trade trough gives the worst-case floating drawdown in the table: 19.62R, or
10.99 sd. The truth is somewhere between 9.82 and 10.99 sd; it cannot be pinned down without the
intraday tape.

**The daily loss rule was never evaluated on intraday equity.** The simulator compares each day's
closed P&L to 3% of the opening balance. The reported "P(daily) = 0.0%" therefore says that no
*closed* day lost 3%, not that the rule was never breached. Given the sizing, the gap is large
enough that I do not think the rule would have been breached, but the report presents an untested
claim as a tested one.

**One R is not a hard cap.** 48.3% of filtered trades lose more than 1R and the worst is -3.31R,
so a single stop is not the maximum loss. That is captured in the daily series, which is why the
daily standard deviation is as large as it is, but it means "1R per trade" in the report's prose
is not literally true.

**Simultaneous exposure is not discussed anywhere in the report.** Both pairs are GBP crosses,
opened within the same London window, and the book is in the market with two positions on almost
every active day. The daily standard deviation already contains that correlation, so the pass
simulation is not wrong; but the absence of any exposure discussion is a gap in a section titled
"Risk".

### 2.4 Are the historical drawdowns exact, rounded, or sizing artefacts?

Three separate answers:

- **The 10.00% is exact and definitional**, because the size was solved for it.
- **The 17.54R is a closed-trade figure** on a series that assumes each trade's P&L lands at the
  day's close. It ignores floating excursions.
- **It is not a rounding artefact.** The same drawdown appears at every size in proportion.

### 2.5 The historical path and the bootstrap disagree, and the report resolves it backwards

At 1.018%/sd the 2015-2024 path ends its worst stretch exactly 10.00% down. The bootstrap puts
the probability of ever breaching the static floor at 0.2-0.3%. Both are in the same table.

The report resolves this by saying the bootstrap is optimistic because a block bootstrap rarely
rebuilds the exact losing stretch. That is right, and then it draws the wrong conclusion: it
describes 1.018 as "the only size that is safe on both readings". It is the one size where the
historical reading is a breach. Safe on history means strictly below 1.018, and safe on the
floating measure means 0.91 or below.

---

## 3. Pass probability against time

### 3.1 The clock is not a rule

FundingPips publishes an unlimited trading period for this model. The 60-day horizon is the
user's own goal. The firm's actual constraints are the static 10% floor, the 3% or 5% daily limit,
three minimum trading days per phase (waived entirely when the 3% daily-loss configuration is
chosen, which is the configuration this research was specified against), and a 30-day inactivity
breach.

That changes what a good result looks like. A size that funds in 100 days with a 99% probability
is not worse than a size that funds in 40 days with a 70% probability. The report's framing, where
a slower size is a compromise, is the wrong frame.

The inactivity rule is worth one line: the longest run without a trade in the filtered book is 19
calendar days, so the book is not close to breaching it, but the margin is not large.

### 3.2 The size ladder

Filtered book, 4,000 block-bootstrap paths of 21-day blocks, 3% daily limit, 10% static floor,
phase 2 as a separate account at the purchased size. Historical columns are what the 2015-2024
path actually did at that size. Simulated columns are the bootstrap.

| size %/sd | risk per 1R (% equity) | hist DD closed | hist DD floating bound | hist worst day | 60d pass | 60d static | 60d daily | 60d median (p10-p90) | no clock: pass | no clock: static | no clock: median days |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.75 | 0.420% | 7.37% | 8.24% | 1.39% | 15.6% | 0.0% | 0.0% | 45 (29-57) | 99.7% | 0.3% | 117 |
| 0.85 | 0.476% | 8.35% | 9.34% | 1.57% | 21.3% | 0.1% | 0.0% | 44 (26-57) | 99.0% | 1.0% | 104 |
| 0.90 | 0.504% | 8.84% | 9.89% | 1.67% | 23.6% | 0.1% | 0.0% | 43 (23-57) | 98.6% | 1.4% | 99 |
| 0.95 | 0.532% | 9.33% | 10.44% | 1.76% | 25.9% | 0.2% | 0.0% | 42 (23-57) | 98.3% | 1.7% | 93 |
| 1.00 | 0.560% | 9.82% | 10.99% | 1.85% | 28.7% | 0.3% | 0.0% | 41.5 (22-57) | 98.0% | 2.1% | 89 |
| 1.018 | 0.570% | **10.00%** | 11.18% | 1.89% | 30.0% | 0.3% | 0.0% | 42 (22-57) | 97.6% | 2.4% | 87 |
| 1.05 | 0.588% | 10.31% | 11.53% | 1.95% | 31.8% | 0.4% | 0.0% | 42 (22-57) | 97.4% | 2.6% | 85 |
| 1.10 | 0.616% | 10.80% | 12.08% | 2.04% | 33.4% | 0.6% | 0.0% | 41 (20-57) | 97.0% | 3.0% | 81 |
| 1.15 | 0.644% | 11.30% | 12.64% | 2.13% | 34.8% | 0.8% | 0.0% | 39 (19-57) | 96.3% | 3.7% | 78 |
| 1.25 | 0.700% | 12.28% | 13.73% | 2.32% | 38.8% | 1.5% | 0.0% | 39 (18-56) | 95.4% | 4.6% | 72 |

Every size from 1.018 upward fails on history. 1.00 is inside the floor on closed trades and
outside it on the floating bound. 0.90 is inside both, with 0.11 percentage points of room on the
pessimistic measure.

For comparison, the original book at 0.50%/sd already has a 12.35% historical drawdown and a 12%
bootstrap static-failure rate. The filter is the difference between having a book and not having
one; that part of the previous report is right.

### 3.3 How much of this to believe

The bootstrap pass probabilities are a restatement of the backtest edge, not an independent risk
measure. At zero drift the same book funds only about 32% of the time; at the measured drift it
funds 99.7% of the time. Nothing in the simulation is evidence about whether the drift is real.

The historical drawdown column is the only column built from a path that actually happened, which
is why it should govern the size. The report's own rule, "never describe a size as safe on the
strength of the bootstrap alone", applied honestly, rules out 1.018.

### 3.4 Robustness of the ladder to the data defect in section 6.2

Re-labelling every trade from weekday bars only, and rebuilding the boundaries on weekday bars
(which is what a live implementation would do), gives a slightly weaker book: 1,509 trades,
+0.425R, calendar Sharpe 2.27, drawdown 16.5R. The ladder then reads:

| size %/sd | hist DD closed | no clock pass | no clock static | no clock median | 60d pass |
|---|---|---|---|---|---|
| 0.75 | 7.22% | 99.3% | 0.7% | 130 | 12.2% |
| 0.90 | 8.66% | 98.2% | 1.8% | 109 | 19.8% |
| 1.00 | 9.62% | 97.4% | 2.6% | 99 | 24.6% |
| 1.018 | 9.80% | 97.2% | 2.8% | 97 | 24.4% |

Same conclusion, slightly less flattering numbers.

---

## 4. Statistical validity and the selection surface

### 4.1 The permutation test, corrected

See 1.1. p = 0.00002 with 50,000 permutations, 0.00005 with day-clustered permutation. The test
statistic is the maximum of the ten pairwise bucket differences, which does control the family-wise
error rate over the five-bucket structure. That part of the method is sound.

### 4.2 Clustering

Trades arrive two at a time on the same day in correlated instruments. Day-clustered t-statistics
are 10-15% lower than the naive ones (filtered 2015-2024: 8.53 against 9.58). The block-bootstrap
intervals, which are the numbers that matter, already account for this: +0.378 to +0.621 for the
2015-2024 filtered book.

### 4.3 The selection surface is larger than 13

Thirteen portfolio variants, seven boundary shapes, two rolling windows, three periods. Taking the
13 variants as the honest count and Bonferroni-adjusting the corrected p gives 13 × 0.00002 =
0.00026, still tiny. The boundary shapes and rolling windows are not independent selections
because they were run after the frozen result was in hand, so I would not multiply them in, but
they belong in the description of how many things were looked at.

The single-cut-at-R=1.0 defence is the strongest thing in the report, and it is also slightly
circular: 1.0 sits within 10% of the fitted top-2 boundary of 0.9075, so a cut "with no fitting"
was chosen in the neighbourhood of the fitted answer. It is better evidence than the 13-variant
selection, weaker than the report implies.

### 4.4 A placebo the report did not run, and it is informative

If the effect is a volatility-regime effect, the range from two days ago should carry some of it,
because daily ranges autocorrelate. I shifted the label back one more bar and re-ran the filter:

| period | label from day D-1 (as shipped) | label from day D-2 |
|---|---|---|
| validation 2015-2019 | +0.478R (n=740) | +0.059R (n=737) |
| scoring 2020-2024 | +0.518R (n=779) | +0.081R (n=778) |

The effect vanishes completely at a one-day lag. That is not what a generic volatility-clustering
story predicts, and it is the single most interesting unexplained fact in the whole dataset. It is
not a defect in itself: the effect is specific to the immediately preceding completed session, and
the mechanism section (stop-out rate falling from 56% to 47-50% while stops widen) is consistent
with a genuine one-day follow-through effect. But a reader should know that the effect is a
one-day effect, not a regime effect, and that the report's framing overstates how well it is
understood.

### 4.5 What is genuinely out of sample, and what is not

The boundaries were fitted on 2005-2014 and evaluated on 2015-2019 and 2020-2024. For the
*filter*, that is real out-of-sample evidence, and it is monotone in both later periods with
positive means in all ten individual years (2015 to 2024: +0.615, +0.298, +0.427, +0.441, +0.569,
+0.518, +0.604, +0.344, +0.668, +0.467).

For the *strategy*, nothing is established. The ORB entry, stop, target and clock exit were
developed at some earlier point on data that I have to assume includes 2015-2024. The filter is
validated; the thing being filtered is not. Any statement of the form "this edge is out of sample"
has to say which edge.

---

## 5. Fee and payout economics

### 5.1 The $467 has no surviving source and was replaced, not verified

The figure cannot be reconstructed. The agent that produced it has been deleted, no formula, fee
per attempt, retry assumption or payout source survives, and the only trace is a one-line summary
of a conclusion. Everything below is a rebuild from named inputs. Nothing here confirms or
contradicts $467, because there is nothing to confirm it against.

### 5.2 Inputs, with each assumption labelled

| input | value | status |
|---|---|---|
| Fee per attempt, $5k / $10k / $25k / $50k / $100k | $32 / $59 / $160 / $288 / $544 | **measured**, checkout page, 3% daily-loss configuration, 8 Dec 2026 |
| Fee as % of account | 0.64% / 0.59% / 0.64% / 0.58% / 0.54% | derived |
| Account size | unknown | **assumption**: run at $10k, $25k and $50k; the user has to supply it |
| Phase 1 target | +8% | rule |
| Phase 2 target | +5% on the purchased size | rule, with the reset-to-purchased-size reading flagged as an inference |
| Static floor | -10%, equity including floating | rule |
| Daily limit | 3% | rule (3% configuration, which also waives minimum trading days) |
| Time limit | none | rule |
| Retry | buy a new attempt at full price after a breach | **assumption**; a discounted reset (12% off phase 1) exists and would reduce expected fees slightly |
| Master profit split | 80% bi-weekly (base case), 60% weekly (sensitivity) | rule |
| Payout cadence | every 14 trading days, profit above the starting balance withdrawn, balance resets | **assumption**, approximating the bi-weekly cycle |
| Master survival | same book, same size, breach only on the 10% and 3% rules | **assumption**; ignores the news-profit deduction rule |
| Time from purchase to first payout | about 4 working days of Master onboarding plus the challenge | rule of thumb from the cost agent |

### 5.3 Expected fees per funded account

Expected attempts = 1 / P(eventual funding). Fees are so small relative to the account that
retries barely move the total.

| account | fee | P(funded) at 0.75 | expected attempts | expected fees | P(funded) at 0.90 | expected fees |
|---|---|---|---|---|---|---|
| $10,000 | $59 | 99.7% | 1.003 | **$59.18** | 98.6% | **$59.84** |
| $25,000 | $160 | 99.7% | 1.003 | **$160.48** | 98.6% | **$162.27** |
| $50,000 | $288 | 99.7% | 1.003 | **$288.87** | 98.6% | **$292.09** |

At 1.018%/sd the same figures are $60.45 / $163.93 / $295.08. The fee difference between the safe
size and the recommended size is about $2. It is not a reason to take more risk.

### 5.4 Expected payouts

Master account, filtered book at the same size, 80% bi-weekly split, 250 trading days:

| size %/sd | mean payout, % of account | median | P(at least one payout) | P(still alive at day 250) |
|---|---|---|---|---|
| 0.75 | 24.0% | 23.3% | 99.8% | 99.1% |
| 0.90 | 28.8% | 27.9% | 99.6% | 97.4% |
| 1.00 | 31.8% | 30.9% | 99.3% | 95.1% |
| 1.018 | 32.3% | 31.4% | 99.2% | 94.7% |
| 1.25 | 38.8% | 38.2% | 98.3% | 87.1% |

On a $10,000 account at 0.75%/sd that is about $2,400 in the first year against $59 of fees.

### 5.5 Sensitivity: what if the edge is weaker than the backtest says

I cut the daily drift to a fraction of the measured value, holding volatility constant, and re-ran
both the challenge and the Master account:

| edge retained | P(funded) at 0.75 | expected attempts | expected fees, $10k | payout, % of account, 250 days | net on $10k |
|---|---|---|---|---|---|
| 100% | 99.7% | 1.00 | $59 | 24.0% | +$2,344 |
| 75% | 96.2% | 1.04 | $61 | 18.8% | +$1,814 |
| 50% | 83.1% | 1.20 | $71 | 13.8% | +$1,312 |
| 25% | 40.6% | 2.46 | $145 | 9.6% | +$818 |
| 0% | 31.8% | 3.14 | $186 | 6.4% | +$455 |

Even at a quarter of the backtest edge the fee economics are positive, and they stay positive at
zero edge. That last row is not a free lunch and should not be read as one: it is the option value
of the withdrawal structure. You keep 80% of every positive fortnight and the loss is capped at
10% of the account, so a driftless book still has positive expected withdrawals before it
breaches. That asymmetry is exactly what consistency rules exist to close. The point for this
audit is that the fee model cannot tell you anything about the edge in either direction.

That is the important finding about part 5: **the fee economics cannot discriminate.** They are
positive at every plausible fraction of the edge, so they cannot be used as evidence for the edge.
Break-even needs a payout of 0.54-0.64% of the account; the book produces 24% in a year on the
backtest numbers. The whole question is whether the backtest is real, and the fee model says
nothing about that.

### 5.6 Challenge pass probability is not payout probability

Kept separate throughout, as asked. Passing the challenge is 97-99% conditional on the edge;
receiving a payout additionally requires the Master account to survive its own rules and the firm
to process the withdrawal. The Master simulation puts the first payout at 99.2% conditional on
funding at 0.75%/sd, but it does not model the news-profit deduction, the 4-day onboarding, or any
firm-side discretion.

---

## 6. Implementation and execution audit

### 6.1 The prior-day range is known before the decision, and there is no same-day leak

The labelling takes the last bar strictly before the trade date (`searchsorted(..., side="left") - 1`),
which is correct by construction. I also tested it empirically: if the same-day bar leaked into the
label, the prior-day R would correlate strongly with the same day's R. It does not.

| trade weekday | correlation of prior-day R with that day's R |
|---|---|
| Monday | +0.13 |
| Tuesday | +0.24 |
| Wednesday | +0.19 |
| Thursday | +0.23 |
| Friday | +0.10 |

No leak. The mild positive correlation is ordinary volatility persistence.

### 6.2 The daily data does not agree with itself across the weekend, and this is a real defect

The report states that "Each bar covers 00:00-24:00 UTC of the date it carries" and that for a
Monday trade the prior bar is "the Friday session bar (Yahoo labels some of those Sunday; it still
closes by 00:00 UTC Monday)". That is not what the shipped data shows.

The vendor's last bar of the week is labelled Sunday in some weeks and Friday in others, and never
both (9 exceptions in 522 weeks). In 2015-2024, 258 weeks have Monday to Thursday plus a Sunday
bar and no Friday bar; 181 weeks have Monday to Friday and no Sunday bar.

The Sunday-labelled bar is a shorter session. Its range averages 0.0088 against 0.00997 for a
normal day, and its close chains exactly to the next Monday's open, so it is a genuine partial
session, not the Friday session relabelled. The consequence for the filter:

- 1,173 of 2,064 Monday trades (57%) take their regime label from a Sunday bar.
- Those trades average prior-R 0.76 and put 34% of themselves in the bottom quintile.
- Monday trades with a Friday bar average prior-R 0.91 and are spread evenly across the five
  buckets, as they should be.

So the bottom bucket is systematically over-filled with Mondays labelled from a short session, and
the boundary set was fitted on a distribution that mixes both kinds of bar.

How much it matters: removing Sunday bars from the regime series and rebuilding the boundaries on
weekday bars only changes the bucket of 13.2% of all trades and 44% of Mondays. The filtered book
goes from +0.499R to +0.425R over 2015-2024, Sharpe from 2.58 to 2.27, drawdown from 17.5R to
16.5R. The edge survives; the reported magnitude is about 15% too high.

Two practical consequences. A live implementation cannot reproduce the backtest's labels, because
the artefact is in how the vendor dates bars. And whichever convention is chosen, it must be
chosen once and applied to both pairs and every weekday.

### 6.3 Timezone and daylight saving

The regime variable uses whole UTC calendar days, so DST does not enter it. The London opening
range does shift by an hour against UTC twice a year, but that affects the trade, not the filter,
and the trade logic is unchanged from the original book. No issue found.

### 6.4 The M15 alignment check cannot be verified, and the claim it supports is weaker than stated

The M15 file is not shipped, so the "about 2bp of range on a 66bp day" figure is unverified. Two
things I can say from the shipped file: a 3% range error is not small in this context, because R
is a ratio and a uniform 3% shift in the numerator moves every trade's R by 3%, which reclassifies
trades sitting near a boundary; and the weekend issue in 6.2 is a much larger labelling error than
3% on 44% of Mondays. The substitution is probably safe for the body of the week and is not safe
at the weekend.

### 6.5 Applied consistently to both pairs

Yes. One boundary set, both pairs. The gradient appears in both (High: GBPJPY +0.431R, GBPUSD
+0.425R; Extreme: +0.627R and +0.553R).

### 6.6 Costs and slippage

The backtest's cost is the difference between gross and net R, averaging 0.0379R per trade, which
on a stop of about 20.5bp is a round-trip cost of 0.78bp. The measured FundingPips cost model gives
0.59-0.80bp round trip for GBPUSD and 0.91bp for GBPJPY, with a recommended modelling figure of
0.35bp per leg for majors and 0.75bp per leg for crosses. So the backtest sits at the optimistic
end for GBPJPY by roughly 0.02R per trade.

Sensitivity, all on the filtered book, 2015-2024:

| stress | mean R | total R |
|---|---|---|
| as shipped | +0.499 | +757.7 |
| costs x2 | +0.461 | +700.1 |
| costs x3 | +0.423 | +642.5 |
| +1bp round-trip slippage | +0.450 | +683.9 |
| +2bp round-trip slippage | +0.401 | +609.1 |

Each 1bp of round-trip cost or slippage is worth 0.049R, because the stop is only about 20bp.
Realistic slippage on stop-entry and stop-exit orders of 0.5-1.5bp per leg takes the mean to
roughly +0.42 to +0.45R. The book is not cost-fragile, but the margin is thinner than the headline
suggests, and the previous report never states its cost assumption.

### 6.7 Sizing against the firm's limits

At 0.75%/sd, one R is 0.420% of equity. On a $10,000 account that is $42 per trade, about 1.7 lots
of GBPUSD on a 19bp stop, roughly 22:1 leverage against the 1:100 cap. Two positions open at once
is 0.84% of equity, inside the 3% daily limit with room. At 0.90%/sd it is 0.504% per trade and
1.01% for two positions, which is worth noting because the Master account's Striking System treats
a 1% loss on a single trade idea as a warning threshold (it applies to the On Demand 100% split,
not the bi-weekly 80% used here).

One practical constraint the report does not mention: FundingPips caps a single order at 20 lots.
At $100,000 and 1.018%/sd the required GBPUSD size is about 23 lots, so the cap would bind and the
achievable size on that account is about 0.88%/sd in one order, or the position has to be split.

### 6.8 Rules the backtest does not model

- **News deductions on the Master account.** Profits from trades opened or closed within 5 minutes
  of a high-impact event on an affected currency may be deducted. The book enters between 08:00 and
  10:00 London, which is when UK and euro-area data lands. This is a live, unquantified deduction
  risk that the backtest cannot see.
- **No overnight holding on the 2-Step Standard Master** without the Swing add-on. The book is
  intraday and exits by 16:00-17:00, so this is not binding.
- **Inactivity.** 30 consecutive days without a completed trade breaches the account. Longest
  historical run for this book is 19 days.
- **Master onboarding**, about 4 working days between passing and the first trade on the funded
  account, which lengthens the purchase-to-payout clock beyond the challenge.

---

## 7. Conclusions and decision

### A. Research validity

**Supported for the filter, not for the strategy.**

The filter's out-of-sample evidence is real and it survives everything I threw at it: corrected
permutation p = 0.00002 (0.00005 clustered), monotone bucket ordering in two unseen periods,
positive mean in all ten individual years, block-bootstrap interval excluding zero, robust to
tripling costs, robust to removing the weekend-bar artefact, robust to day-clustering.

The caveats are material and belong next to the result: the underlying ORB book's own
out-of-sample status is unknown; the headline Sharpe is 2.58, not 4.09; the effect is specific to
the immediately preceding day and vanishes at a one-day lag, which no volatility story explains;
and the fit-period data is a reconstruction from the same code path, not an independent source.

### B. Operational viability

**Yes at or below 0.90%/sd. No at 1.018%/sd.**

1.018 is the size at which the book's own history touches the 10% floor exactly, and with two
positions open the intraday equity drawdown could have reached about 11.2%. Under a rule written
as "equity or balance cannot touch 10% below the starting size, including floating losses", that
is a breach. The bootstrap's 0.2-0.3% static-failure probability at that size is not evidence to
the contrary; it is a block bootstrap failing to rebuild a losing stretch that is sitting in the
data.

The firm imposes no clock, so the operationally correct question is not "how fast" but "how
surely". At 0.75%/sd the book funds in a median 117 trading days with a 99.7% simulated pass rate
and a historical drawdown of 7.37% (8.24% on the floating bound).

### C. Economic viability

**Positive, and not the binding constraint.**

The fee is 0.54-0.64% of the account, break-even needs a payout of the same size, and on the
backtest's own numbers the Master account returns about 24% of the account in the first year at
0.75%/sd. Even at a quarter of the measured edge the expected value is positive. The economics
cannot fail on fee grounds; they fail only if the edge is not there.

### Recommended sizes

| | size %/sd | 60-day pass | pass with no clock | median days | expected fees, $10k / $25k / $50k | historical DD (closed / floating bound) |
|---|---|---|---|---|---|---|
| **Provisional** | **0.75%** | 15.6% | 99.7% | 117 | $59 / $160 / $289 | 7.37% / 8.24% |
| **Absolute maximum** | **0.90%** | 23.6% | 98.6% | 99 | $60 / $162 / $292 | 8.84% / 9.89% |
| Not recommended | 1.018% | 30.0% | 97.6% | 87 | $60 / $164 / $295 | 10.00% / 11.18% |

The 60-day pass probability at 0.75% is 15.6%, not the 39.2% in the previous report. Both are
honest measurements of different sizes under different phase models; the 39.2% belongs to a size
that would have failed on its own history.

### Main unresolved risks

1. **The strategy is not out of sample.** Only the filter is. If the ORB rules were developed with
   knowledge of 2015-2024, the whole 0.499R is in-sample and the pass probabilities collapse
   toward the no-edge case (about 32%).
2. **The one-day specificity.** The effect disappears at a two-day lag. That is unexplained and it
   is the weakest link in the mechanism story.
3. **The weekend bar defect.** It inflates the reported edge by about 15% and cannot be reproduced
   live using the same data source.
4. **Floating equity is unmeasured.** The 10% and 3% rules are both equity-based; every drawdown
   figure in both reports is closed-trade only.
5. **News deductions on the Master** are unquantified and the book trades into the London data
   window.
6. **Account size is not recorded anywhere** and changes the absolute economics, though not the
   percentages.

### Verdict

**CONDITIONAL GO.**

Conditions, in order of importance:

1. Run at 0.75%/sd, never above 0.90%/sd. Do not use 1.018 under any circumstances; it is the
   exact size at which the ten-year path fails.
2. Drop the 60-day target as a sizing input. It is your goal, not the firm's rule, and paying for
   speed with static-failure risk is the only thing here that can lose the account.
3. Rebuild the regime variable from weekday bars only, or from your own feed, before the first
   live trade, and confirm the filtered book still shows the gradient on the corrected labels
   (it does, at +0.425R instead of +0.499R).
4. Treat the first 40 to 50 live trades as a test. At a true mean of +0.5R and a per-trade
   standard deviation near 1.4R, 50 trades give a standard error of about 0.2R, so a live mean
   below +0.2R is a stop signal.

