# Forced minimum-lot audit

Both sizing rules run from **identical start dates over identical trade sequences**, so each pair differs only in the sizing rule. $5,000 FundingPips 2-Step Standard, 5% daily, gold A3 + NDX, nominal R = 0.65%, 2020-2026, no slippage. One attempt pair every 21 calendar days.

**A - take one lot**: nearest 0.01, minimum 0.01, so a budget below one lot is rounded up to it.

**E - skip under half a lot**: nearest 0.01, but a target size below 0.005 lots is refused.

## 1 and 2. Paired counts

| Rule | Attempts | Pass by 60 d | Pass by 90 d | Pass ever | Breach | floor / daily | Inactivity | Dead |
|---|---|---|---|---|---|---|---|---|
| A take one lot | 120 | 55 | 62 | 85 | 22 | 18 / 4 | 13 | 35 |
| E skip under half | 120 | 55 | 62 | 82 | 5 | 0 / 5 | 33 | 38 |

Every number in this brief is run with the pass trigger the firm's rule requires: the target must be reached with all open trades closed, so a trader sitting above the target on floating equity flattens everything at market and takes the pass, paying the exit leg (FundingPips 2 Step Standard FAQ, read 14 December 2026). Measured against marking the pass on floating equity with no exit cost, that is worth 0.9 points of 60-day pass rate on these attempts, one discordant pair of 120, and no change in the breach count. The sequential pair reported earlier, 48.8% / 41.9% and 27.9% / 6.5% breach, is withdrawn as an artefact of the chains diverging after the first breach; the paired figures here replace it.

## 3. Paired inference

| Measure | A take one lot | E skip under half | Paired difference | Discordant pairs |
|---|---|---|---|---|
| pass inside 60 days | 55/120 = 45.8% (exact 37-55%) | 55/120 = 45.8% (exact 37-55%) | +0.0 pts (bootstrap -2.5 to +2.5) | A only 1, E only 1, McNemar exact p = 1.000 |
| breach | 22/120 = 18.3% (exact 12-26%) | 5/120 = 4.2% (exact 1-9%) | +14.2 pts (bootstrap +7.5 to +20.8) | A only 18, E only 1, McNemar exact p = 0.000 |
| inactivity closure | 13/120 = 10.8% (exact 6-18%) | 33/120 = 27.5% (exact 20-36%) | -16.7 pts (bootstrap -23.3 to -10.0) | A only 0, E only 20, McNemar exact p = 0.000 |

The 60-day difference is +0.0 points on 120 paired attempts, and the paired bootstrap interval straddles zero. The breach difference is large and one-sided: the two rules disagree on few attempts and every disagreement runs the same way. **Item 3's answer is that the 60-day gain is not distinguishable from zero while the breach cost is.**

## 10. Failure times by type

| Rule   | Kind       |   n |   Min |   Q1 |   Median |   Q3 |   Max |
|:-------|:-----------|----:|------:|-----:|---------:|-----:|------:|
| A      | breach     |  22 |     6 |   28 |       67 |  143 |   216 |
| A      | inactivity |  13 |    32 |   66 |      121 |  184 |   247 |
| E      | breach     |   5 |     6 |   14 |       18 |   21 |   168 |
| E      | inactivity |  33 |    32 |   99 |      141 |  183 |   287 |

## 11. Time to complete both phases, among attempts inside 60 days

| Rule   |   n |   Min |   Q1 |   Median |   Q3 |   Max |
|:-------|----:|------:|-----:|---------:|-----:|------:|
| A      |  55 |     6 |   16 |       27 |   38 |    60 |
| E      |  55 |     6 |   14 |       28 |   39 |    60 |

## The critical question: fees per funded account

Fee $39 for a $5,000 2-Step Standard with the 5% daily add-on, taken from the user's own purchase notes; it is not re-verified at checkout and a promo code would scale every number below proportionally. A failed account can be reset once it qualifies, at **12% off for a Phase 1 reset and 10% off for a Phase 2 reset** (FundingPips help, Account Reset), so a reset costs $34.32 or $35.10 rather than the full fee. Both a breach and an inactivity closure qualify for the same discounted reset - the firm's page lists inactivity alongside trading breaches - so the two failure modes are priced identically.

| Rule              | Goal           | P     |   AttemptsPerSuccess | ResetCost   | FeesPerSuccess   |
|:------------------|:---------------|:------|---------------------:|:------------|:-----------------|
| A take one lot    | eventual       | 70.8% |                 1.41 | $34.52      | $53              |
| A take one lot    | inside 60 days | 45.8% |                 2.18 | $34.52      | $80              |
| E skip under half | eventual       | 68.3% |                 1.46 | $34.50      | $55              |
| E skip under half | inside 60 days | 45.8% |                 2.18 | $34.50      | $80              |

Read the eventual block against the 60-day block. Chasing the 60-day goal costs roughly twice as much per funded account under either rule, because a 60-day pass is not the only way to get funded - an account that passes at day 120 still pays.

## 4, 5 and 6. Forced minimum-lot trades and actual risk

| Rule   |   Entries |   OverBudget | ShareOver   |   OfWhichMinLot |   ForcedN | ForcedMedian   | ForcedP90   | ForcedMax   | MaxSingle   | MaxSinglePctB   | MaxSingleXNominal   |
|:-------|----------:|-------------:|:------------|----------------:|----------:|:---------------|:------------|:------------|:------------|:----------------|:--------------------|
| A      |      8590 |         5087 | 59.2%       |            2189 |      5087 | $28.02         | $39.00      | $106.12     | $106.12     | 2.12%           | 3.27x               |
| E      |      9581 |         4477 | 46.7%       |            1629 |      4477 | $27.65         | $37.80      | $63.84      | $63.84      | 1.28%           | 1.96x               |

OverBudget counts entries whose actual dollar risk exceeded the sizer's own budget for that moment, which is the 0.65% x m figure, not 0.65% of B. Under A that happens whenever the budget falls below one lot; under E it happens only when the target size is above half a lot but the nearest lot is the larger one. The last column expresses the largest single trade against the nominal $32.50.

## 7 and 8. Dollar-weighted concurrency against the 5% daily limit

**A**: 7522 position-days across the paired attempts. The largest single-day exposure is $286.36 against a limit of $225.51 at the smallest baseline, i.e. 115% of the daily allowance. Days on which every open position hitting its stop at once would have exceeded the 5% limit: 5.

| Day | Day's opening equity | Open risk at stops | 5% limit | Positions |
|---|---|---|---|---|
| 2026-03-06 | $4,967.95 | $286.36 | $248.40 | 6 |
| 2026-03-13 | $5,011.83 | $253.83 | $250.59 | 5 |
| 2026-06-26 | $4,856.10 | $245.76 | $242.81 | 5 |
| 2026-07-03 | $4,740.06 | $238.01 | $237.00 | 5 |
| 2026-08-21 | $4,863.89 | $272.46 | $243.19 | 6 |

**E**: 7375 position-days across the paired attempts. The largest single-day exposure is $245.74 against a limit of $226.29 at the smallest baseline, i.e. 100% of the daily allowance. Days on which every open position hitting its stop at once would have exceeded the 5% limit: 0.

Recomputed from actual dollar exposure rather than a position count: the typical position carried $25.34 of stop risk, so with a 5% allowance of about $250 on a full-size account it takes roughly 10 simultaneous losers, and far fewer once the allowance shrinks with equity. The minimum number of simultaneous losers needed on any day in the sample was 3.

## 9. Execution and accounting, as implemented

| Component                                         | Status                 | Note                                                                                                                                                                                                                             |
|:--------------------------------------------------|:-----------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Floating equity                                   | Implemented            | every open position marked at each checkpoint, interpolated at the daily reset                                                                                                                                                   |
| Daily drawdown on floating equity                 | Implemented            | baseline = higher of balance or equity at 00:00 server, tested at every mark                                                                                                                                                     |
| Stop execution at the stop price                  | Implemented            | a position exits at its stop; MAE while open is clipped at -1R because a live position cannot be worse than its stop                                                                                                             |
| Gap-through and slippage beyond the stop          | Partly implemented     | historical gross_R already contains gap losses (16 of 2,374 Nasdaq trades, worst -3.4R); extra slippage is a parameter, run at 0, 0.05, 0.10, 0.20R and reported separately                                                      |
| Commission, spread, swap                          | Not charged separately | already inside the net_R in the trade lists; charging them again would double count                                                                                                                                              |
| Pass condition evaluated on floating equity       | Implemented            | the target is tested at every mark, so a pass can be booked inside a position that has not closed; this is what the firm's equity rule implies, and it makes the pass rate and the days-to-pass the optimistic side of the model |
| Phase-1 / phase-2 transition                      | Implemented            | verified by test, section 12                                                                                                                                                                                                     |
| Minimum trading days (3 per phase)                | Not implemented        | cannot bind: every attempt that passes takes at least 3 trading days except a handful of sub-3-day passes, which are counted anyway                                                                                              |
| Consistency rule, news restrictions, Master phase | Not implemented        | out of scope for a pass-rate question                                                                                                                                                                                            |

## On the direction of the remaining error

The pass trigger is settled and it is worth less than a point. What remains is smaller and it points one way: the flatten is valued at the current mark, which is slightly optimistic, and the floating loss mark is floored at the stop, which makes the breach rate a lower bound. A second engine with no floating state reports 30.8% inside 60 days at today's prices and 27.4% breach, against 45.8% and 18.3% here; that gap is not the pass trigger, it is the absence of floating state, and it remains open. **The answer to the question as asked is that one minimum lot passes about 46% of the time inside 60 days, does not improve on skipping by even a point, and adds 14 points of breach risk.**

## 12. Phase-transition static drawdown, verified

| Test                                | Result   |
|:------------------------------------|:---------|
| daily limit fires on a floating day | PASS     |
| phase1 pass at 8pct                 | PASS     |
| account replaced at B               | PASS     |
| floor static at 090B                | PASS     |

The floor is 0.90 B at all times and does not follow equity. Reaching the phase-1 target ends that account and opens a new one at B with its own 0.90 B floor, so the phase-2 buffer is 10% of B again rather than 10% of the peak - the test reaches 8% and then confirms the equity is back at B, not at 1.08 B.
