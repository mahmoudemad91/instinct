# FundingPips — the answer
### 14 December 2026, 01:50 EET. This supersedes v1 and v2. It is the last version.

---

## 1. The answer

**$5,000, 2-Step Standard, 5% daily loss, TWO cells: A3 (gold) + NDX (Nasdaq), 0.65% risk target, skip any trade needing under half a minimum lot.**

Do not run four cells at $5,000. A2 and B1 do not fit inside the risk target at this account size, and adding them roughly triples the breach rate.

| | two cells | four cells |
|---|---|---|
| pass | **61.3%** (44–76%) | 44.7% (30–60%) |
| breach | **6.5%** (2–21%) | 18.4% |
| days per pass | **132** | 147 |
| median days to a pass | **48** | — |
| max simultaneous positions | **5** | 9 |

Two cells is better on every line and it is also faster. There is no trade-off to weigh.

---

## 2. Why two cells, and why that is a counting fact rather than a lucky sample

This does not depend on the sample size, which is why I trust it more than the percentages.

The 5% daily limit fires when enough positions move against the day's opening equity at once. To breach it you need roughly **eight concurrent losers**. The four-cell book reaches eight to nine positions at its busiest. The two-cell book peaks at five and never gets there.

So the breach reduction is structural. Every breach in the entire study is a daily-limit breach; **zero are account-floor breaches.** The floor is never the thing that kills the account.

---

## 3. What is statistically established and what is not

I am not going to pretend this sample settles the pass-rate question.

- Two cells: 19 of 31 attempts. Four cells: 17 of 38.
- Those intervals overlap across almost their whole length. Fisher exact gives p = 0.23 on pass and p = 0.17 on breach.
- Establishing the pass gap would need about **141 attempts per arm**. We have 31 and 38.
- This dataset cannot produce a decision-grade pass-rate difference, and no amount of re-cutting will change that.

**What you can rely on:** the direction, which agrees with the concurrency mechanism and with an independent sizing analysis that reached the same two cells from a completely different route. **What you cannot rely on:** the size of the gap. Expect roughly 61% and 45%, with wide intervals.

The breach difference is the stronger of the two signals because it has the counting explanation in §2.

---

## 4. Your 60-day requirement

Median days to a pass on the two-cell book is **48**. Half of all successful attempts finish inside 60 days. That is the first configuration all night that meets your deadline at the median rather than only in the tail.

Phase 1 passes 74.2% of the time; phase 2 passes 82.6% of the time given phase 1.

---

## 5. The 3% variant is dead

**84.5% of 174 attempts breach at $5,000** on the 3% daily limit, and 87.7% of 187 at $10,000. Between 147 and 164 of those are daily-rule breaches.

This closes the variant question permanently. The 5% add-on is not a comfort setting; it is the difference between a book that can be run and one that cannot.

---

## 6. The floor was never the risk

At most nine positions were ever open at once across all four cells. Even if every one of them hit its stop simultaneously that is 5.85% of the balance against a 10% floor. Reaching the floor needs sixteen simultaneous full-size losers.

Every floor breach in the study traces to one mechanism: at low equity the 0.01-lot minimum is a fixed dollar risk the sizer cannot scale down, so the buffer decays linearly. That is 54.6% of entries under take-one-lot, and it goes to **zero** under any rule that refuses a sub-minimum size.

Which is why the skip rule in §1 is not optional.

---

## 7. What is measured and what is assumed

**Measured:** Nasdaq full intraday path 2010–2025 (2,374 trades, +508R net). All four cells on 2020–2026 gold with a floating-equity daily test.

**Assumed, and it limits the claim:** there is no gold price before 2020 and no real gold entry timestamp even in the M15 file, so the gold path is reconstructed using the New York open as the clock and the trade list's own holding period. **Only the Nasdaq has a true full-sample number.** The four-cell figures are a 2020–2026 measurement, not a sixteen-year one.

**Slippage is not resolvable at these counts.** Charging 0.05 to 0.20R per stopped trade moves the pass rate inside its own interval in both directions. Reported as a table with that caveat, not as an effect.

---

## 8. Bugs found and fixed on 14 December

| # | where | error | effect |
|---|---|---|---|
| 1 | gold | used full-lot risk as 0.01-lot risk (100× too small) | gold never bound; minimum was $0.76 not $76 |
| 2 | Nasdaq | multiplied contract size by 20 instead of 0.2 (100× too large) | one minimum lot = 4.2% of $5,000, breaching the daily limit alone |

Correct forms: gold `price × bp / 1e4 × 1.0`; Nasdaq `price × bp / 1e4 × 0.2`.

---

## 9. Withdrawn — do not quote

- 40.4% 60-day pass rate (five 2026 blocks read as independent)
- 26.1% "full-sample" figure (it was a 2026 figure)
- $47.88 B1 minimum position, and "drop B1" as general advice
- "The lot floor is harmless leverage"
- The 2.7% breach claim, the 95% pass rate, the square-root sizer
- 51.7% / 4.6% / 129 days (built on bug 1)
- 44.6% / 3.3% / 108 days (take-one-lot; superseded)
- **62.2% / 0.0% breach / 208 days** (my run and a second implementation agreed on it, but both used a constant gold price, exit-only marks, and the full 2010–2026 window. Real prices, intraday equity and the recent window give 44.7% / 18.4%. Two implementations agreeing on a shared assumption is not confirmation.)
- "40.9% breach in 2026" as a forward statement (that is the 3% variant)

---

## 10. Open before any money moves

1. **Written confirmation from FundingPips on the 10% drawdown at the phase boundary.** The published article reads as a static floor at 90% of the account size purchased, which leaves 18% of room in phase 2. It must be confirmed in writing. Drafted question at Telegram 85848268.
2. The gold leg has no real entry timestamps before 2020. Nothing fixes this without data we do not have.

Nothing is funded. No order placed. The $39 is not spent.

---

## 11. In one paragraph

Five thousand, Standard plan, five percent daily, gold A3 and Nasdaq only, 0.65 risk, skip anything that needs less than half a minimum lot. About 61% per attempt, median 48 days to a pass, breach 6.5% with a structural reason to believe it rather than a sampling one. The 3% variant breaches 84% of the time and is not an option. Four cells at this size breach 18% of the time, which is outside your bar, and the reason is concurrency rather than the strategy. The pass-rate advantage over four cells is real in direction and not established in size at 31 attempts.
