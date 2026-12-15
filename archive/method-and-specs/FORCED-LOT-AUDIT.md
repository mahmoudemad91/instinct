# Forced minimum-lot audit

Both sizing rules run from **identical start dates over identical trade sequences**, so each pair differs only in the sizing rule. $5,000 FundingPips 2-Step Standard, 5% daily, gold A3 + NDX, nominal R = 0.65%, 2020-2026, no slippage. One attempt pair every 21 calendar days.

**A - take one lot**: nearest 0.01, minimum 0.01, so a budget below one lot is rounded up to it.

**E - skip under half a lot**: nearest 0.01, but a target size below 0.005 lots is refused.

## 1 and 2. Paired counts

| Rule | Attempts | Pass by 60 d | Pass by 90 d | Pass ever | Breach | floor / daily | Inactivity | Dead |
|---|---|---|---|---|---|---|---|---|
| A take one lot | 120 | 56 | 63 | 86 | 22 | 18 / 4 | 12 | 34 |
| E skip under half | 120 | 55 | 62 | 82 | 5 | 0 / 5 | 33 | 38 |

The audited sequential figures were 48.8% / 41.9% inside 60 days, 27.9% / 6.5% breach and 4.7% / 32.3% starvation. The paired design **corrects** them: it gives 46.7% / 45.8% inside 60 days, 18.3% / 4.2% breach and 10.0% / 27.5% starvation. The 6.9-point 60-day gap was largely an artefact of the two sequential chains seeing different paths once one of them breached earlier.

## 3. Paired inference

| Measure | A take one lot | E skip under half | Paired difference | Discordant pairs |
|---|---|---|---|---|
| pass inside 60 days | 56/120 = 46.7% (exact 38-56%) | 55/120 = 45.8% (exact 37-55%) | +0.8 pts (bootstrap -1.7 to +4.2) | A only 2, E only 1, McNemar exact p = 1.000 |
| breach | 22/120 = 18.3% (exact 12-26%) | 5/120 = 4.2% (exact 1-9%) | +14.2 pts (bootstrap +7.5 to +20.8) | A only 18, E only 1, McNemar exact p = 0.000 |
| inactivity closure | 12/120 = 10.0% (exact 5-17%) | 33/120 = 27.5% (exact 20-36%) | -17.5 pts (bootstrap -24.2 to -10.8) | A only 0, E only 21, McNemar exact p = 0.000 |

The 60-day difference is +0.8 points on 120 paired attempts, and the paired bootstrap interval straddles zero. The breach difference is large and one-sided: the two rules disagree on few attempts and every disagreement runs the same way. **Item 3's answer is that the 60-day gain is not distinguishable from zero while the breach cost is.**

## 10. Failure times by type

| Rule   | Kind       |   n |   Min |   Q1 |   Median |   Q3 |   Max |
|:-------|:-----------|----:|------:|-----:|---------:|-----:|------:|
| A      | breach     |  22 |     6 |   28 |       67 |  143 |   216 |
| A      | inactivity |  12 |    32 |   60 |      131 |  189 |   247 |
| E      | breach     |   5 |     6 |   14 |       18 |   21 |   168 |
| E      | inactivity |  33 |    32 |   99 |      141 |  183 |   287 |

## 11. Time to complete both phases, among attempts inside 60 days

| Rule   |   n |   Min |   Q1 |   Median |   Q3 |   Max |
|:-------|----:|------:|-----:|---------:|-----:|------:|
| A      |  56 |     6 |   14 |       26 |   37 |    60 |
| E      |  55 |     6 |   14 |       28 |   39 |    60 |

## The critical question: fees per funded account

Fee $39 for a $5,000 2-Step Standard with the 5% daily add-on, taken from the user's own purchase notes; it is not re-verified at checkout and a promo code would scale every number below proportionally. A failed account can be reset once it qualifies, at **12% off for a Phase 1 reset and 10% off for a Phase 2 reset** (FundingPips help, Account Reset), so a reset costs $34.32 or $35.10 rather than the full fee. Both a breach and an inactivity closure qualify for the same discounted reset - the firm's page lists inactivity alongside trading breaches - so the two failure modes are priced identically.

| Rule              | Goal           | P     |   AttemptsPerSuccess | ResetCost   | FeesPerSuccess   |
|:------------------|:---------------|:------|---------------------:|:------------|:-----------------|
| A take one lot    | eventual       | 71.7% |                 1.4  | $34.53      | $53              |
| A take one lot    | inside 60 days | 46.7% |                 2.14 | $34.53      | $78              |
| E skip under half | eventual       | 68.3% |                 1.46 | $34.53      | $55              |
| E skip under half | inside 60 days | 45.8% |                 2.18 | $34.53      | $80              |

Read the eventual block against the 60-day block. Chasing the 60-day goal costs roughly twice as much per funded account under either rule, because a 60-day pass is not the only way to get funded - an account that passes at day 120 still pays.

## 4, 5 and 6. Forced minimum-lot trades and actual risk

| Rule   |   Entries |   OverBudget | ShareOver   |   OfWhichMinLot |   ForcedN | ForcedMedian   | ForcedP90   | ForcedMax   | MaxSingle   | MaxSinglePctB   | MaxSingleXNominal   |
|:-------|----------:|-------------:|:------------|----------------:|----------:|:---------------|:------------|:------------|:------------|:----------------|:--------------------|
| A      |      8546 |         5054 | 59.1%       |            2161 |      5054 | $27.94         | $38.96      | $106.12     | $106.12     | 2.12%           | 3.27x               |
| E      |      9581 |         4472 | 46.7%       |            1624 |      4472 | $27.66         | $37.80      | $63.84      | $63.84      | 1.28%           | 1.96x               |

OverBudget counts entries whose actual dollar risk exceeded the sizer's own budget for that moment, which is the 0.65% x m figure, not 0.65% of B. Under A that happens whenever the budget falls below one lot; under E it happens only when the target size is above half a lot but the nearest lot is the larger one. The last column expresses the largest single trade against the nominal $32.50.

## 7 and 8. Dollar-weighted concurrency against the 5% daily limit

**A**: 7485 position-days across the paired attempts. The largest single-day exposure is $286.36 against a limit of $225.51 at the smallest baseline, i.e. 115% of the daily allowance. Days on which every open position hitting its stop at once would have exceeded the 5% limit: 5.

| Day | Day's opening equity | Open risk at stops | 5% limit | Positions |
|---|---|---|---|---|
| 2026-03-06 | $4,967.95 | $286.36 | $248.40 | 6 |
| 2026-03-13 | $5,011.83 | $253.83 | $250.59 | 5 |
| 2026-06-26 | $4,856.10 | $245.76 | $242.81 | 5 |
| 2026-07-03 | $4,740.06 | $238.01 | $237.00 | 5 |
| 2026-08-21 | $4,863.89 | $272.46 | $243.19 | 6 |

**E**: 7373 position-days across the paired attempts. The largest single-day exposure is $245.74 against a limit of $226.29 at the smallest baseline, i.e. 100% of the daily allowance. Days on which every open position hitting its stop at once would have exceeded the 5% limit: 0.

Recomputed from actual dollar exposure rather than a position count: the typical position carried $25.27 of stop risk, so with a 5% allowance of about $250 on a full-size account it takes roughly 10 simultaneous losers, and far fewer once the allowance shrinks with equity. The minimum number of simultaneous losers needed on any day in the sample was 3.

## 9. Execution and accounting, as implemented

| Component                                         | Status                 | Note                                                                                                                                                                        |
|:--------------------------------------------------|:-----------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Floating equity                                   | Implemented            | every open position marked at each checkpoint, interpolated at the daily reset                                                                                              |
| Daily drawdown on floating equity                 | Implemented            | baseline = higher of balance or equity at 00:00 server, tested at every mark                                                                                                |
| Stop execution at the stop price                  | Implemented            | a position exits at its stop; MAE while open is clipped at -1R because a live position cannot be worse than its stop                                                        |
| Gap-through and slippage beyond the stop          | Partly implemented     | historical gross_R already contains gap losses (16 of 2,374 Nasdaq trades, worst -3.4R); extra slippage is a parameter, run at 0, 0.05, 0.10, 0.20R and reported separately |
| Commission, spread, swap                          | Not charged separately | already inside the net_R in the trade lists; charging them again would double count                                                                                         |
| Phase-1 / phase-2 transition                      | Implemented            | verified by test, section 12                                                                                                                                                |
| Minimum trading days (3 per phase)                | Not implemented        | cannot bind: every attempt that passes takes at least 3 trading days except a handful of sub-3-day passes, which are counted anyway                                         |
| Consistency rule, news restrictions, Master phase | Not implemented        | out of scope for a pass-rate question                                                                                                                                       |

## 12. Phase-transition static drawdown, verified

| Test                                | Result   |
|:------------------------------------|:---------|
| daily limit fires on a floating day | PASS     |
| phase1 pass at 8pct                 | PASS     |
| account replaced at B               | PASS     |
| floor static at 090B                | PASS     |

The floor is 0.90 B at all times and does not follow equity. Reaching the phase-1 target ends that account and opens a new one at B with its own 0.90 B floor, so the phase-2 buffer is 10% of B again rather than 10% of the peak - the test reaches 8% and then confirms the equity is back at B, not at 1.08 B.
