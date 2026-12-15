# Capped book: the price of the compliance fix

**What this is.** A descriptive measurement, run on the corrected engine (`min_days = 3`) against the corrected control. It is not registered, it consumes no declared budget, it does not enter the ledger as a screened result, and nothing here is an improvement claim or a degradation claim. It prices a compliance fix.

**Window and grid.** Validation only, 2020-01-03 to 2024-11-01, 85 starts every 21 days, identical starts across every arm. Position stream cut at 2024-12-31. Holdout not read.

**Two rules, measured separately, never combined into one number.**

- Cap: at most one open position per instrument and direction (primary), and at most one per cell and direction (second arm).
- Cooling-off: no new entry in the same instrument and direction for N minutes after a losing close. Run at 10, 30 and 60 minutes. **On Nasdaq only.** Gold has no intraday path before 2026 in the owned data, so a gold cooling-off is absent rather than approximate, and no gold number is reported for it.

## 1. The book he actually trades: A3 + NDX

| Book | Arm | 60-day | Eventual | Breach | Delta 60-day (pts) | Against / for | Eras | Non-negative |
|---|---|---|---|---|---|---|---|---|
| A3+NDX | control | 35 (41.2%) | 58 | 2 | +0.0 | 0/0 | +0.0, +0.0, +0.0 | 3/3 |
| A3+NDX | cap_instrument | 19 (22.4%) | 57 | 0 | -18.8 | 17/1 | -19.4, -10.3, -28.0 | 0/3 |
| A3+NDX | cap_cell | 19 (22.4%) | 57 | 0 | -18.8 | 17/1 | -19.4, -10.3, -28.0 | 0/3 |
| A3+NDX | cool10 | 35 (41.2%) | 54 | 2 | +0.0 | 1/1 | -3.2, +0.0, +4.0 | 2/3 |
| A3+NDX | cool30 | 35 (41.2%) | 54 | 2 | +0.0 | 1/1 | -3.2, +0.0, +4.0 | 2/3 |
| A3+NDX | cool60 | 35 (41.2%) | 54 | 2 | +0.0 | 1/1 | -3.2, +0.0, +4.0 | 2/3 |

On a two-cell book the per-instrument and per-cell caps are the same rule, so they give the same run: 19 of 85, 22.4%, against 35 and 41.2%. Breach falls from 2 to 0. That is an 18.8-point cost for the compliant configuration, on the book he would actually trade.

## 2. The four-cell book, which is where the ceiling finding lives

| Book | Arm | 60-day | Eventual | Breach | Delta 60-day (pts) | Against / for | Eras | Non-negative |
|---|---|---|---|---|---|---|---|---|
| A2+A3+B1+NDX | control | 35 (41.2%) | 40 | 17 | +0.0 | 0/0 | +0.0, +0.0, +0.0 | 3/3 |
| A2+A3+B1+NDX | cap_instrument | 14 (16.5%) | 51 | 0 | -24.7 | 25/4 | -9.7, -34.5, -32.0 | 0/3 |
| A2+A3+B1+NDX | cap_cell | 26 (30.6%) | 44 | 13 | -10.6 | 15/6 | +0.0, -13.8, -20.0 | 1/3 |
| A2+A3+B1+NDX | cool10 | 36 (42.4%) | 41 | 17 | +1.2 | 0/1 | +0.0, +0.0, +4.0 | 3/3 |
| A2+A3+B1+NDX | cool30 | 35 (41.2%) | 40 | 18 | +0.0 | 1/1 | +0.0, +0.0, +0.0 | 3/3 |
| A2+A3+B1+NDX | cool60 | 35 (41.2%) | 40 | 18 | +0.0 | 1/1 | +0.0, +0.0, +0.0 | 3/3 |

Eras are the three fixed in the S07 registration: 2020-01-03 to 2021-09-30 (31 starts), 2021-10-01 to 2023-05-31 (29), 2023-06-01 to 2024-11-01 (25).

The per-instrument cap costs 24.7 points and removes breach entirely, 17 to 0. The per-cell cap costs 10.6 and leaves 13 breaches, because three gold cells still stack inside one instrument. **The difference between the two arms is the whole point: the Terms point at per instrument, and per instrument is the expensive one.**

## 3. Per-cell books, the cap applied to one cell at a time

| Cell | Control 60-day | Capped 60-day | Delta | Trades removed | Sum of their net_R |
|---|---|---|---|---|---|
| XAUUSD_A2 | 9 (10.6%) | 2 (2.4%) | -8.2 | 8918 | -60.9 |
| XAUUSD_A3 | 15 (17.6%) | 4 (4.7%) | -12.9 | 4606 | +147.0 |
| XAUUSD_B1 | 1 (1.2%) | 0 (0.0%) | -1.2 | 8437 | +209.3 |
| NSXUSD_A3 | 20 (23.5%) | 9 (10.6%) | -12.9 | 1860 | +916.3 |

## 4. What each rule removes, kept separate

| Book | Rule | Trades removed | Sum of their net_R | of which gold | gold net_R | of which Nasdaq | Nasdaq net_R |
|---|---|---|---|---|---|---|---|
| all4 | cap_instrument | 17473 | +1534.9 | 16027 | +643.7 | 1446 | +891.2 |
| all4 | cap_cell | 4687 | +654.8 | 3916 | +166.6 | 771 | +488.3 |
| all4 | cool10 | 14 | +9.8 | 0 | +0.0 | 14 | +9.8 |
| all4 | cool30 | 20 | +10.2 | 0 | +0.0 | 20 | +10.2 |
| all4 | cool60 | 22 | +8.3 | 0 | +0.0 | 22 | +8.3 |
| A3+NSX | cap_instrument | 3336 | +727.3 | 2100 | +43.0 | 1236 | +684.3 |
| A3+NSX | cap_cell | 3336 | +727.3 | 2100 | +43.0 | 1236 | +684.3 |
| A3+NSX | cool10 | 44 | +3.1 | 0 | +0.0 | 44 | +3.1 |
| A3+NSX | cool30 | 54 | +0.7 | 0 | +0.0 | 54 | +0.7 |
| A3+NSX | cool60 | 60 | -5.1 | 0 | +0.0 | 60 | -5.1 |

The cooling-off is almost free. It removes 14 to 22 Nasdaq trades across 85 attempts and their net_R is a small positive number, so it neither helps nor hurts completion. The cap is where all the cost sits, and within the cap the cost is not in the trades removed: the removed gold trades sum to a positive net_R under the per-instrument cap (+643.7) and under the per-cell cap (+166.6). Removing them is not what costs completion.

**The cost is in what the cap prevents from ever being taken.** Under the per-instrument cap the book stops breaching, so attempts run far longer and take 6,647 gold trades against the control's 5,116, while the median completion day moves from 23 to 102. The capped book is not a worse version of the same strategy; it is a different, slower strategy that eventually completes more often (eventual 51 against 40) and cannot do it inside 60 days.

## 5. Reconciliation with the date-level estimate

The estimate to check was 59.2% of gold trades removed at +625.7R per instrument, and 19.9% at +179.3R per cell.

**The R sums reconcile.** My engine gives +643.7R per instrument (3% above the estimate) and +166.6R per cell (7% below it). That is close enough to say the two methods are measuring the same quantity.

**The removal shares do not, and I can say why.** Two different denominators are in play and neither is 9,116. On the control's own path, with the horizon fixed, 3,871 of 5,116 gold trades would be blocked by the per-instrument cap, 75.7%, and 2,143 by the per-cell cap, 41.9%. Inside the capped arm itself, where the book survives longer and sees more signals, the per-instrument cap blocks 16,027 of 22,674 gold signals, 70.7%, and the per-cell cap 3,916 of 11,126, 35.2%. Both of my bases sit above 59.2% and 19.9%, so the estimate's denominator is not the one my engine uses: it appears to be a fixed count of gold trades across the sample rather than signals encountered per attempt, which lowers the share. The R figures, which do not depend on that denominator, agree.

One more check on the ceiling measurement itself. On the control's path I count 5,116 gold trades in this book and window, with the same-direction gold concurrency distribution 0 open 1,245, then 1,310, 1,039, 724, 439, 226, 81, 40, 11 and 1 at nine. That is 75.7% taken with at least one same-direction gold position open, not 84%, and the maximum I see is nine rather than ten. The difference is the denominator again: my count is the trades the control actually took inside 85 attempts, and the 9,116 figure is larger, so it is counting a different set. The conclusion is unaffected, and it is not a small effect either way.

## 6. The framing, in my own words

I agree with it, and the numbers make the case harder than the framing does.

The uncapped book's 41.2% is produced substantially by stacking same-direction gold positions. Remove that stacking and the same strategy on the same data gives 22.4% on his book and 16.5% on the four-cell book. So the completion probability and the prohibited conduct are not two facts about the strategy that can be weighed against each other; the probability is largely a function of the conduct. It is not that the strategy is good and the compliance fix is expensive. It is that the part of the edge that survives the fix is small, and the part that does not survive it was never legitimately available.

That also means the 41.2% should not be carried forward as the book's expected performance. The compliant configuration is 22.4% on his book and 16.5% on the four-cell book, both with breach at or near zero, and both far from the 70% target. The choice in front of him is not whether to pay a price for compliance; it is whether a 22.4% configuration is worth $39, which is a different question and a clearer one.

## 7. Reproducibility

- `cap_run.py` runs every arm on every book; `cap_path.py` computes the counterfactual removal share on the control's own path; `cap_analyze.py` assembles the tables.
- `results/cap_attempts.csv`, `results/cap_skips.pkl`, `results/cap_summary.json`, `results/cap_path.json`.
- Engine: `src/sim.py` with `cap_instrument`, `cap_cell`, `cooldown_min` and `cooldown_scope` config fields, all defaulting to off; the equivalence guard still reproduces the delivered engine on 85 attempts with 0 field mismatches.
