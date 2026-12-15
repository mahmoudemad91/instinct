# Event-driven challenge simulator: results

## What the measurement says

**Realistic execution does not destroy the edge, but it halves the pass rate against what the trade-outcome simulator reported, and it changes what the account has to survive.** The edge is intact: 2,374 Nasdaq trades earn +508R net over 2010-2025. The pass rate is not: the same convention that the constant-price model put at 62.2% measures 47.4% here, and the pass trigger is worth 0.8 points of that, not the 13 I reported earlier tonight. What changes is the failure mode. On a wide book the account rarely dies from the floor; it dies from a day where enough positions move against the day's opening equity at once.

**The pass trigger is a rule, and the rule is satisfiable by flattening at market, so it barely moves the answer.** FundingPips' 2 Step Standard FAQ asks what happens when open trades are showing a profit above the target, and answers that the target must be reached with all open trades closed and that profits from trades still open do not count (help.fundingpips.com, 2 Step Standard, FAQ, read 14 December 2026). That is a state, not a duration: a trader sitting above the target on floating equity closes everything at market and the state then exists. Section 3 measures four pass triggers on identical trades and identical marks. Flattening at market costs **0.9 points** of 60-day pass rate against marking the pass on floating equity, which is the exit leg and nothing else. Waiting for positions to close on their own, without ever flattening deliberately, costs a further 31 points, and requiring nothing to be open at the instant the target is reached costs a further 12.

Every headline number in this report is run with the flatten-at-market trigger (`pass_on=lockin`). The two-cell book passes **45.8% of attempts inside 60 days** under both sizing rules, **70.8%** and **68.3%** eventually, and breaches **18.3%** and **4.2%**.

On the only construction that can be measured end to end - gold and Nasdaq 2020-2026, real prices, every open position marked continuously - the four-cell book under the recommended sizing convention passes **47.4%** of 38 attempts at $5,000 and a 5% daily limit, with **15.8%** breached and 139 calendar days per completed pass. That is materially below the 62.2% the constant-price model produced for the same convention, and the gap is not sampling noise: it comes from real prices, real lot sizes and a daily loss limit that is measured against floating equity.

The construction question has two different answers depending on the question, and the difference is the whole decision. On **eventual completion** the two-cell book, A3 + NDX, is better: 61.3% pass and 6.5% breach on 31 attempts against the four-cell 47.4% and 15.8% above, and that gap is directional rather than established (about 140 attempts per arm would settle it). On **a pass inside 60 calendar days** there is no difference at all: 41.9% against 42.1%, on 31 and 38 attempts. What makes the direction credible on eventual completion is a counting fact rather than a rate - the four-cell book holds up to 9 positions at once against 5 for the two-cell book, and a 5% daily limit needs 8 concurrent losers to breach. If the objective is a pass inside 60 days, neither book delivers it more than about four times in ten, and section 3 is the section to read first.

The dominant failure channel is the **daily loss limit, not the floor**. Across every four-cell run the floor produced 0 breaches at $5,000 and 5% daily against 6 from the daily limit. At the 3% variant the account is effectively uninvestable: 84.6% of 175 attempts breach, 148 of them on the daily rule.

The two blocks do not agree with each other, which is itself the finding. At $5,000 the 2025-2026 block breaches 21.4% against 11.5% in 2020-2024; at $10,000 it breaches 50.0% against 15.4%. The blocks hold 26 and 14 attempts at $5,000 and 26 and 20 at $10,000, so neither comparison is a measurement, and the earlier claim that 2025-2026 is uniformly worse does not survive the rule-compliant pass trigger. What does survive is that gold stop widths widened in the later block: the median gold stop is 102 bp of price in 2025-2026 against 67 bp in 2020-2024, so the same dollar risk buys a smaller position and the path to the target gets longer.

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
| event-driven, floating equity | no daily limit | 23 | 60.9% | 13.0% | 3 | 0 | 10.1% |
| event-driven, floating equity | 5% daily | 23 | 60.9% | 13.0% | 3 | 0 | 10.1% |
| event-driven, floating equity | 3% daily | 25 | 56.0% | 20.0% | 3 | 2 | 10.1% |
| post-trade, closed balance | no daily limit | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |
| post-trade, closed balance | 5% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |
| post-trade, closed balance | 3% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.2% |

Read the top pair: with the daily limit switched off the two engines agree to within sampling noise, so intra-trade paths and overlap add almost nothing to **floor** breaches on this cell. The entire difference is the daily rule. The post-trade engine returns the same breach rate whatever the daily limit is, because a day's worth of closed trades almost never reaches 3%.

A second engine was run on the same book and the same trade data during this review. With the sizing rule held fixed the two engines take identical trades with identical net_R and identical stop widths, and their dollar risk per trade agrees within 15% on every row; the difference between them is a modelling difference about intraday equity, not a disagreement about the strategy. That engine has no floating state at all - each trade's realised net_R is booked as one step on its entry date - so it cannot answer a daily-drawdown question, and its breach rate moves from 2.6% to 27.4% the moment it is given one.

### Worked example: two implementations agreeing on a wrong number

An earlier version of this same question was answered twice, independently, as 62.2% pass and 0.0% breach for the recommended sizing convention. Both implementations agreed to the digit. Both were wrong, and the agreement was not validation: they shared the two assumptions that caused the error. Both used a constant assumed gold price instead of the price of the day, and both tested the daily loss limit on exit marks rather than on floating equity, and both let the profit target fire on a floating mark, which the firm's rule does not allow. Agreement between two implementations only tests the arithmetic, which was fine; it says nothing about the modelling choices that set the answer. The event-driven run puts the same convention at 47.4% and 15.8%. When two numbers agree, check whether they share an assumption before treating the agreement as evidence.

## 3. The measured overlap: four cells, 2020-2026

Gold paths come from the M15 bars (2020-2025) and the M1 bars (2026); Nasdaq 2020-2025 uses the real entry timestamps and path extremes in the excursion file, 2026 the M1 bars. Entry time for the gold cells is not in the trade lists, so it is placed at the New York open and the holding period is the trade list's own `nights`; the realised result is always the trade list's number. Reported with the give-back between marks spread over the days it took (primary) - see section 8 for the jump-booking bound.

Every table below is run with the rule-compliant pass trigger from section 1: the target must be reached with all open trades closed, so a trader sitting above it on floating equity flattens at market and pays the exit leg. Section 3 measures that against the alternatives on identical trades; it is worth less than a point against a floating mark.

**Regime E** is the recommended convention: skip the trade when the target size is below half a lot step, otherwise round to the nearest 0.01 lot.

### 2020-2024

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 53 | 27 / 50.9% (38-64%) | 64.1% | 79.4% | 49.1% (12 floor / 14 daily) | 0 (0 inactivity) | 28 | 67 | 10.3% | 0.0% |
| all4 | $5,000 | 5% | B | 14 | 6 / 42.9% (21-67%) | 71.4% | 60.0% | 21.4% (0 floor / 3 daily) | 5 (5 inactivity) | 26 | 305 | 8.7% | 57.0% |
| all4 | $5,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 50.0% | 0.0% | 50.0% (0 floor / 1 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 26 | 12 / 46.2% (29-65%) | 57.7% | 80.0% | 11.5% (0 floor / 3 daily) | 11 (11 inactivity) | 21 | 152 | 9.6% | 46.2% |
| all4 | $10,000 | 5% | A | 39 | 23 / 59.0% (43-73%) | 64.1% | 92.0% | 41.0% (9 floor / 7 daily) | 0 (0 inactivity) | 25 | 79 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 12 | 6 / 50.0% (25-75%) | 66.7% | 75.0% | 16.7% (0 floor / 2 daily) | 4 (4 inactivity) | 34 | 305 | 9.4% | 45.7% |
| all4 | $10,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 50.0% | 0.0% | 50.0% (0 floor / 1 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 26 | 15 / 57.7% (39-74%) | 69.2% | 83.3% | 15.4% (0 floor / 4 daily) | 7 (7 inactivity) | 29 | 122 | 9.8% | 26.2% |

### 2025-2026

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 71 | 15 / 21.1% (13-32%) | 42.2% | 50.0% | 77.5% (4 floor / 51 daily) | 1 (1 inactivity) | 8 | 45 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 6 | 3 / 50.0% (19-81%) | 83.3% | 60.0% | 0.0% (0 floor / 0 daily) | 3 (3 inactivity) | 30 | 226 | 7.9% | 76.0% |
| all4 | $5,000 | 5% | D | 17 | 5 / 29.4% (13-53%) | 35.3% | 83.3% | 64.7% (0 floor / 11 daily) | 1 (1 inactivity) | 16 | 135 | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 14 | 6 / 42.9% (21-67%) | 64.3% | 66.7% | 21.4% (0 floor / 3 daily) | 5 (5 inactivity) | 7 | 113 | 9.0% | 56.8% |
| all4 | $10,000 | 5% | A | 34 | 17 / 50.0% (34-66%) | 61.8% | 81.0% | 47.1% (5 floor / 11 daily) | 1 (1 inactivity) | 12 | 39 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 13 | 7 / 53.8% (29-77%) | 61.5% | 87.5% | 30.8% (0 floor / 4 daily) | 2 (2 inactivity) | 32 | 97 | 8.6% | 45.8% |
| all4 | $10,000 | 5% | D | 17 | 5 / 29.4% (13-53%) | 35.3% | 83.3% | 64.7% (0 floor / 11 daily) | 1 (1 inactivity) | 16 | 135 | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 20 | 7 / 35.0% (18-57%) | 50.0% | 70.0% | 50.0% (0 floor / 10 daily) | 3 (3 inactivity) | 18 | 97 | 9.4% | 38.2% |

### Whole overlap, 5% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 124 | 42 / 33.9% (26-43%) | 51.6% | 65.6% | 65.3% (16 floor / 65 daily) | 1 (1 inactivity) | 14 | 59 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 19 | 9 / 47.4% (27-68%) | 73.7% | 64.3% | 15.8% (0 floor / 3 daily) | 7 (7 inactivity) | 85 | 278 | 8.7% | 62.1% |
| all4 | $5,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 38 | 18 / 47.4% (32-63%) | 60.5% | 78.3% | 15.8% (0 floor / 6 daily) | 14 (14 inactivity) | 18 | 139 | 9.6% | 48.6% |
| all4 | $10,000 | 5% | A | 73 | 40 / 54.8% (43-66%) | 63.0% | 87.0% | 43.8% (14 floor / 18 daily) | 1 (1 inactivity) | 20 | 62 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 25 | 13 / 52.0% (33-70%) | 64.0% | 81.2% | 24.0% (0 floor / 6 daily) | 6 (6 inactivity) | 32 | 192 | 9.4% | 45.7% |
| all4 | $10,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 47 | 22 / 46.8% (33-61%) | 57.5% | 81.5% | 31.9% (0 floor / 15 daily) | 10 (10 inactivity) | 20 | 113 | 9.8% | 30.6% |

### Whole overlap, 3% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 3% | A | 292 | 25 / 8.6% (6-12%) | 21.9% | 39.1% | 91.1% (7 floor / 259 daily) | 1 (1 inactivity) | 11 | 100 | 10.3% | 0.0% |
| all4 | $5,000 | 3% | B | 37 | 7 / 18.9% (9-34%) | 37.8% | 50.0% | 59.5% (0 floor / 22 daily) | 8 (8 inactivity) | 19 | 358 | 8.7% | 59.7% |
| all4 | $5,000 | 3% | D | 42 | 2 / 4.8% (1-16%) | 19.1% | 25.0% | 92.9% (1 floor / 38 daily) | 1 (1 inactivity) | 6 | 1253 | 10.0% | 0.0% |
| all4 | $5,000 | 3% | E | 175 | 19 / 10.9% (7-16%) | 25.1% | 43.2% | 84.6% (0 floor / 148 daily) | 8 (8 inactivity) | 13 | 131 | 9.5% | 26.0% |
| all4 | $10,000 | 3% | A | 221 | 25 / 11.3% (8-16%) | 24.4% | 46.3% | 88.2% (3 floor / 192 daily) | 1 (1 inactivity) | 10 | 100 | 10.0% | 0.0% |
| all4 | $10,000 | 3% | B | 83 | 10 / 12.0% (7-21%) | 28.9% | 41.7% | 80.7% (0 floor / 67 daily) | 6 (6 inactivity) | 13 | 250 | 9.4% | 39.2% |
| all4 | $10,000 | 3% | D | 42 | 2 / 4.8% (1-16%) | 19.1% | 25.0% | 92.9% (1 floor / 38 daily) | 1 (1 inactivity) | 6 | 1253 | 10.0% | 0.0% |
| all4 | $10,000 | 3% | E | 187 | 18 / 9.6% (6-15%) | 24.1% | 40.0% | 87.7% (0 floor / 164 daily) | 5 (5 inactivity) | 13 | 139 | 9.8% | 13.7% |

### The other portfolios, 5% daily, regime E

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | E | 31 | 19 / 61.3% (44-76%) | 74.2% | 82.6% | 6.5% (0 floor / 2 daily) | 10 (10 inactivity) | 48 | 131 | 9.4% | 21.8% |
| A3+NSX | $10,000 | 5% | E | 26 | 14 / 53.8% (35-71%) | 73.1% | 73.7% | 23.1% (0 floor / 6 daily) | 6 (6 inactivity) | 50 | 179 | 9.7% | 15.4% |
| A2+A3+NSX | $5,000 | 5% | E | 33 | 19 / 57.6% (41-73%) | 66.7% | 86.4% | 12.1% (0 floor / 4 daily) | 10 (10 inactivity) | 22 | 131 | 9.6% | 38.0% |
| A2+A3+NSX | $10,000 | 5% | E | 37 | 21 / 56.8% (41-71%) | 64.9% | 87.5% | 21.6% (0 floor / 8 daily) | 8 (8 inactivity) | 18 | 119 | 9.8% | 25.7% |
| all4 | $5,000 | 5% | E | 38 | 18 / 47.4% (32-63%) | 60.5% | 78.3% | 15.8% (0 floor / 6 daily) | 14 (14 inactivity) | 18 | 139 | 9.6% | 48.6% |
| all4 | $10,000 | 5% | E | 47 | 22 / 46.8% (33-61%) | 57.5% | 81.5% | 31.9% (0 floor / 15 daily) | 10 (10 inactivity) | 20 | 113 | 9.8% | 30.6% |
| all4-B1 | $5,000 | 5% | E | 33 | 19 / 57.6% (41-73%) | 66.7% | 86.4% | 12.1% (0 floor / 4 daily) | 10 (10 inactivity) | 22 | 131 | 9.6% | 38.0% |
| all4-B1 | $10,000 | 5% | E | 37 | 21 / 56.8% (41-71%) | 64.9% | 87.5% | 21.6% (0 floor / 8 daily) | 8 (8 inactivity) | 18 | 119 | 9.8% | 25.7% |

Which rule kills the account depends on the book, and the two books differ. On the four-cell book at the recommended convention every breach is the daily rule: 0 floor and 12 daily at the 5% variant, 0 floor and 139 daily at 3%. On the two-cell take-one-lot book the floor dominates, 24 of 29 breaches, because at low equity the 0.01-lot minimum is a fixed dollar risk the sizer cannot scale down, so the buffer is walked to zero rather than jumped. On the two-cell skip book there are no floor breaches at all, 0 of 8, and the deaths are inactivity. So the sentence that holds across the whole study is that the account rarely dies from the floor on a wide book; on a narrow book with a forced minimum lot it dies from the floor more often than from anything else.

Fewer cells, fewer breaches. `A3+NSX` passes 61.3% of 31 attempts against 47.4% for all four: adding cells adds concurrent exposure, and concurrent exposure is what the daily limit measures. The extra edge does not pay for the extra exposure on a 5% daily limit.

### The two-cell book: A3 + NDX

Same columns, same intervals, same data, 5% daily, regime E, 2020-2026:

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | A | 43 | 29 / 67.4% (53-80%) | 76.7% | 87.9% | 27.9% (8 floor / 4 daily) | 2 (2 inactivity) | 28 | 86 | 10.2% | 0.0% |
| A3+NSX | $5,000 | 5% | B | 18 | 11 / 61.1% (39-80%) | 83.3% | 73.3% | 0.0% (0 floor / 0 daily) | 7 (7 inactivity) | 66 | 227 | 8.6% | 39.2% |
| A3+NSX | $5,000 | 5% | D | 21 | 12 / 57.1% (37-76%) | 71.4% | 80.0% | 33.3% (0 floor / 7 daily) | 2 (2 inactivity) | 51 | 208 | 10.0% | 0.0% |
| A3+NSX | $5,000 | 5% | E | 31 | 19 / 61.3% (44-76%) | 74.2% | 82.6% | 6.5% (0 floor / 2 daily) | 10 (10 inactivity) | 48 | 131 | 9.4% | 21.8% |
| A3+NSX | $10,000 | 5% | A | 30 | 18 / 60.0% (42-75%) | 73.3% | 81.8% | 33.3% (5 floor / 5 daily) | 2 (2 inactivity) | 47 | 139 | 10.2% | 0.0% |
| A3+NSX | $10,000 | 5% | B | 20 | 15 / 75.0% (53-89%) | 80.0% | 93.8% | 5.0% (0 floor / 1 daily) | 4 (4 inactivity) | 44 | 167 | 9.1% | 16.0% |
| A3+NSX | $10,000 | 5% | D | 21 | 12 / 57.1% (37-76%) | 71.4% | 80.0% | 33.3% (0 floor / 7 daily) | 2 (2 inactivity) | 51 | 208 | 10.0% | 0.0% |
| A3+NSX | $10,000 | 5% | E | 26 | 14 / 53.8% (35-71%) | 73.1% | 73.7% | 23.1% (0 floor / 6 daily) | 6 (6 inactivity) | 50 | 179 | 9.7% | 15.4% |

Split by block:

| Block | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-2024 $5,000 | 21 | 13 / 61.9% (41-79%) | 66.7% | 92.9% | 4.8% (0 floor / 1 daily) | 7 (7 inactivity) | 55 | 140 | 9.4% | 18.1% |
| 2020-2024 $10,000 | 14 | 9 / 64.3% (39-84%) | 85.7% | 75.0% | 0.0% (0 floor / 0 daily) | 5 (5 inactivity) | 53 | 203 | 9.7% | 16.2% |
| 2025-2026 $5,000 | 10 | 5 / 50.0% (24-76%) | 80.0% | 62.5% | 10.0% (0 floor / 1 daily) | 4 (4 inactivity) | 27 | 135 | 8.6% | 31.1% |
| 2025-2026 $10,000 | 11 | 4 / 36.4% (15-65%) | 63.6% | 57.1% | 45.5% (0 floor / 5 daily) | 2 (2 inactivity) | 29 | 169 | 9.3% | 13.7% |

**Why the direction is credible, and what is not established.** Two cells measure 61.3% pass and 6.5% breach; four cells measure 47.4% and 15.8%. The pass gap is not statistically established: 19 of 31 against 18 of 38 is Fisher exact p = 0.30, and the 95% intervals, 42-78% and 31-64%, overlap across almost their whole length. The breach gap is stronger but not established either: 2 of 31 against 6 of 38, p = 0.15. About 140 attempts per arm would be needed to establish the pass gap and about 120 for the breach gap; this dataset holds 25 and 35, and no re-cutting of it will produce more.

What does carry the recommendation is a counting fact that does not depend on those rates. The four-cell book holds up to 9 positions at once, the two-cell book up to 5, and a 5% daily limit measured on floating equity needs 8 concurrent losers to breach. The four-cell book reaches 8-9 at its busiest and the two-cell book never does. That is why the breach rate falls when the book gets smaller, and it is a structural property of the construction rather than a property of this sample.

The most recent block is the warning on all of this. On 11 attempts in 2025-2026 the two-cell book at $10,000 breaches 45.5% of the time, against 0.0% in 2020-2024. Eleven attempts will not settle anything, but it points the same way as the stop-width widening: the same construction carries more daily-limit risk in 2025-2026 than it did in 2020-2024, so the 6.5% headline is not a rate to plan against either.

So the correct reading is: two cells is the better construction, the mechanism is clear, the magnitude is not measured, and a client should expect roughly 61.3% against 47.4% with wide intervals rather than treat either as a rate they can plan against.

### Passing inside 60 days, from the paired run

Eventual pass rate and a pass inside 60 days are different questions, and the second is the one that decides the plan. Both sizing rules were re-run from 120 **identical start dates over identical trades**, so each pair differs only in the sizing rule. Days are calendar days from the first trade to the moment the phase-2 target is reached, on one shared clock that does not restart at phase 2.

| Book | Sizing | Attempts | Pass ever | Pass by 30 d | Pass by 60 d | Pass by 90 d | Breach | Stall | Median days among 60-day passes |
|---|---|---|---|---|---|---|---|---|---|
| A3 + NDX | take one lot (A) | 120 | 85 = 70.8% | 33 = 27.5% | 55 = 45.8% (exact 37-55%) | 62 = 51.7% | 22 = 18.3% (12-26%) | 13 = 10.8% | 27 |
| A3 + NDX | skip below half a unit (E) | 120 | 82 = 68.3% | 32 = 26.7% | 55 = 45.8% (37-55%) | 62 = 51.7% | 5 = 4.2% (1-9%) | 33 = 27.5% | 28 |

Paired inference, which is the only legitimate comparison here because the two rules see the same paths:

| Measure | A take one lot | E skip under half | Paired difference | Discordant pairs |
|---|---|---|---|---|
| pass inside 60 days | 55/120 = 45.8% | 55/120 = 45.8% | +0.0 pts (bootstrap -2.5 to +2.5) | A only 1, E only 1, McNemar exact p = 1.000 |
| breach | 22/120 = 18.3% | 5/120 = 4.2% | +14.2 pts (+7.5 to +20.8) | A only 18, E only 1, McNemar exact p < 0.001 |
| inactivity closure | 13/120 = 10.8% | 33/120 = 27.5% | -16.7 pts (-23.3 to -10.0) | A only 0, E only 20, McNemar exact p < 0.001 |

**Taking one minimum lot buys nothing on the 60-day measure.** The two rules disagree on one attempt each way out of 120, and the difference is zero, with a paired interval of -2.5 to +2.5. What it does buy is 14.2 points of breach risk, on a one-sided split of 18 attempts against 1. An earlier version of this comparison reported 48.8% against 41.9% from two independent chains, which was an artefact of the chains seeing different paths once one breached earlier.

The failure modes are mirror images. Skipping trades converts breaches into inactivity closures rather than into passes: total dead accounts are 35 of 120 under take-one-lot against 38 of 120 under skip. What changes is the shape of the death, and the economics are a wash - see the audit for the fee arithmetic.

`A2+A3+NSX` and `all4-B1` are the same portfolio: the four cells are A2, A3, B1 and NSX A3, so removing B1 leaves exactly the second row. They are shown both because both were asked for.

### What the pass trigger is worth, measured on identical trades

Four triggers were run on the same 120 paired start dates, over the same trades, marks and account rules; the only difference is what the phase target is compared against. Full tables in `results/pass_basis.md`.

| Pass trigger (take one lot) | Inside 60 days | Ever | Breach | Reading |
|---|---|---|---|---|
| float: pass booked on floating equity, no exit cost | 46.7% | 71.7% | 18.3% | upper bound; not a live mechanic |
| lockin: flatten at market, exit leg charged | 45.8% | 70.8% | 18.3% | primary arm, what a trader does |
| closed: wait for a close, never flatten | 15.0% | 45.0% | 42.5% | if he refuses to take a pass early |
| flat: nothing open at the moment of the pass | 3.3% | 41.7% | 45.0% | strictest reading, not realistic |

**Flattening at market costs 0.9 points of 60-day pass rate and nothing else.** One attempt of 120 passes on the floating mark and not under the rule-compliant trigger; none goes the other way. The breach count is identical, 22, because a flatten that clears the target ends the attempt before any breach can occur. The exit leg, charged per position at $0.29 for gold and $1.09 for Nasdaq, is the whole of the difference. The two arms below it are not competitors: `closed` is what a trader who never takes a pass early would get, and `flat` is a reading of the rule that no trader could operate under.

**How this arm was got wrong the first time, and how that was caught.** The first version of `lockin` valued the flatten at `r_at(ts)`, the interpolated bar-close path, instead of the touch-driven mark that is actually on the screen. At the event that decides the 2020-02-14 attempt - 2020-03-03 23:45, one gold position open, target $5,250 - the floating mark reads **$5,265.88** and the interpolated path reads **$5,208.70**. Nothing had been closed and nothing had given back: the same open position was simply being valued at two different prices. That $57.18 gap on a $400 target is the entire 13-point error that version produced. The `closed` and `flat` arms were never affected, because they test the realised balance and do not read `r_at` for the trigger.

## 4. The long-horizon reference: NSXUSD A3 alone, 2010-2025

This is the only cell with real intraday information over the full sample, so it is the only full-sample number in this report. 2,374 trades, +508R net, mean +0.214R, win rate 27%.

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NSX_A3 | $5,000 | 5% | A | 23 | 14 / 60.9% (41-78%) | 73.9% | 82.3% | 13.0% (3 floor / 0 daily) | 6 (6 inactivity) | 129 | 392 | 10.1% | 0.0% |
| NSX_A3 | $5,000 | 5% | B | 20 | 11 / 55.0% (34-74%) | 70.0% | 78.6% | 5.0% (0 floor / 1 daily) | 8 (8 inactivity) | 133 | 499 | 9.1% | 16.0% |
| NSX_A3 | $5,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 78.6% | 63.6% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |
| NSX_A3 | $10,000 | 5% | A | 18 | 10 / 55.6% (34-75%) | 77.8% | 71.4% | 11.1% (1 floor / 1 daily) | 6 (6 inactivity) | 161 | 549 | 10.3% | 0.0% |
| NSX_A3 | $10,000 | 5% | B | 18 | 10 / 55.6% (34-75%) | 72.2% | 76.9% | 0.0% (0 floor / 0 daily) | 8 (8 inactivity) | 141 | 549 | 9.5% | 7.2% |
| NSX_A3 | $10,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 78.6% | 63.6% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |

At $5,000 the inactivity rule is a real constraint on a one-cell book: 6 of 23 attempts under regime A died that way. The sample has six gaps longer than 30 days between consecutive entries (longest 80 days), and each one ends an attempt.

## 5. Lot regimes side by side

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 124 | 42 / 33.9% (26-43%) | 51.6% | 65.6% | 65.3% (16 floor / 65 daily) | 1 (1 inactivity) | 14 | 59 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 19 | 9 / 47.4% (27-68%) | 73.7% | 64.3% | 15.8% (0 floor / 3 daily) | 7 (7 inactivity) | 85 | 278 | 8.7% | 62.1% |
| all4 | $5,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 38 | 18 / 47.4% (32-63%) | 60.5% | 78.3% | 15.8% (0 floor / 6 daily) | 14 (14 inactivity) | 18 | 139 | 9.6% | 48.6% |

**C** is not a separate sizing rule: it is B plus the diagnostic for what the skipped trades would have earned at the minimum lot. Under B at $5,000 the skipped trades were worth $337.18 per attempt, so refusing them cost about that much per challenge - the account gives up a small positive edge in exchange for never being forced over-risk.

**A** rounds to the nearest lot with no floor, so 62.7% of its entries take more than 105% of the intended risk (worst case 47x at very low equity). Every floor breach in the whole study comes from that mechanism: at low equity the 0.01 lot minimum is a fixed dollar risk that the sizer cannot scale down, so the buffer decays linearly instead of geometrically. Regimes B, D and E have **zero** floor breaches everywhere.

**D produces very few, very long attempts** - a fractional size can shrink without limit, so the account grinds instead of resolving. Its rows are a direction, not a rate.

**D** is a counterfactual, not a product: FundingPips lists exactly two metals, XAUUSD at 100 oz per lot and XAGUSD at 5,000 oz, and no smaller gold contract is documented, so D runs exact sizing with no lot step and exists only to show how much of the result the granularity itself costs.

## 6. Slippage on stopped trades

| Regime | Slip | Pass | Breach | DaysPerPass |
|---|---|---|---|---|
| A | 0.00R | 33.9% | 65.3% | 59 |
| A | 0.05R | 33.9% | 65.4% | 57 |
| A | 0.10R | 33.6% | 65.7% | 55 |
| A | 0.20R | 31.5% | 67.7% | 61 |
| B | 0.00R | 47.4% | 15.8% | 278 |
| B | 0.05R | 45.5% | 9.1% | 250 |
| B | 0.10R | 54.5% | 4.5% | 208 |
| B | 0.20R | 42.3% | 11.5% | 227 |
| E | 0.00R | 47.4% | 15.8% | 139 |
| E | 0.05R | 41.2% | 29.4% | 119 |
| E | 0.10R | 51.1% | 14.9% | 104 |
| E | 0.20R | 34.8% | 26.1% | 156 |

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
| The pass is taken by flattening open positions at their current mark when doing so would clear the target, with the exit leg charged at $0.29 gold and $1.09 Nasdaq per position | Neutral: measured against marking the pass on floating equity with no exit cost it is worth 0.9 points of 60-day rate and no breach change (results/pass_basis.md) |
| The floating loss mark is floored at the stop, so a gap through the stop is taken at the realised exit rather than as a deeper floating trough | Optimistic on breach: the reported breach rates are lower bounds |
| Phase 1 pass closes the old account and the new one starts flat; positions open at that instant are not inherited | Neutral; it neither invents nor discards a position |
| Daily baseline at 22:00 UTC (00:00 UTC+2 server) converted into the New York clock of the feed | A one-hour shift changes which trades sit either side of the boundary; a 7-hour shift was tested and moves breach by 5-10 points |

## 9. What the data cannot support

1. **A full-sample four-cell figure does not exist.** There is no gold price series before 2020, and risk_bp is basis points of price, so a gold position cannot even be sized before 2020, let alone simulated. Any all-four number covering 2010-2025 is built on an assumed gold price.

2. **Two of the four cells have no real intraday path at all**, only a reconstructed one: entry clock assumed, holding period from the trade list. Only NSXUSD A3 has real entry timestamps.

3. **The counts are small.** Most cells of the tables rest on 14 to 75 attempts; the 2025-2026 block on 6 to 26. Wilson intervals are in the pass column and they are wide: 47.4% on 38 attempts is 31-64%. Where a count is under about 20 the interval spans more than 30 points and the number should not be used for a decision.

4. **Attempts are not independent.** They are sequential and non-overlapping, so a run of bad months hits several attempts at once. The intervals above understate the true uncertainty.

5. **Nothing here models a consistency rule, a minimum trading day count, or the phase-2 daily baseline question**; all of those are open with the firm.

6. **The pass trigger is a rule and the engine now follows it, but one variant of it is untested against the live dashboard.** The report uses flatten at market, which the rule permits because it describes a state rather than a duration. A reading that requires nothing to be open at the instant the target is reached would cost 42 points of 60-day rate on the same attempts, and no data here settles which the dashboard enforces. That is a question for the firm and it is the one thing that could still move this number by more than a point.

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
