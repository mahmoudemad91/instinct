# Path A: can the USDJPY ORB and the book share one 10% floor

Ledger row T850. Common window 2016-01-04 to 2025-12-31, the only window in which the book exists. Every drawdown below is minute-level floating with stops honoured at the level, not closed-trade.

**Short answer: yes, and the floor then allows more total risk than either leg gets alone. The combined engine reaches +8% faster than either: median 150 days against 190 for the ORB alone and 281 for the book alone, with a bootstrap phase-1 pass rate of 83.5% at a 40/60 split against 71.5% and 18.4% on a 250-business-day horizon. The gain is real arithmetic and it is not out-of-sample. Both legs are sized on the same window that selected them, and the drawdown relief comes from the ORB's profit rate offsetting the book's losses, not from a structural hedge. It lasts exactly as long as the ORB's measured edge does.**

Naming: the figures quoted in the brief, 13.2 trades per 60 days, 16.92R floating, 15.41R realised, are the EURUSD two-leg book in T740, not the GBPUSD cable arm. The book that matches those numbers is the one used here; the cable arm was run as a sensitivity.

## The two legs

| leg | trades | per 60d | R/60d | floating DD | realised DD | floor size %/R |
|---|---|---|---|---|---|---|
| USDJPY ORB 90m/16h | 2,433 | 40.0 | +4.52 | -29.99R | -29.86R | 0.333 |
| book EURUSD 2-leg | 800 | 13.2 | +0.853 | -16.60R | -15.26R | 0.602 |

The reproduction of the book's floating excursion is 16.60R against T740's 16.92R, and 15.26R realised against its 15.41R, so the machinery reproduces the known ratio and the floating marks are sound.

## 1. Correlation, and the co-drawdown

| measure | value |
|---|---|
| daily R, Pearson | +0.046 (p 0.019) |
| daily R, Spearman | +0.042 |
| drawdown-path correlation | -0.286 (p 0.0000) |
| days both under water | 75.4% against an independent expectation of 75.6%, ratio 1.00 |
| P(book under water given ORB under water) | 82.4% against a base rate of 82.6% |
| ORB worst drawdown day | 2019-04-30, -29.86R, book at -0.45R |
| book worst drawdown day | 2020-12-07, -13.29R, ORB at -2.81R |

The return correlation is not the test and the brief was right to say so. The test comes out better than the return correlation suggests, not worse: the two drawdown paths are negatively correlated, so when one is deep the other is usually near its own peak. The two worst drawdowns of the sample are five years apart and each leg is nearly flat on the other's worst day. Both legs are under water most of the time anyway, 91.5% and 82.6% of days, so the co-drawdown share is uninformative on its own and the independent expectation is given beside it.

## 2. Combined sizing under one floor

Joint floating excursion for a unit split of 1% of the account per R on each leg, and the risk the floor then allows:

| ORB share w | joint DD at unit | sum of parts | ratio | floor-implied total %/R | worst single day at that size | binding rule |
|---|---|---|---|---|---|---|
| 0.0, book alone | 16.60% | 16.60% | 1.00 | 0.602 | 1.45% | floor |
| 0.1 | 11.29% | 17.94% | 0.63 | 0.886 | 2.01% | floor |
| 0.2 | 9.12% | 19.27% | 0.47 | 1.096 | 2.34% | floor |
| 0.3 | 10.25% | 20.61% | 0.50 | 0.975 | 1.95% | floor |
| 0.4 | 11.50% | 21.96% | 0.52 | 0.869 | 1.62% | floor |
| 0.5 | 13.31% | 23.30% | 0.57 | 0.751 | 1.30% | floor |
| 0.6 | 15.12% | 24.63% | 0.61 | 0.661 | 1.05% | floor |
| 0.8 | 22.21% | 27.32% | 0.81 | 0.450 | 0.59% | floor |
| 1.0, ORB alone | 29.99% | 29.99% | 1.00 | 0.333 | 0.50% | floor |

The 10% static floor binds at every split. The 3% daily rule never binds: the worst single day at the floor-implied size peaks at 2.34% of the account. The joint drawdown is 9.12% at a 20% ORB share, less than either leg's own, and 47% of the sum of the two legs' separate unit drawdowns.

Phase 1 on realised profit, floor and daily rule on floating, floor static at 90 through both phases, no time limit. In-sample from 120 monthly starts, and a block bootstrap of 2,000 paths over 250 business days:

| sizing | ORB %/R | book %/R | in-sample P(+8%) | in-sample median days | full 2-phase pass | bootstrap P(+8%) | bootstrap median days |
|---|---|---|---|---|---|---|---|
| ORB alone | 0.333 | - | 74.2% | 190 | 36.7% | 71.5% | 115 |
| book alone | - | 0.602 | 19.2% | 281 | 0.8% | 18.4% | 196 |
| 20/80 | 0.219 | 0.877 | 79.2% | 182 | 44.2% | 68.2% | 139 |
| 30/70 | 0.293 | 0.683 | 82.5% | 173 | 53.3% | 71.7% | 129 |
| 40/60 | 0.348 | 0.522 | 86.7% | 156 | 54.2% | 74.8% | 123 |
| 50/50 | 0.376 | 0.376 | 85.8% | 158 | 54.2% | 74.5% | 119 |
| 60/40 | 0.397 | 0.265 | 85.0% | 150 | 60.0% | 74.2% | 116 |
| 80/20 | 0.360 | 0.090 | 79.2% | 190 | 43.3% | 65.6% | 130 |

The bootstrap above is at 0.8 times the floor-implied size, so it carries a 20% cushion; at the full size the bootstrap phase-1 rates are 83.5% at 40/60 and 83.0% at 60/40, with 95 to 98 day medians. Bootstrap floor-breach rates are 0.6% to 1.7% at the floor-implied size, and the daily rule never fires.

The split the floor actually allows and that also earns: 40/60 to 60/40. The floor permits the largest total risk at a 20% ORB share, 1.096% per R, but that earns less than the middle splits because the ORB carries the return. Above a 70% ORB share the joint drawdown rises fast enough that the allowed size collapses.

## 3. Floating against realised, and a correction

The book's floating excursion is 8.8% deeper than its realised one, 16.60R against 15.26R, which matches the 9.8% previously quoted. The ORB's is not: -29.99R floating against -29.86R realised, 0.4% deeper, not 10%. The reason is structural. The book carries up to four legs open at once, so its floating extra is multi-leg overlap, which is what T740 found, 1.51R of the 16.92R. The ORB holds one position a session with a stop at the opposite range extreme, and its drawdown is a run of -1R stops rather than a set of open positions, so there is almost nothing for floating to add. Applying the 10% assumption to the ORB would have overstated its excursion by about 3R and understated the size the floor allows by about 9%.

## 4. What the combined engine earns, and how independent it is

At 50/50 at the floor-implied size, 0.376% per R each: +2.017% of the account per 60 days, which is +3.41 book-R per 60 days at 1 book-R = 0.591% of the account, or +4.03R per 60 days at the 0.5% per R the 0.82 benchmark is quoted in. The book alone on the same window earns +0.514% and +0.869 book-R. The combination is 3.9 times the book's own rate at the same floor.

Independence: 3,233 legs across 2,535 distinct trading days, both legs active on 628 days, which is 86.0% of the book's 730 trading days and 25.8% of the ORB's 2,433. The variance-based independent count is 3,091 at rho 0.046, so the leg count barely overstates the number of bets.

The trade clocks: the book fires 13.2 times per 60 days and the ORB 40.0, and 74% of the ORB's profit sits in the top 1% of its trades, which at 40 trades per 60 days is one trade every five months. In the combination the ORB is 75% of the leg count, 2,433 of 3,233 legs, and 84% of the expected return at 50/50, so the account's calendar is the ORB's calendar and its outcome is the ORB's tail.

## 5. The two cautions that govern whether any of this matters

**Neither leg has out-of-sample evidence of its own, and the combination does not repair that.** The book has none at all. The ORB's 2016-2025 block is its selection window: T525 chose the yen pairs after seeing seven, and T549 selected 90m/16h from 333 cells. A combination of two in-sample edges is an in-sample edge with a smoother equity curve. What the combination establishes is that the floor arithmetic improves, which is a fact about the joint drawdown path and would survive a smaller version of either edge. What it does not establish is that either edge exists forward.

**The sizing is set from the same window's drawdown, so it cannot breach inside that window.** Sizing to the sample's worst excursion makes the breach rate zero by construction, which is why the bootstrap was added and why its floor breaches sit at 0.6% to 1.7% rather than zero. The honest statement of the sizing result: the floor allows about 0.87% per R of combined risk on this window's drawdown, and 20% should come off that for the difference between a backtest excursion and a live one.

## Defect found while building this

The file `usdjpy_orb_nine_cells.csv` and its builder stamp `entry_t` with the global series index instead of the session's own timestamp, so every trade in that CSV carries a date from early 2005. No R statistic is affected, because the exit engine works on each trade's own arrays, but any work that joins that file on time is wrong. Fixed in the builder. It is the kind of thing that would have quietly corrupted a minute-level study.

## Not done here

The forward recorder for the ORB sits with the range-break task, not this one, and has been handed to it separately. Its purpose is fill quality and slippage at the London open, not a verdict: a 60-day window at 40 trades per 60 days will most likely contain none of the tail that carries 74% of the profit.
