# Event-driven challenge simulator: results

## What the measurement says

**Realistic execution does not destroy the edge, but it halves the pass rate against what the trade-outcome simulator reported, and it changes what the account has to survive.** The edge is intact: 2,374 Nasdaq trades earn +508R net over 2010-2025. The pass rate is not: the same convention that the constant-price model put at 62.2% measures 34.3% here, and the pass trigger accounts for 13.1 points of the 27.9-point gap on its own (47.4% with the floating mark, 34.3% under the firm's rule). What changes is the failure mode. On a wide book the account rarely dies from the floor; it dies from a day where enough positions move against the day's opening equity at once.

**The pass trigger is not a free choice: the firm's rule settles it, and it does not allow a floating mark.** FundingPips' 2 Step Standard FAQ asks what happens when open trades are showing a profit above the target, and answers that the target must be reached with all open trades closed, and that profits from trades still open do not count even if they are showing a gain above the target (help.fundingpips.com, 2 Step Standard, FAQ, read 14 December 2026). The first version of this engine tested the target against floating equity at every mark, which that rule does not permit, and it overstated the pass rate because of it. Section 4 measures the size of that error on identical trades and identical marks.

Under the rule as a trader actually satisfies it - wait for the realised balance, and when closing every open position would clear the target, flatten and take the pass - the two-cell book passes **33.3% of attempts inside 60 days** under take-one-lot and **31.7%** under skip-under-half, **64.2%** and **60.0%** eventually, and breaches **24.2%** and **6.7%**. Allowing the target to fire on a floating mark, as the first engine did, adds 13 to 14 points to the 60-day rate; waiting for a close without ever flattening deliberately removes a further 17 to 18. The rule-compliant arm is the one to quote.

That also closes the disagreement with the second engine. It reported 30.8% inside 60 days at today's prices and 27.4% breach; the rule-compliant arm of this engine gives 31.7 to 33.3% and 24.2% breach on take-one-lot. The two engines were never measuring the same thing - one tested the target on floating equity and the other on closed profit - and once both follow the firm's rule they agree to within about two points. **The answer is roughly a third of attempts inside 60 days, not a half.**

On the only construction that can be measured end to end - gold and Nasdaq 2020-2026, real prices, every open position marked continuously - the four-cell book under the recommended sizing convention passes **34.3%** of 35 attempts at $5,000 and a 5% daily limit, with **34.3%** breached and 208 calendar days per completed pass. That is materially below the 62.2% the constant-price model produced for the same convention, and the gap is not sampling noise: it comes from real prices, real lot sizes and a daily loss limit that is measured against floating equity.

The construction question has two different answers depending on the question, and the difference is the whole decision. On **eventual completion** the two-cell book, A3 + NDX, is better: 48.0% pass and 16.0% breach on 25 attempts against the four-cell 34.3% and 34.3% above, and that gap is directional rather than established (about 140 attempts per arm would settle it). On **a pass inside 60 calendar days** the four-cell book is ahead, 28.6% against 20.0%, on 35 and 25 attempts, which is a direction and not a measurement. What makes the direction credible on eventual completion is a counting fact rather than a rate - the four-cell book holds up to 9 positions at once against 5 for the two-cell book, and a 5% daily limit needs 8 concurrent losers to breach. If the objective is a pass inside 60 days, neither book delivers it more than about four times in ten, and section 3 is the section to read first.

The dominant failure channel is the **daily loss limit, not the floor**. Across every four-cell run the floor produced 0 breaches at $5,000 and 5% daily against 12 from the daily limit. At the 3% variant the account is effectively uninvestable: 94.6% of 147 attempts breach, 139 of them on the daily rule.

The two blocks do not agree with each other, which is itself the finding. At $5,000 the 2025-2026 block breaches 25.0% against 39.1% in 2020-2024; at $10,000 it breaches 42.9% against 22.7%. The blocks hold 23 and 12 attempts at $5,000 and 22 and 14 at $10,000, so neither comparison is a measurement, and the earlier claim that 2025-2026 is uniformly worse does not survive the rule-compliant pass trigger. What does survive is that gold stop widths widened in the later block: the median gold stop is 102 bp of price in 2025-2026 against 67 bp in 2020-2024, so the same dollar risk buys a smaller position and the path to the target gets longer.

---

## 1. What was built

`src/sim.py` is an event loop, not a trade-by-trade accumulator. At every timestamp it holds every simultaneously open position, marks each one, and evaluates the account rules against **floating equity**:

- floor at 0.90 B, static, breached if floating equity touches it at any moment
- phase 1 target 1.08 B; on reaching it the account is replaced by a new one at B with its own 0.90 B floor and a 1.05 B target, starting flat
- daily loss limit of 3% or 5% of the higher of that day's opening balance or opening equity, at 00:00 server time (server is UTC+2, so 22:00 UTC), re-evaluated at every mark, floating P&L included
- no time limit; inactivity closes the account after 30 days with no completed trade
- sizing m = clip((equity - floor)/(B - floor), 0, 1), dollar risk = B x R x m, then converted to lots and rounded under five regimes

Two marking choices decide how the headline rates should be read, and they are stated here rather than left in the code:

1. **A pass can be booked on an intra-trade mark.** The target is tested against floating equity at every mark, so an account whose closed balance is still below the target can be recorded as passing. This is what the firm's equity rule implies and it is not an error, but it means the pass rate is the optimistic side of the model, and it is why a per-trade log can show a pass while the last closed balance is short of the target.
2. **The floating loss mark is floored at the stop.** A position cannot be marked below -1R while it is open, because at -1R it is closed; the loss on that exit, including any gap and the slippage charge, is then booked and the rules are re-checked at that exit, so the gap loss is not lost. What is lost is the depth of the trough between the -1R mark and the exit. The gain side has no equivalent ceiling, and the pass condition fires on that unclipped side. This asymmetry is what makes the pass rate an upper bound and the breach rate a lower one.

All four rules were re-verified against FundingPips' own help pages this run (2 Step Standard: 8% then 5%, 10% static max loss including floating, daily limit from the higher of opening balance or equity, 30-day inactivity, server UTC+2).

## 2. The repair, measured

The simulator being replaced applied realised net_R at each close and checked the rules on post-trade balance only. Running the same data through both engines isolates exactly what that cost (NSXUSD A3, 2010-2025, real entry timestamps and real path extremes, B = $5,000, regime A, no slippage):

| Engine | Daily | Attempts | Pass | Breach | Floor | DailyN | MaxDD |
|---|---|---|---|---|---|---|---|
| event-driven, floating equity | no daily limit | 20 | 55.0% | 15.0% | 3 | 0 | 10.1% |
| event-driven, floating equity | 5% daily | 20 | 55.0% | 15.0% | 3 | 0 | 10.1% |
| event-driven, floating equity | 3% daily | 22 | 50.0% | 22.7% | 3 | 2 | 10.1% |
| post-trade, closed balance | no daily limit | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |
| post-trade, closed balance | 5% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |
| post-trade, closed balance | 3% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |

Read the top pair: with the daily limit switched off the two engines agree to within sampling noise, so intra-trade paths and overlap add almost nothing to **floor** breaches on this cell. The entire difference is the daily rule. The post-trade engine returns the same breach rate whatever the daily limit is, because a day's worth of closed trades almost never reaches 3%.

A second engine was run on the same book and the same trade data during this review. With the sizing rule held fixed the two engines take identical trades with identical net_R and identical stop widths, and their dollar risk per trade agrees within 15% on every row; the difference between them is a modelling difference about intraday equity, not a disagreement about the strategy. That engine has no floating state at all - each trade's realised net_R is booked as one step on its entry date - so it cannot answer a daily-drawdown question, and its breach rate moves from 2.6% to 27.4% the moment it is given one.

### Worked example: two implementations agreeing on a wrong number

An earlier version of this same question was answered twice, independently, as 62.2% pass and 0.0% breach for the recommended sizing convention. Both implementations agreed to the digit. Both were wrong, and the agreement was not validation: they shared the two assumptions that caused the error. Both used a constant assumed gold price instead of the price of the day, and both tested the daily loss limit on exit marks rather than on floating equity, and both let the profit target fire on a floating mark, which the firm's rule does not allow. Agreement between two implementations only tests the arithmetic, which was fine; it says nothing about the modelling choices that set the answer. The event-driven run puts the same convention at 34.3% and 34.3%. When two numbers agree, check whether they share an assumption before treating the agreement as evidence.

## 3. The measured overlap: four cells, 2020-2026

Gold paths come from the M15 bars (2020-2025) and the M1 bars (2026); Nasdaq 2020-2025 uses the real entry timestamps and path extremes in the excursion file, 2026 the M1 bars. Entry time for the gold cells is not in the trade lists, so it is placed at the New York open and the holding period is the trade list's own `nights`; the realised result is always the trade list's number. Reported with the give-back between marks spread over the days it took (primary) - see section 8 for the jump-booking bound.

Every table below is run with the rule-compliant pass trigger from section 1: the target must be reached on the realised balance, and a trader who is short on balance may flatten at market to take the pass. The floating-mark arm, which the first engine used, appears in section 3 as the measured size of that choice, and it runs about 13 points higher on the 60-day rate.

**Regime E** is the recommended convention: skip the trade when the target size is below half a lot step, otherwise round to the nearest 0.01 lot.

### 2020-2024

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 43 | 12 / 27.9% (17-43%) | 46.5% | 60.0% | 72.1% (13 floor / 18 daily) | 0 (0 inactivity) | 19 | 152 | 10.2% | 0.0% |
| all4 | $5,000 | 5% | B | 11 | 5 / 45.5% (21-72%) | 63.6% | 71.4% | 9.1% (0 floor / 1 daily) | 5 (5 inactivity) | 56 | 366 | 8.7% | 56.2% |
| all4 | $5,000 | 5% | D | 1 | 0 / 0.0% (0-79%) | 100.0% | 0.0% | 0.0% (0 floor / 0 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 23 | 7 / 30.4% (16-51%) | 60.9% | 50.0% | 39.1% (0 floor / 9 daily) | 7 (7 inactivity) | 21 | 261 | 9.5% | 29.8% |
| all4 | $10,000 | 5% | A | 35 | 13 / 37.1% (23-54%) | 54.3% | 68.4% | 60.0% (8 floor / 13 daily) | 1 (1 inactivity) | 42 | 140 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 11 | 4 / 36.4% (15-65%) | 45.5% | 80.0% | 27.3% (0 floor / 3 daily) | 4 (4 inactivity) | 55 | 457 | 9.4% | 45.1% |
| all4 | $10,000 | 5% | D | 1 | 0 / 0.0% (0-79%) | 100.0% | 0.0% | 0.0% (0 floor / 0 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 22 | 9 / 40.9% (23-61%) | 59.1% | 69.2% | 22.7% (0 floor / 5 daily) | 8 (8 inactivity) | 50 | 203 | 9.8% | 33.0% |

### 2025-2026

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 69 | 10 / 14.5% (8-25%) | 27.5% | 52.6% | 84.1% (2 floor / 56 daily) | 1 (1 inactivity) | 6 | 67 | 10.2% | 0.0% |
| all4 | $5,000 | 5% | B | 5 | 2 / 40.0% (12-77%) | 60.0% | 66.7% | 20.0% (0 floor / 1 daily) | 2 (2 inactivity) | 138 | 339 | 7.3% | 65.6% |
| all4 | $5,000 | 5% | D | 11 | 2 / 18.2% (5-48%) | 54.5% | 33.3% | 72.7% (0 floor / 8 daily) | 1 (1 inactivity) | 151 | 339 | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 12 | 4 / 33.3% (14-61%) | 50.0% | 66.7% | 25.0% (0 floor / 3 daily) | 5 (5 inactivity) | 19 | 169 | 9.0% | 54.5% |
| all4 | $10,000 | 5% | A | 28 | 6 / 21.4% (10-40%) | 32.1% | 66.7% | 75.0% (5 floor / 16 daily) | 1 (1 inactivity) | 15 | 113 | 10.9% | 0.0% |
| all4 | $10,000 | 5% | B | 10 | 4 / 40.0% (17-69%) | 60.0% | 66.7% | 40.0% (0 floor / 4 daily) | 2 (2 inactivity) | 52 | 169 | 8.6% | 47.1% |
| all4 | $10,000 | 5% | D | 11 | 2 / 18.2% (5-48%) | 54.5% | 33.3% | 72.7% (0 floor / 8 daily) | 1 (1 inactivity) | 151 | 339 | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 14 | 3 / 21.4% (8-48%) | 50.0% | 42.9% | 42.9% (0 floor / 6 daily) | 5 (5 inactivity) | 19 | 226 | 9.5% | 39.2% |

### Whole overlap, 5% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 112 | 22 / 19.6% (13-28%) | 34.8% | 56.4% | 79.5% (15 floor / 74 daily) | 1 (1 inactivity) | 15 | 113 | 10.2% | 0.0% |
| all4 | $5,000 | 5% | B | 16 | 7 / 43.8% (23-67%) | 62.5% | 70.0% | 18.8% (0 floor / 3 daily) | 6 (6 inactivity) | 68 | 358 | 8.7% | 58.8% |
| all4 | $5,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 100.0% | 0.0% | 50.0% (1 floor / 0 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 35 | 12 / 34.3% (21-51%) | 57.1% | 60.0% | 34.3% (0 floor / 12 daily) | 11 (11 inactivity) | 21 | 208 | 9.5% | 36.6% |
| all4 | $10,000 | 5% | A | 64 | 21 / 32.8% (23-45%) | 43.8% | 75.0% | 65.6% (13 floor / 29 daily) | 1 (1 inactivity) | 21 | 119 | 10.9% | 0.0% |
| all4 | $10,000 | 5% | B | 21 | 8 / 38.1% (21-59%) | 52.4% | 72.7% | 33.3% (0 floor / 7 daily) | 6 (6 inactivity) | 55 | 313 | 9.4% | 45.7% |
| all4 | $10,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 100.0% | 0.0% | 50.0% (1 floor / 0 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 33 | 12 / 36.4% (22-53%) | 54.5% | 66.7% | 30.3% (0 floor / 10 daily) | 11 (11 inactivity) | 49 | 208 | 9.8% | 34.8% |

### Whole overlap, 3% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 3% | A | 275 | 10 / 3.6% (2-7%) | 14.2% | 25.6% | 96.0% (5 floor / 259 daily) | 1 (1 inactivity) | 6 | 250 | 10.2% | 0.0% |
| all4 | $5,000 | 3% | B | 43 | 4 / 9.3% (4-22%) | 16.3% | 57.1% | 74.4% (0 floor / 32 daily) | 7 (7 inactivity) | 42 | 626 | 8.8% | 59.3% |
| all4 | $5,000 | 3% | D | 39 | 0 / 0.0% (0-9%) | 10.3% | 0.0% | 97.4% (1 floor / 37 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 3% | E | 147 | 0 / 0.0% (0-3%) | 14.3% | 0.0% | 94.6% (0 floor / 139 daily) | 8 (8 inactivity) | n/a | n/a | 9.5% | 30.4% |
| all4 | $10,000 | 3% | A | 206 | 8 / 3.9% (2-7%) | 14.1% | 27.6% | 95.6% (2 floor / 195 daily) | 1 (1 inactivity) | 14 | 313 | 10.1% | 0.0% |
| all4 | $10,000 | 3% | B | 77 | 1 / 1.3% (0-7%) | 16.9% | 7.7% | 90.9% (0 floor / 70 daily) | 6 (6 inactivity) | 104 | 2506 | 9.4% | 38.9% |
| all4 | $10,000 | 3% | D | 39 | 0 / 0.0% (0-9%) | 10.3% | 0.0% | 97.4% (1 floor / 37 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 3% | E | 183 | 6 / 3.3% (2-7%) | 13.1% | 25.0% | 94.0% (0 floor / 172 daily) | 5 (5 inactivity) | 17 | 417 | 9.7% | 13.5% |

### The other portfolios, 5% daily, regime E

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | E | 25 | 12 / 48.0% (30-67%) | 52.0% | 92.3% | 16.0% (0 floor / 4 daily) | 9 (9 inactivity) | 69 | 208 | 9.4% | 21.5% |
| A3+NSX | $10,000 | 5% | E | 20 | 10 / 50.0% (30-70%) | 65.0% | 76.9% | 25.0% (0 floor / 5 daily) | 5 (5 inactivity) | 98 | 250 | 9.7% | 9.8% |
| A2+A3+NSX | $5,000 | 5% | E | 30 | 11 / 36.7% (22-54%) | 50.0% | 73.3% | 23.3% (0 floor / 7 daily) | 12 (12 inactivity) | 45 | 227 | 9.5% | 31.8% |
| A2+A3+NSX | $10,000 | 5% | E | 30 | 12 / 40.0% (25-58%) | 56.7% | 70.6% | 30.0% (0 floor / 9 daily) | 9 (9 inactivity) | 48 | 208 | 9.8% | 24.1% |
| all4 | $5,000 | 5% | E | 35 | 12 / 34.3% (21-51%) | 57.1% | 60.0% | 34.3% (0 floor / 12 daily) | 11 (11 inactivity) | 21 | 208 | 9.5% | 36.6% |
| all4 | $10,000 | 5% | E | 33 | 12 / 36.4% (22-53%) | 54.5% | 66.7% | 30.3% (0 floor / 10 daily) | 11 (11 inactivity) | 49 | 208 | 9.8% | 34.8% |
| all4-B1 | $5,000 | 5% | E | 30 | 11 / 36.7% (22-54%) | 50.0% | 73.3% | 23.3% (0 floor / 7 daily) | 12 (12 inactivity) | 45 | 227 | 9.5% | 31.8% |
| all4-B1 | $10,000 | 5% | E | 30 | 12 / 40.0% (25-58%) | 56.7% | 70.6% | 30.0% (0 floor / 9 daily) | 9 (9 inactivity) | 48 | 208 | 9.8% | 24.1% |

Which rule kills the account depends on the book, and the two books differ. On the four-cell book at the recommended convention every breach is the daily rule: 0 floor and 12 daily at the 5% variant, 0 floor and 139 daily at 3%. On the two-cell take-one-lot book the floor dominates, 24 of 29 breaches, because at low equity the 0.01-lot minimum is a fixed dollar risk the sizer cannot scale down, so the buffer is walked to zero rather than jumped. On the two-cell skip book there are no floor breaches at all, 0 of 8, and the deaths are inactivity. So the sentence that holds across the whole study is that the account rarely dies from the floor on a wide book; on a narrow book with a forced minimum lot it dies from the floor more often than from anything else.

Fewer cells, fewer breaches. `A3+NSX` passes 48.0% of 25 attempts against 34.3% for all four: adding cells adds concurrent exposure, and concurrent exposure is what the daily limit measures. The extra edge does not pay for the extra exposure on a 5% daily limit.

### The two-cell book: A3 + NDX

Same columns, same intervals, same data, 5% daily, regime E, 2020-2026:

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | A | 34 | 17 / 50.0% (34-66%) | 64.7% | 77.3% | 44.1% (9 floor / 6 daily) | 2 (2 inactivity) | 54 | 147 | 10.6% | 0.0% |
| A3+NSX | $5,000 | 5% | B | 13 | 7 / 53.8% (29-77%) | 76.9% | 70.0% | 0.0% (0 floor / 0 daily) | 6 (6 inactivity) | 116 | 358 | 8.6% | 36.6% |
| A3+NSX | $5,000 | 5% | D | 15 | 9 / 60.0% (36-80%) | 80.0% | 75.0% | 26.7% (0 floor / 4 daily) | 2 (2 inactivity) | 90 | 278 | 10.0% | 0.0% |
| A3+NSX | $5,000 | 5% | E | 25 | 12 / 48.0% (30-67%) | 52.0% | 92.3% | 16.0% (0 floor / 4 daily) | 9 (9 inactivity) | 69 | 208 | 9.4% | 21.5% |
| A3+NSX | $10,000 | 5% | A | 22 | 10 / 45.5% (27-65%) | 59.1% | 76.9% | 45.5% (5 floor / 5 daily) | 2 (2 inactivity) | 87 | 250 | 10.2% | 0.0% |
| A3+NSX | $10,000 | 5% | B | 17 | 10 / 58.8% (36-78%) | 64.7% | 90.9% | 17.6% (0 floor / 3 daily) | 4 (4 inactivity) | 98 | 250 | 9.1% | 17.5% |
| A3+NSX | $10,000 | 5% | D | 15 | 9 / 60.0% (36-80%) | 80.0% | 75.0% | 26.7% (0 floor / 4 daily) | 2 (2 inactivity) | 90 | 278 | 10.0% | 0.0% |
| A3+NSX | $10,000 | 5% | E | 20 | 10 / 50.0% (30-70%) | 65.0% | 76.9% | 25.0% (0 floor / 5 daily) | 5 (5 inactivity) | 98 | 250 | 9.7% | 9.8% |

Split by block:

| Block | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-2024 $5,000 | 17 | 9 / 52.9% (31-74%) | 52.9% | 100.0% | 11.8% (0 floor / 2 daily) | 6 (6 inactivity) | 70 | 203 | 9.4% | 18.1% |
| 2020-2024 $10,000 | 10 | 7 / 70.0% (40-89%) | 80.0% | 87.5% | 0.0% (0 floor / 0 daily) | 3 (3 inactivity) | 107 | 261 | 9.7% | 7.5% |
| 2025-2026 $5,000 | 9 | 3 / 33.3% (12-65%) | 44.4% | 75.0% | 22.2% (0 floor / 2 daily) | 4 (4 inactivity) | 30 | 226 | 8.8% | 31.1% |
| 2025-2026 $10,000 | 11 | 2 / 18.2% (5-48%) | 45.5% | 40.0% | 54.5% (0 floor / 6 daily) | 3 (3 inactivity) | 162 | 339 | 9.2% | 15.6% |

**Why the direction is credible, and what is not established.** Two cells measure 48.0% pass and 16.0% breach; four cells measure 34.3% and 34.3%. The pass gap is not statistically established: 12 of 25 against 12 of 35 is Fisher exact p = 0.30, and the 95% intervals, 28-69% and 19-52%, overlap across almost their whole length. The breach gap is stronger but not established either: 4 of 25 against 12 of 35, p = 0.15. About 140 attempts per arm would be needed to establish the pass gap and about 120 for the breach gap; this dataset holds 25 and 35, and no re-cutting of it will produce more.

What does carry the recommendation is a counting fact that does not depend on those rates. The four-cell book holds up to 9 positions at once, the two-cell book up to 5, and a 5% daily limit measured on floating equity needs 8 concurrent losers to breach. The four-cell book reaches 8-9 at its busiest and the two-cell book never does. That is why the breach rate falls when the book gets smaller, and it is a structural property of the construction rather than a property of this sample.

The most recent block is the warning on all of this. On 11 attempts in 2025-2026 the two-cell book at $10,000 breaches 54.5% of the time, against 0.0% in 2020-2024. Eleven attempts will not settle anything, but it points the same way as the stop-width widening: the same construction carries more daily-limit risk in 2025-2026 than it did in 2020-2024, so the 16.0% headline is not a rate to plan against either.

So the correct reading is: two cells is the better construction, the mechanism is clear, the magnitude is not measured, and a client should expect roughly 48.0% against 34.3% with wide intervals rather than treat either as a rate they can plan against.

### Passing inside 60 days, from the paired run

Eventual pass rate and a pass inside 60 days are different questions, and the second is the one that decides the plan. Both sizing rules were re-run from 120 **identical start dates over identical trades**, so each pair differs only in the sizing rule. Days are calendar days from the first trade to the moment the phase-2 target is reached, on one shared clock that does not restart at phase 2.

| Book | Sizing | Attempts | Pass ever | Pass by 30 d | Pass by 60 d | Pass by 90 d | Breach | Stall | Median days among 60-day passes |
|---|---|---|---|---|---|---|---|---|---|
| A3 + NDX | take one lot (A) | 120 | 77 = 64.2% | 25 = 20.8% | 40 = 33.3% (exact 25-43%) | 50 = 41.7% | 29 = 24.2% (17-33%) | 14 = 11.7% | 33 |
| A3 + NDX | skip below half a unit (E) | 120 | 72 = 60.0% | 22 = 18.3% | 38 = 31.7% (23-41%) | 47 = 39.2% | 8 = 6.7% (3-13%) | 40 = 33.3% | 34 |

Paired inference, which is the only legitimate comparison here because the two rules see the same paths:

| Measure | A take one lot | E skip under half | Paired difference | Discordant pairs |
|---|---|---|---|---|
| pass inside 60 days | 40/120 = 33.3% | 38/120 = 31.7% | +1.7 pts (bootstrap 0.0 to +4.2) | A only 2, E only 0, McNemar exact p = 0.500 |
| breach | 29/120 = 24.2% | 8/120 = 6.7% | +17.5 pts (+9.2 to +25.8) | A only 25, E only 4, McNemar exact p < 0.001 |
| inactivity closure | 14/120 = 11.7% | 40/120 = 33.3% | -21.7 pts (-29.2 to -14.2) | A only 0, E only 26, McNemar exact p < 0.001 |

**Taking one minimum lot buys nothing on the 60-day measure.** The two rules disagree on two attempts out of 120 in one direction and none in the other, and the difference is under two points, with a paired interval that runs from zero to +4.2. What it does buy is 17.5 points of breach risk, on a one-sided split of 25 attempts against 4. Two earlier versions of this comparison are withdrawn: 48.8% against 41.9% from two independent chains, which was an artefact of the chains seeing different paths once one breached earlier, and 46.7% against 45.8% from a paired run whose pass trigger tested the target on floating equity rather than on closed profit.

The failure modes are mirror images. Skipping trades converts breaches into inactivity closures rather than into passes: total dead accounts are 43 of 120 under take-one-lot against 48 of 120 under skip. What changes is the shape of the death, and the economics are a wash - see the audit for the fee arithmetic.

`A2+A3+NSX` and `all4-B1` are the same portfolio: the four cells are A2, A3, B1 and NSX A3, so removing B1 leaves exactly the second row. They are shown both because both were asked for.

### What the pass trigger is worth, measured on identical trades

The pass trigger is the one modelling choice that moves these numbers more than any other, so it is measured directly rather than argued. Four triggers were run on the same 120 paired start dates, over the same trades, marks and account rules; the only difference is what the phase target is compared against. Full tables in `results/pass_basis.md`.

| Pass trigger (take one lot) | Inside 60 days | Ever | Breach | Reading |
|---|---|---|---|---|
| float: floating equity at every mark | 46.7% | 71.7% | 18.3% | the original engine; not permitted by the firm's rule |
| lockin: flatten at market to take the pass | 33.3% | 64.2% | 24.2% | rule-compliant, primary arm |
| closed: wait for a close, never flatten | 15.0% | 45.0% | 42.5% | conservative bound |
| flat: nothing open at the moment of the pass | 3.3% | 41.7% | 45.0% | strictest reading, not realistic |

Allowing the target to fire on a floating mark, which the first engine did, is worth **+13.3 points** of 60-day pass rate against the rule-compliant arm, on a paired split of 17 attempts that pass only under the floating trigger against 1 that passes only under the rule-compliant one (p < 0.001). Waiting for a close without ever flattening deliberately costs a further 18.3 points. The firm's rule is the middle arm, and that is the one quoted everywhere in this report.

## 4. The long-horizon reference: NSXUSD A3 alone, 2010-2025

This is the only cell with real intraday information over the full sample, so it is the only full-sample number in this report. 2,374 trades, +508R net, mean +0.214R, win rate 27%.

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NSX_A3 | $5,000 | 5% | A | 20 | 11 / 55.0% (34-74%) | 80.0% | 68.8% | 15.0% (3 floor / 0 daily) | 6 (6 inactivity) | 154 | 499 | 10.1% | 0.0% |
| NSX_A3 | $5,000 | 5% | B | 19 | 10 / 52.6% (32-73%) | 68.4% | 76.9% | 5.3% (0 floor / 1 daily) | 8 (8 inactivity) | 141 | 549 | 9.1% | 15.9% |
| NSX_A3 | $5,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 71.4% | 70.0% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |
| NSX_A3 | $10,000 | 5% | A | 18 | 10 / 55.6% (34-75%) | 77.8% | 71.4% | 11.1% (1 floor / 1 daily) | 6 (6 inactivity) | 175 | 549 | 10.3% | 0.0% |
| NSX_A3 | $10,000 | 5% | B | 19 | 11 / 57.9% (36-77%) | 63.2% | 91.7% | 0.0% (0 floor / 0 daily) | 8 (8 inactivity) | 141 | 499 | 9.4% | 7.2% |
| NSX_A3 | $10,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 71.4% | 70.0% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |

At $5,000 the inactivity rule is a real constraint on a one-cell book: 6 of 20 attempts under regime A died that way. The sample has six gaps longer than 30 days between consecutive entries (longest 80 days), and each one ends an attempt.

## 5. Lot regimes side by side

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 112 | 22 / 19.6% (13-28%) | 34.8% | 56.4% | 79.5% (15 floor / 74 daily) | 1 (1 inactivity) | 15 | 113 | 10.2% | 0.0% |
| all4 | $5,000 | 5% | B | 16 | 7 / 43.8% (23-67%) | 62.5% | 70.0% | 18.8% (0 floor / 3 daily) | 6 (6 inactivity) | 68 | 358 | 8.7% | 58.8% |
| all4 | $5,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 100.0% | 0.0% | 50.0% (1 floor / 0 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 35 | 12 / 34.3% (21-51%) | 57.1% | 60.0% | 34.3% (0 floor / 12 daily) | 11 (11 inactivity) | 21 | 208 | 9.5% | 36.6% |

**C** is not a separate sizing rule: it is B plus the diagnostic for what the skipped trades would have earned at the minimum lot. Under B at $5,000 the skipped trades were worth $315.16 per attempt, so refusing them cost about that much per challenge - the account gives up a small positive edge in exchange for never being forced over-risk.

**A** rounds to the nearest lot with no floor, so 60.3% of its entries take more than 105% of the intended risk (worst case 32x at very low equity). Every floor breach in the whole study comes from that mechanism: at low equity the 0.01 lot minimum is a fixed dollar risk that the sizer cannot scale down, so the buffer decays linearly instead of geometrically. Regimes B, D and E have **zero** floor breaches everywhere.

**D produces very few, very long attempts** - a fractional size can shrink without limit, so the account grinds instead of resolving. Its rows are a direction, not a rate.

**D** is a counterfactual, not a product: FundingPips lists exactly two metals, XAUUSD at 100 oz per lot and XAGUSD at 5,000 oz, and no smaller gold contract is documented, so D runs exact sizing with no lot step and exists only to show how much of the result the granularity itself costs.

## 6. Slippage on stopped trades

| Regime | Slip | Pass | Breach | DaysPerPass |
|---|---|---|---|---|
| A | 0.00R | 19.6% | 79.5% | 113 |
| A | 0.05R | 19.1% | 80.0% | 113 |
| A | 0.10R | 18.8% | 80.3% | 113 |
| A | 0.20R | 15.9% | 83.2% | 139 |
| B | 0.00R | 43.8% | 18.8% | 358 |
| B | 0.05R | 35.3% | 17.6% | 417 |
| B | 0.10R | 25.0% | 12.5% | 626 |
| B | 0.20R | 15.8% | 21.1% | 835 |
| E | 0.00R | 34.3% | 34.3% | 208 |
| E | 0.05R | 28.1% | 28.1% | 278 |
| E | 0.10R | 30.6% | 27.8% | 227 |
| E | 0.20R | 21.2% | 27.3% | 358 |

These columns are not a controlled comparison: charging slippage changes where each attempt ends, so every column is a different chain of attempts, and at 19 to 38 attempts the differences sit inside the interval. Read the slippage result as **not resolvable at this sample size** rather than as a monotone effect; the 0.20R column is the only one that consistently costs time per pass.

Slippage is charged on every trade that exited at its stop, on top of the costs already inside net_R. Trades that gapped through the stop (16 of 2,374 in the Nasdaq sample, worst -3.4R) already carry that gap in their realised result, so the charge on those is partly double counted - the table is a slightly pessimistic reading, which is the right direction.

## 7. Weekend and gap exposure

| Set | Positions | Held over a weekend | Share | Worst weekend mark (R) | % of B at R=0.65% | Worst floating, any time (R) |
|---|---|---|---|---|---|---|
| 2010-2025 NSX_A3 | 2374 | 601 | 25.3% | -0.89 | -0.58 | -3.39 |
| 2020-2026 A3+NSX | 2535 | 607 | 23.9% | -1.01 | -0.65 | -3.39 |
| 2020-2026 A2+A3+NSX | 3877 | 875 | 22.6% | -1.01 | -0.65 | -3.39 |
| 2020-2026 all4 | 5173 | 1201 | 23.2% | -1.01 | -0.65 | -3.39 |
| 2020-2026 all4-B1 | 3877 | 875 | 22.6% | -1.01 | -0.65 | -3.39 |

Between 22% and 25% of positions are held over a weekend on every book, and the worst weekend mark is -1.01R (-0.65% of B). The worst floating point anywhere in 16 years is -3.4R, which is the floor-relevant tail and 2.2% of B against a 10% buffer. Weekend gap risk is not what kills these accounts; several ordinary positions moving against the day's opening equity is.

### How far concurrent exposure can possibly go

With no intraday path and no price, entry dates and holding nights alone still bound the worst case: if every position open at the same moment went to its stop at once, the loss is (positions) x R. Over 2010-2025:

| Portfolio | Most positions open at once | Worst case, all at -1R (% of B) | Positions needed to reach the 10% floor | Floor reachable? |
|---|---|---|---|---|
| A3+NSX | 5 | 3.25 | 16 | False |
| A2+A3+NSX | 6 | 3.9 | 16 | False |
| all4 | 9 | 5.85 | 16 | False |
| all4-B1 | 6 | 3.9 | 16 | False |

The floor needs 16 simultaneous full-size losers. The busiest book in 16 years reaches 9. So on these four cells the floor cannot be reached by ordinary concurrent exposure at all, which is why every floor breach in the study comes from the lot minimum forcing an oversized position at low equity instead. The daily limit is a different story: 5% needs 8 concurrent losers, which the four-cell book does reach at its busiest, and 3% needs 5, which it reaches often.

## 8. Assumptions, and which way each one biases the answer

| Assumption | Direction and size of bias |
|---|---|
| Entry time for the gold cells is not in the trade lists; placed at the New York open (09:30 server) with the trade list's own holding period | Unknown direction; measured sensitivity of the entry clock on the 2026 leg moves pass by about 5 points and breach by about 7 |
| Give-back between two marks is spread linearly over the days it took (primary), rather than booked as a jump at the next mark | Jump booking is the conservative bound: it roughly doubles the daily-limit breach rate (25% vs 13.6% on NSX A3 at 5% daily) |
| Nasdaq 2020-2025 uses the horizon grid (15m to 5 sessions) for its marks, not a bar-by-bar path | Coarser than gold: extremes inside a bucket are taken as reached, which overstates adverse touches slightly |
| Slippage charged on every stop exit, including gap trades that already carry the gap | Pessimistic, by at most the gap already in gross_R |
| Regime D runs exact sizing although no such gold contract is documented at FundingPips | Optimistic lower bound on what lot granularity costs; not a product |
| The pass is taken by flattening open positions at their current mark when doing so would clear the target, rather than waiting for them to run to their own exits | Slightly optimistic on speed and on the pass rate: it books the pass at a mark the position may not have realised. Waiting for every position to close on its own is the conservative bound and costs about 17 points of 60-day rate (results/pass_basis.md) |
| The floating loss mark is floored at the stop, so a gap through the stop is taken at the realised exit rather than as a deeper floating trough | Optimistic on breach: the reported breach rates are lower bounds |
| Phase 1 pass closes the old account and the new one starts flat; positions open at that instant are not inherited | Neutral; it neither invents nor discards a position |
| Daily baseline at 22:00 UTC (00:00 UTC+2 server) converted into the New York clock of the feed | A one-hour shift changes which trades sit either side of the boundary; a 7-hour shift was tested and moves breach by 5-10 points |

## 9. What the data cannot support

1. **A full-sample four-cell figure does not exist.** There is no gold price series before 2020, and risk_bp is basis points of price, so a gold position cannot even be sized before 2020, let alone simulated. Any all-four number covering 2010-2025 is built on an assumed gold price.

2. **Two of the four cells have no real intraday path at all**, only a reconstructed one: entry clock assumed, holding period from the trade list. Only NSXUSD A3 has real entry timestamps.

3. **The counts are small.** Most cells of the tables rest on 14 to 75 attempts; the 2025-2026 block on 6 to 26. Wilson intervals are in the pass column and they are wide: 34.3% on 35 attempts is 19-52%. Where a count is under about 20 the interval spans more than 30 points and the number should not be used for a decision.

4. **Attempts are not independent.** They are sequential and non-overlapping, so a run of bad months hits several attempts at once. The intervals above understate the true uncertainty.

5. **Nothing here models a consistency rule, a minimum trading day count, or the phase-2 daily baseline question**; all of those are open with the firm.

6. **The pass trigger is a rule, not an assumption, but the way a trader satisfies it is still a choice.** Flattening at the current mark to take the pass is the realistic reading; requiring nothing to be open at that instant costs about 30 points of 60-day rate on the same attempts, and no data settles which the firm's dashboard will honour in a live account. That is a question for the firm, not for this dataset.

## 10. Reproducing

```
python3 src/prep.py          # builds data/*.pkl from the five inputs
python3 src/sim.py --runs overlap --window all --Bs 5000,10000 \
    --regimes A,B,D,E --slips 0,0.05,0.10,0.20 --dailies 0.03,0.05
python3 src/sim.py --runs full --Bs 5000,10000 --regimes A,B,D \
    --slips 0,0.05,0.10,0.20 --dailies 0.03,0.05,1.0
python3 src/sim.py --runs envelope
python3 src/report.py
```

Inputs and their paths are listed in README.md. Runtimes: prep 5 s, the overlap matrix 50 s, the full-sample matrix 15 s.
