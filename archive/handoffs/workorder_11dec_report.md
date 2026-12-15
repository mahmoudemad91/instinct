# Four-part work order, 11 December 2026

Ledger rows T836 to T849. Next free row T850. Executed against the harness conventions; every figure below comes from the run's own stats block and is written into the ledger.

## Premise checks

**T770 at t 1.27 against a 2.64 bar.** Confirmed from the row and reproduced independently from the trade files: n 743, mean +0.0549R, sd 1.174R, se 0.0431R, t 1.27, drawdown -28.5R, top-1%-cut +0.0270R, 30.5 trades per 60 days, +1.67R per 60 days.

**The 0.82R per 60 days benchmark.** Confirmed and traced. It is stated in the T835 note. The 0.591% per R leg comes from T740, which derives it as 10% divided by the cable book's 16.92R measured floating excursion. The benchmark is therefore the programme's own book at the size the floor allows, not an independent market fact, and should always be quoted that way.

## Item 1: the unrun 8-currency interbank carry, T067 to T070. Dead as a book candidate.

| cell | window | n | mean %/mo | t | maxDD | R/60d raw | floor risk %/R | R/60d at cap | 2016-25 | t |
|---|---|---|---|---|---|---|---|---|---|---|
| T067 k=2 | 2002-04..2026-01 | 285 | +0.1703 | +2.22 | -40.3R | +0.681 | 0.248 | 0.338 | +0.1145 | 1.36 |
| T068 k=3 | same | 285 | +0.1096 | +1.73 | -31.8R | +0.438 | 0.315 | 0.276 | +0.0679 | 0.82 |
| T069 k=1 | same | 285 | +0.1663 | +1.68 | -55.4R | +0.665 | 0.181 | 0.240 | +0.0910 | 0.81 |
| T070 k=2 flat 5bp | same | 285 | +0.1212 | +1.58 | -41.7R | +0.485 | 0.240 | 0.233 | +0.0654 | 0.78 |
| T067 spliced | 1999-07..2026-09 | 326 | +0.1727 | +2.45 | -40.3R | +0.691 | 0.248 | 0.343 | same | 1.36 |

The decomposition is the finding. Spot component +0.0178% a month at t 0.23. Accrual +0.1534% a month. The entire registered edge is the carry; the spot path is zero. C1a's spot-only +0.0716R a month is 0.0358% of the account a month, the same order and the same insignificance. C1 and C2 measured the half of the trade with no money in it. The half with money in it is the half a retail account pays the swap markup on: a 25% haircut plus the flat 5bp charge leaves +0.0828% a month at t 1.08, which is 0.151R per 60 days. A 40% haircut leaves +0.0598 at t 0.78.

Pass/fail clauses:

- Pre-registered confirmatory bar, direction fixed in advance, one-sided 5%: PASS, p 0.0131.
- Family bar 3.90 (56 cells, T777) or 4.3283 (6,654, T764): FAIL, t 2.22.
- Holdout replication 2016-2025: FAIL, +0.1145% a month at t 1.36, half the training rate.
- Book benchmark, scaled R/60d at least 0.82: FAIL, 0.338, which is 41% of the book.
- Retail friction survival: FAIL, t 1.08.

Coverage, not silently shortened: the JP interbank series starts 2002-04 and GB and EZ end 2026-01, so 285 of the registered 327 months are pure interbank. The registered window is also run with the missing ends spliced from BIS policy rates and agrees to 0.0024% a month. Turnover is 0.037 units a month and the turnover cost 0.0009% a month, which is why T070's flat charge matters and T067's does not. Carry stays off mission: this closes the cell, it does not license a variant, an instrument change or leverage.

## Item 2a: London ORB yen legs. The tail is the finding, not the cost.

Tail removal, full sample 2005-2025, mean net R after deleting the best x% of trades, at real FundingPips cost:

| cell | drop 0 | drop 1% | drop 3% | drop 5% |
|---|---|---|---|---|
| USDJPY 90m/16h | +0.1024 (t 4.38) | +0.0275 (t 1.37) | -0.0579 (t -3.23) | -0.1249 |
| USDJPY 60m/16h | +0.1122 | +0.0235 | -0.0815 | -0.1637 |
| GBPJPY 60m/16h | +0.0723 | +0.0068 | -0.0831 | -0.1557 |
| GBPJPY 90m/16h | +0.0581 | +0.0051 | -0.0664 | -0.1237 |

On USDJPY 90m/16h the top 10 trades of 3,974 (0.3%) carry 27% of the profit and the top 40 (1.0%) carry 74%. At 40 trades per 60 days that is one trade every five months. The 40 best are spread over 17 of 21 years, so this is not a crisis bet, it is the shape of a breakout with a 2R to 15R right tail. It does mean a single missed fill in a year can change the year.

Friction, and the swap question is empty. Live FundingPips samples give USDJPY 0.1 pip and GBPJPY 1.1 pips at both the 08:00 and 16:00 London hours. With $5 a lot round turn the real cost is 0.59bp on USDJPY against 20.1bp of mean risk, 0.029R, and 1.19bp on GBPJPY against 28.3bp, 0.042R. T527's break-even spreads are 3.89 and 5.35 pips, so the live quotes sit at 39 times and 4.9 times headroom. Swap and roll are zero by construction: entry 08:00 to 15:00 London, exit by 16:00, one session, never held across the 21:00 to 22:00 London rollover, so the FundingPips swap markup cannot touch this cell at all.

What the firm's rules do bind is the 10% static floor: a 38.5R drawdown allows 0.26% a trade, and at 0.5% the book breaches the floor. A single -1R stop at 0.26% is far inside the 3% and 5% daily rules; five consecutive stops is 1.3%.

Sub-periods, USDJPY 90m/16h: 2005-09 +0.127 at t 2.0, 2010-14 +0.084 at t 1.6, 2015-19 +0.039 at t 1.0, 2020-25 +0.162 at t 4.0, positive in 19 of 21 years. GBPJPY 60m/16h: +0.120, +0.031, +0.065, +0.074, positive in 18 of 21. The middle five years are the weak ones and that is where a live record would start.

Validation 2016-2025 at real cost: USDJPY 90m/16h n 2,433, +0.1133R, t 3.79, drawdown -29.9R; 60m/16h n 2,452, +0.1242, t 3.52, -41.2R; GBPJPY 60m/16h n 2,460, +0.0645, t 2.18, -33.2R; GBPJPY 90m/16h n 2,432, +0.0587, t 2.35, -26.3R.

Pass/fail: clears the best-of-333 bar of 3.4 (T549), fails the 4.3283 programme bar on validation. Real cost PASS with 5 to 39 times headroom. Swap not applicable. Sub-period PASS in the weak sense. Tail robustness FAIL. Drawdowns are closed-trade only, so the floating path will be about 10% deeper on the T740 measurement.

## Item 2b: T770 GBPUSD VWAP 3R. Why 1.27 and not 2.64.

The bar was mis-specified for the sample size. At n 743 and sd 1.174R the standard error is 0.0431R, so 2.64 demands a mean of +0.1137R, which is 2.07 times the observed edge. At the observed edge the same bar needs 3,188 trades, 17.2 years at 371 a year. In book terms the 2.64 bar demands +3.47R per 60 days, 4.2 times the book's 0.82R per 60 days: a mechanism delivering exactly the book's rate could never have passed it. That is a defect in the bar as applied, not in the cell.

Distribution, validation: 425 of 743 exit on the 17:00 time stop, 269 on the stop, 49 (6.6%) reach the 3R target. Median trade -0.16R, median adverse excursion 0.69R, 90th percentile 1.15R, median hold 226 minutes. The payoff is a 6.6% tail against a 36% stop rate. Under water 95% of the record, longest underwater run 458 trades of 743. Bootstrap of the validation sequence: max drawdown -25.6R median, -48.2R at the 5th percentile, -102.7R worst of 2,000 draws, against an observed -28.5R. The observed drawdown is luckier than the median draw.

Pass/fail: t 1.27 against 2.64 FAIL; drawdown 20R or less FAIL at 28.5R; 50 trades per 60 days FAIL at 30.5; positive after the top 1% cut PASS at +0.0270; positive in both blocks PASS. Development drawdown -55.4R, return over drawdown 1.01; validation 1.43.

The 4H variant was not run. The H4 trend family is already dead on 718 matched signals (T823-T834) and the ADX gate improved the mix without creating an edge (T833), so dropping the ADX filter removes a claim rather than a constraint. A 4H bias on a 1H pullback is a horizon change on a construction already measured at 1H, and it needs a pre-registration and a reason before any new data read. There is no reason on the record: the binding constraint is the drawdown-per-edge arithmetic, which a horizon change does not touch. No new cell opened.

## Item 3: every candidate against the book

Book-R scaled rate is R/60d times (10 divided by maxDD in R) divided by 0.5, capped at 1. The book is 0.82R per 60 days, which is 0.41% of the account per 60 days.

| candidate | R/60d | maxDD R | floor risk %/R | scaled R/60d | x book |
|---|---|---|---|---|---|
| USDJPY ORB 90m/16h, 2016-25 | 4.53 | 29.9 | 0.334 | 3.03 | 3.7 |
| USDJPY ORB 60m/16h | 5.01 | 41.2 | 0.243 | 2.43 | 3.0 |
| GBPJPY ORB 90m/16h | 2.34 | 26.3 | 0.380 | 1.78 | 2.2 |
| GBPJPY ORB 60m/16h | 2.61 | 33.2 | 0.301 | 1.57 | 1.9 |
| T770 GBPUSD VWAP 3R | 1.67 | 28.5 | 0.351 | 1.18 | 1.4 |
| book | 0.82 | 16.92 | 0.591 | 0.82 | 1.0 |
| T067 k=2 carry | 0.681 | 40.3 | 0.248 | 0.338 | 0.41 |
| T068 k=3 | 0.438 | 31.8 | 0.315 | 0.276 | 0.34 |
| T069 k=1 | 0.665 | 55.4 | 0.181 | 0.240 | 0.29 |
| T070 k=2 flat | 0.485 | 41.7 | 0.240 | 0.233 | 0.28 |
| C1b | 0.199 | 28.9 | 0.346 | 0.138 | 0.17 |
| C1a | 0.143 | 22.1 | 0.452 | 0.129 | 0.16 |
| C2b | 0.113 | 11.9 | 0.591 | 0.113 | 0.14 |
| C2a | -0.411 | 29.5 | 0.339 | -0.278 | negative |
| C3c | -0.946 | 55.5 | 0.180 | -0.341 | negative |
| C3a | -1.593 | 52.5 | 0.190 | -0.607 | negative |
| C3b | -1.706 | 55.9 | 0.179 | -0.610 | negative |

This contradicts the ledger's own "fails the drawdown basis" verdict on the ORB, and the contradiction is the two-basis trap, not an error. The drawdown-basis test compares whole-sample return over worst drawdown, where the ORB's 10.6 loses to the book's 17.3. This test compares the rate achievable at the same floor, where the ORB wins. Both are true. The rate-at-floor metric is the one that governs a FundingPips pass, because the floor is the hard constraint and the pass needs +8% then +5%. The ratio metric governs how much of the record is spent waiting. Neither result is a promotion: the ORB carries 74% of its profit in the top 1% of trades, and every ORB drawdown here is closed-trade only.

## Item 4: the gate, held with one defect disclosed

No new cell was opened. T067 to T070 were already registered as S14b with k fixed, so executing them is not a new cell. The implementation choices this run had to make, rate vendor, spot vendor, month-end convention and R unit, were written into the script and into the pre-registration file before it ran, but the sha256 was computed after the run. That is a defect against the letter of the gate even though no parameter was chosen from any result, and it is disclosed in T845. Final hashes: the carry script e02cda08, the split script 00ec7974, the ORB audit 7f5a8d9c. Tail cuts are reported at 1, 3 and 5 percent rather than the one that looked best. No open-ended sweep ran anywhere. The 4H variant was not run. From here a cell needs its spec and hash in the ledger before the first data read.

## Disclosures

- Ledger schema repair, in place, disclosed in T846. Twenty-seven rows held 11 fields against a 10-field header: the 26 rows written on 11 December carried a leading short-status field the header does not have, so every column sat one place right and spec_id read "dead"; T764 had a spurious "n/a". Repaired by deleting the one offending field, which is lossless. The 24 older 9-field rows (T701-T728, T778) are left as written and cannot be repaired losslessly. Backups taken before the repair.
- Two hash corrections, T848 and T849: a stale docstring sentence and a print-only arithmetic error in the at-cap column of the first script. Every ledger figure came from the stats block, so no number changes.
- Item 1's R unit is 1R equals 0.5% of the account, the book's convention, not an ATR. H10 publishes no daily high or low, so no ATR exists for 1999-2026. That is why C1's R and T067's R are not the same object and the per-month percentage figures are the only like-for-like comparison.
