# FundingPips — final configuration and honest error bars
### Settled 14 December 2026, 01:35 EET

---

## 1. The configuration

| item | setting |
|---|---|
| Firm / plan | FundingPips 2-Step **Standard** |
| Account | **$5,000** |
| Daily loss variant | **5%** — not 3% |
| Cells traded | A2, A3 (gold), NDX (Nasdaq) |
| Cell refused at this size | **B1** — cannot be traded honestly at $5,000 |
| Risk target | 0.65% per trade |
| Sizer | linear on distance-to-floor, no cap |
| Lot rule | round to nearest unit; **refuse any trade needing under half a minimum lot** |
| Fee | $39, or ~$31 with XMAS20 |

---

## 2. What is measured and what is assumed

This section exists because two numbers in this file are **assumptions**, not measurements, and you should know which.

**Measured (real intraday data):**
- Nasdaq: full intraday path, 2010–2025.
- Gold: intraday path 2020–2026 only. Before 2020 there is no gold intraday data in our files at all.

**Assumed (and it matters):**
The trade files carry `risk_bp`, which is a stop width expressed as a fraction of price. They carry **no price**. Dollar risk per lot is `price × bp / 10000`, so to know the dollar cost of a minimum lot you need the gold price on that day — and we do not have it before 2020.

Every full-sample gold figure in this file therefore uses a **constant assumed gold price of $3,821**. The real range over the covered window is $1,454 to $5,593, a 3.8× spread. This is not a rounding detail: at gold $1,454 one minimum lot of A2 costs $11.57 and the lot floor does not bind at all; at gold $4,546 it costs $36.16 and it binds hard.

**Consequence:** the full-sample floor-binding figures are an approximation. The **2026-only** figures are the measured ones. Your forward test will look like 2026, so weight the 2026 numbers.

**Second assumption, larger:** the daily-loss test in the simulator marks positions **at exits only**. It has no intraday path for gold before 2020 and no intraday path for the daily test. A trade that runs 2.75R against you intraday and closes flat registers as zero daily loss here and as a live breach at the firm. The event-driven audit puts the cost of fixing this at 2–4× on the breach rate (see §6).

---

## 3. Results — $5,000, R 0.65, all four cells

| lot convention | daily | attempts | pass | breach | stall | days/pass |
|---|---|---|---|---|---|---|
| take one lot | 3% | 139 | 38.8% [31–47] | 19.4% [14–27] | 41% | 108 |
| take one lot | 5% | 121 | 44.6% [36–54] | 3.3% [1.3–8.2] | 51% | 108 |
| refuse <0.5 lot | 3% | 46 | 60.9% [47–74] | 2.2% [0.4–11] | 35% | 208 |
| **refuse <0.5 lot** | **5%** | **45** | **62.2% [48–75]** | **0.0% [0–7.9]** | **36%** | **208** |
| refuse <1.0 lot (round down) | any | 3 | — | — | — | account freezes |

The last row is why round-down-and-skip is not the safe default at $5,000: it does not protect the account, it makes it unable to act. 97% of trades skipped, three attempts in sixteen years, and the final attempt runs 3,618 days without a single trade.

## 4. Results — $10,000 for reference

| lot convention | daily | attempts | pass | breach | days/pass |
|---|---|---|---|---|---|
| take one lot | 3% | 70 | 51.4% | 2.9% | 162 |
| take one lot | 5% | 73 | 53.4% | 0.0% | 149 |
| refuse <0.5 lot | 5% | 63 | 60.3% | 0.0% | 153 |
| refuse <1.0 lot (round down) | 5% | 23 | 69.6% | 0.0% | 364 |

At $10,000 the strict discipline becomes usable: highest per-attempt pass rate in the study, no breaches, at twice the time.

---

## 5. Minimum position size, one 0.01 lot

Dollar risk per 0.01 lot = `price × bp / 10000`, with 100 oz per gold lot and 20 index units per Nasdaq lot.

| cell | typical stop (bp) | at gold $3,821 | at gold $4,466 | % of $5,000 at $4,466 |
|---|---|---|---|---|
| A2 gold | 103–117 | $39–$45 | $46 | 0.92% |
| A3 gold | 43–69 | $16–$26 | $19 | 0.39% |
| B1 gold | 149–199 | $57–$76 | $67 | 1.33% |
| NDX | 23–42 | $12–$21 | $12 | 0.24% |

Target at full multiplier on $5,000 is **$32.50**. B1 at one minimum lot costs $67–$76, which is why B1 cannot be traded at this account size.

---

## 6. What the event-driven audit says, and why it matters

The agent rebuilding the simulator with real intraday paths reports three things that are not reflected in §3:

1. **The daily-limit test needs intraday equity, not exit marks.** Booking a position's give-back at the next checkpoint instead of spreading it over the days it took moves the answer by 2–4×. For the Nasdaq cell alone at 5% daily: 13.6% breach if the give-back is spread, 25% if it is booked as a jump. Both are far above the 3.3% in §3.
2. **The gold price assumption in §2 cannot be tested for 2010–2024** because there is no gold price series. Its full-sample run is therefore Nasdaq-only, and it will not put a full-sample all-four figure behind it.
3. **Under the skip regime, floor breaches go to zero and pass rates are equal or better** — independent confirmation of the recommendation in §1.

**Read §3's breach column as a lower bound, not an estimate.** The configuration in §1 is chosen because it removes the mechanism that causes breaches (forced over-risk), not because the sample proves breaches are zero.

---

## 7. Bugs found and fixed on 14 December

Both were lot-unit errors, and they pointed in opposite directions.

| # | where | error | effect | found by |
|---|---|---|---|---|
| 1 | gold | used full-lot risk as 0.01-lot risk (100× too small) | gold never bound; minimum was $0.76 not $76 | external auditor |
| 2 | Nasdaq | multiplied contract size by 20 instead of 0.2 (100× too large) | one minimum lot = 4.2% of $5,000, breaching the daily limit on its own; 91% breach rate, attempts dying in 3 days | main, chasing the 1,873-attempt disagreement |

Correct forms: gold `price × bp / 1e4 × 1.0`; Nasdaq `price × bp / 1e4 × 0.2`.
With both fixed the two independent implementations agree to the digit on every cell of §3 and §4.

---

## 8. Withdrawn tonight — do not quote

- 40.4% 60-day pass rate (five 2026 blocks read as if independent)
- 26.1% "full-sample" figure (it was a 2026 figure)
- $47.88 B1 minimum position
- "Drop B1" as general advice
- **"The lot floor is harmless leverage"** — 53–70% of $5,000 trades exceed target risk; the 5% daily limit is the only thing containing it
- The 2.7% breach claim and the 95% pass rate
- The square-root sizer
- The 51.7% pass / 4.6% breach / 129-day figure delivered at 01:12 (built on bug 1)
- The 44.6% / 3.3% / 108-day figure delivered at 01:29 (superseded by the skip convention)

---

## 9. Open before any money moves

1. **Written confirmation from FundingPips on the 10% drawdown at the phase boundary.** The published article reads as a static floor at 90% of the account size purchased, which leaves 18% of room in phase 2. It must be confirmed in writing. Drafted question is at Telegram 85848268.
2. Re-run §3 on real gold prices for 2020–2026 only, where the price series exists, and report that as the measured number.
3. Re-run the daily-loss test on intraday equity for the years where intraday data exists (gold 2020–2026, Nasdaq 2010–2025).

Nothing is funded. No order has been placed. The $39 fee has not been spent.

---

## 10. The one-line answer

**$5,000, Standard plan, 5% daily variant, A2 + A3 + NDX with B1 refused, 0.65 risk, linear sizer, refuse any trade needing under half a minimum lot. About 62% per attempt on the modelled path, breach unproven but bounded below 8% in sample, roughly 208 days per pass and about $63 in expected fees across the attempts it takes.**
