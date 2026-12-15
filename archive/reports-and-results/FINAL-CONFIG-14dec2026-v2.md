# FundingPips — final configuration, reconciled
### v2, 14 December 2026, 01:40 EET. Supersedes the file sent at 01:31.

---

## 1. The configuration

| item | setting |
|---|---|
| Firm / plan | FundingPips 2-Step **Standard** |
| Account | **$5,000** |
| Daily loss variant | **5%** — the 3% variant is not usable at this size (see §6) |
| Cells at $5,000 | A3 (gold) + NDX (Nasdaq) traded as specified; A2 only if you accept 0.89% risk; **B1 not tradeable** |
| Risk target | 0.65% per trade |
| Sizer | linear on distance-to-floor, no cap |
| Lot rule | skip any trade needing under half a minimum lot; otherwise round to nearest unit |
| Fee | $39, or ~$31 with XMAS20 |

---

## 2. The two readings of the same book

This is the most important table in the file. Same strategy, same account, two rules.

| rule | pass | breach | days/pass | trades refused |
|---|---|---|---|---|
| take every trade at one minimum lot | 44.6% | 3.3% | **108** | 0% |
| skip what does not fit | **62.2%** | 0.0% | 208 | **57%** |

Taking everything is faster and slightly riskier. Skipping what does not fit raises the pass rate by seventeen points and removes breaches from the sample, at the cost of refusing more than half the book and doubling the time.

**The 62.2% is confirmed to the digit by two independent implementations.** It is not an artefact of my code. Both are true; neither is free.

---

## 3. Results, full sample, all four cells, R 0.65

| account | rule | daily | attempts | pass | breach | stall | days/pass |
|---|---|---|---|---|---|---|---|
| $5,000 | take one lot | 3% | 139 | 38.8% [31–47] | 19.4% [14–27] | 41% | 108 |
| $5,000 | take one lot | 5% | 121 | 44.6% [36–54] | 3.3% [1.3–8.2] | 51% | 108 |
| $5,000 | skip <0.5 lot | 3% | 46 | 60.9% [47–74] | 2.2% [0.4–11] | 35% | 208 |
| **$5,000** | **skip <0.5 lot** | **5%** | **45** | **62.2% [48–75]** | **0.0% [0–7.9]** | **36%** | **208** |
| $10,000 | take one lot | 5% | 73 | 53.4% | 0.0% | 45% | 149 |
| $10,000 | skip <0.5 lot | 5% | 63 | 60.3% | 0.0% | 38% | 153 |
| $10,000 | skip <1.0 lot (round down) | 5% | 23 | 69.6% | 0.0% | 26% | 364 |

At $5,000 the strictest rule (round down and skip anything below a full unit) **freezes the account**: 3 attempts in sixteen years, 97% of trades skipped. It does not protect the account, it removes its ability to act.

---

## 4. The forward year, and what it actually says

2026 alone, $5,000, **at the 5% daily limit you would actually trade**:

| rule | attempts | pass | breach | days/pass |
|---|---|---|---|---|
| take one lot, 5% daily | 13 | 46.2% | **0.0%** | 52 |
| take one lot, 3% daily | 22 | 31.8% | 40.9% | — |

**The 40.9% breach figure belongs to the 3% variant, not to your plan.** At 5% daily, 2026 has no breaches at all. I over-stated this to you at 01:34 and this corrects it.

## 5. Why 2026 is the worst year: the stops widened

Gold stop widths have widened and stayed wide.

| year | pooled gold median stop | breach rate at 3% daily |
|---|---|---|
| 2014 | ~65 bp | 0.0% |
| 2024 | ~74 bp | 0.0% |
| 2025 | 85.2 bp | 40.0% |
| 2026 | 131.1 bp | 40.9% |

The change is monotone across four years, all three gold cells widened together (+59%, +33%, +59%), and a stationary bootstrap puts the chance of this being noise at 0.00–0.04%.

**It is mechanical and reversible in both directions**, which is how we know it is the cause and not a coincidence:
- 2026's own trades, rescaled to 2019 stop widths: **0.0% breach** in 8 attempts.
- 2019's own trades, rescaled to 2026 stop widths: **70.3% breach** in 37 attempts.

Wider stops mean a larger dollar minimum lot, which means the lot floor bites harder and more trades have to be refused or over-risked. That is the whole mechanism.

**What it does not tell us:** whether the widening persists. If stops narrow again the account gets easier; if they widen further it gets harder.

---

## 6. Why the 3% variant is not the right choice at $5,000

Every breach in the 2026 run was a **daily-limit** breach on a day carrying three or four legs. None came near the 10% account floor. The 3% limit is what fires; the floor never does.

That is why the 5% variant is not a comfort preference. At 3% the account fails your own 10% breach bar. At 5% the 2026 breach rate is zero.

---

## 7. The $5,000 versus $10,000 question, stated honestly

At 2026 stop widths, one minimum lot costs:

| cell | stop | one 0.01 lot | % of $5,000 | % of $10,000 |
|---|---|---|---|---|
| A2 gold | 117.0 bp | $44.69 | **0.89%** | 0.45% |
| A3 gold | 68.8 bp | $26.29 | 0.53% | 0.26% |
| B1 gold | 199.1 bp | $76.09 | **1.52%** | 0.76% |
| NDX | 41.9 bp | $20.93 | 0.42% | 0.21% |

Target at full multiplier on $5,000 is $32.50.

So on $5,000 today, only A3 and NDX can be traded at the intended 0.65%. A2 needs 0.89% and B1 needs 1.52%. The honest $5,000 book is **two cells at 194 days per pass**, not four cells at 108.

At $10,000 all four cells fit inside intent and the four-cell book is tradable as specified: 60.3% pass, 0.0% breach, 153 days per pass, only 14% of trades refused.

The constraint is specific to $5,000. It is not a property of the strategy.

---

## 8. What is measured and what is assumed

**Measured:** Nasdaq full intraday path 2010–2025. Gold intraday 2020–2026 only.

**Assumed:** the trade files carry `risk_bp` (a stop width as a fraction of price) but **no price**. Every gold dollar figure uses a constant $3,821 gold price. The real range in the covered window is $1,454 to $5,593. This is why the floor-binding figures are approximations and the 2026-only figures are the measured ones.

**Second limitation:** the daily-loss test marks positions **at exits only**. A trade that runs against you intraday and closes flat shows as zero loss here and as a live breach at the firm. The event-driven audit puts the correction at 2–4× on the breach rate. **Every breach figure in this file is a floor, not an estimate.**

---

## 9. Bugs found and fixed on 14 December

| # | where | error | effect | found by |
|---|---|---|---|---|
| 1 | gold | used full-lot risk as 0.01-lot risk (100× too small) | gold never bound; minimum was $0.76 not $76 | external auditor |
| 2 | Nasdaq | multiplied contract size by 20 instead of 0.2 (100× too large) | one minimum lot = 4.2% of $5,000, breaching the daily limit alone; 91% breach, attempts dying in 3 days | main |

Correct forms: gold `price × bp / 1e4 × 1.0`; Nasdaq `price × bp / 1e4 × 0.2`. Three independent implementations now agree on every cell of §3.

---

## 10. Withdrawn — do not quote

- 40.4% 60-day pass rate (five 2026 blocks read as independent)
- 26.1% "full-sample" figure (it was a 2026 figure)
- $47.88 B1 minimum position
- "Drop B1" as general advice
- "The lot floor is harmless leverage" — 53–70% of $5,000 trades exceed target risk
- The 2.7% breach claim and the 95% pass rate
- The square-root sizer
- The 51.7% / 4.6% / 129-day figures delivered at 01:12 (built on bug 1)
- The 44.6% / 3.3% / 108-day headline delivered at 01:29 (superseded by §2)
- "40.9% breach in 2026" as a forward statement — that is the 3% variant; at 5% it is zero

---

## 11. Open before any money moves

1. **Written confirmation from FundingPips on the 10% drawdown at the phase boundary.** The published article reads as a static floor at 90% of the account size purchased, which leaves 18% of room in phase 2. Must be confirmed in writing. Drafted question at Telegram 85848268.
2. Re-run §3 on real gold prices for 2020–2026, split 2020–2024 and 2025–2026.
3. Re-run the daily-loss test on intraday equity where intraday data exists.

Nothing is funded. No order placed. The $39 is not spent.

---

## 12. The answer

**$5,000, Standard plan, 5% daily, A3 + NDX traded as specified, A2 only if you accept 0.89% risk, B1 not at this size, 0.65 target, skip anything needing under half a minimum lot. About 50% per attempt on the two-cell book at 194 days, or 62% at 208 days if you also take A2 and refuse the rest. Breach zero in sample at the 5% limit, but read that as a floor.**

**If the extra fee is not the constraint, $10,000 is the better account: all four cells at intended risk, 60.3% pass, no breaches, 153 days per pass.**
