# Correction record: the 60-day clock, and the minimum-trading-day rule

14 December 2026. To be carried in the ledger as a correction, not a silent edit. Two changes, both
to how the engine counts, neither a re-tuning: every parameter of the frozen configuration is
exactly as it was.

## 1. The clock: from the first trade's entry to the account's start date

**Ruling.** The 60 days run from the date the account was opened to the completion day. This
supersedes "calendar days from the first trade day" in `05-ACCOUNT-RULES` line 190 and "identical
definition to the 45.8% baseline" in `06-EXPERIMENT-PLAN` line 103.

**Why.** He buys the account on that date, and 47 idle days are still 47 of his 60. The superseded
clock was generous in exactly the case that matters.

**Which attempts differ.** Two on the 85-start validation grid, 2023-05-26 and 2023-06-16. Both begin
trading on 2023-07-12, 47 days after the earlier account opened, and both pass 48 days later. From
the first trade they are 48-day passes; from the account start they are 95 and 74. The same two
attempts move on the 120-start baseline. Every other attempt is unaffected, which is why eventual,
breach and inactivity are identical under both clocks.

**What changed, old value first:**

| Number | First-trade clock | Account-start clock |
|---|---|---|
| Frozen baseline, 120 starts | 55 = 45.8%, median 39.0 | **53 = 44.2%, median 39.5** |
| Control 0.65% floor-aware, 85 starts | 37 = 43.5%, median 48.0 | **35 = 41.2%, median 53.5** |
| Trigger arms E: float / lockin / closed / flat | 45.8 / 45.8 / 14.2 / 2.5% | **44.2 / 44.2 / 14.2 / 2.5%** |
| Trigger arms A: float / lockin / closed / flat | 46.7 / 45.8 / 15.0 / 3.3% | **45.0 / 44.2 / 15.0 / 3.3%** |
| Slippage 0 / 0.05 / 0.10 / 0.20R | 45.8 / 42.5 / 42.5 / 35.8% | **44.2 / 40.8 / 40.8 / 34.2%** |
| Slippage medians | 39 / 37 / 36.5 / 34 | **39.5 / 39 / 38 / 34** |
| Ten-arm risk sweep | see `04c` | **see `04e` table 1** |

Unchanged by the clock: eventual pass, breach and its floor/daily split, inactivity, entries taken
and rejected, maximum drawdown, and every phase-1 and phase-2 median.

## 2. `min_days = 3` is implemented, and it is not inert

**What was believed.** `frozen/audit.md` records minimum trading days as "not implemented, cannot
bind: every attempt that passes takes at least 3 trading days except a handful of sub-3-day passes".
That reasoning counted calendar weekdays from the account start. The rule does not count weekdays; it
counts platform days **on which a trade completed, per phase** (`05-ACCOUNT-RULES` line 141, 3 for
the 5% variant). Those are different measures, and on the second one the rule binds.

**Implementation.** `sim.py` v1.1, delivered with this record as `sim_min_days.py` and
`sim_min_days.diff`. A `min_days` parameter, default 0, plus a count of distinct platform days on
which a trade completed in the current phase, reset at the phase transition. The pass test becomes
`if trig >= target and len(phase_days) >= cfg.min_days`, so the target must still be met once the
days exist. Verified neutral at 0: `audit.md` reproduces byte-identically and the 240-row paired
table matches with zero cell mismatches.

**What it does at 3:**

| Number | min_days 0 | min_days 3 |
|---|---|---|
| Frozen baseline, 120 starts | 53 = 44.2% | **45 = 37.5%** |
| Baseline eventual / breach / inactivity | 82 / 5 / 33 | **78 / 7 / 35** |
| Baseline median days | 39.5 | **51.5** |
| Control 0.65% floor-aware, 85 starts | 35 = 41.2% | **32 = 37.6%** |
| Trigger arms E: float / lockin | 44.2 / 44.2% | **38.3 / 37.5%** |
| Trigger arms A: float / lockin | 45.0 / 44.2% | **38.3 / 37.5%** |
| Sweep, floor-aware 0.80% / 1.00% | 45.9 / 47.1% | **44.7 / 42.4%** |
| Sweep, fixed 0.65% | 54.1% | **49.4%** |

It bites only where the book passes fast. On the baseline the four affected attempts pass in 7 to 13
days from the account start, before three qualifying days exist; under the rule two of them then
breach on the daily limit and two die of inactivity. At 0.40% and 0.50% risk it changes nothing,
because those arms are slow enough to satisfy it every time.

**This is a decision, not a detail.** The rulebook says 3 for the 5% variant, so the rule-compliant
baseline is **37.5%**, not 44.2%. Until it is adopted, every number in the programme is computed on a
rule the firm publishes and the engine ignores.

## 3. Screening decisions

Stated rather than assumed, as asked. **No screening decision flips on either change.**

- **S05** fails on breach, and breach is clock-invariant: fixed sizing runs 20.0% to 44.7% under
  either clock, and floor-aware crosses 10% only at 1.00% (12.9% to 15.3%). `min_days` makes it
  worse, not better.
- **S06** versus S02 is inert, and neither change alters that: both arms are capacity rules that
  see the same marks and the same clock, so their paired difference is unaffected.
- **S08**'s mechanism, phase-2 survival after a phase 1 that consumed calendar time, is unchanged in
  direction. Phase-2 median days is 13 at 0.65% and 6 at 0.80% against phase-1 medians of 26.5 and
  17, so the calendar time is still mostly spent in phase 1.
- The best combination under a 10% breach bar is still floor-aware 0.80%, at 45.9% / 4.7% or 44.7% /
  5.9% with the three-day rule, and it is still not expressible at today's gold price.

## 4. What to tell him

One correction covering both, in this order: the clock, which costs 1.6 points and changes the
baseline to 44.2%; and the minimum-trading-day rule, which the engine was not applying and which
costs a further 6.7 points, taking the baseline to 37.5% if it is adopted. The second is the larger
of the two and it is the one he has not heard.

The frozen package in `/downloads/fundingpips-canonical-sim-c82ca3be.zip` is untouched and still
reproduces byte-for-byte at `min_days = 0`. The patched engine is a separate file so that the
reproduction guarantee survives.
