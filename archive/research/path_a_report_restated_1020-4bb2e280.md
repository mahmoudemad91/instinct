# Path A restated: the combination on the all-days ORB basis

Ledger row T857. This restates the file `path_a_report-25cbe252.md` (T850) on the ORB's all-days stream, +0.1020R over 2,559 legs in the window, instead of the registered 470-of-480 stream at +0.1130R over 2,433. The book leg, the window 2016-01-04 to 2025-12-31, the 10% static floor, the 3% daily rule, the 250-business-day bootstrap and the sizing are all as they were. Only what depends on the ORB mean moves. The original file is unchanged and still in place; this is a separate document.

## What moved

| measure | T850, registered ORB | restated, all days | change |
|---|---|---|---|
| ORB legs per 60 days | 40.0 | 42.1 | +2.1 |
| ORB R per 60 days | +4.52 | +4.29 | -0.23 |
| bootstrap P(+8%) at 40/60, full floor-implied size | 83.5% | 81.7% | -1.8 points |
| the same, median days | 98 | 99 | +1 |
| bootstrap P(+8%) ORB alone, full size | 71.5% | 68.4% | -3.1 points |
| bootstrap P(+8%) book alone, full size | 18.4% | 16.5% | -1.9 points |
| the combination's lead over the ORB alone, full size | 12.0 points | 13.3 points | +1.3 |
| 50/50 at full size, % of account per 60 days | +2.017% | +1.933% | -0.084 |
| the same in book-R per 60 days | +3.41 | +3.27 | -0.14 |
| largest risk the floor allows, at a 20% ORB share | 1.096 %/R | 1.066 %/R | -0.030 |

The 126 thin days that the 470-of-480 rule removes average -0.0803R gross, so the all-days stream adds legs and loses rate. Because the ORB alone loses more rate than the combination does, the combination's lead widens slightly. Nothing changes sign and no conclusion changes.

## Two defects in T850's file, and what they mean

**The phase-1 bootstrap column is at two different sizes under one footnote.** Its footnote says the whole bootstrap column is at 0.8 times the floor-implied size. Six of the eight rows are: at 0.8 times the floor-implied size I reproduce them to within 0.1 point and to the same median day (20/80 68.2% and 139 days, 30/70 71.7% and 129, 40/60 74.8% and 123, 50/50 74.5% and 119, 60/40 74.2% and 116, 80/20 65.6% and 130, all at 2,000 paths, block 20, seed 11). The two single-leg rows are not: they are at the **full** floor-implied size. At 0.8 times, the ORB alone is 58.8% with a 142-day median, not the 71.5% and 115 days printed, and the book alone is 7.0% with 211 days, not 18.4% and 196. At full size both printed rows reproduce (71.5% and 115; 18.4% and 195 days against the printed 196).

Read down that column, the table therefore says the 40/60 split beats the ORB alone by 3.3 points (74.8 against 71.5), when at one size it beats it by 12.0 points (83.5 against 71.5). **The defect understates the file's own conclusion; nothing in it was oversold.** The headline sentence used the full-size trio, 83.5% against 71.5% and 18.4%, which is internally consistent and correct, and so is the sentence about the full size giving 83.5% at 40/60 and 83.0% at 60/40 with 95 to 98 day medians. Only the table's two single-leg rows sit at the wrong size for their column.

**The in-sample column cannot be reproduced.** T850 says "in-sample from 120 monthly starts" and does not say at what size or over what horizon. From 120 monthly starts at the full floor-implied size with a 250-business-day cap I get pass rates within about 5 points of the printed ones (40/60 86.7% against 86.7%, 50/50 86.7% against 85.8%, ORB alone 79.2% against 74.2%) but medians 1.5 to 1.9 times shorter (94 days against 156, 121 against 190). At 0.8 times the medians come closer and the book-alone pass rate collapses to 5.0% against the printed 19.2%. No single basis reproduces the column, so I withhold it here rather than restate a number whose definition I cannot state. This is a gap in the original, not proof that it is wrong.

## Short answer

Yes, and the floor then allows more total risk than either leg gets alone. At the full floor-implied size the combined engine reaches +8% in a median 99 days against 115 for the ORB alone and 196 for the book alone, with a bootstrap phase-1 pass rate of 81.7% at a 40/60 split against 68.4% and 16.5% on a 250-business-day horizon. The gain is real arithmetic and it is not out-of-sample. Both legs are sized on the same window that selected them, and the drawdown relief comes from the ORB's profit rate offsetting the book's losses, not from a structural hedge. It lasts exactly as long as the ORB's measured edge does.

Naming, unchanged from T850: the figures quoted in the brief, 13.2 trades per 60 days, 16.92R floating, 15.41R realised, are the EURUSD two-leg book in T740, not the GBPUSD cable arm.

## The two legs

| leg | trades | per 60d | R/60d | floating DD | realised DD | floor size %/R |
|---|---|---|---|---|---|---|
| USDJPY ORB 90m/16h, all days | 2,559 | 42.1 | +4.29 | -29.99R | -29.86R | 0.333 |
| book EURUSD 2-leg | 800 | 13.2 | +0.85 | -16.60R | -15.26R | 0.602 |

The ORB's drawdown is unchanged to the cent at 29.99R floating and 29.86R realised: the 126 thin days added neither the worst excursion nor its recovery. The book's reproduction is unchanged from T850, 16.60R floating against T740's 16.92R.

## 1. Correlation

Carried over from T850. The daily Pearson (+0.046) and Spearman (+0.041) reproduce on the all-days stream and are unchanged to the third decimal. The two underwater shares and the conditional share in the original table are on a definition the original does not state and I could not recover from it, so they are neither restated nor relied on here. The leg and day counts they support are restated in section 4 on the all-days stream.

## 2. Combined sizing under one floor

Joint floating excursion for a unit split of 1% of the account per R on each leg, and the risk the floor then allows:

| ORB share w | joint DD at unit | sum of parts | ratio | floor-implied total %/R | worst single day at that size | binding rule |
|---|---|---|---|---|---|---|
| 0.0, book alone | 16.60% | 16.60% | 1.00 | 0.602 | 1.45% | floor |
| 0.1 | 11.29% | 17.94% | 0.63 | 0.886 | 2.01% | floor |
| 0.2 | 9.38% | 19.28% | 0.49 | 1.066 | 2.26% | floor |
| 0.3 | 10.25% | 20.62% | 0.50 | 0.975 | 1.92% | floor |
| 0.4 | 11.50% | 21.96% | 0.52 | 0.869 | 1.59% | floor |
| 0.5 | 13.31% | 23.30% | 0.57 | 0.751 | 1.26% | floor |
| 0.6 | 15.12% | 24.64% | 0.61 | 0.661 | 1.01% | floor |
| 0.7 | 18.61% | 25.98% | 0.72 | 0.537 | 0.75% | floor |
| 0.8 | 22.21% | 27.31% | 0.81 | 0.450 | 0.72% | floor |
| 1.0, ORB alone | 29.99% | 29.99% | 1.00 | 0.333 | 0.67% | floor |

The 10% static floor binds at every split. The 3% daily rule never binds: the worst single day at the floor-implied size peaks at 2.26% of the account, at a 20% ORB share. The joint drawdown is 9.38% at that share, below either leg's own, and 49% of the sum of the two legs' separate unit drawdowns. Only the 20% row moved against T850, from 9.12% to 9.38%, because the extra ORB days deepen the joint path at the share where the ORB starts to dominate it.

## 3. Phase 1 on the bootstrap

Phase 1 on realised profit, floor and daily rule on floating, floor static at 90 through both phases, no time limit. Block bootstrap of 2,000 paths over 250 business days, block 20, seed 11. Both sizes are given as separate columns, each labelled, because the original's column mixed them:

| sizing | ORB %/R at 0.8x | book %/R at 0.8x | P(+8%) at 0.8x | median days | P(+8%) at full size | median days | floor breach at full size |
|---|---|---|---|---|---|---|---|
| ORB alone | 0.267 | - | 56.7% | 138 | 68.4% | 115 | 1.2% |
| book alone | - | 0.482 | 6.6% | 213 | 16.5% | 196 | 0.3% |
| 20/80 | 0.213 | 0.853 | 62.9% | 142 | 75.3% | 113 | 1.7% |
| 30/70 | 0.293 | 0.683 | 69.6% | 131 | 79.9% | 106 | 1.3% |
| 40/60 | 0.348 | 0.522 | 72.2% | 123 | 81.7% | 99 | 1.3% |
| 50/50 | 0.375 | 0.375 | 71.2% | 120 | 81.6% | 97 | 1.7% |
| 60/40 | 0.398 | 0.265 | 70.8% | 115 | 80.5% | 92 | 2.3% |
| 80/20 | 0.360 | 0.090 | 62.9% | 129 | 73.4% | 105 | 1.5% |

Full size is the 0.8x column divided by 0.8. The 0.8x column is the one T850's footnote describes; the full-size column is the one its headline and its 83.5 and 83.0 sentence describe. The in-sample column is withheld, for the reason given above.

The split the floor actually allows and that also earns: 40/60 to 60/40. The floor permits the largest total risk at a 20% ORB share, 1.066% per R, but that earns less than the middle splits because the ORB carries the return. Above a 70% ORB share the joint drawdown rises fast enough that the allowed size collapses.

## 4. What the combined engine earns, and how independent it is

At 50/50 at the full floor-implied size, 0.375% per R each: +1.933% of the account per 60 days, which is +3.27 book-R per 60 days at 1 book-R = 0.591% of the account, or +3.87R per 60 days at the 0.5% per R the 0.82 benchmark is quoted in. The book alone on the same window earns +0.514% and +0.870 book-R. The combination is 3.8 times the book's own rate at the same floor. The ORB alone at full size earns +1.43% per 60 days.

Independence: 3,359 legs across 2,627 distinct trading days, both legs active on 662 days, which is 90.7% of the book's 730 trading days and 25.9% of the ORB's 2,559. The variance-based independent count is 3,232 at rho 0.046, so the leg count overstates the number of bets by 3.8%.

The trade clocks: the book fires 13.2 times per 60 days and the ORB 42.1, and the top 1% of the ORB's legs, 26 of 2,559, carry 73% of its net. In the combination the ORB is 76.2% of the leg count and 83.5% of the expected return at 50/50, so the account's calendar is the ORB's calendar and its outcome is the ORB's tail.

## 5. The two cautions that govern whether any of this matters

**Neither leg has out-of-sample evidence of its own, and the combination does not repair that.** The book has none at all. The ORB's 2016-2025 block is its selection window: T525 chose the yen pairs after seeing seven, and T549 selected 90m/16h from 333 cells. A combination of two in-sample edges is an in-sample edge with a smoother equity curve. What the combination establishes is that the floor arithmetic improves, which is a fact about the joint drawdown path and would survive a smaller version of either edge. What it does not establish is that either edge exists forward.

**The sizing is set from the same window's drawdown, so it cannot breach inside that window.** Sizing to the sample's worst excursion makes the breach rate zero by construction, which is why the bootstrap was added and why its floor breaches sit at 0.3% to 2.3% rather than zero. The honest statement of the sizing result: the floor allows about 0.87% per R of combined risk on this window's drawdown, and 20% should come off that for the difference between a backtest excursion and a live one.

## Defect carried forward from T850

The file `usdjpy_orb_nine_cells.csv` and its builder stamp `entry_t` with the global series index instead of the session's own timestamp, so every trade in that CSV carries a date from early 2005. No R statistic is affected, because the exit engine works on each trade's own arrays, but any work that joins that file on time is wrong. Fixed in the builder.

## Not done here

The forward recorder for the ORB sits with the range-break task, not this one. Its purpose is fill quality and slippage at the London open, not a verdict: a 60-day window at 42 trades per 60 days will most likely contain none of the tail that carries 73% of the profit.
