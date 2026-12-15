# Portfolio composition, tail dependence and the gold stop-width regime
### Audit of the four-cell book, 14 December 2026

Measurement on the existing trade files. No cell was re-specified, no parameter tuned, no filter added. Figures that rest on fewer than 30 attempts or fewer than 10 tail events are labelled as such.

## Summary

1. **The lot arithmetic in the earlier runs was wrong and every figure built on it is superseded.** Corrected, at $5,000 the full book is 44.6% pass / 3.3% breach / 108 days per pass on the 5% daily limit, and 38.8% / 19.4% on the 3% daily limit. The 52% and 4.6% figures are withdrawn.
2. **B1 is the cell to cut.** None of the top 20 R values, 11.5% of gross R on 26% of the trades, 14% of its trades sizeable at $5,000, and a minimum position of 1.52% of a $5,000 account. Cutting it takes $5,000 breach from 19.4% to 9.1% (3% daily) and lifts pass by 3 to 6.6 points.
3. **A2 and the Nasdaq are what produce passes**, through throughput and gross R respectively; gold A3 is carried for size, not edge, and its mean R is negative in the wide-stop tercile.
4. **The result does not depend on the tail.** Deleting the top 10 trades of sixteen years costs 3.3 points of pass rate at $5,000 and 4.1 at $10,000; deleting the single best trade costs 0.4 points.
5. **Tails are frequent and stable**: 2.46% of trades clear 5R, 1% clear the 99th percentile, every year, no trend. The tail is a Nasdaq tail.
6. **The edge is not concentrated in wide-stop years, but the breach risk is**: at $5,000 the wide tercile breaches 32.2% of attempts on the 3% daily limit against 3.2% in the narrow one.
7. **The non-executable trades were dragging, not carrying**: they average +0.0089R against +0.1235R for the sizeable ones.
8. **The 2023-2026 gold stop-width expansion is a regime change, not sampling noise**: bootstrap p about 0.0003, and the only monotone four-year window in seventeen years.
9. **Consequence for the plan**: at 2026 stop widths on $5,000 only A3 + Nasdaq can be sized at 0.65%, and that book needs 194 days per pass, not 108.

## 0. Correction: the lot-size arithmetic in the earlier runs was wrong

The simulator behind the 01:12 figures sized positions with `risk_per_unit = price x stop_bp x 1e-4` and treated that as the risk of a 0.01-lot increment for gold, then rounded the increment to two decimals. That allows 1.78 oz positions. **A 0.01 lot of gold is 1 oz, so the true minimum increment is 18.30 dollars and the only positions available are 1 oz, 2 oz, 3 oz.** The Nasdaq line in that engine happened to land on the right minimum (20 index units per 1.00 lot, so 0.01 lot = 0.2 units = 20.95 dollars), so the error is gold-only. Its effect was to let gold positions be tuned 100 times finer than the broker allows, which understated the lot floor and therefore overstated the pass rate.

Corrected sizing, risk per 0.01 lot at today's prices, and the corrected reference figures:

| cell | 2026 median stop | risk per 0.01 lot | % of $5,000 | % of $10,000 |
|---|---|---|---|---|
| A2 | 117.0 bp | $44.69 | 0.89% | 0.45% |
| A3 | 68.8 bp | $26.29 | 0.53% | 0.26% |
| B1 | 199.1 bp | $76.09 | 1.52% | 0.76% |
| NDX | 41.9 bp | $20.93 | 0.42% | 0.21% |

Every figure in this report uses the corrected engine. It reproduces the reference exactly: $5,000 R 0.65 all four, 3% daily, 139 attempts / 38.8% pass / 19.4% breach / 108 days per pass; 5% daily, 121 / 44.6% / 3.3% / 108; $10,000 5% daily, 73 / 53.4% / 0.0%.

**What this does to what the client has already been told.** The figures in the 01:12 update, all at the 3% daily limit (52.3% / 4.6% / 253 days for A3+NSX at $5,000; 51.7% / 4.6% / 129 days for all four) came from the mis-sized engine and are superseded. Corrected, at $5,000 with the 5% daily variant the full book is **44.6% pass, 3.3% breach, 108 days per pass**; with the 3% daily variant it is **38.8% / 19.4%**, which breaks the ten percent breach bar outright. The correction cuts the pass rate and, at 3% daily, breaks the risk constraint. It does not change the direction of any recommendation below, but it changes the numbers the decision rests on.

## 1. Which cells help you pass

"All four minus B1" and "A2 + A3 + NSX" are the same set of trades and produce identical numbers. There are three distinct portfolios here, not four; both labels are shown so the table maps onto how the question was put.

### 1.1 Portfolios, daily limit 5% (the variant chosen for the plan)

**B = $5,000, R = 0.65%**

| portfolio | attempts | pass | breach | stall | median days to pass | calendar days per pass | passes within 60d |
|---|---|---|---|---|---|---|---|
| A3 + NSX | 60 | 50.0% | 0.0% | 48.3% | 74 | 194 | 11/30 (37%) |
| A2 + A3 + NSX | 84 | 47.6% | 2.4% | 48.8% | 50 | 145 | 25/40 (62%) |
| all four | 121 | 44.6% | 3.3% | 51.2% | 28 | 108 | 40/54 (74%) |
| all four minus B1 | 84 | 47.6% | 2.4% | 48.8% | 50 | 145 | 25/40 (62%) |

**B = $10,000, R = 0.65%**

| portfolio | attempts | pass | breach | stall | median days to pass | calendar days per pass | passes within 60d |
|---|---|---|---|---|---|---|---|
| A3 + NSX | 40 | 52.5% | 0.0% | 45.0% | 129 | 277 | 5/21 (24%) |
| A2 + A3 + NSX | 65 | 53.8% | 0.0% | 44.6% | 45 | 166 | 21/35 (60%) |
| all four | 73 | 53.4% | 0.0% | 45.2% | 37 | 149 | 23/39 (59%) |
| all four minus B1 | 65 | 53.8% | 0.0% | 44.6% | 45 | 166 | 21/35 (60%) |

### 1.2 Portfolios, daily limit 3% (the tighter variant, shown because it is where the lot floor bites)

**B = $5,000, R = 0.65%**

| portfolio | attempts | pass | breach | stall | median days to pass | calendar days per pass | passes within 60d |
|---|---|---|---|---|---|---|---|
| A3 + NSX | 61 | 49.2% | 1.6% | 47.5% | 74 | 194 | 11/30 (37%) |
| A2 + A3 + NSX | 88 | 45.5% | 9.1% | 44.3% | 50 | 145 | 24/40 (60%) |
| all four | 139 | 38.8% | 19.4% | 41.0% | 26 | 108 | 41/54 (76%) |
| all four minus B1 | 88 | 45.5% | 9.1% | 44.3% | 50 | 145 | 24/40 (60%) |

**B = $10,000, R = 0.65%**

| portfolio | attempts | pass | breach | stall | median days to pass | calendar days per pass | passes within 60d |
|---|---|---|---|---|---|---|---|
| A3 + NSX | 40 | 52.5% | 0.0% | 45.0% | 129 | 277 | 5/21 (24%) |
| A2 + A3 + NSX | 65 | 53.8% | 1.5% | 43.1% | 51 | 166 | 20/35 (57%) |
| all four | 70 | 51.4% | 2.9% | 44.3% | 42 | 162 | 21/36 (58%) |
| all four minus B1 | 65 | 53.8% | 1.5% | 43.1% | 51 | 166 | 20/35 (57%) |

**Read the two account sizes separately, because they behave differently.**

At **$5,000 with the 5% daily limit** the four-cell book passes least often per attempt (44.6%) but produces a pass every 108 days, against 145 for three cells and 194 for two. The reason is throughput: 718 trades a year against 530 and 333. At 3% daily the same book breaches 19.4% of attempts, because on the wide-stop cells the minimum position is 0.9 to 1.5 percent of the account against a 0.65 percent intent, so three losing trades in one day exhaust the allowance. **The 5% daily variant is not a preference at $5,000; it is what keeps the book inside the ten percent breach bar.**

At **$10,000** the lot floor is half as binding, the daily limit almost never fires (0.0% at 5%, 2.9% at 3%), and the ranking is the ordinary one: all four 53.4% at 149 days per pass, three cells 53.8% at 166, two cells 52.5% at 277.

The 60-day column is the answer to the separate question of speed: at $5,000 the four-cell book puts 74% of its passes inside 60 days, the three-cell 62%, the two-cell 37%. A book without A2 cannot pass quickly, because it trades 530 times a year instead of 718.

### 1.3 Contribution: remove one cell, hold the other three

**B = $5,000, daily 5%.** Baseline all four: 121 attempts, 44.6% pass, 3.3% breach, 108 days per pass.

| removed | remaining | attempts | pass | change | breach | change | days per pass | change |
|---|---|---|---|---|---|---|---|---|
| A2 | A3+B1+NDX | 77 | 46.8% | +2.1 pp | 1.3% | -2.0 pp | 162 | +54 |
| A3 | A2+B1+NDX | 89 | 49.4% | +4.8 pp | 0.0% | -3.3 pp | 132 | +24 |
| B1 | A2+A3+NDX | 84 | 47.6% | +3.0 pp | 2.4% | -0.9 pp | 145 | +38 |
| NDX | A2+A3+B1 | 83 | 38.6% | -6.1 pp | 1.2% | -2.1 pp | 182 | +74 |

**B = $5,000, daily 3%.** Baseline all four: 139 attempts, 38.8% pass, 19.4% breach, 108 days per pass.

| removed | remaining | attempts | pass | change | breach | change | days per pass | change |
|---|---|---|---|---|---|---|---|---|
| A2 | A3+B1+NDX | 82 | 42.7% | +3.8 pp | 11.0% | -8.4 pp | 166 | +58 |
| A3 | A2+B1+NDX | 91 | 46.2% | +7.3 pp | 7.7% | -11.7 pp | 138 | +31 |
| B1 | A2+A3+NDX | 88 | 45.5% | +6.6 pp | 9.1% | -10.3 pp | 145 | +38 |
| NDX | A2+A3+B1 | 93 | 37.6% | -1.2 pp | 10.8% | -8.7 pp | 166 | +58 |

**B = $10,000, daily 5%.** Baseline all four: 73 attempts, 53.4% pass, 0.0% breach, 149 days per pass.

| removed | remaining | attempts | pass | change | breach | change | days per pass | change |
|---|---|---|---|---|---|---|---|---|
| A2 | A3+B1+NDX | 52 | 55.8% | +2.3 pp | 0.0% | +0.0 pp | 201 | +51 |
| A3 | A2+B1+NDX | 51 | 58.8% | +5.4 pp | 0.0% | +0.0 pp | 194 | +45 |
| B1 | A2+A3+NDX | 65 | 53.8% | +0.4 pp | 0.0% | +0.0 pp | 166 | +17 |
| NDX | A2+A3+B1 | 54 | 48.1% | -5.3 pp | 0.0% | +0.0 pp | 224 | +75 |

**B = $10,000, daily 3%.** Baseline all four: 70 attempts, 51.4% pass, 2.9% breach, 162 days per pass.

| removed | remaining | attempts | pass | change | breach | change | days per pass | change |
|---|---|---|---|---|---|---|---|---|
| A2 | A3+B1+NDX | 52 | 53.8% | +2.4 pp | 1.9% | -0.9 pp | 208 | +46 |
| A3 | A2+B1+NDX | 51 | 58.8% | +7.4 pp | 0.0% | -2.9 pp | 194 | +32 |
| B1 | A2+A3+NDX | 65 | 53.8% | +2.4 pp | 1.5% | -1.3 pp | 166 | +5 |
| NDX | A2+A3+B1 | 55 | 47.3% | -4.2 pp | 1.8% | -1.0 pp | 224 | +62 |

**How much of that is signal.** Resampling attempt outcomes gives 90% intervals at $5,000 (3% daily) of 32.4-45.3% for all four, 36.4-54.5% without B1, 37.4-54.9% without A3. The pass-rate gains from dropping a cell (+6.6 for B1, +7.3 for A3) sit at the edge of what this sample can resolve; they are consistent with a real effect and with noise. The breach changes are larger and rest on a mechanism rather than a correlation: 27 breaches in 139 attempts becomes 8 in 88 when B1 goes, and B1 is the cell whose minimum position is 1.52% of a $5,000 account against a 0.65% intent.

The contribution that survives on every account size is **A2's frequency and NDX's gross R**. Removing A2 costs 54-58 days per pass at $5,000 and 46-51 at $10,000 while barely moving the pass rate; removing the Nasdaq costs 58-75 days and, at $5,000, 6 points of pass rate (38.6% vs 44.6%). Neither cell earns its place through the pass rate on its own; they earn it through throughput and through the R they carry.

### 1.4 Each cell's share of the book (2010-2025, 11,490 trades)

| cell | trades | share of trades | gross R | share of gross R | mean net R | win rate | in top-20 R | top-20 R | >5R rate | sizeable at $5,000 |
|---|---|---|---|---|---|---|---|---|---|---|
| A2 | 3,153 | 27.4% | +334.6 | 25.9% | +0.0795 | 34.1% | 5 of 20 | +107.8 | 2.35% | 86% |
| A3 | 2,951 | 25.7% | +178.8 | 13.8% | +0.0334 | 31.8% | 4 of 20 | +79.9 | 2.24% | 86% |
| B1 | 3,012 | 26.2% | +148.7 | 11.5% | +0.0384 | 38.7% | 0 of 20 | +0.0 | 0.23% | 14% |
| NDX | 2,374 | 20.7% | +631.6 | 48.8% | +0.2140 | 27.0% | 11 of 20 | +217.1 | 5.73% | 80% |
| **book** | 11,490 | 100% | +1293.7 | 100% | +0.0847 | 32.8% | 20 | +404.8 | 2.46% | 66% |

### 1.5 Verdict on each cell

**B1 does not earn its place, and on a small account it is actively harmful.** It is 26.2% of the trades for 11.5% of the gross R, it supplies none of the top 20 R values, its mean net R (+0.0384) is half A2's and a sixth of the Nasdaq's, only 14.4% of its trades can be sized at 0.65% on $5,000, and its minimum position at 2026 widths is 1.52% of a $5,000 account. Removing it at $5,000 (3% daily) takes breach from 19.4% to 9.1% and pass from 38.8% to 45.5%; at $10,000 it takes breach from 2.9% to 1.5% and adds 2.4 points of pass. Four statistics, same direction, and a mechanism that explains why.

**A2 earns its place on frequency, not on pass rate.** 27.4% of trades, 25.9% of gross R, 5 of the top 20. Removing it leaves the pass rate flat to slightly better and adds 54-58 days per pass at $5,000, because it is the cell that takes the book from 530 trades a year to 718. It is also the cell whose 2026 stop width (117 bp) makes it un-sizeable on $5,000.

**The Nasdaq A3 earns its place on gross R and on the tail.** 20.7% of the trades, 48.8% of the gross R, 11 of the top 20, mean +0.2140R, 5.73% of trades above 5R, and the finest lot granularity of the four at any account size. Removing it costs 58-75 days per pass and 6 points of pass rate at $5,000. It is the one cell that earns its place on every statistic.

**Gold A3 is the weakest on gross R** (13.8% of gross, mean +0.0334, t = 1.02), and removing it does not lower the pass rate at either size (+4.8 to +7.4 points). It stays because it is the only gold cell that is still sizeable at 0.65% on $5,000 at 2026 widths, and because its removal gain is inside the noise band. It is the cell the book depends on structurally while paying the least.

**The one-line answer to "which cells help you pass":** the Nasdaq and A2 supply the throughput that produces passes; B1 consumes risk without producing them; gold A3 is carried for size, not for edge. The book that survives the size constraint at $5,000 is A3 + Nasdaq, which passes 49-50% per attempt but needs 194 days per pass.

## 2. Tail dependence and the gold volatility regime

### (a) Contribution of the largest trades

Whole sample, 11,490 trades, +973.2R net:

| top k | R contributed | share of total net R |
|---|---|---|
| 1 | +32.5 | 3.3% |
| 5 | +130.2 | 13.4% |
| 10 | +235.2 | 24.2% |
| 20 | +404.8 | 41.6% |
| 50 | +790.3 | 81.2% |

Per year, with the top-k sum as a share of that year's **sum of positive R** - the only denominator that stays meaningful in a losing year (2010 and 2012 are negative net, where a share of net R is uninterpretable).

| year | trades | net R | top1 | top5 | top10 | top20 | top50 | top1 % | top5 % | top10 % | top20 % | top50 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2010 | 538 | -37.7 | +14.8 | +44.8 | +64.8 | +95.0 | +153.4 | 6.4% | 19.3% | 27.9% | 41.0% | 66.1% |
| 2011 | 703 | +34.4 | +14.1 | +54.7 | +81.8 | +123.9 | +218.0 | 3.7% | 14.3% | 21.4% | 32.4% | 57.0% |
| 2012 | 684 | -15.7 | +12.3 | +46.2 | +75.2 | +122.1 | +206.3 | 3.7% | 13.8% | 22.4% | 36.3% | 61.4% |
| 2013 | 627 | +177.0 | +32.5 | +98.0 | +140.5 | +208.1 | +319.1 | 7.2% | 21.6% | 31.0% | 45.9% | 70.4% |
| 2014 | 660 | +62.9 | +21.6 | +66.0 | +105.6 | +162.1 | +258.9 | 5.5% | 16.7% | 26.7% | 41.1% | 65.6% |
| 2015 | 741 | +86.2 | +26.0 | +75.6 | +116.9 | +181.1 | +300.5 | 5.5% | 16.0% | 24.7% | 38.2% | 63.5% |
| 2016 | 746 | +62.9 | +14.9 | +64.1 | +103.7 | +160.3 | +265.5 | 3.4% | 14.8% | 23.9% | 37.0% | 61.3% |
| 2017 | 709 | +20.2 | +13.9 | +46.3 | +80.0 | +128.2 | +224.5 | 3.8% | 12.5% | 21.6% | 34.6% | 60.6% |
| 2018 | 786 | +31.5 | +24.5 | +79.3 | +117.8 | +176.6 | +276.1 | 5.6% | 18.2% | 27.0% | 40.4% | 63.2% |
| 2019 | 784 | +77.4 | +10.5 | +48.8 | +89.7 | +150.4 | +268.8 | 2.2% | 10.0% | 18.5% | 31.0% | 55.4% |
| 2020 | 776 | +49.0 | +16.4 | +65.0 | +113.0 | +181.1 | +299.1 | 3.5% | 13.7% | 23.8% | 38.2% | 63.0% |
| 2021 | 771 | +139.1 | +21.1 | +94.0 | +143.4 | +208.9 | +337.2 | 4.0% | 17.7% | 27.0% | 39.3% | 63.4% |
| 2022 | 793 | +51.1 | +22.8 | +75.0 | +113.1 | +164.6 | +270.5 | 5.0% | 16.4% | 24.7% | 35.9% | 59.0% |
| 2023 | 613 | +51.7 | +21.1 | +66.9 | +101.4 | +155.0 | +253.1 | 6.0% | 19.0% | 28.7% | 43.9% | 71.7% |
| 2024 | 788 | +130.6 | +20.2 | +56.1 | +92.3 | +152.1 | +281.3 | 4.0% | 11.1% | 18.3% | 30.1% | 55.6% |
| 2025 | 771 | +52.7 | +17.5 | +69.8 | +102.9 | +158.1 | +269.5 | 3.9% | 15.6% | 23.0% | 35.3% | 60.2% |

Top-20 trades are 30-46% of positive R in every year with no trend (2010 41.0%, 2019 31.0%, 2023 43.9%, 2025 35.3%). Concentration is a stable property of the book, not a feature of one regime.

**Sensitivity: delete the largest winners outright and re-run the account.**

| dropped | $5,000 (5%) attempts | pass | breach | days/pass | $10,000 (5%) attempts | pass | days/pass |
|---|---|---|---|---|---|---|---|
| top 0 | 121 | 44.6% | 3.3% | 108 | 73 | 53.4% | 149 |
| top 1 | 120 | 44.2% | 3.3% | 110 | 72 | 52.8% | 153 |
| top 3 | 120 | 44.2% | 3.3% | 110 | 69 | 52.2% | 162 |
| top 5 | 118 | 43.2% | 3.4% | 114 | 68 | 51.5% | 166 |
| top 10 | 109 | 41.3% | 3.7% | 129 | 69 | 49.3% | 171 |

**The pass rate does not collapse.** At $5,000 it goes 44.6% -> 44.2% -> 44.2% -> 43.2% -> 41.3% as the top 1, 3, 5 and 10 trades are deleted; at $10,000, 53.4% -> 52.8% -> 52.2% -> 51.5% -> 49.3%. Deleting the single best trade of sixteen years (+32.50R, gold A2, 2013-04-10) costs 0.4 points at $5,000 and 0.6 at $10,000. The book's passes come from the mass of small positives, not from the tail. On the three-cell book the same test gives $5,000 45.5 / 44.3 / 43.8 / 43.2 / 41.7% and $10,000 53.8 / 54.7 / 53.2 / 50.0 / 46.4%.

### (b) Tail-event frequency and its uncertainty

Tail defined on net R. The book's 99th percentile is 7.73R.

| definition | count | rate | 1 in | Wilson 95% CI |
|---|---|---|---|---|
| above 5R | 283 | 2.46% | 41 | 2.20% - 2.76% |
| above p99 (7.73R) | 115 | 1.00% | 100 | 0.83% - 1.20% |

| cell | n | >5R | rate | 95% CI | own p99 | max |
|---|---|---|---|---|---|---|
| A2 | 3,153 | 74 | 2.35% | 1.87-2.94% | 6.86R | +32.50R |
| A3 | 2,951 | 66 | 2.24% | 1.76-2.84% | 6.32R | +24.39R |
| B1 | 3,012 | 7 | 0.23% | 0.11-0.48% | 2.89R | +8.21R |
| NDX | 2,374 | 136 | 5.73% | 4.86-6.74% | 12.23R | +25.97R |

| year | n | >5R | rate | >p99 | max |
|---|---|---|---|---|---|
| 2010 | 538 | 5 | 0.93% | 3 | +14.78R |
| 2011 | 703 | 7 | 1.00% | 5 | +14.14R |
| 2012 | 684 | 12 | 1.75% | 3 | +12.29R |
| 2013 | 627 | 26 | 4.15% | 12 | +32.50R |
| 2014 | 660 | 16 | 2.42% | 8 | +21.63R |
| 2015 | 741 | 23 | 3.10% | 8 | +25.97R |
| 2016 | 746 | 18 | 2.41% | 7 | +14.91R |
| 2017 | 709 | 12 | 1.69% | 4 | +13.90R |
| 2018 | 786 | 18 | 2.29% | 8 | +24.51R |
| 2019 | 784 | 22 | 2.81% | 9 | +10.52R |
| 2020 | 776 | 23 | 2.96% | 13 | +16.41R |
| 2021 | 771 | 26 | 3.37% | 11 | +21.07R |
| 2022 | 793 | 15 | 1.89% | 8 | +22.81R |
| 2023 | 613 | 16 | 2.61% | 5 | +21.14R |
| 2024 | 788 | 26 | 3.30% | 6 | +20.21R |
| 2025 | 771 | 18 | 2.33% | 5 | +17.53R |

A 5R trade arrives every year, 5 to 26 times, with no gap year and no trend. At about 18 a year the Poisson 95% band on an annual count is roughly 11-27, so the year-to-year spread is ordinary count noise. The tail is a Nasdaq tail: 5.73% of Nasdaq trades clear 5R (1 in 17) against 0.23% of B1 (1 in 430).

### (c) Performance across the gold stop-width terciles

Years are split on the median gold stop of all gold trades that year (A2+A3+B1 pooled), so the partition is a property of the metal rather than of one cell. 16 years: 5 / 5 / 6.

- **Tercile 1** (48.2-62.0 bp): 2012, 2017, 2018, 2019, 2023
- **Tercile 2** (64.6-70.9 bp): 2014, 2015, 2021, 2022, 2024
- **Tercile 3** (71.0-86.2 bp): 2010, 2011, 2013, 2016, 2020, 2025

| cell | T1 narrow: n / mean net R | T2 mid: n / mean net R | T3 wide: n / mean net R |
|---|---|---|---|
| A2 | 991 / +0.0270 | 997 / +0.1017 | 1165 / +0.1052 |
| A3 | 885 / +0.0219 | 930 / +0.0871 | 1136 / -0.0015 |
| B1 | 952 / -0.0086 | 935 / +0.0650 | 1125 / +0.0561 |
| NDX | 748 / +0.1698 | 891 / +0.2544 | 735 / +0.2100 |

| B | daily | tercile | attempts | pass | breach | median days | days per pass | mean net R per trade |
|---|---|---|---|---|---|---|---|---|
| $5,000 | 5% | T1 | 31 | 38.7% | 0.0% | 50 | 365 | +0.0461 |
| $5,000 | 5% | T2 | 49 | 49.0% | 2.0% | 24 | 167 | +0.1252 |
| $5,000 | 5% | T3 | 47 | 40.4% | 6.4% | 41 | 306 | +0.0813 |
| $5,000 | 3% | T1 | 31 | 38.7% | 3.2% | 50 | 365 | +0.0461 |
| $5,000 | 3% | T2 | 53 | 43.4% | 13.2% | 20 | 175 | +0.1252 |
| $5,000 | 3% | T3 | 59 | 32.2% | 32.2% | 41 | 306 | +0.0813 |
| $10,000 | 5% | T1 | 16 | 37.5% | 0.0% | 82 | 730 | +0.0461 |
| $10,000 | 5% | T2 | 32 | 59.4% | 0.0% | 36 | 211 | +0.1252 |
| $10,000 | 5% | T3 | 26 | 53.8% | 0.0% | 54 | 416 | +0.0813 |
| $10,000 | 3% | T1 | 16 | 37.5% | 0.0% | 82 | 730 | +0.0461 |
| $10,000 | 3% | T2 | 30 | 56.7% | 3.3% | 37 | 236 | +0.1252 |
| $10,000 | 3% | T3 | 25 | 52.0% | 4.0% | 56 | 447 | +0.0813 |

**The edge is not concentrated in the wide-stop years, but the risk is.** Pass rate across narrow / mid / wide runs 38.7 / 49.0 / 40.4% at $5,000 (5% daily) and 37.5 / 59.4 / 53.8% at $10,000: no monotone relation, and the narrow tercile is the worst, not the best. What does track stop width is breach: at $5,000 with the 3% daily limit the wide tercile breaches **32.2%** of attempts against 3.2% in the narrow one, because a wide stop means a minimum position that is 1 to 1.5 percent of the account. And the narrow tercile is the slowest: 365 days per pass at $5,000 and 730 at $10,000, against 175 and 236 in the mid tercile.

Per cell, the one degradation worth naming: **gold A3's mean net R is +0.0219 in the narrow tercile, +0.0871 in the mid, -0.0015 in the wide.** In wide-stop years A3 stops earning, which matters because A3 is the only gold cell still sizeable on $5,000 at 2026 widths. The Nasdaq is flat-to-improving (+0.170 / +0.254 / +0.210) and carries the book's edge.

Caveat: 16 to 59 attempts per tercile cannot separate 45% from 60%. The pass-rate columns are directionally uninformative; the per-cell mean-R columns rest on 735-1,165 trades each and are the part of this section that carries weight.

### (d) Stop-width distribution by cell and year (basis points of entry price)

**A2**

| year | n | median | mean | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 2010 | 190 | 47.6 | 53.3 | 64.5 | 81.3 | 99.0 |
| 2011 | 206 | 55.3 | 72.0 | 93.1 | 127.9 | 160.8 |
| 2012 | 202 | 41.7 | 48.4 | 58.8 | 80.4 | 89.4 |
| 2013 | 195 | 57.3 | 71.0 | 83.1 | 125.1 | 150.9 |
| 2014 | 195 | 43.0 | 53.6 | 66.2 | 94.2 | 106.5 |
| 2015 | 200 | 46.8 | 53.7 | 67.5 | 84.8 | 102.7 |
| 2016 | 195 | 58.3 | 64.5 | 76.1 | 107.4 | 127.6 |
| 2017 | 199 | 38.8 | 41.7 | 49.8 | 63.7 | 69.8 |
| 2018 | 198 | 39.6 | 42.0 | 49.8 | 62.7 | 66.8 |
| 2019 | 195 | 39.1 | 45.6 | 52.9 | 78.9 | 96.6 |
| 2020 | 194 | 62.8 | 75.2 | 82.8 | 121.9 | 169.6 |
| 2021 | 202 | 49.5 | 54.5 | 65.4 | 79.6 | 96.2 |
| 2022 | 203 | 49.4 | 56.3 | 67.0 | 87.4 | 100.3 |
| 2023 | 197 | 41.4 | 45.4 | 52.4 | 69.2 | 80.3 |
| 2024 | 197 | 51.7 | 58.7 | 68.6 | 96.3 | 113.5 |
| 2025 | 185 | 73.6 | 88.6 | 107.9 | 160.8 | 184.7 |
| 2010-25 | 3,153 | 47.9 | 57.7 | 68.1 | 97.3 | 120.8 |
| 2026 | 164 | 117.0 | 135.9 | 152.6 | 215.4 | 277.1 |

**A3**

| year | n | median | mean | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 2010 | 164 | 59.9 | 64.6 | 74.2 | 97.9 | 120.9 |
| 2011 | 195 | 59.7 | 68.5 | 84.4 | 120.5 | 137.5 |
| 2012 | 185 | 48.7 | 56.7 | 65.6 | 88.5 | 109.0 |
| 2013 | 190 | 64.4 | 72.6 | 85.0 | 124.9 | 140.0 |
| 2014 | 177 | 48.5 | 53.7 | 64.6 | 90.6 | 105.5 |
| 2015 | 180 | 55.0 | 63.1 | 73.9 | 98.5 | 117.0 |
| 2016 | 194 | 48.7 | 58.5 | 68.8 | 97.9 | 121.9 |
| 2017 | 196 | 37.3 | 41.0 | 49.5 | 65.2 | 80.2 |
| 2018 | 194 | 34.7 | 39.1 | 43.4 | 60.4 | 78.3 |
| 2019 | 197 | 35.8 | 42.1 | 50.1 | 65.4 | 82.4 |
| 2020 | 195 | 54.2 | 63.1 | 76.0 | 100.5 | 131.8 |
| 2021 | 186 | 50.0 | 59.1 | 71.8 | 99.9 | 115.4 |
| 2022 | 194 | 51.6 | 59.0 | 69.0 | 89.3 | 102.3 |
| 2023 | 113 | 41.8 | 49.4 | 56.1 | 83.6 | 106.5 |
| 2024 | 193 | 48.7 | 54.8 | 64.0 | 92.0 | 110.7 |
| 2025 | 198 | 51.7 | 58.9 | 69.9 | 97.8 | 119.9 |
| 2010-25 | 2,951 | 48.7 | 56.6 | 67.7 | 95.2 | 116.8 |
| 2026 | 170 | 68.8 | 79.6 | 91.6 | 134.9 | 174.2 |

**B1**

| year | n | median | mean | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 2010 | 183 | 133.2 | 130.4 | 146.7 | 168.0 | 173.4 |
| 2011 | 192 | 126.1 | 155.5 | 181.0 | 261.7 | 296.5 |
| 2012 | 187 | 115.3 | 117.7 | 137.0 | 153.3 | 166.8 |
| 2013 | 181 | 161.2 | 156.9 | 190.4 | 210.8 | 240.5 |
| 2014 | 181 | 107.7 | 112.2 | 120.9 | 151.9 | 165.4 |
| 2015 | 185 | 117.9 | 119.0 | 128.8 | 138.5 | 147.6 |
| 2016 | 193 | 119.4 | 124.4 | 144.7 | 167.8 | 175.1 |
| 2017 | 193 | 84.7 | 86.8 | 93.7 | 99.9 | 103.5 |
| 2018 | 194 | 82.5 | 82.9 | 90.4 | 97.2 | 102.1 |
| 2019 | 190 | 81.7 | 95.5 | 127.8 | 139.9 | 145.3 |
| 2020 | 186 | 132.9 | 150.4 | 163.3 | 233.2 | 292.8 |
| 2021 | 181 | 113.2 | 117.4 | 132.0 | 151.5 | 157.4 |
| 2022 | 196 | 119.5 | 123.1 | 137.5 | 147.2 | 176.6 |
| 2023 | 188 | 106.7 | 107.8 | 128.3 | 142.4 | 148.4 |
| 2024 | 192 | 116.3 | 119.0 | 135.0 | 152.0 | 163.8 |
| 2025 | 190 | 124.8 | 145.9 | 171.2 | 231.0 | 242.2 |
| 2010-25 | 3,012 | 113.7 | 121.4 | 137.6 | 170.1 | 194.9 |
| 2026 | 164 | 199.1 | 230.9 | 249.5 | 376.3 | 429.0 |

**NDX**

| year | n | median | mean | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 2010 | 1 | 27.1 | 27.1 | 27.1 | 27.1 | 27.1 |
| 2011 | 110 | 60.1 | 68.6 | 83.5 | 109.8 | 142.0 |
| 2012 | 110 | 36.3 | 40.8 | 49.3 | 61.2 | 66.4 |
| 2013 | 61 | 36.4 | 39.9 | 46.1 | 69.3 | 77.5 |
| 2014 | 107 | 38.0 | 41.0 | 49.5 | 64.8 | 85.6 |
| 2015 | 176 | 30.7 | 38.3 | 44.8 | 73.2 | 87.5 |
| 2016 | 164 | 28.5 | 37.3 | 47.7 | 69.9 | 84.1 |
| 2017 | 121 | 22.8 | 26.0 | 33.6 | 46.6 | 49.8 |
| 2018 | 200 | 33.4 | 43.5 | 52.7 | 81.5 | 104.7 |
| 2019 | 202 | 29.6 | 37.1 | 49.3 | 64.8 | 83.5 |
| 2020 | 201 | 41.0 | 60.2 | 77.3 | 118.1 | 178.2 |
| 2021 | 202 | 31.1 | 42.5 | 53.2 | 74.9 | 92.2 |
| 2022 | 200 | 68.9 | 84.3 | 94.4 | 145.9 | 185.8 |
| 2023 | 115 | 43.8 | 53.5 | 64.9 | 78.4 | 147.7 |
| 2024 | 206 | 38.1 | 45.7 | 56.1 | 80.7 | 104.0 |
| 2025 | 198 | 36.1 | 47.8 | 60.6 | 91.3 | 131.6 |
| 2010-25 | 2,374 | 37.1 | 47.9 | 58.0 | 87.3 | 118.6 |
| 2026 | 165 | 41.9 | 48.2 | 60.4 | 83.0 | 96.9 |

Two features to read off it. Gold B1's median stop is 1.5 to 3 times every other cell's in every single year, which is what makes it un-sizeable on a small account regardless of regime. And every gold cell's median roughly doubles in 2026 against its 2023-2024 level while the Nasdaq's does not (41.9 bp in 2026 against 36-44 through 2015-2025). The expansion is a gold phenomenon.

### (e) Dollar-executable returns at $5,000

A trade is *executable* if the smallest position the broker allows (0.01 lot) risks no more than the 0.65% target: minimum risk <= $32.50 at $5,000. Gold 0.01 lot = 1 oz at $3,821; Nasdaq 0.01 lot = 0.2 index units at 25,000.

**B = $5,000, target risk $32.50**

| cell | executable | share | median stop | minimum position risk |
|---|---|---|---|---|
| A2 | 2,719 of 3,153 | 86.2% | 47.9 bp | $18.32 |
| A3 | 2,550 of 2,951 | 86.4% | 48.7 bp | $18.62 |
| B1 | 433 of 3,012 | 14.4% | 113.7 bp | $43.45 |
| NDX | 1,899 of 2,374 | 80.0% | 37.1 bp | $18.55 |
| **book** | 7,601 of 11,490 | 66.2% | | |

Mean net R: executable subset **+0.1235** against non-executable **+0.0089**.

Book re-run on the executable subset only (5% daily): 67 attempts, **50.7% pass**, 0.0% breach, 47.8% stall, 171 days per pass. All trades: 44.6% pass, 108 days per pass.

**B = $10,000, target risk $65.00**

| cell | executable | share | median stop | minimum position risk |
|---|---|---|---|---|
| A2 | 3,102 of 3,153 | 98.4% | 47.9 bp | $18.32 |
| A3 | 2,921 of 2,951 | 99.0% | 48.7 bp | $18.62 |
| B1 | 2,710 of 3,012 | 90.0% | 113.7 bp | $43.45 |
| NDX | 2,284 of 2,374 | 96.2% | 37.1 bp | $18.55 |
| **book** | 11,017 of 11,490 | 95.9% | | |

Mean net R: executable subset **+0.0879** against non-executable **+0.0093**.

Book re-run on the executable subset only (5% daily): 78 attempts, **53.8% pass**, 0.0% breach, 44.9% stall, 138 days per pass. All trades: 53.4% pass, 149 days per pass.

**The non-executable trades were not carrying the result; they were the weaker half of it.** At $5,000 the trades that cannot be sized at 0.65% average +0.0089R against +0.1235R for the ones that can. Restricting the book to the executable subset raises pass from 44.6% to 50.7% and takes breach to 0.0%, at 171 days per pass instead of 108. The caveats are real: the selection is on stop width, which correlates with cell and year, so the subset is a different book rather than a filtered version of the same one, and it is selected on outcomes, so part of the higher mean R is selection. What it does establish is the direction: the trades a small account cannot take are the wide-stop trades, and the wide-stop trades are the lower-expectancy ones.

**Why the 2026 breach rate is what it is.** All 8 breaches in the 2026 sequence at $5,000 on the 3% daily limit are daily-limit breaches on days carrying three or four legs, none of them close to the 10% floor. Scaling the 2026 trades back to 2019 stop widths removes every one of them (0.0% breach in 8 attempts); scaling the 2019 trades up to 2026 widths turns 16.7% into 70.3% (37 attempts). The stop-width expansion is the cause and the daily limit is the channel. At the 5% daily limit the same 2026 sequence breaches 0.0% of 13 attempts.

**The forward-looking consequence.** At 2026 stop widths and $3,821 gold, A2 needs 0.89% and B1 1.52% of a $5,000 account just to place the minimum position, so neither can be traded at a 0.65% intent. On $5,000 the tradable book is A3 + Nasdaq. That is the 194-days-per-pass portfolio, not the 108-day one. Running the 2026 trades alone at $5,000 (22 attempts, so a rate with a wide interval) gives 31.8% pass and 40.9% breach with the 3% daily limit, and 12 attempts / 41.7% / 16.7% at $10,000: the forward year is worse than the full-sample average on every metric, which is what a wide-stop regime does to a small account.

### (f) The 2023-2026 stop-width expansion: regime change or sampling variation?

A2 year medians, verified from the files (2023-2025 from `XAUUSD_A2_trailed`, 2026 from `oos2026_trades`): **41.4, 51.7, 73.6, 117.0 bp** on 197, 197, 185, 164 trades. Strictly monotone, ratio 2.82x.

**Test.** Stationary bootstrap (Politis-Romano) of the pooled 2023-2026 A2 trade sequence: geometric block lengths with mean L, circular wrapping, 20,000 replicates, the resampled series cut back into the original four year sizes, year medians recomputed each replicate. Two statistics: (i) all four medians strictly increasing; (ii) monotone **and** the 2026/2023 ratio at least the observed 2.82x. The bootstrap holds the marginal stop distribution fixed across years, which is exactly the null of one stationary distribution and four years of sampling noise.

| block length L | P(four monotone medians) | P(monotone AND ratio >= 2.82) | bootstrap ratio 5 / 50 / 95 / 99th pct |
|---|---|---|---|
| 10 | 4.23% | 0.00% | 0.67 / 1.00 / 1.50 / 1.77 |
| 20 | 4.42% | 0.00% | 0.61 / 1.00 / 1.68 / 2.02 |
| 50 | 5.36% | 0.04% | 0.52 / 1.00 / 1.91 / 2.38 |

**Result: this is a regime change, not sampling variation.** A monotone four-year rise of this size has a bootstrap p-value of roughly 0.0002 to 0.0004, with 0 to 8 occurrences in 20,000 replicates depending on block length. Monotonicity alone is not rare at about 4-5%; what is essentially absent from the null is a 2.8x rise in four years. The realised sample agrees: across the 14 overlapping four-year windows from 2010 to 2026, 2023-2026 is the **only** monotone window, and its ratio of 2.82 is more than double the largest ratio any other window reaches (1.62, 2017-2020).

Supporting evidence that this is a gold-wide shift rather than an A2 quirk:

| year | A2 | A3 | B1 | pooled gold |
|---|---|---|---|---|
| 2020 | 62.8 | 54.2 | 132.9 | 78.7 |
| 2021 | 49.5 | 50.0 | 113.2 | 66.8 |
| 2022 | 49.4 | 51.6 | 119.5 | 68.0 |
| 2023 | 41.4 | 41.8 | 106.7 | 58.2 |
| 2024 | 51.7 | 48.7 | 116.3 | 66.8 |
| 2025 | 73.6 | 51.7 | 124.8 | 85.2 |
| 2026 | 117.0 | 68.8 | 199.1 | 131.1 |

All three gold cells widen together in 2026 (A2 +59%, A3 +33%, B1 +59% against 2025). The pooled gold median rises to 131.1 bp with a bootstrap 90% interval of 122.2-140.6, against 73.6 (68.1-81.2) in 2025: the intervals do not overlap. The Nasdaq's 2026 median stop is 41.9 bp against 36.1 in 2025, a rise but nothing like the gold shift.

**What this settles and what it does not.** It settles that a stationary process would not produce this four-year rise by chance, so a forward sizing plan must not assume 2015-2024 stop widths return. It does not say whether the regime persists into 2027, and it does not identify the cause. The consequence is mechanical: at 117 bp the A2 stop needs 0.89% of a $5,000 account as a minimum position, so a persistent wide regime removes A2 and B1 from a $5,000 account entirely.

Caveats on (f): 2026 is 164 A2 trades over a partial year (6 January to 13 November), so its median carries a bootstrap 90% interval of 109.2-124.8 rather than being a point. The bootstrap preserves the 2023-2026 sequence's own dependence structure and year sizes; changing the block length moves the p-value by far less than the effect size does. And one four-year test on one cell cannot rule out a temporary cause that decays.

## 3. Where the sample cannot support a conclusion

- **Breach rates.** 27 events in 139 attempts at $5,000 (3% daily) is the only one large enough to rank on; at $10,000 there are 2 in 70. Cell-level and tercile-level breach rates rest on 2 to 19 events.
- **Pass-rate differences between portfolios.** 40 to 139 attempts each, standard error 4-8 points, overlapping 90% intervals everywhere. Only days-per-pass differences (30 to 150 days) are large enough to act on.
- **Tercile pass rates.** 16 to 59 attempts each. Directionally uninformative, reported because asked for.
- **2026-only rates.** 12 and 22 attempts. Do not quote these as rates.
- **Per-cell tail rates.** B1's 7 events in 3,012 trades gives a 95% interval of 0.11% to 0.48%, a factor of four. The Nasdaq's 136 in 2,374 is the only per-cell tail rate tight enough to rely on.
- **Intra-trade path.** Every check here is after a close. A trade that dips through the floor and closes back above is a breach live and not a breach here. Nothing in these files fixes that, and it biases every breach figure downward.
- **Fill assumption.** Stops are assumed to fill at the stop. Slippage, gaps and weekend opens all worsen the worst trade beyond the measured -3.464R.
- **Concurrency.** Trades are applied in date order with no limit on how many cells are open at once, so the daily loss check can charge three or four legs to one day. That is the conservative direction for the daily limit and the optimistic direction for the floor.
- **Phase-2 boundary.** Phase 2 is simulated as a fresh account at B with a fresh 10% floor. The alternative reading (floor carried across) is unconfirmed in writing and would make every phase-2 figure optimistic.
- **The skip convention, which now has two different answers depending on the rule.** Under the rule *refuse a trade whose target risk is under half a minimum lot, otherwise round to the nearest 0.01 lot*, a $5,000 account refuses 6,588 of 11,490 trades (57%) and runs 45 attempts at 62.2% pass, 0.0% breach, 35.6% stall, 208 days per pass; at $10,000 it refuses 14% and runs 63 attempts at 60.3% pass, 0.0% breach, 153 days per pass. Under the stricter rule *refuse any trade the minimum position would over-risk*, a $5,000 account refuses 97% of trades and runs 3 attempts in sixteen years. The first rule is the one to quote; the second is what skip-rather-than-over-risk literally implies once rounding is included, and it freezes the account.

## 4. Reproduction

Sequential attempt simulator: attempts chained from the date of the first unused trade, multiplier = (equity - 0.90B)/(0.10B) clamped to [0,1], abandoned when the multiplier falls to 0.10, per-trade target = 0.65% x B x multiplier, position = max(0.01, round(target / risk_per_lot, 2)) lots with risk_per_lot = 100 x price x stop_bp x 1e-4 for gold and 20 x price x stop_bp x 1e-4 for the Nasdaq, prices held at gold 3,821 and NDX 25,000, daily loss limit 5% (3% shown) of the day's opening equity, phase 1 +8% then phase 2 +5% of B, no time cap, all checks after each close.

Sample for every figure except the 2026 rows and (f): 11,490 trades, 2010-01-27 to 2025-12-31. 2026 figures come from `oos2026_trades-bd15a81c.csv` and are labelled wherever used. The engine reproduces the corrected reference figures in section 0 exactly.
