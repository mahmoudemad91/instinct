# 10. Final result

Version 1.2, 13 December 2026. Supersedes versions 1.1 and 1.0 of the same date, both retained unedited. Companion to `04-AUDIT-FINDINGS.md` v1.2, `05-ACCOUNT-RULES.md` v1.2.0, `06-COST-VALIDATION.md` v1.0, `07-RESEARCH-ROADMAP.md` v1.0, `08-PORTFOLIO-RESEARCH.md` **v1.2** and `09-VALIDATION-REPORT.md` v1.2. Overwrites nothing.

## What changed in 1.2, and what did not

The two account simulators have now been run against each other. The verified engine and an independent re-implementation of the same rule set agree on the outcome of all **720 block-configuration pairs, zero disagreements**. The `08` engine differs, and every difference traces to three declared conventions rather than to a defect: profit booked at exit date rather than entry date, the daily limit measured from the phase's initial balance rather than the day's opening balance, and phase 2 restarted on the same day rather than the next. Align those three and the independent runner reproduces the verified engine exactly.

The four-cell rows are therefore replaced with the verified engine's numbers, and the best admissible row moves from 6 passes in 60 blocks to **7, which is 11.7 percent**, still with 1 breach and 52 of 60 blocks still open at day 60. The clean-six and all-eight rows in `08` remain the older engine's and are labelled as such wherever this document quotes them. Section 4 gains the reconciliation result and the floating-drawdown caveat that came out of it.

Nothing else moves. The bound in section 2 is unaffected, both relative value families are still void, the gate is still unmet on every row, and the shape of the result is unchanged.

No trade was placed. No account was opened. No money was spent. Every number below is simulation on historical prices.

---

## The answer

**No qualifying candidate has been established.** Not one portfolio in 34 families clears the gate the user set: a 70 percent chance of completing both phases of a $5,000 FundingPips 2-Step Standard account inside 60 calendar days, with the chance of breaching a loss limit under 10 percent, both measured on the same simulation. The highest two-phase pass rate measured anywhere in the programme is 44.3 percent, it belongs to a family that is void on execution, and it carries a 42.6 percent breach rate. The best row in the portfolio grid that holds the breach ceiling passes 7 blocks in 60, 11.7 percent, with one breach, and leaves 52 of 60 attempts still open at day 60. The gap to the gate is not a matter of tuning risk, phase structure or portfolio weights. It is the size of the edge.

---

## 1. The best pass probability anywhere, against both bars

The highest two-phase pass rate in the record, with its risk level and its window, because a pass rate without all three is not interpretable:

| quantity | value | bar | distance |
|---|---|---|---|
| pass, both phases, 60 calendar days | **44.3 percent** | 70 percent | **25.7 points short** |
| 95 percent interval | 32.8 to 55.7 percent | | the top of the interval is still 14.3 points short |
| breach | **42.6 percent** | under 10 percent | **4.3 times the ceiling** |
| 95 percent interval | 31.1 to 54.1 percent | | the bottom of the interval is 3.1 times the ceiling |
| risk per trade | 1.00 percent of the phase's initial balance | | |
| window | decade, 2016 to 2025, 61 non-overlapping 60-day blocks | | |
| book | the 28-pair FX relative value cross | | |
| fill | minute data, open-gap fill, entry day included | | |
| source | `05-ACCOUNT-RULES.md` section 5.10 | | |

Three things about that row matter more than the row itself.

**It is on a void family.** The 28-pair cross nets -0.0036R under the honest fill, so the 44.3 percent cannot be a candidate under any reading. It is the highest number the programme ever produced for a two-phase pass, and it is a number for a strategy that does not exist.

**It is not the maximum of the table.** The same run at 1.25 percent risk on the decade window gives 45.9 percent. No interval was published for that cell, so the figure above is the highest pass rate in the record that carries a stated interval. Quoting the 45.9 without one would be quoting a point estimate as if it were a measurement.

**Nothing in the surviving book comes near it.** The portfolio grid, decade window, 60 blocks, pass and breach as counts, with the engine that produced each row:

| book | risk per trade | pass | pass rate | breach | breach rate | still open | engine |
|---|---|---|---|---|---|---|---|
| four cells, Nasdaq and three gold | 0.25 percent | 7 of 60 | **11.7 percent** | 1 | **1.7 percent** | 52 | verified, reconciled |
| four cells | 0.50 percent | 21 of 60 | 35.0 percent | 18 | 30.0 percent | 21 | verified, reconciled |
| four cells | 1.00 percent | 20 of 60 | 33.3 percent | 40 | 66.7 percent | 0 | verified, reconciled |
| clean six, no FX | 0.25 percent | 13 of 60 | 21.7 percent | 11 | 18.3 percent | 36 | `08` engine, older conventions |
| clean six, no FX | 0.50 percent | 20 of 60 | 33.3 percent | 38 | 63.3 percent | 2 | `08` engine, older conventions |
| all eight | 0.25 percent | 16 of 60 | 26.7 percent | 43 | 71.7 percent | 1 | `08` engine, older conventions |

Read as two levels, because there are only two questions a reader is asking.

- The **highest pass rate anywhere** on a surviving book is 33.3 percent, reached by two rows: the four-cell book at 1.00 percent risk on the verified engine, with 40 breaches, 66.7 percent, and the clean-six book at 0.50 percent risk on the older engine, with 38 breaches, 63.3 percent. Neither is admissible and neither is close.
- The **highest pass rate that also holds the breach ceiling** is 11.7 percent, the four-cell book at 0.25 percent risk on the decade window: 7 passes in 60 blocks, 1 breach, 52 still open. Every other row in the grid that holds the ceiling does worse, and every row that beats it breaches at 30 percent or more.

That last row is the one to quote, and three caveats travel with it. It is the decade window only; the full-span and recent windows have not been reissued on the reconciled engine in what I hold, and the older engine's figures for them should not be mixed with it. The grid runs on net R, which carries spread and commission as the programme defined them but not slippage and not financing, so 11.7 percent is an upper bound before honest costs. And three of the four cells in that book, the two gold range cells and prior-session B1, go negative once a modelled slippage charge is applied at the per-family level, so the row is the best admissible row in the grid rather than the property of a book whose components survive. The only cell in it that clears both the fill and the cost tests is the Nasdaq.

The shape of the result is now clean and it is the same shape. At 0.25 percent risk the clock kills the attempt: 52 of 60 blocks are still open at day 60, because the book delivers about 2.2R per 60 days against the 52R the account needs. At 1.00 percent risk the floor kills it: 40 of 60 blocks breach and none are still open. At 0.50 percent risk both happen at once, 21 passes against 18 breaches. There is no risk setting in between, and `01-OBJECTIVES.md` section 3 was right about that shape even though it was wrong about the cause. It is a property of this book at a 60-day ratio near 0.50, not of the objective.

---

## 2. The bound that makes the negative robust

One result in the programme needs no simulator, no distributional assumption and no cost model, and it holds whatever else is wrong with the record.

A block can pass both phases only if its cumulative profit ever reaches the target in R: 8R for phase 1, then a fresh phase 2 needing 5R more, so 13R in total. The fresh-account reading is the documented one (`05` sections 0 and 3). The floor, the phase reset, the daily limit and the minimum-days rule can only reduce the pass rate from that ceiling, never raise it. And the firm requires the target to be reached with every trade closed, so counting the level at a close is exact rather than conservative.

Counting directly in the ledger the share of blocks that ever reach it:

| risk per trade | R required | blocks reaching it, full span | blocks reaching it, decade |
|---|---|---|---|
| 0.50 percent | 26.0R | 24.7 percent | 32.8 percent |
| 0.75 percent | 17.3R | 41.2 percent | 44.3 percent |
| 1.00 percent | 13.0R | **51.5 percent** | **57.4 percent** |
| 1.25 percent | 10.4R | 58.8 percent | 62.3 percent |
| 1.50 percent | 8.7R | 61.9 percent | 62.3 percent |
| 2.00 percent | 6.5R | 68.0 percent | 62.3 percent |

Reproduction: 13.0 percent of the initial balance divided by the risk per trade gives the R requirement in every row, which is arithmetic and which I recomputed. The share counts are `04` F2 and `05` section 5.10, which agree to the decimal, and which I could not recount because neither the ledger nor the trade file was supplied. Treat the counts as one computation reported twice, not as two independent confirmations.

**What the bound proves.** A pass rate above the share of blocks that ever reach the target is impossible on this book, at that risk, on that window. The withdrawn 68.9 percent exceeded 51.5 and 57.4 and was therefore not a two-phase pass rate at all. That is the whole of the claim, and it does not depend on any modelling choice.

**Why it survives everything else.** It uses only the trade sequence and the account arithmetic. It does not care which fill convention produced the trades, whether slippage or financing was charged, whether the stop was capped, how many pairs were in the book, how the blocks were anchored, whether an open-risk cap was applied, which of the three conventions the portfolio engine used, or whether the floating-drawdown rule was exercised. Every other defect found in this programme makes the true pass rate lower, never higher. That is the property that makes it the right check to run first, and it is why it caught an error that four other checks missed.

**Two limits on the bound, stated because they bound what it can carry.** First, it was counted on the 28-pair FX cross, which is void. It is a bound on that family's pass rate, not on the surviving book's. `04` section 10 and `07` section 3 quote it in support of the programme-wide conclusion, and that is a scoping error: the bound and the surviving book are different populations. No model-free bound has been counted for the surviving book. Second, it is a bound and not an estimate, so it says what cannot happen, not what does. On the surviving book the direct simulation is the evidence, and its best admissible row passes 11.7 percent of blocks against a bound of 32.8 percent at the same risk level, so the bound is not what binds there. The edge is.

The second leg of the robustness argument is the ratio. The surviving book's measured 60-day ratio is 0.402 over the full span, 0.498 over the decade and 0.504 over the recent window for the four-cell book, and 0.655 for the six-family book on the recent window. The requirement, recomputed here as a normal-approximation barrier test on a 60-calendar-day clock with a fresh phase 2, is a ratio of about **2.7 at 0.25 percent risk** (60-day dispersion 6.0 percent of balance) and about **1.5 at 0.50 percent risk** (dispersion 12.1 percent), so the working figure of "near 2.0" is the right order and the exact value depends on the dispersion, which is `04` F4's point. The gap from 0.50 to the requirement is a factor of four to five, and `04` F10 puts it at about sixteen standard errors on a ratio estimated from 97 blocks. No sampling error, no anchoring choice, no cost treatment, no position-sizing convention and no simulator disagreement closes sixteen standard errors.

---

## 3. The evidence, sorted by what kind it is

**Measured.** FX spreads on eight pairs, sampled on the firm's own platform 7 to 11 December 2026, 0.0923 to 0.6237 bp, ledger row T1184. Gold base spread 0.70 bp. Crude 5.8 to 6.3 bp, ledger row T1159. These are the best evidence in the programme and the only cost inputs that are readings rather than assumptions. The account rules are also measured in the sense that they were read off the firm's own pages and archived: static 10 percent floor, a 3 or 5 percent daily limit off the higher of opening balance and opening equity at midnight platform time and reset daily, floating P&L counts against the limits, floating profit does not count toward a pass, phase 2 a fresh account at the initial size.

**Modelled.** Slippage, which is charged nowhere in the published results and which is the assumption that kills five of the ten families carrying full numbers. Financing, which is charged nowhere and which removes 21 to 71 percent of the only family that had headroom. The era multiplier of 3.0, 2.0, 1.4, 1.15 applied to spreads. The fill conventions themselves. The open-risk cap that `08` v1.0 carried and v1.1 removed. The adverse excursion that the reconciliation found missing, discussed in section 4. Every barrier simulation in `04`, `05` and here.

**Assumed, with nothing behind it.** The $5 per lot round turn, which the firm states but does not say whether it is per side, and which one third-party reading calls a round turn. The index spreads. The contract specifications. That the phase 2 account displays a $5,000 balance, which only a live account would prove. The date the 60-day clock starts. The size of the intraday adverse excursion.

**Unverified.** The trial ledger, the trade files and the correlation matrix were never supplied to the auditor, so no finding in `04` rests on the raw data. The participation ratio of 21.8 that `03-TESTED.md` claimed. The look-ahead file, which exists and was never read. Swap rates, which have never been measured anywhere in the programme. The anchor row in `01-OBJECTIVES.md` section 3, which needs a 60-day ratio between 0.13 and 0.17 to reproduce and which the record does not identify as belonging to any book.

**How many defects, and where they came from.** The audit records 24 findings, eight of them critical. Every one of the eight critical findings was established from the record's own numbers or from the firm's own published terms, without a single new market observation: the stop-fill defect from a result that improved monotonically in a direction it should not have, the hidden data error from an implied-move scan, the bound from counting in the ledger, the compounded-target error from the terms, the withdrawal of 68.9 from the bound, the anchor row from re-reading the document it came from, the impossible "ratio up to 10" sentence from arithmetic, and the participation ratio from factor algebra. Not one critical finding came from external review of the code.

That is the most important sentence in this document. The programme's errors were not found by anyone looking from outside. They were found by the research loop noticing that its own results were too good, and by a bound that did not share an assumption with the thing it was checking. Four published claims were retracted in a single day, two by the coordinating agent and two by the auditor, and all four were basis errors: a number from one context compared against a figure from another book, price level, granularity or basis, with no check that the two shared one.

---

## 4. What is still wrong with this record

- **The reconciliation reconciles the closing-balance rules, not the floating rule.** The audit pack stores no adverse excursion, so every comparison between the two engines ran with an excursion of zero and the floating-drawdown check never bound. Nothing in this document tests whether a position that goes against the account mid-trade would have breached the daily limit. Sized with a declared excursion of 1R on stopped trades, the outcome moves not at all at a quarter and a half percent and substantially at 1.00 percent, where the 3 percent daily variant goes from 20 passes and 40 breaches to 8 and 52. So the floating rule is immaterial at the risk level the best admissible row sits at, and decisive above it, and the excursion figure is an assumption rather than a measurement. Until an excursion is measured, every pass rate in this record is a closing-balance pass rate and should be described as one.
- **The portfolio pass numbers changed twice in one day, by a factor of thirteen in one cell and by one block in the headline.** `08` v1.0 carried a 2 percent open-risk cap that the verified engine does not model; it truncated positions in file order and suppressed pass and breach together, cutting passes from 19 to 2 at 0.50 percent risk on the four-cell book. That was the fifth execution-model defect found in one day, alongside the capped stop, the omitted entry-day stop check, the stale gold conversion and the uncapped participation ratio. The reconciliation then moved the headline row from 6 passes to 7. Both are the reason no number in this record should be treated as final until the engine that produced it and the conventions it used are named beside it.
- **Every document in the set has had one author.** `04` is one auditor. `05` is one workstream. `06` is one workstream and is version 1.0 against an audit that has since moved to 1.2. `07` and `08` are one author each. `09` and this document are the first second read any of them has had, and they are a read, not a replication: I held no trade file and no engine.
- **The clean-six and all-eight rows have not been re-run on the reconciled engine.** They are the `08` engine's, and they differ from the verified engine by the three declared conventions. The two highest pass rates in the grid are one from each engine, so they are not strictly comparable, and I have said which is which rather than picking one.
- **The audit's own numbers were wrong in places, and one of the two the mandate asked me to check does not hold up.** The free two-parameter fit in F6 is not reproducible as printed: at its own stated parameters the breach rate is about 31.7 percent, not 28.7, and the median is 74 trading days, not 101, and no physical day convention produces a 101-day median together with a 28.7 percent breach. The row is nevertheless reproducible, more closely than the audit claims, by a fit at 0.60 percent mean and 4.50 percent dispersion per 60 days, which gives 68.5 / 31.5 / 127 against a stated 68.3 / 31.7 / 128 at a 60-day ratio of 0.133 rather than 0.167. The F2 bound's arithmetic holds and its logic is sound, but its counts are unverified by me and it was counted on the void family.
- **The gold charge correction in `06` is overstated by roughly a factor of three.** Its table applies a flat 2.5 bp where the actual charge difference is 0.54 bp in the recent window. The direction is right and `04` F17 states the correct magnitude; `06` section 3.2 should not be quoted.
- **`07` and `08` disagree about how far the best book is from the bar.** `07` says the best surviving ratio is 0.221 and the gap is nine times the edge or eighty times the trade count. `08` says the portfolio ratio is about 0.50 and the gap is a factor of three to four, and explains that 0.221 is the best single family while 0.50 is the book. The portfolio number is the one that answers a portfolio question, and this document uses it.
- **The slippage charge that kills five families is modelled, not measured.** The deaths are stated with more confidence than a modelled cost supports. The honest form is that they die on the programme's own stated slippage assumption, and that the assumption is conservative rather than generous but is still an assumption.
- **One row of the older engine's grid does not reconcile with its own header.** In `08` v1.1 the full-span table reported 109 blocks of which 12 contain no trade in any family, and four of its five rows used 97 live blocks while the all-eight row counted 109. I cannot confirm from what I hold whether v1.2 corrected it. No conclusion turns on it, and it is recorded because a table that does not add up is how the other defects in this record started.
- **Nothing has been tested out of sample, and nothing is reproducible from what was circulated.** Those two limits are not fixable by more analysis of the same data.

---

## 5. What would have to be true for a candidate to pass

Taken from `07` section 5, which is the mandate's own working-back from the gate, and answered against what this instrument set can supply.

| requirement | why it is needed | available from this instrument set |
|---|---|---|
| A 60-day ratio of roughly 2.0 to 2.7 at the book's own dispersion | that is what the barrier arithmetic needs for 70 percent pass with breach under 10 percent; recomputed here, 2.7 at 0.25 percent risk and 1.5 at 0.50 percent risk, so the working figure of 2.0 is the right order | **No.** The best measured is 0.50 on the decade anchor and 0.65 on the recent one for the six-family book. The gap is a factor of four to five. |
| A book where a far higher share of blocks reach the target, roughly double the edge per block rather than more risk | the bound caps the pass rate at the share of blocks that reach 13R, so raising risk moves breach, not pass | **No.** The 28-pair cross reaches 13R in 51.5 percent of full-span blocks at 1 percent risk and still passes only 29.9. The best admissible row on the surviving book passes 11.7 percent of blocks against a 32.8 percent bound at the same risk. Raising risk does not close that: at 1.00 percent the four-cell book passes 33.3 percent and breaches 66.7. |
| Enough independent bets to make the ratio stable | a candidate near the bound has no margin for sampling error, and the ratio's standard error on 97 blocks is about 0.11 | **No.** Eight pairs on seven currencies span six independent degrees of freedom, and the five index pairs span about three markets and one style factor, so about two effective bets. The ceiling is six, not twenty-eight, and it is arithmetic, not a measurement question. |
| No dependence on a tail | six of the seven families the record called fat-tailed were indistinguishable from noise once multiple testing was accounted for | **No.** The one that cleared the threshold was the best of 1,193 trials, and on the honest fill nothing in the programme is distinguishable from the best of 1,193 coin-flips. |

The one item that is genuinely open rather than closed is the nine-pair metals and energy relative value block, which is the only family in the record that is neither void nor resolved, and which has minute data available for XAUUSD at least. Every other daily-close spread family measured under an honest fill came out at or below zero, so the prior is poor, and re-measuring it would settle a question rather than open a route.

What is not available from this instrument set, at any amount of work: nine times the edge, or eighty times the trade count at the same edge, on a universe whose independent dimension is capped at six. That is a different class of signal, not a larger version of this one, and no data purchase changes it.

---

## 6. The single sentence

The programme was right that nothing qualifies, wrong about why, and wrong by more than the conclusion was ever worth, because the two families it ranked highest were voided by filling stops at prices the market would not have given them, and the one bound that would have caught the error first was run last.

This document contains no view on whether the user should fund a challenge. That is his decision, and `07` section 5 records the gate he set and has not moved.
