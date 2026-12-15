# Capped book at the risk ceiling: 0.65, 0.80 and 1.00 percent

**What this is.** Descriptive, not a slot. No declared budget, not a screened result, no improvement or degradation claim. It answers one question: with the compliance cap in place and breach at zero, how far does raising nominal risk move the 60-day rate toward 70 percent?

**Setup.** Corrected engine at `min_days = 3`, cap at one open position per instrument and direction (the compliant configuration), closed-balance pass trigger, validation window 2020-01-03 to 2024-11-01, 85 starts, holdout sealed. Risk levels 0.65, 0.80 and 1.00 percent of initial balance, the same three on every book.

## 1. The headline: the lever works, and it is worth seven points

| Book | 60-day | Eventual | Breach | Median days | Delta vs 0.65 (against/for) | Eras | Largest single trade (% of daily budget) |
|---|---|---|---|---|---|---|---|
| A3+NDX capped, 0.65% | 19 (22.4%) | 57 (67.1%) | 0 (0.0%) | 96 | n/a | n/a | $58.60 (23.4%) |
| A3+NDX capped, 0.80% | 23 (27.1%) | 49 (57.6%) | 8 (9.4%) | 74 | +4.7 (0/4) | +6.5, +0.0, +8.0 | $66.26 (26.5%) |
| A3+NDX capped, 1.00% | 25 (29.4%) | 46 (54.1%) | 5 (5.9%) | 54 | +7.1 (1/7) | +12.9, +0.0, +8.0 | $99.44 (39.8%) |

On the book he would trade, raising risk from 0.65 to 1.00 percent takes 60-day completion from 22.4 to 29.4 percent, +7.1 points, 7 starts gained against 1 lost, positive in two of three eras. On the four-cell book it is +10.6 points, 16.5 to 27.1.

| Book | 60-day | Eventual | Breach | Median days | Delta vs 0.65 (against/for) | Eras | Largest single trade (% of daily budget) |
|---|---|---|---|---|---|---|---|
| A2+A3+B1+NDX capped, 0.65% | 14 (16.5%) | 51 (60.0%) | 0 (0.0%) | 102 | n/a | n/a | $58.60 (23.4%) |
| A2+A3+B1+NDX capped, 0.80% | 22 (25.9%) | 44 (51.8%) | 3 (3.5%) | 64 | +9.4 (1/9) | +6.5, +13.8, +8.0 | $66.26 (26.5%) |
| A2+A3+B1+NDX capped, 1.00% | 23 (27.1%) | 39 (45.9%) | 6 (7.1%) | 48 | +10.6 (2/11) | +0.0, +20.7, +12.0 | $99.44 (39.8%) |

## 2. What the lever costs: eventual completion falls as risk rises

This is the part that has to travel with the 60-day figure. On his book, eventual completion goes 67.1, then 57.6, then 54.1 percent as risk goes 0.65, 0.80, 1.00. On the four-cell book, 60.0, 51.8, 45.9. The median completion day falls from 96 to 54 on his book, so the book is finishing faster and finishing less often: the same trade-off S05 and S07 showed, in the other direction.

So the honest one-line reading is that the lever buys speed with survival. It moves the 60-day rate by 7.1 points and the eventual rate by minus 13. It closes 7.1 points of a 47.6-point gap to the 70 percent target.

## 3. Where breach sits, and the non-monotonicity

His book: 0.0, 9.4, 5.9 percent at 0.65, 0.80 and 1.00. Four-cell book: 0.0, 3.5 and 7.1. Breach does not rise monotonically, because at the higher level more attempts pass early and stop running, so fewer paths live long enough to hit a limit. That is a real feature of the data and not a measurement artefact, but it means "breach is under 10 percent at 1.00" should not be read as "1.00 is safer than 0.80". The correct statement is that all three levels stay under the 10 percent line on both books, and the gold-only book crosses it at 1.00 (10.6 percent).

## 4. The catch you expected is not the catch that binds, and there is a different one

**Gold expressibility moves the other way.** One minimum gold lot risks more than the budget on 132 of 2,814 gold trades at 0.65 percent (4.7 percent), 49 at 0.80 (1.7 percent) and 9 at 1.00 (0.3 percent). Raising the budget makes gold more expressible, not less: the minimum lot is a floor that forces oversizing at low risk, and the higher budget moves more trades above that floor. Gold's mean lot rises from 0.0226 to 0.0291 across the three levels, +29 percent, and the gold-only book responds strongly, 3.5 to 18.8 percent. **The lever is not Nasdaq-only.** The Nasdaq-only book goes 10.6, 10.6, 27.1, so both cells carry part of the effect.

**The constraint that does bind is the per-trade ceiling, and it binds through lot rounding.** Nearest-lot rounding can put a trade up to half a lot above its budget, and on wide-stop Nasdaq trades half a lot is a lot of dollars. Counting every entry in the four-cell capped book against 1 percent of balance ($50):

| Nominal risk | Entries | Above $50 | Share | Gold / Nasdaq | Largest single trade | As % of balance |
|---|---|---|---|---|---|---|
| 0.65% | 12,103 | 27 | 0.22% | 2 / 25 | $58.60 | 1.17% |
| 0.80% | 9,920 | 56 | 0.56% | 25 / 31 | $66.26 | 1.33% |
| 1.00% | 7,401 | 706 | 9.54% | 404 / 302 | $99.44 | 1.99% |

At a nominal 1.00 percent, 9.5 percent of trades risk more than 1 percent of the account and the worst risks 1.99 percent, because it rounded from just over half a lot to a full one on a Nasdaq stop of 476 basis points. **1.00 percent is therefore not inside the guideline ceiling, it is outside it on nearly a tenth of its trades.** 0.80 percent is nearly clean at 0.56 percent of trades, with a worst case of 1.33 percent. Even 0.65 percent is not perfectly clean: 27 trades, 0.22 percent, worst 1.17 percent.

That matters for the decision more than the 60-day number does. The lever is capped by the per-trade ceiling before it is capped by the daily breach limit, and the ceiling that binds is the one nobody was measuring.

## 5. Nominal risk is not deployed risk

Mean deployed risk per entry in the four-cell capped book at a nominal 1.00 percent: gold A2 $26.90, gold A3 $26.44, gold B1 $32.35, Nasdaq $27.93. All between 0.53 and 0.65 percent of the account, against a nominal 1.00. The floor-aware multiplier is below one for most of the capped book's life, because the capped book spends its time under the starting balance. So raising the nominal target mostly buys headroom that the multiplier then removes, which is why a 54 percent increase in nominal risk produced a 7-point move rather than a 20-point one.

## 6. The answer to the only question he is asking

The compliant configuration at the highest risk that stays inside the guideline is about 29 percent within 60 days on his book, and 27 percent on the four-cell book. The 70 percent target is not reachable by this lever, or by any combination of the levers tested so far: capping the book, changing the sizing rule, adding a capacity reservation, re-phasing the risk, or raising the nominal risk to the ceiling. Every one of them moves a few points, and several move them the wrong way.

## 7. Reproducibility

- `risk_run.py` runs the four books at the three levels; `risk_analyze.py` builds the tables and the per-cell deployed risk.
- `results/risk_attempts.csv`, `results/risk_summary.json`.
- Engine unchanged from the packaged archive: `cap_instrument` plus the `R` config field, `min_days = 3`, equivalence guard still 85 attempts and 0 mismatches.
