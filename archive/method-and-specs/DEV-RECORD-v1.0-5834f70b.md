# Volatility-scaled sizing: development record and rejection

**Written:** 15 December 2026, 04:21 EET
**Authority:** the owner's "run it" at 04:16 EET, 15 December 2026, relayed by main.
**Status:** rejected on the pre-condition. No validation trade was read for this record. No experiment slot was consumed.

---

## 1. What was asked, and where it sits in the plan

The question: is the book's per-trade R monotone in a volatility measure known at the moment of entry, and if so does scaling risk with that measure beat constant risk on the 60-day both-phase completion rate at equal or lower breach.

**Slot.** Main directed S09. The plan's own text does not support that:

> "### S09 - 4F, one complementary strategy family
> **Hypothesis.** Reserved. To be declared only when a specific family is named with its economic rationale, its data source, its broker specification, and its own validation plan...
> **Data.** None owned. Requires acquisition.
> **Feasibility.** Blocked. This is a money decision for you, not a research decision."

S09 is the reserved slot for a new complementary strategy family that needs a data purchase. A sizing overlay on the existing book is not a new family, needs no acquisition, and is a 4C risk-allocation question. Registering it as S09 would spend the one slot held open for a future family, and would describe the study in the ledger as something it is not. It was therefore not registered under S09, and no slot budget was consumed.

**The plan also says, in section 3, that this study is structurally limited before it starts:**

> "Any experiment that varies the risk *fraction* is inert on three of your four cells at $5,000. The gold position size is all-or-nothing before the floor-aware multiplier even applies. A risk-allocation study at this account size moves the Nasdaq cell only."

That is decisive for a risk-fraction overlay on the frozen control. On the gold cells at $5,000 the position is one minimum lot or nothing, so multiplying the risk fraction by a volatility ratio cannot change the position unless it crosses the lot boundary. The overlay can move the NDX cell only.

## 2. Process disclosure

A first measurement was run at 04:18:49 EET, before the plan file reached this agent (it arrived at 04:18:49-04:19). That run pooled all six files and used entry dates before 2022-01-01 as its window, so it included 2020 and 2021, which the plan assigns to the validation window. It produced a pooled decile table and a pooled Spearman of +0.011. That is a prior look at part of the validation period and it is recorded here rather than omitted.

Nothing in this record uses it. Every number below is computed on the plan's development window only, 2010-12-15 to 2019-12-31, which section 4 assigns to "parameter choices, descriptive work, anything a human looks at while thinking". No validation or holdout trade enters any statistic in this record.

## 3. Method

Exactly the proxy and sizing function registered in `O01-REGISTRATION-v1.0.md`, unchanged:

    travel_i = |gross_R_i| × risk_bp_i / sqrt(max(hold_i, 1))
    V_t      = median(travel) over the 20 most recent same-group trades that closed
               strictly before this trade's entry date (minimum 10 priors)
    risk_t   = r0 × clip(V_ref_t / V_t, 0.5, 1.5)

Group = (file, pair). Book = the frozen control's four cells: XAUUSD A2, XAUUSD A3, XAUUSD B1, NSXUSD A3. Intervals are paired block bootstraps over 60-day blocks, 4,000 resamples.

## 4. Result: no monotonicity anywhere, and the sign runs the wrong way

**Four-cell book, development, n = 6,457**

| decile | n | V range (bp/√day) | mean net_R | median | win rate |
|---|---|---|---|---|---|
| 1 | 645 | 15.0 - 23.9 | +0.253 | -0.675 | 34% |
| 2 | 646 | 23.9 - 27.2 | +0.110 | -0.617 | 30% |
| 3 | 646 | 27.2 - 29.8 | +0.221 | -0.485 | 37% |
| 4 | 645 | 29.8 - 32.6 | +0.079 | -0.504 | 30% |
| 5 | 646 | 32.6 - 35.9 | +0.021 | -0.483 | 33% |
| 6 | 646 | 35.9 - 39.3 | -0.012 | -0.459 | 31% |
| 7 | 645 | 39.3 - 43.2 | +0.040 | -0.409 | 33% |
| 8 | 646 | 43.2 - 48.1 | +0.154 | -0.312 | 37% |
| 9 | 646 | 48.1 - 56.9 | -0.024 | -0.364 | 35% |
| 10 | 646 | 56.9 - 169.2 | -0.018 | -0.289 | 35% |

5 inversions in 9 steps. Spearman +0.109. Top-decile-minus-bottom-decile **-0.271R, 95 percent interval [-0.439, -0.003]** over 56 blocks. The interval excludes zero on the negative side: the relationship is not merely absent, it is weakly inverted.

**Per cell, development**

| cell | n | inversions | Spearman | top minus bottom | 95% interval |
|---|---|---|---|---|---|
| XAU A2 | 1,795 | 5/9 | +0.021 | -0.205R | [-0.591, +0.174] |
| XAU A3 | 1,717 | 6/9 | +0.026 | -0.455R | [-0.872, +0.113] |
| XAU B1 | 1,704 | 4/9 | +0.002 | +0.065R | [-0.257, +0.253] |
| NSX A3 | 1,241 | 4/9 | +0.097 | +0.097R | [-0.549, +0.602] |
| FX cross (not the book) | 3,030 | 5/9 | +0.032 | -0.064R | [-0.339, +0.198] |

No cell is monotone. No cell has a positive top-minus-bottom interval excluding zero. The best-behaved cell is B1, which is flat.

## 5. The diagnostic that explains it

Spearman correlation between the proxy and the stop distance `risk_bp`:

| | four-cell book | A2 | A3 | B1 | NSX | FX cross |
|---|---|---|---|---|---|---|
| ρ(V, risk_bp) | +0.511 | +0.421 | +0.400 | **+0.714** | +0.363 | +0.294 |

The proxy is substantially a restatement of the stop width. `travel = |gross_R| × risk_bp / sqrt(hold)` divides out the stop only if `gross_R` were the move over the stop for that trade; in practice `|gross_R|` is bounded by the exit rule and the stop together, so the product retains a strong stop-width component. On B1, where stop width varies most (15.7 to 169.2 bp/√day), the correlation is +0.714.

This is the exact failure mode the study was designed to guard against. It does not change the decision, because a proxy that is a stop-width restatement cannot be monotone in expectancy when the stop width is not.

## 6. Decision

**Rejected at the pre-condition, on development data, before any validation look and before any slot budget was consumed.**

The pre-condition was that expectancy be monotone in an entry-time volatility proxy. It is not. Five inversions in nine steps on the book, Spearman +0.109, and the top-minus-bottom difference significantly negative. The overlay therefore fails C1 of the registered adoption rule and the study stops there. C2 and C3 were not evaluated, because the mechanism they would have measured does not exist.

Two further reasons the study would have struggled even had C1 passed, both from the plan rather than from this measurement:

1. At $5,000 a risk-fraction change is inert on three of the four cells (plan section 3). The overlay could only have acted on the NDX cell, one quarter of the book.
2. The plan's screening gate requires breach under 10 percent. The frozen control sits at 4.2 percent, so a breach gate is available there, but the power table in section 5 puts the smallest detectable effect at alpha 0.005 between 9.6 and 23.5 points depending on the flip rate, against a +5 point screening threshold.

## 7. What would justify a resumption

A different volatility measure that is genuinely independent of the stop distance, most plausibly a real price series for the underlying (daily ranges or M1 bars) rather than anything derived from the book's own R. The plan notes that gold M1 bars before 2026 are not on this machine, and the Nasdaq excursion files do carry real `entry_ts_utc` and `risk_distance_price`, so a clean test exists for the NDX cell alone. That would be a new registration under a new identifier, not a re-run of this one.
