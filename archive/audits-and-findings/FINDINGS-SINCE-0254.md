# Findings since the audit brief at 02:54
### 14 December 2026, 03:08 EET. Everything established since your 12-item prompt.

Two independent simulators were run. **They disagree on the headline level and agree on the decision.** Items marked **[CONTESTED]** are where they still differ; items marked **[BOTH]** are where they agree. Nothing here is optimised, no new family was added, no nominal risk was changed.

---

## 1. The critical question, answered

**Taking one minimum lot does not improve the probability of passing both phases inside 60 days by any amount either model can demonstrate.**

| design | take-one-lot vs skip, 60-day | discordant | McNemar |
|---|---|---|---|
| Engine 1, 120 paired starts, 2020-26 | 46.7% vs 45.8%, **+0.8 pts** | 2 vs 1 | p = 1.000 |
| Engine 2, 264 paired starts, 2010-25 | 61.0% vs 61.7%, **0.0 pts** | 5 vs 5 | p = 1.00 |
| Engine 2, 117 paired starts, 2020-26 | 30.8% vs 25.6%, **+5.1 pts** | 7 vs 1 | p = 0.070 |

Paired interval on the difference in the cleanest design: **−2.3 to +2.3 points**.

The 6.9-point gap reported in the sequential runs was an artefact. Once one chain breaches earlier the two runs stop seeing the same paths, so the sequential comparison was measuring paths, not the rule.

---

## 2. Where the two engines disagree, and why

**Trade data is identical.** On ten matched trades from 2020-01-24, net_R matches to three decimals, stop widths to a tenth of a basis point, the order matches, and dollar risk is within 15% on every row. After ten trades the two equity paths are 0.4% apart.

The divergence is a modelling choice, not a data or arithmetic question:

1. **Engine 2 has no floating state at all.** No marks, no open positions, no intra-trade path. Each trade's full recorded net_R is booked as a single jump on its **entry date**. It therefore cannot answer a daily-drawdown question, because it has no intraday equity for the limit to test against.
2. **Engine 1 books passes on an intra-trade mark.** Verified on 2020-02-14: phase 2 peaks at **5,265.88** against a **5,250** target, but the last closed balance is **4,967.38**. Recorded as a pass at 18 days. The pass is on an open position, which is arguably correct because the firm measures equity, not closed balance.
3. **Engine 1's asymmetry:** gains run uncapped intra-trade; a position is not marked below −1R while open (at −1R it is closed), and any gap beyond the stop is booked at the exit. So gains are counted the moment they happen and losses are held at the stop until the close.
4. **Engine 2 priced all history at today's levels** (gold 3,821, NDX 25,000) against a March-2020 Nasdaq near 7,400, making positions about 3× too large. At era prices its breach falls 27.4% → 23.9% and its eventual rate rises 65.0% → 76.1%.
5. **Engine 2 had an abandonment-at-multiplier-0.10 rule labelled "inactivity."** Its closures fired at 18–42 days elapsed while the firm's rule requires 30 days with no completed trade. Corrected, its breach rate went 2.6% → 27.4%.

**Direction of the bias:** engine 1 over-counts passes and under-counts breaches; engine 2 does the reverse. Neither is right on its own.

**The phase transition is NOT a divergence.** Both engines agree: close phase 1 at the target, open phase 2 at B, discard positions still open at the transition.

---

## 3. The headline numbers, as a bracket

| measure | lower bound (close-only) | upper bound (marks gains only) |
|---|---|---|
| pass inside 60 days | **30.8%** | **46.7%** |
| pass ever | 65.0% | 71.7% |
| breach, take one lot | 18.3% | 27.4% |
| breach, skip rule | 0.0% | 4.2% |

**Plan on the lower end.** A single experiment now running — floating marks on both sides, identical daily and floor tests, only the pass trigger changed from an intra-trade mark to a closed balance — will replace this bracket with one number.

**The 70% objective is not met on any reading, at any rule, on either engine.**

---

## 4. Why the account dies, and why it depends on book width [BOTH]

**Wide book (four cells), $5,000, 5% daily:** 0 floor breaches, 6 daily-limit breaches. At 3% daily: 0 floor, 147 daily.

**Narrow book (two cells), take one lot:** 18 floor breaches, 4 daily, out of 22. **The floor dominates.**

**Narrow book, skip rule:** 0 floor breaches. Deaths are inactivity, 33 of 120.

**Mechanism.** At low equity the 0.01-lot minimum is a fixed dollar risk the sizer cannot scale down, so the buffer is walked to zero rather than jumped over. A wide book has enough concurrency to trip the daily limit first; a narrow book reaches the floor first.

**This is the strongest argument for the skip rule**, because the floor is the one failure that can be eliminated by construction. Take-one-lot loses 18 of 120 accounts to the floor; skip loses none.

---

## 5. Concurrency, in dollars [BOTH]

The 5% daily limit needs about **eight positions losing at once**. Four cells peak at 8–9 simultaneous positions; two cells peak at 5 and never reach it.

A typical position carries **$25.27** of stop risk, so a full-size account needs about **10 simultaneous losers** to lose 5%, and as few as **3** once equity has fallen and the allowance has shrunk with it.

**Five dates** where every open position hitting its stop would have breached the 5% limit under take-one-lot and none under skip — all in 2026, the wide-stop regime: 6 Mar, 13 Mar, 26 Jun, 3 Jul, 21 Aug.

---

## 6. The 3% variant is disqualified [BOTH]

**84.5% of 174 attempts breach at $5,000** on the 3% daily limit; **87.7% of 187** at $10,000. Between 147 and 164 of those are daily-rule breaches.

---

## 7. Fees and resets, verified from published terms

| item | figure | source |
|---|---|---|
| Fresh $5,000 2-Step Standard, 5% daily | **$39** | fundingpips.com/#pricing, read 02:55 EET |
| Fresh, 3% daily variant | $32 | same page; variant is a purchase-time parameter |
| Reset, phase 1 | **12% off = $34.32** | help.fundingpips.com 2-Step Standard |
| Reset, phase 2 | 10% off | same |
| Reset, master | 7% off | same |

**A breach and an inactivity closure cost the same.** The clause names all three causes in one sentence — "breached due to trading behavior, risk violations, or inactivity breaches" — before one discount table. Same price, same 7-day window, same account, both restart at Phase 1.

No published ladder by number of resets. Not published whether XMAS20 stacks with the reset discount (if it did, $27.46). No refund on either path (Terms 8(f)).

**Fees per funded account:** $53 taking one lot, $55 skipping. **Per 60-day pass:** $78 against $80. Insisting on a 60-day pass costs about **$25 more per success** than simply getting funded.

### The asymmetry that is not priced
Appendix A of the Terms names **"repeated rapid account failures"** and **"churning: buying and burning through accounts in a pattern that seeks to pass by chance, reset exposure, or work around our risk rules,"** and reserves the right to "apply different trading conditions, risk parameters, rules or onboarding requirements." Separately, Terms 9(d) allows **termination rather than reset** where forbidden practices are suspected.

Take-one-lot breaches at a **median of 67 days**; inactivity closures land at a median of 141. That is 4.5× as many fast failures in the same period, which is exactly the pattern those clauses describe.

---

## 8. Position risk detail

**[CONTESTED — the two engines classify forced trades differently]**

| | Engine 1 | Engine 2 |
|---|---|---|
| forced share | 25.3% of entries | 16.5% of the book at full size |
| mean net R, forced vs rest | +0.047 vs +0.157 | −0.036 vs +0.144 |
| share of >5R winners that were forced | 45.9% | 3.5% |
| worst forced trade | 2.28% of account | 4.76% of account |
| entries over budget | 59.1% | 46.7% |

Engine 1's figure counts actual trades taken at the minimum lot; engine 2's counts the share of the book whose minimum position exceeds the target at full size. Different quantities. **Do not use the forced-trade argument until this is resolved.**

Worst single trade overall: **$106.12**, which is 3.27× the nominal $32.50 budget.

---

## 9. The gold stop-width regime [BOTH]

Gold stop widths widened from a **73.6 bp** median to **131.1 bp**, monotone across four years, all three gold cells together (+59%, +33%, +59%), stationary bootstrap p ≈ **0.0003**. It is the only monotone four-year window in seventeen years.

**Mechanically reversible, which proves causation:** 2026's own trades rescaled to 2019 widths give **0.0%** breach; 2019's trades rescaled to 2026 widths give **70.3%**.

**Consequence at current widths:** on $5,000 only A3 (0.53%) and NDX (0.42%) fit inside a 0.65% target. A2 needs 0.89%, B1 needs 1.52%.

---

## 10. Tail dependence [BOTH]

The passes do **not** come from the tail. Deleting the top 10 trades of sixteen years costs 3.3 points of pass rate at $5,000; deleting the single best trade costs 0.4 points.

2.46% of trades clear 5R and 1% clear the 99th percentile, every year, with no trend. It is a Nasdaq tail.

B1 is zero of the top 20 R values and 11.5% of gross R on 26% of the trades.

---

## 11. Execution status, stated plainly

| feature | status |
|---|---|
| floating equity | implemented |
| daily drawdown on floating equity | implemented |
| stop execution at the stop | implemented |
| gap-through | partly — historical gross_R contains it; extra slippage is a parameter |
| commission / spread / swap | not charged separately; already inside net_R |
| phase transition and static floor | implemented and tested (four tests, all passing) |
| minimum trading days | **NOT implemented** |
| consistency rules | **NOT implemented** |
| slippage | **not resolvable at these counts** — 0.05 to 0.20R per stopped trade moves the pass rate inside its own interval in both directions |

**Correction made during the audit:** the daily reset is **22:00 UTC in winter and 21:00 UTC in summer** (it follows EU summer time), not a fixed 22:00.

---

## 12. What the recommendation rests on

**Two cells (gold A3 + Nasdaq NDX), $5,000, 2-Step Standard, 5% daily loss, 0.65% target, skip any trade needing under half a minimum lot.**

It rests on three things that hold on both engines, none of which depends on the contested level:

1. The sizing rule buys no measurable pass probability: +0.8, 0.0 and +5.1 points across three designs, none significant.
2. Take-one-lot breaches far more often: 18.3% against 4.2% on one engine, 27.4% against 0.0% on the other.
3. Skipping removes the floor failure entirely — 18 of 120 accounts lost to it under take-one-lot, none under skip.

**And the 70% objective is not met on any reading.**
