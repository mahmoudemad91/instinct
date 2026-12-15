# FundingPips challenge: where this stands

9 December 2026, written after the overnight session.

Everything in this document is simulation on historical data, apart from his own gold account record in section 4, which is real money already traded. No challenge is funded, no real order has been placed and no money has moved.

The short version. The book we have does fund. At 0.50% risk per R, the largest size with real room under the floor, it makes 2.40% a year and reaches the 8% target on 63% of start dates with a median of 794 days, about 26 months. Sixty days is not reachable at the spreads we pay, and section 7 shows the arithmetic rather than asserting it. What follows is the terms, the book, what it does at a size that survives, everything that was tested and died with the number that killed it, how a candidate is judged now, the arithmetic of speed, and what is still open.

---

## 1. The target and the terms

Source: FundingPips' own help page for the 2 Step Standard account,
https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard

| Term | What it says | Status |
|---|---|---|
| Phase 1 target | 8%, measured off that phase's own starting balance | Confirmed on the help page |
| Phase 2 target | 5%, measured off its own start | Confirmed |
| Maximum loss | 10% of the starting account size, static floor | Wording confirmed; how it behaves at the phase boundary is open, see below |
| Daily loss limit | 3% or 5%, depending on the configuration bought, from the higher of the opening balance or opening equity that day | Confirmed |
| Minimum trading days | 3, waived when the 3% daily add-on is selected | Confirmed |
| Time limit | None on either phase | Confirmed |
| Inactivity | At least one trade completed every 30 days | Confirmed |
| Target reached | With all trades closed | Confirmed |
| 10% profit-target variant | Withdrawn 24 July 2026, so 8% then 5% is the only shape on offer | Confirmed |

The drawdown clause, verbatim: "Max Loss Limit: 10% of the starting account size. This is a static floor; it never moves. Equity or balance cannot touch this level at any point across all phases, including floating losses from open trades."

On time, the page says: "Any pace works, as long as at least one trade is completed every 30 days to avoid inactivity."

**What is open, and it is material.** That sentence does not say what happens to the floor when phase 1 is passed. Two readings survive:

- Reading A: the floor is re-based to each account's own opening balance, so a phase-1 pass at +8% starts phase 2 with a floor 10% below the new balance.
- Reading B: one fixed level at 90% of the original nominal size runs across the whole evaluation, so after passing phase 1 there is 18% of room rather than 10%.

The words "of the starting account size" and "across all phases" point at B. Phase 2 being issued as a new account with its own credentials points at A. They are materially different and this is a money decision, so it needs confirming with the firm in writing before anything is bought. Nothing in this document is built on either reading; every figure below uses the phase-1 floor alone, which both readings agree on.

The sixty-day target is ours, not the firm's.

---

## 2. The book we have

Three legs, all EURUSD, all held out 2016-2025:

1. A fade of a close beyond a prior extreme.
2. A sweep and reclaim.
3. An overnight gap reversion (G1), added last night, paper only.

| | two-leg | three-leg |
|---|---|---|
| Trades held out, 2016-2025 | 802 | 916 (802 + 114) |
| Trades per 60 days | 13.4 | 15.3 |
| Total | +49.6R | +64.3R |
| Mean per trade | +0.0619R | not separately stated |
| Sharpe | 0.77 | 0.85 |
| Max drawdown from peak | -15.4R (-7.7% at 0.50%) | -18.9R (-9.4%) |
| Deepest excursion below any start balance | -15.41R | -18.86R |
| Return / drawdown | 3.22 | 3.40 |

One line on the drawdown figure: an earlier run the same session reported -14.4R for the same book on a peak-to-trough basis. -15.41R is the start-relative excursion, and that is the one the floor arithmetic rests on.

G1 on its own: 114 held-out trades, median +0.081R, mean +0.129R, 55.3% wins, +14.7R, +11.3R after deleting its best 1% of trades, cost 0.048R a trade. It fires 1.9 times per 60 days. It overlaps the existing legs on 24.6% of trade days.

What it does to the book, which is the uncomfortable part: +30% on the total, a 22% deeper drawdown, and the cushion to the floor at 0.50% risk falls from 2.29 points to 0.57. Return over drawdown barely moves, 3.22 to 3.40. A 25% overlap is not enough to smooth anything; it adds risk on days the book is already working. It is kept because it is a real edge in its own cell, not because it makes the book safer.

**The caveat that travels with all of it.** The book is positive on 2016-2025 and negative on 2005-2015: EURUSD-only makes -7.4R at the 1R exit and -7.7R at the 5-day exit, Sharpe about -0.20. Everything here is a bet that the last decade is the relevant one.

---

## 3. What it does at a size that survives

Run as every business-day start with 60 or more business days of data left, +8% against the -10% floor, on the two-leg book:

| Risk per R | R needed for +8% | Reach +8% | Hit the floor | Still open at data end | Median calendar days to +8% |
|---|---|---|---|---|---|
| 0.30% | 26.7 | 27% | 0% | 73% | 2,045 |
| 0.40% | 20.0 | 49% | 0% | 51% | 969 |
| **0.50%** | 16.0 | **63%** | **0%** | 37% | **794** |
| 0.65% | 12.3 | 73% | 0% | 27% | 613 |
| 0.80% | 10.0 | 69% | 6% | 25% | 461 |
| 1.00% | 8.0 | 72% | 9% | 18% | 325 |
| 1.25% | 6.4 | 71% | 21% | 8% | 209 |

Two things in that table need reading carefully.

**The 0% at 0.65% is not a margin.** The deepest the book has ever gone below any start balance is -15.41R, which is -10.02% of equity at 0.65%. So at 0.65% it goes two hundredths of a point through the floor. It does not show as a failure because on that path the +8% target arrived first. The correct statement is that the floor is never touched before the target, and at 0.65% the margin is zero.

**0.50% is the largest size with real room.** The same excursion is -7.71% there, so 2.29 points of cushion. That is the working size: 63% of start dates reach +8% inside the data, median 794 calendar days, about 26 months, and 37% are still open when the data ends.

**The censored starts.** At 0.65%, 686 of 2,548 starts were censored by the data ending: 259 were above +4% and climbing, 427 sat between 0% and +4%, and none was negative. Median level +3.5%, minimum +0.1%. So "essentially every start eventually funds" is fair at that size, with the honest caveat that they are in profit by a median of 3.5%, not by much. The 0.50% censored group is larger, 37% of starts, and has not been distributed separately. Treat the "all in profit" statement as measured at 0.65%.

**The daily rule does not bind at these sizes.** The worst single day is -2.88R, which is -1.87% at 0.65%. The first risk at which any day would touch a 3% daily limit is 1.04%.

**What that is worth a year.** Floor-normalised, meaning the size at which the worst excursion exactly equals the 10% floor: 0.649% per R for two legs, 3.11% a year; 0.530% for three legs, 3.30% a year. At the same 2.29-point cushion instead, two legs run at 0.41% and make 2.40%, three legs at 2.54%.

---

## 4. Everything tested and killed, with the number that killed it

| What was tested | The number that killed it |
|---|---|
| Three-arm book (the cable opening-range book, the yen leg, the EURUSD arm) | Its entire return is one percent of its trades. The best 1% carried 184% of the total; delete them and the book loses 161R. |
| Level-break continuation, prior 10-day extreme, 2 ATR stop, 5-day exit, six pairs | Negative on all six pairs in both halves. Held-out medians EURUSD -0.670, GBPUSD -0.400, USDJPY -0.262, EURJPY -0.354, AUDUSD -0.155, USDCAD -0.178; median of medians -0.308R, training -0.225R. |
| Displacement continuation, 2 ATR stop, six pairs | Positive in training and negative held out in every one of four cells: held out -0.257, -0.490, -0.477, -0.075R against training -0.108, +0.035, +0.137, +0.349. |
| Two-leg cross-sectional reversion, major against the basket | 0 of 4 cells positive. Cost was not the problem: 0.04R a trade. |
| Round-number barrier reversion, pokes through 00 and 50 levels | 5-pip band: 0 of 6 pairs positive, medians -0.038 to -0.233, book mean -0.113R over 1,155 trades. 10-pip band: 3 of 6, median of medians +0.008, under the four-of-six bar set before the run. |
| First-session overreaction, entry against the morning move | Dead in both halves: medians -0.019 to -0.091R, means -0.023 to -0.044R, 45-49% wins, negative after the tail cut. |
| The fade transferred to six cheap pairs | It does transfer, five of six pairs positive at the 1R exit, but the six-pair book floor-normalises to 0.83% a year against 2.95% for EURUSD alone, and it is negative in 2005-2015 (-17.7R at 1R, -21.4R at 5D). More instruments, five times the drawdown, a third of the return. |
| The gold account, 354 trades from 30 September to 9 December 2026 | Median +0.016R, mean +0.088R, 51.1% wins, median hold 8 minutes, 38% of trades inside +/-0.5R. The session rule tested on it does not beat its own mirror in either half, and nothing in that window makes money in either direction. |

The broader count, across every family measured in this project: 266 cells, mean of means -0.097R, median -0.029R, 86 of 266 positive. That is the base rate a new idea is competing against.

---

## 5. How a candidate is judged now

Two defects were found in our own method during the night. They are the reason the kills above can be trusted.

**Defect one: R built from the pattern's own extreme.** When the stop sits on the sweep bar's or the pattern's own extreme, it lands 4-5 basis points from entry against a 25-40 basis point daily range. The round turn then costs 0.26R to 0.50R no matter which pair is traded. Cost per unit of range is 1.6% to 2.8% on all twelve instruments tested, so cost is trivially payable at the ATR scale; it only bites when the construction makes R small. Standing rule: no family whose R comes from the pattern's own extreme.

**Defect two: the median as a gate.** For a target-based cell the median is a step function of the win rate, not a measure of edge. At a 2R target against a 1R stop the driftless median is -1.00R, so a cell at -0.004R "beats its baseline by a full R" while its true edge is +0.017R. The median is only a valid gate for time exits. For target exits the test is the mean against zero, and the null is the driftless win rate.

The gate as it stands, five parts:

1. Pre-registered before the run, with the cell named in advance.
2. Held out for the verdict: trained on 2005-2015, judged on 2016-2025.
3. Judged against the driftless baseline for its own geometry: median for time exits, mean against zero and the driftless win rate for target exits.
4. The tail cut: delete the best 1% of trades and it must still work.
5. Measured spread at the hour of the fill, not a constant per instrument.

Plus a frequency precondition that sits in front of all five: at least 15 trades per 60 days. Below that, a family cannot fund anything whatever its edge. Two of the dead families died there before the other checks were reached, and both of them die harder with the clock removed.

---

## 6. The arithmetic of speed

Size cannot buy speed, because size walks into the floor: at 1.25% risk 21% of starts die and the median is still 209 days. Frequency can, because it is the only lever that raises return without raising the risk that survives, and it scales with the square root:

| Independent legs of the same quality | Trades per 60 days | Annual at the size that survives | Time to +8% |
|---|---|---|---|
| 1 | 13.4 | 3.11% | 2.6 years (median path 1.7) |
| 2 | 26.8 | 4.40% | 1.8 years |
| 4 | 53.6 | 6.22% | 1.3 years |
| 9 | 120.6 | 9.33% | 0.86 years |
| 16 | 214.4 | 12.4% | 0.64 years |

That is why the hunt aimed at 90-120 trades per 60 days. The book has 13.4.

Two caveats. The square root assumes each new leg has the same mean and the same per-trade variance as the existing ones and is independent of them; a weaker leg buys less and a correlated one buys nothing, which is why day-overlap has to be reported as a number for every new construction. And the other route, raising the edge, needs 2.6 times what we have: 0.062R to 0.159R a trade. That is a different book, not a tweak.

---

## 7. The sixty-day question, and the answer

Sixty days to +8% against a 10% floor means the book must make about 80% of its own worst drawdown every 60 calendar days. Everything in this section is on that calendar basis, and every book figure is taken at the size where the worst excursion exactly equals the floor, so the drawdown in each line is 10%.

| | Two-leg | Three-leg | Required |
|---|---|---|---|
| r60: return per 60 calendar days divided by worst drawdown | 0.051 | 0.054 | 0.80 |
| Calmar: annual return divided by max drawdown | 0.31 | 0.33 | 4.87 |
| Net annual Sharpe | 0.77 | 0.85 | 1.9 to 3.9 |
| Time to recover the worst drawdown | 3.2 years | 3.2 years | 75 days |

The arithmetic, so it can be followed rather than trusted. Two legs make 3.11% a year at 0.649% risk per R, which is 3.11 x 60/365 = 0.51% per 60 days, against the 10% floor: 0.051. Three legs make 3.30% at 0.530% per R, 0.54% per 60 days: 0.054. The requirement is 8% against 10%, which is 0.80, so the gap is about fifteen and a half times on two legs and fourteen and a half on three. The Calmar requirement annualises 8% simply at 365/60, which is 48.7% a year, over the 10% floor: 4.87.

The Sharpe row is the approximate one. 1.9 is what it takes if the tails behave like a diffusion and 3.9 on this book's tails; both scale with the Calmar requirement above. The range is wide because the tail penalty is large: the worst start-relative excursion is 18.86R against the 4.33R a Gaussian with the same Sharpe implies, so this book takes 4.35 times the drawdown a Gaussian would. Any candidate carries that penalty unless its tails are genuinely thin.

Per trade, the requirement is a product of trades per 60 days and the square of the edge ratio:

| | Trades per 60 days | Mean/sd per trade | Product |
|---|---|---|---|
| Fade, 1R exit | 5.4 | 0.136 | 0.10 |
| G1 gap | 2.6 | 0.114 | 0.03 |
| Combined book | 15.3 | | 0.14 |
| Best cell of the 266 measured | 0.8 | 0.72 | 0.44 |
| Required | | | 6.96 |

The best product anything reached in this entire project is 0.44, from a cell with 47 trades in a decade that then failed the gate held out. The gap is a factor of sixteen, and the pattern is consistent: every cell with a large mean has almost no trades.

Frequency cannot close it. Closing it with frequency alone needs about 700 trades per 60 days, roughly twelve a day on one instrument, at a horizon where cost is 3-7% of R and the measured gross edge is near zero. Every intraday family tested was negative net in both halves.

Costs do not rescue it either, which was the one thing I expected to matter and did not. At daily horizons cost is 0.048R against a 0.129R gross edge, so it is not the binding constraint. Cutting the round turn from 0.9 pip to 0.2 pip lifts the product from 0.14 to about 0.26 and r60 from 0.051 to about 0.092: a factor of 1.8 against a requirement of about fifteen. A raw-spread account would not change the answer, so there is nothing to ask him about his account type.

What is attainable, so the answer is not just a no. r60 of 0.05 to 0.15 is where this book and its close relatives live, which is +8% in ten months to about two and a half years at a size with margin. A genuinely different class, slow horizon with breadth instead of speed, could plausibly reach 0.20 to 0.25, which is +8% in six to eight months. Still three to four times short of sixty days, but a real improvement on two years, and the only direction with headroom I can see.

So: sixty days is not reachable at retail costs, on this instrument or on any class I can construct or name. The honest offers are six to eight months with a different kind of book, if that class holds up, or about two years with this one. If sixty days is fixed, the thing to change is the target, not the setup.

---

## 8. What is open, and what would change the answer

**The phase-boundary wording.** Reading A against reading B in section 1. Material, unresolved, and needs the firm to confirm in writing before any purchase.

**The decade.** Every result rests on 2016-2025. The same book is negative on 2005-2015, and the six-pair version is worse there. Nothing here has been tested on a third decade.

**The censored starts at 0.50%.** "All in profit when the data ends" is measured at 0.65%. At 0.50% the censored group is larger and has not been distributed separately.

**The one direction with headroom.** Slow horizon with breadth: 15-25 instruments whose edge is genuinely per-instrument independent. The six-pair test already showed the four extra FX pairs carry no edge, so this needs data we do not currently use, such as swap rates, positioning or cross-asset series, rather than more of what we have. It is a research programme, not a night's work.

**What would change the answer.** A book with a net Sharpe above 2.5 at retail costs, or an instrument whose cost-to-range ratio is far better than anything in the twelve screened. Neither exists in anything measured here.

---

## 9. Status

Nothing is live. No challenge funded, no real order placed, no money moved. Every figure above is simulation on historical data held out 2016-2025, with costs charged per trade at the measured spread for the hour of the fill. The one exception is the gold account, which is his own trade history and is real money already traded.

Working records: the trial ledger, rows T634 to T720, plus the per-family result files named in each run report. Every figure in this document is quoted from the run reports that wrote those rows; the ledger itself was not re-read for this write-up, so treat the figures as the runs reported them rather than as independently checked.
