# 10. Final result

Version 1.0, 13 December 2026. Companion to `04-AUDIT-FINDINGS.md` v1.2, `05-ACCOUNT-RULES.md` v1.2.0, `06-COST-VALIDATION.md` v1.0, `07-RESEARCH-ROADMAP.md` v1.0, `08-PORTFOLIO-RESEARCH.md` v1.0 and `09-VALIDATION-REPORT.md` v1.0. Overwrites nothing.

No trade was placed. No account was opened. No money was spent. Every number below is simulation on historical prices.

---

## The answer

**No qualifying candidate has been established.** Not one portfolio in 34 families clears the gate the user set: a 70 percent chance of completing both phases of a $5,000 FundingPips 2-Step Standard account inside 60 calendar days, with the chance of breaching a loss limit under 10 percent, both measured on the same simulation. The highest two-phase pass rate measured anywhere in the programme is 44.3 percent, it belongs to a family that is void on execution, and it carries a 42.6 percent breach rate. The best figure on a family that survives the fill audit is 10.0 percent of blocks, with an 18.3 percent breach rate. The gap to the gate is not a matter of tuning risk, phase structure or portfolio weights. It is the size of the edge.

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

**Nothing in the surviving book comes near it.** The best cell in the whole portfolio grid is 6 of 60 blocks, 10.0 percent, for the eight-family book at 1.00 percent risk on the decade window, and there the breach rate is 11 of 60, 18.3 percent. That row includes the two FX cells that cannot be quoted. The best row on a book that is quotable end to end is the four-cell book, Nasdaq and three gold, at 0.25 percent risk on the decade window: 5 passes in 60 blocks, **8.3 percent**, 1 breach, and 90.0 percent of attempts still open at day 60. On the full 2008-2025 span the same book gives 5 passes in 109 blocks, 4.6 percent, 1 breach.

Read those two facts together and the shape of the result is fixed. Below 0.50 percent risk the clock kills the attempt: 90 percent of blocks are still open at day 60 because the book delivers about 2.2R per 60 days against the 52R the account needs. Above 0.75 percent risk the floor kills it: breach runs 41 to 58 percent. There is no risk setting in between, and `01-OBJECTIVES.md` section 3 was right about that shape even though it was wrong about the cause. It is a property of this book at a 60-day ratio near 0.50, not of the objective.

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

**Why it survives everything else.** It uses only the trade sequence and the account arithmetic. It does not care which fill convention produced the trades, whether slippage or financing was charged, whether the stop was capped, how many pairs were in the book, how the blocks were anchored, or whether the simulator was correct. Every other defect in the audit makes the true pass rate lower, never higher. That is the property that makes it the right check to run first, and it is why it caught an error that four other checks missed.

**Two limits on the bound, stated because they bound what it can carry.** First, it was counted on the 28-pair FX cross, which is void. It is a bound on that family's pass rate, not on the surviving book's. `04` section 10 and `07` section 3 quote it in support of the programme-wide conclusion, and that is a scoping error: the bound and the surviving book are different populations. No model-free bound has been counted for the surviving book. Second, it is a bound and not an estimate, so it says what cannot happen, not what does. On the surviving book the direct simulation is the evidence, and it sits far below any plausible bound: 6 of 60 blocks at the most generous risk level.

The second leg of the robustness argument is the ratio. The surviving book's measured 60-day ratio is 0.402 over the full span, 0.498 over the decade and 0.504 over the recent window for the four-cell book, and 0.655 for the six-family book on the recent window. The requirement, recomputed here as a normal-approximation barrier test on a 60-calendar-day clock with a fresh phase 2, is a ratio of about **2.7 at 0.25 percent risk** (60-day dispersion 6.0 percent of balance) and about **1.5 at 0.50 percent risk** (dispersion 12.1 percent), so the working figure of "near 2.0" is the right order and the exact value depends on the dispersion, which is `04` F4's point. The gap from 0.50 to the requirement is a factor of four to five, and `04` F10 puts it at about sixteen standard errors on a ratio estimated from 97 blocks. No sampling error, no anchoring choice and no cost treatment closes sixteen standard errors.

---

## 3. The evidence, sorted by what kind it is

**Measured.** FX spreads on eight pairs, sampled on the firm's own platform 7 to 11 December 2026, 0.0923 to 0.6237 bp, ledger row T1184. Gold base spread 0.70 bp. Crude 5.8 to 6.3 bp, ledger row T1159. These are the best evidence in the programme and the only cost inputs that are readings rather than assumptions. The account rules are also measured in the sense that they were read off the firm's own pages and archived: static 10 percent floor, 3 or 5 percent daily limit off the higher of opening balance and opening equity, floating P&L counts against the limits, floating profit does not count toward a pass, phase 2 a fresh account at the initial size.

**Modelled.** Slippage, which is charged nowhere in the published results and which is the assumption that kills five of the ten families carrying full numbers. Financing, which is charged nowhere and which removes 21 to 71 percent of the only family that had headroom. The era multiplier of 3.0, 2.0, 1.4, 1.15 applied to spreads. The fill conventions themselves. Every barrier simulation in `04`, `05` and here.

**Assumed, with nothing behind it.** The $5 per lot round turn, which the firm states but does not say whether it is per side, and which one third-party reading calls a round turn. The index spreads. The contract specifications. That the phase 2 account displays a $5,000 balance, which only a live account would prove. The date the 60-day clock starts.

**Unverified.** The trial ledger, the trade files and the correlation matrix were never supplied to the auditor, so no finding in `04` rests on the raw data. The participation ratio of 21.8 that `03-TESTED.md` claimed. The look-ahead file, which exists and was never read. Swap rates, which have never been measured anywhere in the programme. The anchor row in `01-OBJECTIVES.md` section 3, which needs a ratio near 0.13 to 0.17 to reproduce and which the record does not identify as belonging to any book.

**How many defects, and where they came from.** The audit records 24 findings, eight of them critical. Every one of the eight critical findings was established from the record's own numbers or from the firm's own published terms, without a single new market observation: the stop-fill defect from a result that improved monotonically in a direction it should not have, the hidden data error from an implied-move scan, the bound from counting in the ledger, the compounded-target error from the terms, the withdrawal of 68.9 from the bound, the anchor row from re-reading the document it came from, the impossible "ratio up to 10" sentence from arithmetic, and the participation ratio from factor algebra. Not one critical finding came from external review of the code.

That is the most important sentence in this document. The programme's errors were not found by anyone looking from outside. They were found by the research loop noticing that its own results were too good, and by a bound that did not share an assumption with the thing it was checking. Four published claims were retracted in a single day, two by the coordinating agent and two by the auditor, and all four were basis errors: a number from one context compared against a figure from another book, price level, granularity or basis, with no check that the two shared one.

---

## 4. What is still wrong with this record

- **Every document in the set has had one author.** `04` is one auditor. `05` is one workstream. `06` is one workstream and is version 1.0 against an audit that has since moved to 1.2. `07` and `08` are one author each. `09` and this document are the first second read any of them has had, and they are a read, not a replication: I held no trade file and no engine.
- **The two simulators have never been run against each other.** `05` verified its engine against a second independent implementation, 582 of 582 blocks. `08` states plainly that its simulator is its own. The portfolio pass and breach numbers, which are the numbers this document quotes for the surviving book, therefore have one implementation.
- **The audit's own numbers were wrong in places, and one of the two the mandate asked me to check does not hold up.** The free two-parameter fit in F6 is not reproducible as printed: at its own stated parameters the breach rate is about 31.7 percent, not 28.7, and the median is 74 trading days, not 101, and no physical day convention produces a 101-day median together with a 28.7 percent breach. The row is nevertheless reproducible, more closely than the audit claims, by a fit at 0.60 percent mean and 4.50 percent dispersion per 60 days, which gives 68.5 / 31.5 / 127 against a stated 68.3 / 31.7 / 128 at a 60-day ratio of 0.133 rather than 0.167. The F2 bound's arithmetic holds and its logic is sound, but its counts are unverified by me and it was counted on the void family.
- **The gold charge correction in `06` is overstated by roughly a factor of three.** Its table applies a flat 2.5 bp where the actual charge difference is 0.54 bp in the recent window. The direction is right and `04` F17 states the correct magnitude; `06` section 3.2 should not be quoted.
- **`08`'s three full-span rows do not reconcile.** The counts are given out of 109 blocks and the open-at-day-60 percentages imply 97, in all three rows. The decade and recent rows reconcile exactly. No headline turns on it, because the best admissible row is a decade row.
- **`07` and `08` disagree about how far the best book is from the bar.** `07` says the best surviving ratio is 0.221 and the gap is nine times the edge or eighty times the trade count. `08` says the portfolio ratio is about 0.50 and the gap is a factor of three to four. Both are internally right at different levels of aggregation, single family against portfolio, and the portfolio number is the one that answers a portfolio question. The record should not carry both as "the best surviving ratio".
- **The slippage charge that kills five families is modelled, not measured.** The deaths are stated with more confidence than a modelled cost supports. The honest form is that they die on the programme's own stated slippage assumption, and that the assumption is conservative rather than generous but is still an assumption.
- **Nothing has been tested out of sample, and nothing is reproducible from what was circulated.** Those two limits are not fixable by more analysis of the same data.

---

## 5. What would have to be true for a candidate to pass

Taken from `07` section 5, which is the mandate's own working-back from the gate, and answered against what this instrument set can supply.

| requirement | why it is needed | available from this instrument set |
|---|---|---|
| A 60-day ratio of roughly 2.0 to 2.7 at the book's own dispersion | that is what the barrier arithmetic needs for 70 percent pass with breach under 10 percent; recomputed here, 2.7 at 0.25 percent risk and 1.5 at 0.50 percent risk, so the working figure of 2.0 is the right order | **No.** The best measured is 0.50 on the decade anchor and 0.65 on the recent one for the six-family book. The gap is a factor of four to five. |
| A book where a far higher share of blocks reach the target, roughly double the edge per block rather than more risk | the bound caps the pass rate at the share of blocks that reach 13R, so raising risk moves breach, not pass | **No.** The 28-pair cross reaches 13R in 51.5 percent of full-span blocks at 1 percent risk and still passes only 29.9. The surviving book does not reach it in more than 10 percent of blocks at any risk tested. |
| Enough independent bets to make the ratio stable | a candidate near the bound has no margin for sampling error, and the ratio's standard error on 97 blocks is about 0.11 | **No.** Eight pairs on seven currencies span six independent degrees of freedom, and the five index pairs span about three markets and one style factor, so about two effective bets. The ceiling is six, not twenty-eight, and it is arithmetic, not a measurement question. |
| No dependence on a tail | six of the seven families the record called fat-tailed were indistinguishable from noise once multiple testing was accounted for | **No.** The one that cleared the threshold was the best of 1,193 trials, and on the honest fill nothing in the programme is distinguishable from the best of 1,193 coin-flips. |

The one item that is genuinely open rather than closed is the nine-pair metals and energy relative value block, which is the only family in the record that is neither void nor resolved, and which has minute data available for XAUUSD at least. Every other daily-close spread family measured under an honest fill came out at or below zero, so the prior is poor, and re-measuring it would settle a question rather than open a route.

What is not available from this instrument set, at any amount of work: nine times the edge, or eighty times the trade count at the same edge, on a universe whose independent dimension is capped at six. That is a different class of signal, not a larger version of this one, and no data purchase changes it.

---

## 6. The single sentence

The programme was right that nothing qualifies, wrong about why, and wrong by more than the conclusion was ever worth, because the two families it ranked highest were voided by filling stops at prices the market would not have given them, and the one bound that would have caught the error first was run last.

This document contains no view on whether the user should fund a challenge. That is his decision, and `07` section 5 records the gate he set and has not moved.
