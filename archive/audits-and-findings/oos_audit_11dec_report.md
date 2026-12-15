# OOS and integrity audit, 11 December 2026

Ledger T851, which closes the T067-T070 registration rows, and T852, the audit itself. Ledger 852 rows, ids complete, index in sync.

## 4. The gate, first

**No setup in this programme has genuine out-of-sample proof today.** Not the USDJPY ORB, not the GBPJPY cells, not T770, not T067-T070, not the T850 combination, and not the book. The size of any in-sample number does not move that.

| lead | what chose it | windows already spent | genuine OOS |
|---|---|---|---|
| USDJPY ORB 90m/16h | 7 pairs seen before choosing (T525), then 126 cells (T543), then 333 (T549) | 2005-2015 trained the grid; 2016-2025 was the grid's validation block and is also the block T525 reports | none |
| GBPJPY 90m/16h | same grid, same windows | same | none |
| GBPJPY 60m/16h | same grid, same windows | same | none |
| T770 GBPUSD VWAP 3R | prereg hashed db667f10 before any price read | 2005-2011 dev, 2012-2015 val | 2016-2025 exists and is unspent (T777), and the family is already dead on its own rule |
| T067-T070 carry | prereg hashed bd618d3f, window 1999-07..2026-10 registered before any read | whole registered window, run tonight (T836-T841) | none |
| T850 combination | legs selected on 2016-2025, correlation and sizing estimated on 2016-2025 | 2016-01-04..2025-12-31, exactly the ORB's selection window | none |
| EURUSD book | built and cut on 2016-2025 | 2016-2025 | none, anywhere |

The ORB's t 3.78 on 2016-2025 at live cost clears the best-of-333 bar of 3.4 and does not clear the programme bar of 4.3283. GBPJPY is 2.35 at 90m/16h and 2.18 at 60m/16h, below the family bar in both cells. The strongest object in the book passed a bar set for its own selection width and fails the bar set for the programme.

One unspent block exists in the whole programme: T770's 2016-2025. Spending it would buy a read on a family that already failed its own pre-registered rule, so it is not worth the only clean block.

## 1. Selection contamination

The sentence the record supports: the programme has spent every window it has looked at except one, and that one belongs to a corpse.

Two mechanics matter. First, the yen row existed at T525 an hour before the grid, and T525's own note records that the seven pairs were seen before the pair was chosen; the 333-cell grid then selected the cell. A 2016-2025 t of 3.78 on a cell chosen from 333 with the instrument pre-filtered from 7 is a selection-contaminated statistic, and the honest reading is that it survived the bar, not that it demonstrated an edge. Second, the 2016-2025 block is doing double duty: it was the validation block the grid was screened on and it is the block the cell is reported on. Those cannot both be true of one window.

## 2. Tail and drawdown stress

Floating against realised, the only place the intraday excursion differs from the closed trade:

| object | realised R | floating R | extra | share |
|---|---|---|---|---|
| ORB 2005-2025 | -38.55 | -38.97 | 0.42 | 1.1% |
| ORB 2016-2025 | -29.86 | -29.99 | 0.13 | 0.4% |
| book 2016-2025 | -15.26 | -16.60 | 1.34 | 8.8% |

Tail removal, 2016-2025, R per trade and t:

| drop | R/trade | t |
|---|---|---|
| 0% | +0.1130 | 3.78 |
| 1% | +0.0396 | 1.54 |
| 3% | -0.0470 | -2.04 |
| 5% | -0.1131 | -5.26 |

Missed fills, 2016-2025, dropping the best trades, which is what a fill distribution that misses the largest moves amounts to:

| missed | % of 2,433 | R/trade | t |
|---|---|---|---|
| 0 | 0 | +0.1130 | 3.78 |
| 10 | 0.4% | +0.0751 | 2.75 |
| 20 | 0.8% | +0.0490 | 1.88 |
| 30 | 1.2% | +0.0266 | 1.05 |
| 40 | 1.6% | +0.0070 | 0.29 |
| 50 | 2.1% | -0.0106 | -0.40 |
| 80 | 3.3% | -0.0571 | -2.51 |

Slippage on every trade: 0.5 pip +0.0857R at t 2.87, 1.0 pip +0.0585R at t 1.96, 2.0 pip +0.0041R at t 0.14, 3.0 pip -0.0503R. One pip is 0.0378R at the mean risk of 26.5 pips. Slippage on only the 104 trades that reach 3R: 1 pip +0.1096R at t 3.69, 2 pip +0.1063R, 5 pip +0.0964R at t 3.34.

The reading: this cell does not die on tail slippage, it dies on universal slippage of about 1.5 pips and on missing about 20 of its best trades across ten years. Five pips on the trades that reach 3R costs only 0.0166R. That is the opposite of what the brief's premise expects, and it matters for the recorder: the number to instrument is the fill on every trade, not the fill on the winners.

The engine already charges a gap on 1.7% of trades, 41 of 2,433, mean 0.82 pips, all-trade mean 0.014 pips. The top 1% of trades have a mean gap of 0.00 pips and a mean risk of 14.6 pips against 26.6 on the rest: the biggest winners come off narrow ranges, so they are the most R-sensitive per pip and the least gapped. Those two facts partly cancel, which is why the tail slippage row is benign.

Bootstrap drawdowns, block 20, 2,000 draws, 2016-2025, at the floor-implied sizes:

| object | risk per R | median DD | 5th pct DD | worst |
|---|---|---|---|---|
| ORB alone | 0.333% | -9.45% | -15.18% | -34.21% |
| book alone | 0.602% | -7.16% | -12.97% | -24.62% |
| 50/50 | 0.376% | -9.97% | -15.45% | -29.87% |

This supersedes the T850 sizing and is the most uncomfortable number in the audit: sized off the sample's own worst drawdown, every one of those objects breaches the 10% floor in more than half of resampled histories. Re-sized so the 5th-percentile drawdown is exactly 10%, which is the defensible reading of a static floor:

| split | hist DD | p5 DD | size now | size at p5=10% | pass +8% | median days |
|---|---|---|---|---|---|---|
| 0/100 book | 16.60% | 25.41% | 0.602 | 0.394 | 2.1% | 214 |
| 20/80 | 9.12% | 15.96% | 1.096 | 0.626 | 43.0% | 173 |
| 40/60 | 11.50% | 18.74% | 0.869 | 0.534 | 58.4% | 157 |
| 50/50 | 13.31% | 22.12% | 0.751 | 0.452 | 56.7% | 156 |
| 100/0 ORB | 29.99% | 47.30% | 0.333 | 0.211 | 41.5% | 166 |

At that size the combination earns 1.235% per 60 days against 0.336% for the book alone and 0.953% for the ORB alone. In the ledger's book-rate unit, 1 book-R per 60 days being 0.82%, that is 1.51 book-R per 60 days at 40/60, 1.16 for the ORB alone and 0.41 for the book alone. The combination still wins, by less than T850 said, and its phase-1 pass rate at the honest size is 58.4% with a 157-day median, not the 74.2% T850 quoted at the in-sample size.

## 3. Hygiene

| item | state |
|---|---|
| ledger | 852 rows, ids T001-T852 complete, no duplicate, no gap |
| field layout | 828 rows at ten fields, 24 at the older nine-field layout (T701-T728, T778), not losslessly repairable |
| index | 852 rows, ids identical to the ledger, zero spec_id mismatches |
| T846 schema repair | verified, holds |
| pre-registration files | 24 present |
| sidecars verifying against the ledger | prereg_cand2 db667f10, prereg_four C1 5aace76c, C2 30dac452, C3 7aa2c7e5, C4 24ae5506, prereg_prefomc f95f47f4, prereg_t067_interbank bd618d3f |
| hash defects | T845: T067's implementation hash computed after the run, corrected in T848 and T849. Final t067_carry_interbank.py e02cda08c497aa6f31fa6dd3f57361afcf3a289c87addb3233b2305a9e7c50b9. Nothing else outstanding |
| broken entry_t | the pattern is in sixteen builders. Nothing that produces a result reads those timestamps: every consumer of usdjpy_orb_nine_cells.csv uses only R, cost and risk columns. No R statistic is affected |
| status-field pollution | seven rows grep as pre-registered. T796, T810, T814, T818, T823 are registration rows whose runs are T797, T811, T815, T819, T824. T777 and T794 read "dead as a family on the pre-registered rule". Any count of unrun cells must read status and run rows together |

**Premise correction.** T067-T070 are not unrun. They ran tonight and closed dead under T836-T849: T067 +0.1703% a month at t +2.22 over 285 months, T068 +0.1096 at t +1.73, T069 +0.1663 at t +1.68, T070 +0.1212 at t +1.58, and the spliced registered window +0.1727 at t +2.45. Verdict in T841: 0.338R per 60 days at the floor-implied size against the book's 0.82. T851 closes the four registration rows so a status scan stops listing them.

The only pre-registered cells still unrun are six of the T001-T016 rows: T005, T006, T007, T013, T014, T015, which are AUDCAD, EURCHF and NZDCAD on each of S1 and S2. They are open by instruction, not by omission.

## 4. What has to be hashed before any future test

1. The exact cell: instrument, session clock, range width, entry rule, exit rule, every filter, in a form a script can only implement one way.
2. The family and its cell count, so the bar is fixed before the search, not after it.
3. The window split with the out-of-sample block named, and a statement of which block the selection may touch. One window cannot be both validation and report.
4. The bar in both units: the family-wise t threshold at that cell count, and the economic bar in R per 60 days at the floor-implied size. State n, because a t threshold at n=12 is not the same test as at n=285.
5. The cost model in bp per side per instrument from measured spreads, plus a slippage allowance in pips stated as a number, with the pass clause written so it must survive that allowance.
6. The sizing rule: floor-implied at the 5th-percentile bootstrap drawdown, not at the sample's own worst drawdown.
7. Hashes of the spec and of the code, plus data file checksums, all recorded before the first data read, with the sidecar written and verified. A hash written after the run is not a pre-registration.
8. Pass and fail written as yes or no clauses, so the verdict cannot be re-read later.

## Forward-recording additions for the range-break recorder

1. Entry fill price against the range level, signed, in pips and in R, on every trade. One pip is 0.0378R at the mean risk, and 1.5 pips of universal slippage is what kills the cell.
2. Fills attempted against fills achieved, with a reason for every non-fill: level never reached, order rejected, range already broken at the open, session closed.
3. The gap at the open when the breakout gaps through the level, in pips.
4. Spread at the entry minute and at the exit minute separately, plus commission actually charged. Record both stamps raw, since the spread table is London wall clock and trade timestamps are UTC.
5. Exit fill against the 16:00 London close, signed, in pips.
6. Risk in pips per trade as its own field, so slippage converts to R without a re-derivation later.
7. Whether a swap or roll charge was applied, which should be zero because no position crosses the rollover.
8. Signal, fill and exit timestamps in both UTC and London time.
9. Running floating minimum alongside realised R, so live drawdown can be compared with the 29.99R backtest excursion.

## What would change the gate answer

Not: another re-slice of 2016-2025, a new filter on the same window, or a better sizing of the same spent series. Yes: a hashed spec on the one unspent block, or forward fills recorded on a live account against a stated bar. The forward record is the cheaper of the two and the only one that also answers the slippage question, which is the cell's real exposure.
