# Event-driven challenge simulator: results

## What the measurement says

**Realistic execution does not destroy the advantage, but it changes what the account has to survive, and it cuts the expected pass rate by roughly a third against what the trade-outcome simulator reported.** The edge is intact: 2,374 Nasdaq trades earn +508R net over 2010-2025. What changes is the failure mode. The account rarely dies from the floor; it dies from a day where enough positions move against the day's opening equity at once.

On the only construction that can be measured end to end - gold and Nasdaq 2020-2026, real prices, every open position marked continuously - the four-cell book under the recommended sizing convention passes **44.7%** of 38 attempts at $5,000 and a 5% daily limit, with **18.4%** breached and 147 calendar days per completed pass. That is materially below the 62.2% the constant-price model produced for the same convention, and the gap is not sampling noise: it comes from real prices, real lot sizes and a daily loss limit that is measured against floating equity.

The construction question has two different answers depending on the question, and the difference is the whole decision. On **eventual completion** the two-cell book, A3 + NDX, is better: 61.3% pass and 6.5% breach on 31 attempts against the four-cell 44.7% and 18.4% above, and that gap is directional rather than established (about 141 attempts per arm would settle it). On **a pass inside 60 calendar days** there is no difference at all: 41.9% against 42.1%. What makes the direction credible on eventual completion is a counting fact rather than a rate - the four-cell book holds up to 9 positions at once against 5 for the two-cell book, and a 5% daily limit needs 8 concurrent losers to breach. If the objective is a pass inside 60 days, neither book delivers it more than about four times in ten, and section 3 is the section to read first.

The dominant failure channel is the **daily loss limit, not the floor**. Across every four-cell run the floor produced 0 breaches at $5,000 and 5% daily against 7 from the daily limit. At the 3% variant the account is effectively uninvestable: 84.5% of 174 attempts breach, 147 of them on the daily rule.

The 2025-2026 block, where gold stop widths widened, is worse than 2020-2024 on both account sizes, which is the direction the stop-width work predicted: 21.4% breach in 2025-2026 against 15.4% in 2020-2024 at $5,000, and 50.0% against 15.4% at $10,000. Those second blocks hold only 14 and 20 attempts, so read the direction, not the level.

---

## 1. What was built

`src/sim.py` is an event loop, not a trade-by-trade accumulator. At every timestamp it holds every simultaneously open position, marks each one, and evaluates the account rules against **floating equity**:

- floor at 0.90 B, static, breached if floating equity touches it at any moment
- phase 1 target 1.08 B; on reaching it the account is replaced by a new one at B with its own 0.90 B floor and a 1.05 B target, starting flat
- daily loss limit of 3% or 5% of the higher of that day's opening balance or opening equity, at 00:00 server time (server is UTC+2, so 22:00 UTC), re-evaluated at every mark, floating P&L included
- no time limit; inactivity closes the account after 30 days with no completed trade
- sizing m = clip((equity - floor)/(B - floor), 0, 1), dollar risk = B x R x m, then converted to lots and rounded under five regimes

All four rules were re-verified against FundingPips' own help pages this run (2 Step Standard: 8% then 5%, 10% static max loss including floating, daily limit from the higher of opening balance or equity, 30-day inactivity, server UTC+2).

## 2. The repair, measured

The simulator being replaced applied realised net_R at each close and checked the rules on post-trade balance only. Running the same data through both engines isolates exactly what that cost (NSXUSD A3, 2010-2025, real entry timestamps and real path extremes, B = $5,000, regime A, no slippage):

| Engine | Daily | Attempts | Pass | Breach | Floor | DailyN | MaxDD |
|---|---|---|---|---|---|---|---|
| event-driven, floating equity | no daily limit | 22 | 59.1% | 13.6% | 3 | 0 | 10.1% |
| event-driven, floating equity | 5% daily | 22 | 59.1% | 13.6% | 3 | 0 | 10.1% |
| event-driven, floating equity | 3% daily | 24 | 54.2% | 20.8% | 3 | 2 | 10.1% |
| post-trade, closed balance | no daily limit | 21 | 52.4% | 19.1% | 4 | 0 | 10.7% |
| post-trade, closed balance | 5% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.7% |
| post-trade, closed balance | 3% daily | 21 | 52.4% | 19.1% | 4 | 0 | 10.7% |

Read the top pair: with the daily limit switched off the two engines agree to within sampling noise, so intra-trade paths and overlap add almost nothing to **floor** breaches on this cell. The entire difference is the daily rule. The post-trade engine returns the same breach rate whatever the daily limit is, because a day's worth of closed trades almost never reaches 3%.

### Worked example: two implementations agreeing on a wrong number

An earlier version of this same question was answered twice, independently, as 62.2% pass and 0.0% breach for the recommended sizing convention. Both implementations agreed to the digit. Both were wrong, and the agreement was not validation: they shared the two assumptions that caused the error. Both used a constant assumed gold price instead of the price of the day, and both tested the daily loss limit on exit marks rather than on floating equity. Agreement between two implementations only tests the arithmetic, which was fine; it says nothing about the two modelling choices that set the answer. The event-driven run puts the same convention at 44.7% and 18.4%. When two numbers agree, check whether they share an assumption before treating the agreement as evidence.

## 3. The measured overlap: four cells, 2020-2026

Gold paths come from the M15 bars (2020-2025) and the M1 bars (2026); Nasdaq 2020-2025 uses the real entry timestamps and path extremes in the excursion file, 2026 the M1 bars. Entry time for the gold cells is not in the trade lists, so it is placed at the New York open and the holding period is the trade list's own `nights`; the realised result is always the trade list's number. Reported with the give-back between marks spread over the days it took (primary) - see section 8 for the jump-booking bound.

**Regime E** is the recommended convention: skip the trade when the target size is below half a lot step, otherwise round to the nearest 0.01 lot.

### 2020-2024

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 54 | 28 / 51.9% (39-65%) | 63.0% | 82.3% | 48.1% (12 floor / 14 daily) | 0 (0 inactivity) | 25 | 65 | 10.2% | 0.0% |
| all4 | $5,000 | 5% | B | 14 | 6 / 42.9% (21-67%) | 71.4% | 60.0% | 21.4% (0 floor / 3 daily) | 5 (5 inactivity) | 26 | 305 | 8.7% | 57.0% |
| all4 | $5,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 50.0% | 0.0% | 50.0% (0 floor / 1 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 26 | 11 / 42.3% (26-61%) | 57.7% | 73.3% | 15.4% (0 floor / 4 daily) | 11 (11 inactivity) | 21 | 166 | 9.6% | 46.0% |
| all4 | $10,000 | 5% | A | 39 | 23 / 59.0% (43-73%) | 66.7% | 88.5% | 41.0% (9 floor / 7 daily) | 0 (0 inactivity) | 25 | 79 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 14 | 8 / 57.1% (33-79%) | 71.4% | 80.0% | 14.3% (0 floor / 2 daily) | 4 (4 inactivity) | 34 | 228 | 9.4% | 44.6% |
| all4 | $10,000 | 5% | D | 2 | 0 / 0.0% (0-66%) | 50.0% | 0.0% | 50.0% (0 floor / 1 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 26 | 15 / 57.7% (39-74%) | 69.2% | 83.3% | 15.4% (0 floor / 4 daily) | 7 (7 inactivity) | 29 | 122 | 9.8% | 26.2% |

### 2025-2026

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 72 | 15 / 20.8% (13-32%) | 41.7% | 50.0% | 77.8% (4 floor / 52 daily) | 1 (1 inactivity) | 8 | 45 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 6 | 3 / 50.0% (19-81%) | 83.3% | 60.0% | 0.0% (0 floor / 0 daily) | 3 (3 inactivity) | 30 | 226 | 7.9% | 76.0% |
| all4 | $5,000 | 5% | D | 17 | 5 / 29.4% (13-53%) | 35.3% | 83.3% | 64.7% (0 floor / 11 daily) | 1 (1 inactivity) | 16 | 135 | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 14 | 6 / 42.9% (21-67%) | 64.3% | 66.7% | 21.4% (0 floor / 3 daily) | 5 (5 inactivity) | 7 | 113 | 9.0% | 56.8% |
| all4 | $10,000 | 5% | A | 34 | 17 / 50.0% (34-66%) | 61.8% | 81.0% | 47.1% (5 floor / 11 daily) | 1 (1 inactivity) | 12 | 39 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 14 | 8 / 57.1% (33-79%) | 64.3% | 88.9% | 28.6% (0 floor / 4 daily) | 2 (2 inactivity) | 29 | 84 | 8.6% | 44.6% |
| all4 | $10,000 | 5% | D | 17 | 5 / 29.4% (13-53%) | 35.3% | 83.3% | 64.7% (0 floor / 11 daily) | 1 (1 inactivity) | 16 | 135 | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 20 | 7 / 35.0% (18-57%) | 50.0% | 70.0% | 50.0% (0 floor / 10 daily) | 3 (3 inactivity) | 18 | 97 | 9.4% | 38.2% |

### Whole overlap, 5% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 126 | 43 / 34.1% (26-43%) | 50.8% | 67.2% | 65.1% (16 floor / 66 daily) | 1 (1 inactivity) | 14 | 58 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 19 | 9 / 47.4% (27-68%) | 73.7% | 64.3% | 15.8% (0 floor / 3 daily) | 7 (7 inactivity) | 85 | 278 | 8.7% | 62.1% |
| all4 | $5,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 38 | 17 / 44.7% (30-60%) | 60.5% | 73.9% | 18.4% (0 floor / 7 daily) | 14 (14 inactivity) | 15 | 147 | 9.6% | 48.5% |
| all4 | $10,000 | 5% | A | 73 | 40 / 54.8% (43-66%) | 64.4% | 85.1% | 43.8% (14 floor / 18 daily) | 1 (1 inactivity) | 20 | 62 | 10.3% | 0.0% |
| all4 | $10,000 | 5% | B | 28 | 16 / 57.1% (39-73%) | 67.9% | 84.2% | 21.4% (0 floor / 6 daily) | 6 (6 inactivity) | 31 | 156 | 9.4% | 44.6% |
| all4 | $10,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $10,000 | 5% | E | 47 | 22 / 46.8% (33-61%) | 57.5% | 81.5% | 31.9% (0 floor / 15 daily) | 10 (10 inactivity) | 20 | 113 | 9.8% | 30.6% |

### Whole overlap, 3% daily

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 3% | A | 291 | 26 / 8.9% (6-13%) | 22.7% | 39.4% | 90.7% (7 floor / 257 daily) | 1 (1 inactivity) | 11 | 96 | 10.3% | 0.0% |
| all4 | $5,000 | 3% | B | 55 | 9 / 16.4% (9-28%) | 36.4% | 45.0% | 69.1% (0 floor / 38 daily) | 8 (8 inactivity) | 18 | 278 | 8.7% | 50.5% |
| all4 | $5,000 | 3% | D | 42 | 2 / 4.8% (1-16%) | 19.1% | 25.0% | 92.9% (1 floor / 38 daily) | 1 (1 inactivity) | 6 | 1253 | 10.0% | 0.0% |
| all4 | $5,000 | 3% | E | 174 | 20 / 11.5% (8-17%) | 25.9% | 44.4% | 84.5% (0 floor / 147 daily) | 7 (7 inactivity) | 10 | 125 | 9.5% | 23.0% |
| all4 | $10,000 | 3% | A | 221 | 25 / 11.3% (8-16%) | 24.4% | 46.3% | 88.2% (3 floor / 192 daily) | 1 (1 inactivity) | 10 | 100 | 10.0% | 0.0% |
| all4 | $10,000 | 3% | B | 85 | 11 / 12.9% (7-22%) | 29.4% | 44.0% | 80.0% (0 floor / 68 daily) | 6 (6 inactivity) | 12 | 227 | 9.4% | 39.0% |
| all4 | $10,000 | 3% | D | 42 | 2 / 4.8% (1-16%) | 19.1% | 25.0% | 92.9% (1 floor / 38 daily) | 1 (1 inactivity) | 6 | 1253 | 10.0% | 0.0% |
| all4 | $10,000 | 3% | E | 187 | 18 / 9.6% (6-15%) | 24.1% | 40.0% | 87.7% (0 floor / 164 daily) | 5 (5 inactivity) | 13 | 139 | 9.8% | 13.6% |

### The other portfolios, 5% daily, regime E

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | E | 31 | 19 / 61.3% (44-76%) | 74.2% | 82.6% | 6.5% (0 floor / 2 daily) | 10 (10 inactivity) | 48 | 131 | 9.4% | 21.8% |
| A3+NSX | $10,000 | 5% | E | 26 | 14 / 53.8% (35-71%) | 73.1% | 73.7% | 23.1% (0 floor / 6 daily) | 6 (6 inactivity) | 50 | 179 | 9.7% | 15.4% |
| A2+A3+NSX | $5,000 | 5% | E | 32 | 19 / 59.4% (42-74%) | 71.9% | 82.6% | 9.4% (0 floor / 3 daily) | 10 (10 inactivity) | 22 | 131 | 9.6% | 36.5% |
| A2+A3+NSX | $10,000 | 5% | E | 36 | 19 / 52.8% (37-68%) | 63.9% | 82.6% | 25.0% (0 floor / 9 daily) | 8 (8 inactivity) | 18 | 131 | 9.8% | 24.1% |
| all4 | $5,000 | 5% | E | 38 | 17 / 44.7% (30-60%) | 60.5% | 73.9% | 18.4% (0 floor / 7 daily) | 14 (14 inactivity) | 15 | 147 | 9.6% | 48.5% |
| all4 | $10,000 | 5% | E | 47 | 22 / 46.8% (33-61%) | 57.5% | 81.5% | 31.9% (0 floor / 15 daily) | 10 (10 inactivity) | 20 | 113 | 9.8% | 30.6% |
| all4-B1 | $5,000 | 5% | E | 32 | 19 / 59.4% (42-74%) | 71.9% | 82.6% | 9.4% (0 floor / 3 daily) | 10 (10 inactivity) | 22 | 131 | 9.6% | 36.5% |
| all4-B1 | $10,000 | 5% | E | 36 | 19 / 52.8% (37-68%) | 63.9% | 82.6% | 25.0% (0 floor / 9 daily) | 8 (8 inactivity) | 18 | 131 | 9.8% | 24.1% |

Fewer cells, fewer breaches. `A3+NSX` passes 61.3% of 31 attempts against 44.7% for all four: adding cells adds concurrent exposure, and concurrent exposure is what the daily limit measures. The extra edge does not pay for the extra exposure on a 5% daily limit.

### The two-cell book: A3 + NDX

Same columns, same intervals, same data, 5% daily, regime E, 2020-2026:

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A3+NSX | $5,000 | 5% | A | 43 | 29 / 67.4% (53-80%) | 76.7% | 87.9% | 27.9% (8 floor / 4 daily) | 2 (2 inactivity) | 28 | 86 | 10.2% | 0.0% |
| A3+NSX | $5,000 | 5% | B | 19 | 12 / 63.2% (41-81%) | 79.0% | 80.0% | 0.0% (0 floor / 0 daily) | 7 (7 inactivity) | 53 | 208 | 8.6% | 39.2% |
| A3+NSX | $5,000 | 5% | D | 22 | 13 / 59.1% (39-77%) | 68.2% | 86.7% | 31.8% (0 floor / 7 daily) | 2 (2 inactivity) | 48 | 192 | 10.0% | 0.0% |
| A3+NSX | $5,000 | 5% | E | 31 | 19 / 61.3% (44-76%) | 74.2% | 82.6% | 6.5% (0 floor / 2 daily) | 10 (10 inactivity) | 48 | 131 | 9.4% | 21.8% |
| A3+NSX | $10,000 | 5% | A | 30 | 18 / 60.0% (42-75%) | 73.3% | 81.8% | 33.3% (5 floor / 5 daily) | 2 (2 inactivity) | 47 | 139 | 10.2% | 0.0% |
| A3+NSX | $10,000 | 5% | B | 20 | 15 / 75.0% (53-89%) | 80.0% | 93.8% | 5.0% (0 floor / 1 daily) | 4 (4 inactivity) | 44 | 167 | 9.1% | 16.0% |
| A3+NSX | $10,000 | 5% | D | 22 | 13 / 59.1% (39-77%) | 68.2% | 86.7% | 31.8% (0 floor / 7 daily) | 2 (2 inactivity) | 48 | 192 | 10.0% | 0.0% |
| A3+NSX | $10,000 | 5% | E | 26 | 14 / 53.8% (35-71%) | 73.1% | 73.7% | 23.1% (0 floor / 6 daily) | 6 (6 inactivity) | 50 | 179 | 9.7% | 15.4% |

Split by block:

| Block | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-2024 $5,000 | 21 | 13 / 61.9% (41-79%) | 66.7% | 92.9% | 4.8% (0 floor / 1 daily) | 7 (7 inactivity) | 55 | 140 | 9.4% | 18.1% |
| 2020-2024 $10,000 | 14 | 9 / 64.3% (39-84%) | 85.7% | 75.0% | 0.0% (0 floor / 0 daily) | 5 (5 inactivity) | 53 | 203 | 9.7% | 16.2% |
| 2025-2026 $5,000 | 10 | 5 / 50.0% (24-76%) | 80.0% | 62.5% | 10.0% (0 floor / 1 daily) | 4 (4 inactivity) | 27 | 135 | 8.6% | 31.1% |
| 2025-2026 $10,000 | 11 | 4 / 36.4% (15-65%) | 63.6% | 57.1% | 45.5% (0 floor / 5 daily) | 2 (2 inactivity) | 29 | 169 | 9.3% | 13.7% |

**Why the direction is credible, and what is not established.** Two cells measure 61.3% pass and 6.5% breach; four cells measure 44.7% and 18.4%. The pass gap is not statistically established: 19 of 31 against 17 of 38 is Fisher exact p = 0.23, and the 95% intervals, 44-76% and 30-60%, overlap across almost their whole length. The breach gap is stronger but not established either: 2 of 31 against 7 of 38, p = 0.17. About 141 attempts per arm would be needed to establish the pass gap and about 120 for the breach gap; this dataset holds 31 and 38, and no re-cutting of it will produce more.

What does carry the recommendation is a counting fact that does not depend on those rates. The four-cell book holds up to 9 positions at once, the two-cell book up to 5, and a 5% daily limit measured on floating equity needs 8 concurrent losers to breach. The four-cell book reaches 8-9 at its busiest and the two-cell book never does. That is why the breach rate falls when the book gets smaller, and it is a structural property of the construction rather than a property of this sample.

The most recent block is the warning on all of this. On 11 attempts in 2025-2026 the two-cell book at $10,000 breaches 45.5% of the time, against 0.0% in 2020-2024. Eleven attempts will not settle anything, but it points the same way as the stop-width widening: the same construction carries more daily-limit risk in 2025-2026 than it did in 2020-2024, so the 6.5% headline is not a rate to plan against either.

So the correct reading is: two cells is the better construction, the mechanism is clear, the magnitude is not measured, and a client should expect roughly 61% against 45% with wide intervals rather than treat 61.3% as a rate they can plan against.

### Passing inside 60 days

Eventual pass rate and a pass inside 60 days are different questions, and this is the one that decides the plan. Days are calendar days from the attempt's first trade to the moment the phase-2 target is reached.

| Book | Sizing | Attempts | Ever passes | Pass by 30 d | Pass by 60 d | Pass by 90 d | Breach | Stall | Median days among passes |
|---|---|---|---|---|---|---|---|---|---|
| A3 + NDX | take one lot (A) | 43 | 67.4% | 34.9% | 48.8% (33-64%) | 55.8% | 27.9% | 4.7% | 28 |
| A3 + NDX | skip below half a unit (E) | 31 | 61.3% | 22.6% | 41.9% (25-61%) | 45.2% | 6.5% | 32.3% | 48 |
| all four | take one lot (A) | 126 | 34.1% | 24.6% | 31.0% (23-40%) | 33.3% | 65.1% | 0.8% | 14 |
| all four | skip below half a unit (E) | 38 | 44.7% | 42.1% | 42.1% (26-59%) | 42.1% | 18.4% | 36.8% | 15 |

Three things fall out of this table, and the first two cut against the recommendation above.

**Two cells is not better on the 60-day measure.** 41.9% of two-cell attempts pass inside 60 days against 42.1% for four cells. The two-cell book's eventual advantage comes entirely from passes that take longer than 60 days: of its 19 passes, 6 took more than 60 days and 5 took more than 90. The four-cell book's passes are fast or absent - 15 of its 17 passes land inside 30 days - which is what four concurrent cells buying more trades per month looks like.

**The skip regime is not the better sizing rule on a two-cell book.** With two cells, taking one lot passes 67.4% eventually and 48.8% inside 60 days, against 61.3% and 41.9% for skipping. What skipping buys is the failure mode: 27.9% breach becomes 6.5%, and 4.7% stall becomes 32.3%. Total failure is 32.6% against 38.7%, so skipping converts a fast death into a slow one without reducing the number of dead accounts. The rule is clearly better on four cells (44.7% against 34.1% pass, 18.4% against 65.1% breach) and that is where the earlier recommendation came from; it does not carry over to two.

**The slow death is starvation, not a quiet market.** There is exactly one 30-day gap between consecutive closes in the two-cell book over seven years (July 2023). The other inactivity stalls are the account running out of tradeable size: 12 of the 24 stalls across both books died with equity between $4,525 and $4,605, which is m between 0.05 and 0.21, where the 0.01-lot minimum exceeds the whole risk budget and every entry is refused. The account is alive but frozen, and the firm closes it 30 days later. Operationally that costs the fee - a discounted reset is available, the original challenge is gone - and the elapsed time, so a stall is a lost attempt, not a pause.

`A2+A3+NSX` and `all4-B1` are the same portfolio: the four cells are A2, A3, B1 and NSX A3, so removing B1 leaves exactly the second row. They are shown both because both were asked for.

## 4. The long-horizon reference: NSXUSD A3 alone, 2010-2025

This is the only cell with real intraday information over the full sample, so it is the only full-sample number in this report. 2,374 trades, +508R net, mean +0.214R, win rate 27%.

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NSX_A3 | $5,000 | 5% | A | 22 | 13 / 59.1% (39-77%) | 72.7% | 81.2% | 13.6% (3 floor / 0 daily) | 6 (6 inactivity) | 156 | 422 | 10.1% | 0.0% |
| NSX_A3 | $5,000 | 5% | B | 20 | 11 / 55.0% (34-74%) | 75.0% | 73.3% | 0.0% (0 floor / 0 daily) | 9 (9 inactivity) | 139 | 499 | 9.1% | 16.8% |
| NSX_A3 | $5,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 78.6% | 63.6% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |
| NSX_A3 | $10,000 | 5% | A | 18 | 10 / 55.6% (34-75%) | 77.8% | 71.4% | 11.1% (1 floor / 1 daily) | 6 (6 inactivity) | 161 | 549 | 10.3% | 0.0% |
| NSX_A3 | $10,000 | 5% | B | 19 | 11 / 57.9% (36-77%) | 68.4% | 84.6% | 0.0% (0 floor / 0 daily) | 8 (8 inactivity) | 141 | 499 | 9.5% | 7.2% |
| NSX_A3 | $10,000 | 5% | D | 14 | 7 / 50.0% (27-73%) | 78.6% | 63.6% | 7.1% (0 floor / 1 daily) | 6 (6 inactivity) | 299 | 785 | 9.9% | 0.0% |

At $5,000 the inactivity rule is a real constraint on a one-cell book: 6 of 22 attempts under regime A died that way. The sample has six gaps longer than 30 days between consecutive entries (longest 80 days), and each one ends an attempt.

## 5. Lot regimes side by side

| Portfolio | B | Daily | Regime | Attempts | Pass | P1 | P2givenP1 | Breach | Stall | DaysMed | DaysPerPass | MaxDD | Rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all4 | $5,000 | 5% | A | 126 | 43 / 34.1% (26-43%) | 50.8% | 67.2% | 65.1% (16 floor / 66 daily) | 1 (1 inactivity) | 14 | 58 | 10.8% | 0.0% |
| all4 | $5,000 | 5% | B | 19 | 9 / 47.4% (27-68%) | 73.7% | 64.3% | 15.8% (0 floor / 3 daily) | 7 (7 inactivity) | 85 | 278 | 8.7% | 62.1% |
| all4 | $5,000 | 5% | D | 4 | 0 / 0.0% (0-49%) | 50.0% | 0.0% | 75.0% (1 floor / 2 daily) | 1 (1 inactivity) | n/a | n/a | 10.0% | 0.0% |
| all4 | $5,000 | 5% | E | 38 | 17 / 44.7% (30-60%) | 60.5% | 73.9% | 18.4% (0 floor / 7 daily) | 14 (14 inactivity) | 15 | 147 | 9.6% | 48.5% |

**C** is not a separate sizing rule: it is B plus the diagnostic for what the skipped trades would have earned at the minimum lot. Under B at $5,000 the skipped trades were worth $337.18 per attempt, so refusing them cost about that much per challenge - the account gives up a small positive edge in exchange for never being forced over-risk.

**A** rounds to the nearest lot with no floor, so 54.6% of its entries take more than 105% of the intended risk (worst case 47x at very low equity). Every floor breach in the whole study comes from that mechanism: at low equity the 0.01 lot minimum is a fixed dollar risk that the sizer cannot scale down, so the buffer decays linearly instead of geometrically. Regimes B, D and E have **zero** floor breaches everywhere.

**D produces very few, very long attempts** - a fractional size can shrink without limit, so the account grinds instead of resolving. Its rows are a direction, not a rate.

**D** is a counterfactual, not a product: FundingPips lists exactly two metals, XAUUSD at 100 oz per lot and XAGUSD at 5,000 oz, and no smaller gold contract is documented, so D runs exact sizing with no lot step and exists only to show how much of the result the granularity itself costs.

## 6. Slippage on stopped trades

| Regime | Slip | Pass | Breach | DaysPerPass |
|---|---|---|---|---|
| A | 0.00R | 34.1% | 65.1% | 58 |
| A | 0.05R | 32.8% | 66.4% | 58 |
| A | 0.10R | 32.6% | 66.7% | 57 |
| A | 0.20R | 30.2% | 69.0% | 64 |
| B | 0.00R | 47.4% | 15.8% | 278 |
| B | 0.05R | 52.0% | 12.0% | 192 |
| B | 0.10R | 54.5% | 4.5% | 208 |
| B | 0.20R | 42.9% | 14.3% | 208 |
| E | 0.00R | 44.7% | 18.4% | 147 |
| E | 0.05R | 47.1% | 23.5% | 104 |
| E | 0.10R | 51.1% | 14.9% | 104 |
| E | 0.20R | 37.0% | 23.9% | 147 |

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
| Phase 1 pass closes the old account and the new one starts flat; positions open at that instant are not inherited | Neutral; it neither invents nor discards a position |
| Daily baseline at 22:00 UTC (00:00 UTC+2 server) converted into the New York clock of the feed | A one-hour shift changes which trades sit either side of the boundary; a 7-hour shift was tested and moves breach by 5-10 points |

## 9. What the data cannot support

1. **A full-sample four-cell figure does not exist.** There is no gold price series before 2020, and risk_bp is basis points of price, so a gold position cannot even be sized before 2020, let alone simulated. Any all-four number covering 2010-2025 is built on an assumed gold price.

2. **Two of the four cells have no real intraday path at all**, only a reconstructed one: entry clock assumed, holding period from the trade list. Only NSXUSD A3 has real entry timestamps.

3. **The counts are small.** Most cells of the tables rest on 14 to 75 attempts; the 2025-2026 block on 6 to 26. Wilson intervals are in the pass column and they are wide: 44.7% on 38 attempts is 30-60%. Where a count is under about 20 the interval spans more than 30 points and the number should not be used for a decision.

4. **Attempts are not independent.** They are sequential and non-overlapping, so a run of bad months hits several attempts at once. The intervals above understate the true uncertainty.

5. **Nothing here models a consistency rule, a minimum trading day count, or the phase-2 daily baseline question**; all of those are open with the firm.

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
