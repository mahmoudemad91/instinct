# FundingPips — the answer, measured against your actual requirement
### 14 December 2026, 02:00 EET. Supersedes every earlier version.

---

## 1. What you asked for, and what the data says

Your requirement: **pass phase 1 and phase 2 inside 60 calendar days, on a $5,000 account.**

No configuration in this dataset delivers that at a rate near 70%. Here is the whole honest menu.

**$5,000, 2-Step Standard, 5% daily loss, two cells (gold A3 + Nasdaq NDX), 2020–2026, real prices, floating equity:**

| sizing rule | pass inside 60 days | pass eventually | breach | starvation stall | dead accounts |
|---|---|---|---|---|---|
| **take one minimum lot** | **48.8%** | **67.4%** | 27.9% | 4.7% | **32.6%** |
| skip under half a lot | 41.9% (24.5–60.9) | 61.3% (44–76) | 6.5% (0.8–21.4) | 32.3% | 38.7% |

For comparison, four cells at $5,000 with the skip rule: 42.1% inside 60 days, 44.7% eventually, 18.4% breach. Four cells taking one lot: 34.1% pass, 65.1% breach.

**Read the first row.** It is the best configuration on the only measure that matters.

---

## 2. The recommendation, and why it is not the one I gave you earlier

**Two cells, take one minimum lot when the target is too small for a smaller one.**

I recommended the skip rule all night and it was wrong for this book. The reason is starvation.

When the account falls to roughly 91% of its start, the 0.01-lot minimum costs more than the entire per-trade risk budget. Every entry is refused. The account is not breached; it simply cannot trade, and the firm closes it for inactivity after 30 days.

**A starvation stall is a dead account.** It costs the fee and the elapsed time exactly as a breach does. So a rule that converts breaches into stalls does not reduce the number of dead accounts, it only makes them die slower.

Twelve of the twenty-four stalls across both books died with equity between $4,525 and $4,605, which is precisely that zone. There was one genuine market gap in seven years; the rest is starvation.

Which means the 10% breach bar measures the wrong thing. It counts rule violations and ignores the larger number of accounts that die quietly. On the measure that actually costs you money, **how often you end up buying another challenge**, taking the trade wins: 32.6% dead against 38.7%.

---

## 3. What the two-cell book looks like in detail

Passes only, days from attempt start to completion:

- minimum 3, first quartile 24, **median 48**, third quartile 81, maximum 226
- under 30 days: 7 · 30–60 days: 6 · 60–90 days: 1 · over 90 days: 5

Cumulative over 31 attempts: 22.6% inside 30 days, **41.9% inside 60**, 45.2% inside 90.

Phase 1 passes 74.2% of the time. Phase 2 passes 82.6% of the time given phase 1.

---

## 4. Why two cells and not four

The 5% daily limit needs about **eight positions losing at once** against the day's opening equity to fire. The four-cell book reaches eight or nine simultaneous positions at its busiest; the two-cell book peaks at five and never gets there.

That is a counting fact, not a statistic, so it holds regardless of sample size.

**Zero breaches in the entire study were account-floor breaches.** Every single one was the daily rule. The floor is never what kills the account.

---

## 5. The 3% variant is disqualified

**84.5% of 174 attempts breach at $5,000**, and 87.7% of 187 at $10,000. Between 147 and 164 of those are daily-rule breaches.

This is not a preference. At 3% the book cannot be run.

---

## 6. What is measured and what is not

**Measured:** gold and Nasdaq 2020–2026, real prices, every open position marked continuously, daily loss measured against floating equity. Nasdaq alone has a true full-sample run: 2010–2025, 2,374 trades, +508R net.

**Not measured:** gold before 2020. There is no gold price series and no real gold entry timestamp, so the gold path is reconstructed using the New York open as the clock and each trade's own holding period. **No full-sample four-cell figure exists and none can be built from this data.**

**Not resolvable at these counts:** slippage. Charging 0.05 to 0.20R per stopped trade moves the pass rate inside its own interval in both directions.

**Sample size:** 31 and 38 attempts. The pass-rate gap between two and four cells is directional, not established: 19 of 31 against 17 of 38 gives p = 0.23, and proving it would need about 141 attempts per arm. The breach difference rests on the concurrency count in §4, which does not depend on the sample.

---

## 7. The recent block is worse than the average

The 2025–2026 window, where gold stop widths widened from a 73.6 bp median to 131.1 bp, is worse than 2020–2024 on every book.

At $5,000, two cells: 2020–2024 is 21 attempts, 61.9% pass, 4.8% breach. 2025–2026 is 10 attempts, 50.0% pass, 10.0% breach.

Ten attempts settles nothing, but do not plan against the averages as though they were current.

---

## 8. Bugs found and fixed on 14 December

| # | where | error | effect |
|---|---|---|---|
| 1 | gold | used full-lot risk as 0.01-lot risk (100× too small) | gold never bound; minimum was $0.76 not $76 |
| 2 | Nasdaq | multiplied contract size by 20 instead of 0.2 (100× too large) | one minimum lot = 4.2% of $5,000, breaching the daily limit alone |

Correct forms: gold `price × bp / 1e4 × 1.0`; Nasdaq `price × bp / 1e4 × 0.2`.

---

## 9. Withdrawn — do not quote

- 40.4% 60-day pass rate; 26.1% "full-sample" figure; $47.88 B1 minimum; "drop B1" as advice
- "The lot floor is harmless leverage"; the 2.7% breach claim; the 95% pass rate; the square-root sizer
- 51.7% / 4.6% / 129 days (built on bug 1)
- 44.6% / 3.3% / 108 days (take-one-lot, exit marks)
- **62.2% / 0.0% breach / 208 days** — two independent implementations agreed on this to the digit and both were wrong, because they shared a constant gold price, exit-only marks, and the full window. Agreement on a shared assumption is not confirmation.
- **61.3% pass / median 48 days as an answer to the 60-day requirement.** 61.3% is eventual, not 60-day. The 60-day figure is 41.9%.
- **"Skip anything under half a minimum lot" as a universal rule.** It is right on four cells and wrong on two.
- "40.9% breach in 2026" as a forward statement (that is the 3% variant)

---

## 10. Open before any money moves

1. **Written confirmation from FundingPips on the 10% drawdown at the phase boundary.** The published article reads as a static floor at 90% of the account size purchased, which leaves 18% of room in phase 2. It must be confirmed in writing. Drafted question at Telegram 85848268.
2. No slippage model. No gold path before 2020.

Nothing is funded. No order placed. The $39 is not spent.

---

## 11. In one paragraph

Five thousand, Standard plan, five percent daily, gold A3 and Nasdaq only, 0.65 risk, and take one minimum lot when the target is smaller than that. About 49% of attempts pass inside 60 days and 67% eventually, with 28% of accounts dying on the daily limit and 5% starving. The alternative rule, skipping the trades that do not fit, cuts breaches to 6.5% but starves a third of the accounts instead, and a starved account is a dead account, so it ends up costing more. There is no configuration here that gets to 70%, and none that gives you half inside 60 days with a breach rate near 10%.
