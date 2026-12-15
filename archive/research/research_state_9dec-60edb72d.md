# Research state, 9 December 2026 (written 19:30 Cairo)

Requested at Telegram 85868092. One document, read end to end.

## How to read this

- Sources read for this version: the trial ledger (747 rows, T001 to T747), METHOD_NOTES, the leg provenance note (T747), the audit pack (audit_9dec_full, books, cells, ledger T497 to T720) and tonight's loop reports. **I did not re-run any test.** "Reproduced" means the research agent reports reproducing it, with its ledger row. Where I inferred something that no row states, it is marked **(inferred)**.
- The ledger is append-only. Corrections are new rows, and the withdrawal flag rows T576 to T599 point at the original row above them. A test with no findable verdict is listed as unresolved, not inferred.
- Where a number is conditional or a lower bound, the same line says so.
- Nothing here is a recommendation to buy or not to buy. Nothing is funded, nothing is live, no money has moved, no order has been placed.

---

## 1. Where the book stands after tonight (corrected numbers only)

> **Limitations that apply to everything in this section.**
> 0. **The two-leg book has no out-of-sample evidence at all.** It rests entirely on 2016-2025, the decade it was designed on. The older-decade tests (1.6, 2.1) are the DAILY six-pair-style fade, a different construction (one position at a time on daily bars; the intraday book enters every breakout day and can hold four legs at once). They say nothing directly about the two-leg book.
> 1. 2016-2025 is the design decade. Nothing in it is out of sample.
> 2. Pre-2005 spreads are unknown. Older windows use the 2023 spread table.
> 3. Floating equity is marked on mid prices; spread and swap are not charged to open legs.
> 4. 37% of start dates are censored (the data ended before they reached +8%). They are neither failures nor successes.
> 5. The daily rule's day boundary is modelled as EET (broker server day). The firm's own boundary has not been confirmed.
>
> Provenance of the 802 legs is settled: 515 fade legs and 287 reclaim legs, both generated from M1 signals by build_intraday_trades.py, and all 802 re-derive exactly (T747, leg_provenance_note). An earlier alarm in this document that the reclaim leg was not rebuilt was my error (see 3.19). One example of a check that fails for the wrong reason: a 2015-2020 slice test mismatched about a third of legs, but the full range reproduced everything (T747).

### 1.1 The book

| item | value | note |
|---|---|---|
| Book | EURUSD only, two legs (fade plus reclaim) | |
| Trades | 802 | 2016-2025 |
| Total | +49.6R | in-sample decade; mid-priced, 2023 spread table |
| Rate | 4.79R a year | |
| Sharpe | 0.77 | as recorded; I did not see it recomputed tonight |
| Frequency | 13.2 trades per 60 days | 802 legs in 3,640 days, full span (Main, from the loop). Split 8.50 fade and 4.73 reclaim. Matches audit_9dec_books.csv. Earlier 13.4 (T699, T715) is superseded (3.13). The three-leg figure (15.3 or 15.1) is pending recomputation, see below |

Provenance and reproduction. The 802 legs are 515 fade legs (+27.36R, about 8.5 trades per 60 days) and 287 reclaim legs (+22.25R, about 4.7 per 60 days), per audit_9dec_books.csv. Re-running build_intraday_trades.py against the original inputs matched all 802 stored legs (T747). The floating-path work (T740) mapped 800 of 802 legs to minute data and reproduced the stored -15.41R realised excursion exactly. The 236-trade, 1414 of 1414 match (T729) was the **daily six-pair fade book** used in the reproduction gate (EURUSD slice 236), not a subset of the 802.

Two properties of the legs that matter when reading any reclaim number:

- **The reclaim leg is short-only** (METHOD_NOTES 24; T628: 678 of 678 pooled rows are upside sweeps of the prior 08:00-16:00 London high that close back inside). Downside sweeps at the same depth were 562 trades at +0.0102R and were never in the pool. So the reclaim edge is a short-side asymmetry on EURUSD, and every reclaim figure in T622, T625, T627 and T628 is a short-side number.
- The 515-leg intraday fade and the daily fade are different constructions (T747). See 1.6 for what that means for the window tests.

### 1.2 Start-date table at 0.50% risk per R (floating path, minute level)

2548 overlapping start dates (the windows overlap, so they are not 2548 independent samples; that remark is mine, not the ledger's). Phase 1 only: target +8% read on closed profit, floor -10% and the daily rule read on floating equity. Phase 2 is not simulated.

| item | value | conditional or bound |
|---|---|---|
| Starts reaching +8% | 63.4% | inside the data only |
| Median days to target | 792 | **median among starts that reached, biased short.** The 36.6% not yet reached are not in it. (Older record said 794, the daily-realised rebuild 793, the floating path 792; same row, one day of granularity.) |
| Starts censored (data ended first) | 36.6% (932 starts) | not failures, not successes |
| Censored starts in profit | 931 of 932 | median +7.04R, worst -0.09R |
| Starts hitting the floor | 0.0% | |
| Starts failing the daily rule | 0.0% | |

### 1.3 Cushion and drawdown

| item | value | conditional or bound |
|---|---|---|
| Realised-equity excursion | -15.41R | reproduced from the stored daily series |
| Floating excursion, minute path | **-16.92R** | marked on **mid** prices; spread and swap not charged to open legs; live is about 0.03R worse with four legs open (research agent's estimate) |
| Cushion at 0.50% | **1.54 points** (8.46% of equity under the 10% floor) | same mid-price, no-spread, no-swap caveat; this is a ceiling on the live cushion |
| Extra over realised | -1.51R | all of it multi-leg overlap (up to 4 legs open at once) |
| Overshoot past stops | 0.00R | 1 of 800 legs went past -1.05R (to -1.17R); none past -1.5R |
| Floor exactly touched at | **0.591% per R** | |
| Coverage | 800 of 802 legs on minute data | the 2 unmapped are 9-minute reclaim trades on 2023-06-16 and 2023-06-22 whose entry and exit fall inside one minute bucket |

### 1.4 Start-date table across sizes (T742), both bases

Column A is the original daily-realised table, kept as control. Column C is the minute-floating answer. Rows at 0.50% and below do not move.

| risk per R | A reach | A floor | C reach | C open | C floor | median days to target (C) |
|---|---|---|---|---|---|---|
| 0.30% | 26.8% | 0.0% | 26.8% | 73.2% | 0.0% | 2045 |
| 0.40% | 49.0% | 0.0% | 50.1% | 49.9% | 0.0% | 972 |
| 0.50% | 63.4% | 0.0% | 63.4% | 36.6% | 0.0% | 792 |
| 0.65% | 72.8% | 0.2% | 71.0% | 26.4% | 2.6% | 601 |
| 0.75% | 68.6% | 5.6% | 68.1% | 25.8% | 6.2% | 524 |
| 0.80% | 69.4% | 6.0% | 68.5% | 24.6% | 6.9% | 452 |
| 1.00% | 72.3% | 9.4% | 69.0% | 17.5% | 13.5% | 308 |
| 1.25% | 70.9% | 21.2% | 67.2% | 5.9% | 26.9% | 196 |

All medians are conditional on reaching the target and biased short. The 0.40% gain of one point of reach comes from the finer clock catching targets touched and given back inside a day, not from floating drawdown. The A column at 0.65% shows 0.2% floor, which the earlier table rounded to 0%.

### 1.5 Daily rule

- Worst floating day: **3.76R on 27 July 2020**, four legs open.
- At 0.50% that is **1.62% of that day's opening baseline** against a 3% allowance, **54% used**. The rule does not bind at 0.50%.
- **Operative basis:** the firm's clause is a percentage of that day's opening baseline, the higher of balance or equity (per Main's confirmation from the firm's wording; I did not read the clause myself). So 1.62% against 3% and **54% used** is the operative test. The same 3.76R is 1.88% of the nominal starting balance (63% of the allowance), which matters only for a start that began on that same day. The gap between the two means that path was already above its start on that day. Both are under the allowance.
- The firm's clause as quoted in T745: "Daily Loss Limit 3% or 5% of the higher value between the opening balance or opening equity for that day ... including floating losses from open trades." The ledger text for 27 July 2020 says the opening baseline that day was 32.21R above the book start, which fits the 16% gap between the two percentages. The day boundary (EET) is modelled, not confirmed.
- The daily-rule failure count is a lower bound wherever it came from an exit-day realised series. The 0.0% at 0.50% is from the floating path.
- Above 0.50% the rule does bind (3% limit, share of starts failing): 0.0% up to 0.75%, 13.2% at 0.80%, 18.3% at 1.00%, 50.0% at 1.25%. Against a 5% limit nothing in the table breaches.

### 1.6 The DAILY fade across three windows (T745, T746), registered rules. Not the two-leg book

**This is the daily fade, a different construction from the two-leg book (confirmed by the loop via Main, T747).** Same chain as the pre-2005 test: HistData 1-minute, New York stamp to UTC to EET server day, 600-bar day filter, ATR14, fade L10, 1R target, 5-day hold, 20% spike filter, cost 2 spreads plus 0.6 pip. Falsified if the 1x uncut mean is below minus two clustered SE.

| window | n | mean (R) | clustered SE | t | line (-2 SE) | verdict |
|---|---|---|---|---|---|---|
| 2000-2004 | 96 | -0.0621 | 0.0729 | -0.85 | -0.1459 | not falsified |
| 2005-2015 | 263 | -0.0281 | 0.0412 | -0.68 | -0.0823 | not falsified |
| 2016-2025 | 235 | **+0.0850** | 0.0449 | +1.89 | -0.0898 | not falsified |

Breakeven cost multiplier (descriptive, no label): 2000-2004 none exists (gross -0.0520 before cost 0.0101); 2005-2015 none exists (gross -0.0185, cost 0.0096); 2016-2025 6.81x (gross +0.0996, cost 0.0146).

What it says, **about the daily fade only**: it is not falsified in any window and it loses gross in both older ones. The only window that pays is 2016-2025, and its t of +1.89 is under 2. "Not falsified" is a label for sitting above the line, not a pass. **It says nothing about whether the two-leg intraday book holds outside 2016-2025, which has never been tested and cannot be measured with the data on hand (T734).** The older windows are underpowered: 2000-2004 has 96 trades.

Caveats: the pre-2005 costs use the 2023 spread table, which flatters older windows (spreads were wider then). A negative result is therefore not rescued by that, and a positive one would not have been proof.

---

## 2. Every test run and its verdict

Marks: **dead** (failed its gate), **descriptive** (reported, no verdict carried), **live** (still standing or running), **struck** (withdrawn, see section 3), **open** (not concluded).

### 2.1 EURUSD funding book and its checks

| test (ledger) | what was done | result | mark |
|---|---|---|---|
| Fade reproduction (T729) | rebuilt the daily six-pair fade book from HistData minutes, 2016-2025 | 1414 of 1414 trades match to 1e-9 (EURUSD slice 236) | live |
| Leg provenance (T747) | re-ran build_intraday_trades.py on the original inputs | all 802 stored legs re-derive (515 fade, 287 reclaim) | live |
| Day-boundary sensitivity (T730) | EET day vs New York day, six-pair, 2016-2025 | pooled shift 0.005R a trade, 0.19 SE; two pairs change sign (GBPUSD moves more than its own edge) | descriptive |
| Pre-2005 falsification, Book A, daily six-pair fade (T731) | six pairs, EET day, 2000-2004, 480 trades | mean -0.0534, clustered SE 0.0301, line -0.0602, t -1.77. **Not falsified** (label, not a pass). Gross -0.0331R, -4.64 pips against a 4.44 pip round turn. 2003 alone -18.4R; two of five years positive | not falsified; edge absent before cost |
| Pre-2005 unlabeled numbers | tail cut -0.0644, 2x cost -0.0737, 3x -0.0940, breakeven none | registered as numbers with no label | descriptive |
| Day-convention correction (T732) | agent had said pre-2005 could only be built on the NY day; wrong | both conventions buildable; EET one counts | correction |
| Book B (T733) | three full pairs, 2000-2004 | -0.0956, SE 0.0416, line -0.0832, t -2.30, below its line | **descriptive only**: not the registered book, a second look at a panel where the registered look did not cross; leans on EURJPY (+0.1318, the only positive pair) |
| History comparison (T733) | pooled six-pair, clustered pair-month | 2000-2004 -0.0534 (t -1.77), 2005-2015 -0.0112 (t -0.66), 2016-2025 +0.0224 (t +1.24); 2016-2025 minus 2000-2004 +0.0758, t +2.16; minus 2005-2015 +0.0337, t +1.35 | descriptive; three windows cannot tell a trend from three draws; the 2.16 is early panel vs late panel |
| Cushion check across windows (T733, T734) | fade leg only, realised equity | excursions at 0.50%: 2000-2004 -9.29R, 2005-2015 -13.55R, 2016-2025 -6.86R. Two-leg book exists only for 2016-2025 | descriptive, realised basis only (floating not measured for fade-only windows); the 2.29-point line in these rows is struck |
| Start-date table rebuild (T736, T737) | two-leg book, 2548 starts | recorded table reproduced to within one day at every level; the 21% / 2253-day figure was a script defect, fixed | live (see 1.4) |
| Minute-level floating rebuild (T740) | 800 of 802 legs | -16.92R, cushion 1.54 | live |
| Start-date table on floating path (T742), worst floating day (T743) | see 1.4, 1.5 | 0.50% row unchanged; higher rows worse | live |
| Concurrency cap (T744) | half size on any leg opened while another is open | see 2.4 below | descriptive, not in the funding case |
| Daily fade, EURUSD-only, three windows (T745, T746) | see 1.6 | daily fade only: all three not falsified. Not a test of the two-leg book | live (as a label, daily fade only) |

### 2.2 Search for other edges

| test | result | mark |
|---|---|---|
| **Rank test** (T722, T723) | 12-pair cross-sectional rank, panel 2007-04-13 to 2025-12-31, four cells. Training mean negative in three of four cells (-0.017, -0.016, -0.127) and +0.007 for the fourth, which fails the tail cut (-4.0R). Fails the both-halves rule in all four. Held-out half is not noise: beats a random-selection null (200 replications) above the 95th percentile in all four cells (held-out means +0.103, +0.108, +0.191, +0.255). The edge is in 2016-2025 only, the same decade dependence as the book. Admitting it would be a second bet on the same assumption | **dead** on the gate; no re-parameterisation |
| **Multi-frame form (a)**, same fade on 1H, 4H and 1D bars (T724) | gross edge flat at about 0.013 to 0.046R across a 24-fold change in bar size while cost falls from 0.052R to 0.008R. 1H and 4H net negative. Daily cells positive held out (mean +0.095, +0.077) and negative in training | **dead** for 1H and 4H (cost 3 to 6 times the edge); the daily result is the book's own decade dependence again, descriptive |
| **Multi-frame form (b)**, daily 200-SMA direction with hourly entry (T725) | 24-hour exit: mean -0.0452, **median -1.0212**, 40.0% win, train +0.0119, held-out -0.0990. 16:00 exit: mean -0.0785. A stop-out machine | **dead** in both halves, both exits |
| Nearest earlier rows (as the agent reported them) | T636 EURUSD fade entered at each hour 00-11 London: edge is hour invariant, a finer entry adds cost not edge. T548 first against last 30/60/120 minutes, six index and gold instruments: dead, 108 cells. T526 the cable prior_R gate does not transfer off cable: dead | dead |
| **Mean reversion on all pairs** (T521, T572, T721) | T521: 8 FX majors plus gold and four indices, fade a 1.0 ATR14 move, hold 3 days: gross +0.0010 ATR against cost 0.0119, train t -0.51, validation t -0.48. T572: 29 pairs, 12 cells, none distinguishable from zero. T721 recorded the scope check and that nothing was re-run | **dead on the gross effect**, not on cost. Untested: the 24 non-FX instruments (blocked: needs measured spread data the gate requires); a 12-pair cross-sectional rank reversion, weekly and monthly (offered by the agent as a thin shot, not run; T705 tested a two-leg version on six majors and it died) |
| Mean reversion on indices (T538, other project) | 2-period RSI below 10 at the cash close on NDX100 and SPX500, validation 2017-2025, n 424, +87.0bp net, t 8.31. Recorded in the ledger. **I did not see this reproduced tonight.** It is an index effect under a different objective and broker, not part of the FX book | live, other project, unreproduced here |
| **Multi-instrument work** | the fade transfers to four of six pairs positive at the traded cell (EURUSD +0.0888 (see 3.8), GBPUSD +0.0542, AUDUSD +0.0187, USDJPY -0.0003, EURJPY -0.0061, USDCAD -0.0231), and only EURUSD is more than 2 SE from zero. Six-pair book floor-normalises to 0.83% a year against 2.95% for EURUSD alone. Weighting does not rescue it: equal risk 0.85%, inverse vol 0.87%, equal risk contribution 0.81%, positive-mean pairs only 2.25%, EURUSD alone 2.95%. Pairwise correlation 0.02 to 0.15, so it is a thin-edge failure, not diversification | **dead** for widening the fade; the agent first said "five of six positive", which was the sign count at another cell, struck (3.9) |
| Six-pair fade in the older windows | breaches the 10% floor at 0.50% in 2005-2015 (-54.60R) and 2000-2004 (-30.56R) in the realised-basis table | descriptive, the same widening failure |
| **Clock-family search** (EURUSD constructions firing on different days from the fade and reclaim) | the one that cleared the gate fired about 1.9 times per 60 days. 15.3 minus the old 13.4 is 1.9, which appears to be the overnight gap leg G1 (inferred). On the corrected 13.2 the difference is no longer 1.9, so that arithmetic is not reliable; the three-leg count is pending recomputation. Four of the last five attempts failed the gate outright. The square-root law was reported to need seven to nine times the current rate (90-120 trades per 60 days) | **open**; "no fast route" stands as a descriptive statement. G1 itself is live (next row) |
| **G1 overnight gap reversion** (eurusd_clock.py, T718, T719) | reproduces: held out 2016-2025 n 114, +14.66R, win 55.3%, +11.27R after the top 1% cut; train 2005-2015 n 168, +52.20R, win 61.3%, +45.02R after the cut; k 0.25 gives +9.72R held out and +28.12R train. G2 in the same script is negative in both windows, so the script is not uniformly flattering. **Scepticism:** its 4R stop never fired in either window, which is what a gap fade looks like when the gap is the risk. Not part of the two-leg book | **live**, with that scepticism. The earlier T738 strike (filename search) is withdrawn (3.3) |
| Closed earlier in the day (from the bench todo, not re-read) | three-arm breakout book (fails the gate); level-break continuation (negative on all six pairs in both halves); displacement continuation (positive in training, negative held out in every cell); two-leg cross-sectional reversion and round-number barrier reversion (under the bar); first-session overreaction (dead in both halves); any family whose R comes from the pattern's own extreme | dead |
| History: decade question (T726-T728) | no pre-2005 data on disk. Re-audit of rows killed by R geometry: none flips, because gross pips edge is below the round turn in pips (T605: 0.45-0.98 pip against 0.9). Target-exit cells judged on a median before T634 (T548, T559, T566, T605, T619, T620, T621): mean also negative in every verdict-carrying cell | dead, re-audit closed |

### 2.3 Other books touched tonight (read from the research agent's reports of about 00:05 to 00:40; not re-read later and not reproduced by me)

| item (ledger) | result as reported | mark |
|---|---|---|
| Clock defect on the GBP opening-range book (T483-T496) | the old panel read the clock an hour late; corrected +0.0837R per trade against +0.0623R, Sharpe 1.07 against 0.75. Rebuilt engine, not the programme engine | live, corrected |
| V1 partial exit at 2R (T497, T506) | the agent's first result (+0.1194R paired, t 14.70, pass rate 44.1% against 26.6%) came from an engine that booked a partial on trades already stopped out. Engine retired | **struck**, T497 superseded, T506 records the withdrawal. Do not quote any V1 figure from it. The other side's figure (-0.0794R paired, fixed risk) was not reconciled |
| S42 sweep and reclaim (T499) | all 18 cells negative on the corrected clock | dead |
| S38 prior_R regime filter (T500-T502) | the quintile and +776.36R results were measured on the stored prior_R column, which T575 quarantined as a look-ahead artefact (the gate used the trade day's own range). T500, T501, T502 and the rows resting on them are withdrawn (flag rows T576 to T599). The loop's earlier report that S38 "settled in favour of the book" on the stored column is superseded | **struck** (3.20) |
| NAS100 opening range (T503-T505) | data starts 14 Nov 2010; 60-minute range -0.0118R t -0.77; 30-minute +0.0065R t +0.31; gross +0.01 to +0.05R against 0.03 to 0.045R round turn | dead |
| New York FVG window from a YouTube video (T507) | gross negative in three of four cells; the fourth killed by a 0.18R round turn | dead |
| Gold statement (354 trades) | median +0.016R, mean +0.088R; 100% of profit in one clock block; behaviour differs between halves; best 4 trades are 43% of the total | descriptive: not a rule and not a system, per the agent |
| MT5 account vs the book | the 1.6 to 1.8 pip a trade gap between the book and his platform is consistent with a spread difference; also consistent with other causes. Needs his MT5 history export to settle | open |

### 2.4 The concurrency cap (T744), measured

Rule: half size on every leg opened while another leg is open. 333 of 802 legs (42%) were opened with another leg already open.

| | baseline | capped | change |
|---|---|---|---|
| total net R | +49.61 | +37.50 | -12.11 (24.4% given up) |
| worst floating excursion | -16.92R | -11.77R | +5.15R |
| cushion at 0.50% | 1.54 | 4.12 | +2.58 points |
| floor touched at | 0.591%/R | 0.850%/R | |
| worst floating day | 3.76R | 2.30R | |

- Room per R given up: cap 0.2126 points, a uniform size cut 0.1705. Same 12.11R given up buys 4.12 points by cap, 3.61 by size cut.
- At 0.50% the cap is strictly worse: pass rate 63.4% falls to 42.0%, to buy room the book does not need.
- At each book's own floor-touch size the pass rates are 66.9% (baseline at 0.58%) against 72.2% (capped at 0.84%), both 0% floor hits. That is a 5.3 point lift in sample.
- **By half decade:** 2016-2020 baseline +24.70R, excursion -16.92R, capped +22.49R, -10.01R. 2021-2025 baseline +25.00R, -11.71R, capped +15.05R, -11.77R. In the second half the capped book is no shallower and 40% poorer. The whole improvement is the 2020 cluster (four of the five worst days are in 2020).
- Designed and measured on the same decade. **Descriptive only. It is not in the funding case.**

### 2.5 Whole ledger by family (T001 to T747)

Marks are my reading of the ledger text, not a verdict the ledger always states. "Unresolved" means the ledger holds only preregistration rows or no verdict row I could find. The full row list is in Appendix A.

| family (ledger rows) | what the rows show | mark |
|---|---|---|
| Turtle trend breakout, EURUSD (S1, S2: T001-T016) | preregistration rows only | unresolved |
| Failed-breakout fade, EURUSD (S3, S4: T017-T040) | preregistration rows only | unresolved |
| Session time-of-day, month-end flow, gold and COT calendar, volatility scaling, carry (S5 to S10, S14b: T041-T070) | preregistration rows only | unresolved |
| Cross-sectional momentum, 35-market panel (S15: T071-T144, part) | 12-1 tercile gross Sharpe 0.268, net 0.209, monthly t 0.59; 364-day financing makes the long-short net negative | descriptive (net Sharpe not distinguishable from zero) |
| CFTC positioning, 7 FX plus gold (S22: T081-T098) | contrarian and momentum arms net negative, e.g. contrarian -6.81bp/wk t -3.18 | dead (my reading: net negative in the rows read) |
| TSMOM wide panel and trend (S23, S01, S30: T099-T142, T200-T234) | gross Sharpe 0.07 to 0.16 and net Sharpe near or below zero on sampled rows; pass-simulation arms carry a 8% to 9% failure share and medians of 700 days or more | dead (my reading) |
| Short-term reversion RSI(2) on 27 equity and commodity series (S11: T134, T145) | net Sharpe -0.248 (T134), 0.298 with t 1.06 and top five days 111% of net (T145) | descriptive |
| IBS, COT commercial index, pre-FOMC drift (S12, S07, S08: T135 to T137) | blocked: data not in the bundle | blocked |
| Session range breakout / ORB harness, many instruments (S27a, S27b: T146-T486, T543-T544) | AUDUSD negative; USDJPY positive on nine of nine cells (best +0.1018R, t 4.36, ret/DD 10.5), recorded as a benchmark and not a candidate | descriptive (USDJPY plateau), others dead |
| Pass simulation on ORB (S28b: T191-T192) | bootstrap pass rates by risk | descriptive |
| Portfolio component study (S29: T193-T199) | labelled in the ledger "NOT a tested rule", in-sample | descriptive |
| Cross-sectional momentum, 42-market (S31: T235-T254) | Sharpe about 0.3, weighted arms fail share 8% to 9% | dead (my reading) |
| 52-week-high proximity, stress, crash, joint with ORB, beta control (S32 to S36: T255-T314) | equity-only crash years large (2008 worst -8.4 sd); the vol-matched beta control has Sharpe 0.35 and correlates 0.85 to 0.94 with the 52-week book | descriptive; I did not find a verdict row |
| Currency-level momentum conditioning (S37: T315-T356) | OOS negative in early stages (-0.29, -0.31); last frozen combination OOS +0.120, full +0.285 | descriptive |
| ORB prior-day range regime, cable and yen (S38: T357-T375, T488) | T357-T375 used a local backward reconstruction and were never transferred to the book. Rows on the stored prior_R column (T500 to T502 and the chain in 3.20) were withdrawn by T575. T488 was not run (spec not reproducible) | **struck** for the stored-column rows; T357-T375 descriptive, clean but untransferred |
| ORB winter decay (S39: T376-T495) | more than half the winter minus summer gap was the clock (T487): corrected gap +0.0257 against +0.0596; 2015-2024 gap gone | descriptive, clock effect |
| ORB exit logic (S40: T399-T490, T497, T506) | V2 trail and V3 time stop worse than V0 on both clocks; V1 partial exit results struck (3.15) | dead (V2, V3); struck (V1) |
| Research coverage audit (S41: T419) | requirement frontier for a second book (Sharpe near 3 at correlation below 0.3); no candidate data | descriptive |
| Sweep and reclaim on GBPUSD and GBPJPY (S42: T420-T496, T499) | 18 cells pooled dev -0.065R, cost 0.054 to 0.059R is the whole loss | dead |
| Ceiling optimisation, 2 Step rules on the filtered cable book (S43: T431-T478) | pass rates 6.8% to 11.5%, drawdown share 0 at the ceiling | descriptive; run on the filtered book. T575 does not list T431 to T478 among the flagged rows, which I read as not withdrawn but did not check row by row |
| Big-figure barrier, GBPUSD (S44: T479-T494) | fade -0.1288R t -3.49; follow-break reconstructions -0.0233R and +0.1130R with t under 1 | dead |
| Mean reversion on index panel (T538, T539) | NDX100 n 424 +87.0bp t 8.31; the Nasdaq composite since 1971 shows the rule fails 1971-1999 (-49.5bp t -7.86), so the edge is a post-2000 regime | live, other project, not reproduced here |
| ORB grid, 14 instruments (T543, T544) | 126 cells; only five USDJPY cells clear t 3.3 | descriptive |
| Portfolio construction, blend with yen arm (T551 to T554) | the blend chain sits on the gated cable book | **struck** by T575 (flagged) |
| Gate withdrawal and independent rebuild (T575 to T601) | stored cable prior_R carries look-ahead; 24 rows withdrawn; ungated book stands, patched 2023 baseline held out 2016-2025 2569 trades +0.0678R, full sample 5046 trades +0.0886R | live (ungated book) |
| DST mirror (T609) | EA server-DST input wrong, about 63R over ten years on the cable book | live, correction |
| Builder defect (T611) | reclaim builder had swapped target test, caught by a 100% win rate, fixed before use | disclosed, fixed |
| Pooled EURUSD book, frequency and frontier (T617 to T630) | pooled 1823 trades, held out 802 at +0.0840R; year-block bootstrap CI +0.0006 to +0.1733; 60-day frame 0 passes from 120 attempts at 0.80% and at 1.25%; per-60 figures were trading days (T623) | live, with corrections in 3 |
| Clock audit (T623) | every per-60 figure up to T622 divided by trading days; multiply by 0.633 for calendar days. Pooled 14.3 calendar (was 22.5), held out 13.2 | corrected |
| Two-leg definition audit (T628) | reclaim short-only; 678 of 678 upside sweeps | live, limitation |
| Zero-edge comparison (T641 to T644) | the book does not beat a zero-edge stream at any risk level on the measured cost basis; the 36% reduction was measured against the flat-cost basis (3.24) | dead as a claim of superiority; descriptive |
| Fourth leg (T634, T635) | retracted by T640: an artefact of a stop on the profit side | **struck** |
| Reclaim across instruments (T647, T649) | eight of nine instruments fail the median; EURUSD +0.0718 misses its own shuffle at the 94th percentile; EURGBP secondary decays 84% after 2019 | descriptive, limits the claim |
| Displacement reversal (T650 to T652) | dead at every size | dead |
| Clock-free sweep, cap as rule arbitrage, guard (T653 to T700) | the cap read as rule arbitrage (T676, T680); guard removed (T679); guard-floor artefact retracted (T672); Sharpe 0.97 corrected to 0.57 for the three-arm book (T695) | partly struck (3.22 to 3.24) |
| EURUSD-only against three-arm book (T698 to T700) | EURUSD-only Sharpe 0.78, 14.4R drawdown, 49.6R, 13.4 per 60 as stated in T699 (superseded, now 13.2) against three-arm 0.57, 37.7R, 192.1R, 94.9 per 60; the three-arm total is 184% in its best 1% of trades | live; the 14.4R drawdown is superseded (3.25) |
| Families A, B, C, D and fade transfer (T704 to T713) | six-pair fade floor-normalises to 0.83% a year against 2.95% for EURUSD alone | dead for widening |
| Funding terms and floor (T714 to T717) | 8% then 5%, static 10% floor, no time limit, 30-day inactivity rule; the 0.65% risk row: median 613 calendar days, floor never touched on realised basis | live; the 0.65% floor statement is struck (3.4) |
| G1 overnight gap (T718, T719) | reproduced from eurusd_clock.py (see 2.2); the T738 strike is withdrawn | live, with scepticism (4R stop never fired) |
| 60-day target arithmetic (T720) | a 60-day pass needs Calmar 3.36 | descriptive |
| Rank test, multi-frame, mean reversion all pairs (T721 to T725) | see 2.2 | dead |
| History tests and Book A, Book B (T726 to T735) | see 2.1; daily six-pair fade only | descriptive; not a test of the two-leg book |
| Start-date rebuild, floating path, daily rule, cap, three windows (T736 to T746) | see 1.2 to 1.6 and 2.4 | live and descriptive |
| Leg provenance (T747) | all 802 legs re-derive | live |

---

## 3. Everything struck, and why

This is the complete list as far as the ledger and the loop's reports show. Nothing in this table stands. Do not quote the left column.

| # | struck figure | why | replacement |
|---|---|---|---|
| 3.1 | **2.29 points of cushion** at 0.50% | computed on realised equity; the floating path is deeper (-16.92R against -15.41R) | **1.54 points**, mid-priced, spread and swap not charged (T739, T741) |
| 3.2 | **Three-leg row: 73% reach, 18.86R excursion, 0.57 points** | the row was built on a G1 series that was thought unfound. G1 is now reproduced (2.2), but the three-leg row itself is being rebuilt as a computed row | **pending computation, row open.** Not struck as false; do not quote the old figures until the rebuild lands |
| 3.3 | **"G1 is struck as unverified" (T738, T739)** | withdrawn. The strike came from a filename search that could not find a script with "weekend" in its name. eurusd_clock.py builds the ATR gap threshold inside a threshold loop and reproduces G1 (2.2) | G1 is live with scepticism attached. Not a struck figure |
| 3.4 | **0.65% row: "0% floor hit, 73% reach"** | realised-basis. Floating path at 0.65% reaches 11.00% of equity | 71.0% reach, 2.6% floor, 26.4% open, median 601 days |
| 3.5 | **Deeper rows: 1.00% floor 9.4%, 1.25% floor 21.2%** | realised-basis, understate floor risk | 13.5% and 26.9% (0.80% floor 6.9%, was 6.0%) |
| 3.6 | **FAST and SLOW routes** (1.00% at 62% pass, 0.40% at 84.2% pass) | priced on the three-arm book whose edge was a missing cost, or on figures since corrected | none |
| 3.7 | **Fee ladders ($32 / $37 / $48 / $99), days-to-funded tables, the no-deadline risk grid** | same reason as 3.6 | none |
| 3.8 | **EURUSD +0.0888 (2016-2025)** | the 2015 warm-up leaked in; n 236 | **+0.0850**, n 235, t +1.89 (T745). Under the asymmetric rule the middle window moves to -0.0324; the table above uses the uniform rule and no verdict moves. **I did not see the six-pair per-pair table (T735 source of 3.9) or its EURUSD t of 2.10 rerun**, so those still carry +0.0888 and should not be quoted until they are |
| 3.9 | **"Five of six pairs positive"** | that was a sign count at another cell; at the traded cell it is four of six, and only EURUSD is more than 2 SE from zero | four of six, one distinguishable |
| 3.10 | **"21% reach, median 2253 days"** at 0.50% | defect in eurusd_book_clock.py (thresholds divided by r twice, demanding 32R instead of 16R). Fixed and confirmed against an independent rebuild (T736, T737). The script's own pre-fix output is what is struck | 63.4%, 792 days |
| 3.11 | **"Floor never touched" statements** | the floor is exactly touched at 0.591% per R | at 0.50% it is not touched on either basis |
| 3.12 | **"No start reaches the floor ... floating unmeasured"** line | floating is now measured | 3.1 |
| 3.13 | **13.4 trades per 60 days** (T699, T715) and **15.3** | 13.2 is the full-span measure: 802 legs over 3,640 days | 13.2 (8.50 fade, 4.73 reclaim) |
| 3.14 | **Median days read as time to funded** | median among reached starts, biased short; reaching +8% is phase 1 only | quote the share not yet reached next to every median |
| 3.15 | **Agent's V1 partial-exit results** (other book) | look-ahead: a partial credited after the stop was already touched. Engine retired (T506) | none |
| 3.16 | **"Six to eight months"** as a timeline | a projection on a book that does not exist yet, never tested | none |
| 3.17 | **The 2.25x scaling (about 30R, about 15% of equity) for the two-leg book in 2005-2015** | extrapolation from one window (2016-2025), labelled as such; the older windows cannot measure the two-leg book | the measured statement: the fade leg alone drew -13.55R in 2005-2015 against -6.86R in 2016-2025. Not a measurement of the two-leg book |
| 3.18 | **A mix-up in T733** (compared the fade leg in one window against the two-leg book in another) | corrected as T734, appended not edited | see 2.1 |
| 3.19 | **My alarm that the reclaim leg was not rebuilt (236 fade / 566 reclaim)** | my error. I read the 236 / 566 split in the T729 scope-limit wording as the composition of the 802 legs. It was the daily six-pair fade book. T747 matches all 802 legs: 515 fade, 287 reclaim | 515 / 287, all re-derive |
| 3.20 | **The stored cable prior_R gate and 24 rows resting on it** (T575, flag rows T576 to T599): T488, T500 to T502, T526, T528 to T531, T535, T536, T541, T551 to T554, T555 to T557, T561, T563, T570, T573, T574, and the recorder document S-cable-yen-two-arm-forward.md. This includes the 96.0% sequential board and the loop's earlier report that S38 "settled in favour of the book" | look-ahead: the gate used the trade day's own range | ungated book: patched held out +0.0678R, 2569 trades (T601) |
| 3.21 | **Ungated cable figures "about +0.058R, 37.5% pass, 61.7% floor-fail"** (T575) | superseded by the 2023 patch (T601) | held out 48.2% pass against 51.8% floor share, unclocked |
| 3.22 | **Fourth leg (T634, T635)** | retracted by T640: artefact of a stop on the profit side | none |
| 3.23 | **Guard-floor artefact (T672) and the guard (T679)** | T672 retracted; T679 removed the guard | none |
| 3.24 | **Sharpe 0.97 for the three-arm book** (T695), **3.0 pip cost** (T639), **36% reduction measured on the flat-cost basis** (T643) | corrected to 0.57, 3.26 pips, and the measured-cost basis in which the book does not beat a zero-edge stream | corrected figures |
| 3.25 | **Per-60 figures up to T622 (e.g. 22.5)** | per trading day, not calendar day (T623, METHOD_NOTES 22). Multiply by 0.633 | pooled 14.3 calendar, held out 13.2 |
| 3.26 | **-14.4R drawdown for the EURUSD-only book** (T699) | superseded by -15.41R realised and -16.92R floating | -15.41R, -16.92R |
| 3.27 | **The T733 cushion sentence** | compared the fade leg in one window against the two-leg book in another; corrected by T734 | see 3.18 |
| 3.28 | **1.88% against a 6R denominator mix** (in T743, corrected by T745) | different denominators in one sentence. Operative figure is the firm's basis | 1.62% of opening baseline, 54% used (1.5) |
| 3.29 | **The earlier 21% / 2253 days figure** | see 3.10 | 63.4%, 792 |

Standing flag, from 3.8: the six-pair per-pair table (T726, T730, T735) still carries +0.0888 and has not been rerun.

---

## 4. What is still open

| item | state |
|---|---|
| **Firm's written answer on the 10% drawdown at the phase boundary** | **Not sent. No answer exists.** Reading A: re-based to each phase's account, phase 2 starts 10% below the new balance. Reading B: one fixed level at 90% of the original size, leaving 18% of room after phase 1 (10% under Reading A). Draft written; support route is support@fundingpips.com (published on their help centre and in section 23 of their terms), ticket form at https://help.fundingpips.com/hc/en-us/requests/new as fallback. Needed from you: approval of the words and the email address your FundingPips account is registered to (Gmail and Outlook are not connected here). The firm's 2 Step Standard article, as the research agent reported it, says "Max Loss Limit: 10% of the starting account size. This is a static floor; it never moves." (https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard). That wording supports both readings because "starting account size" can mean the size at purchase or at the start of each phase. I did not fetch it myself. **Do not pick one.** |
| **30-day inactivity rule** | Wording from T714, which cites the firm's page: "no time limit on either phase: any pace works as long as at least one trade is completed every 30 days to avoid inactivity." The text says the target must be reached with all trades closed, minimum 3 trading days (waived with the 3% daily add-on). I have not read the firm's page myself. Consequence of breach is not stated in T714. |
| Phase 2 | not simulated. The 63.4% is phase 1 only; phase 2 floor handling is unresolved (above) |
| Out-of-sample evidence for the two-leg book | none. The three-window and pre-2005 tests are the daily fade (1.6). The 515-leg intraday fade and the 287-leg reclaim have no out-of-decade test and cannot have one (T734) |
| Three-leg book row | being rebuilt as a computed row by the loop. Pending, not struck. Previously quoted three-leg figures (73% reach, 18.86R, 0.57 points) are not to be quoted until it lands |

| The 36.6% of starts not yet at +8% | 931 of 932 are in profit but have not reached the target |
| Cost model | 2023 FXCM hourly spread table in the backtest. Live FundingPips spread samples exist (below) but are one reading per hour, not a table |
| Concurrency cap | descriptive; needs data it did not see |
| Six-pair per-pair table | still carries +0.0888 (3.8) |
| Clock-family search | no surviving construction; open as a question |
| Index mean reversion (T538) | not reproduced here, different project |
| MT5 history comparison | waiting on the export from your account |
| 24 non-FX instruments for mean reversion | untested, blocked on measured spread data |
| 12-pair weekly or monthly rank reversion | not run |
| Drift estimate for time to target | the standing rule says use the drift estimate as the central figure instead of the median among reached starts. **I did not see that estimate.** |

---

## 5. Paper records running, and the data feed

As of 19:07 on the recorder's own check (the recorder reports its own state; I did not open the files):

| record | state |
|---|---|
| Reversion book B | 12 rows, last completed session 8 Dec, 2 open positions. Fresh log from 7 Dec, no backfill |
| Reversion book C | 42 rows, last completed session 8 Dec, 5 open positions. Fresh log from 7 Dec, no backfill |
| Range-break observation (appearances) | 4 rows, last evaluated 8 Dec |
| Asia range break | 6 rows, last 9 Dec, **+2.460R over six sessions** per the recorder. 9 Dec session: GBPUSD +1.112R net, both pairs closed green. I did not reconcile this total with the earlier "4 sessions, +0.691R" line from 8 Dec. Six sessions is a few days of data and carries no record |
| Strategy A (frozen cable book) at 0.75% per sd, plus eleven arms | forward paper record. Benchmark GBPUSD gated, 60-minute range, 16:00 London exit, Dukascopy ticks. Each arm scored paired within day, no pooled figure, belief threshold 60 sessions for all arms, interim read at 20 sessions is not a result |
| Forward paper test of frozen rules | last status I saw (6 Dec): zero completed forward nights, labelled drift measurement. Scorecards not sent unless something passes (Telegram 67016561). I did not see a newer status |
| Discretionary appearance log | live since 7 Dec, 50 appearances needed for a forward answer. Weekly report Friday 18:45 |
| Scorecards | range break Friday 11 Dec 16:00 |

**Data feed.**

- Dukascopy tick fetch has returned 503 ("No server is available") on different pairs, months and years. Throttling is the agent's diagnosis. A probe at 18:10 timed out. The 8 December cache is **13 of 27** hourly files, so it is intermittently answering.
- 8 December: two rows sit on **Yahoo 1-minute** data, labelled yahoo-1m. One has data_ok 0 (cable, flat feed). Both are **excluded from the measured line** and named separately. No partial session was scored as complete, no gap averaged across.
- The 30-minute arm now refuses to write any row that is not Dukascopy ticks. Tested on 8 December: it wrote no file rather than start on a Yahoo day.
- Next: probe 20:00 tonight, full fetch 07:00 tomorrow, which reports sessions lost and whether a secondary tick source would keep the clean record.
- The crypto book is one session behind on a DATA MISSING bar (a delay, not a hole).
- Spread samples at 16:00 London on FundingPips (one reading each, 18:07 EET): EURUSD 0.1 pip, USDJPY 0.1 pip, GBPJPY 1.1 pip. Samples so far: EURUSD 3, USDJPY 2, GBPJPY 2. The earlier report that the 16:05 sample "fired at 18:05" was wrong; it had not fired, and the agent took it manually at 18:07 to 18:08. These readings suggest the backtest cost is conservative at that hour. **Seven samples is not a table.**

---

## 6. What would change the conclusion

Conditions stated from the record. None of these has happened.

### Would move it toward the book being a real, fundable thing

| condition | where it comes from |
|---|---|
| The firm confirms in writing Reading B (one static floor at 90% of the original size, 18% room in phase 2) | open item, section 4 |
| A forward record on tick data in which the EURUSD fade and reclaim keep a positive mean over a real number of trades. The only registered thresholds I saw are 60 sessions for the cable arms and 50 appearances for the log; I saw no registered threshold for the EURUSD book | sections 1.6, 5 |
| Any out-of-sample evidence for the two-leg book. There is none today. A forward record, or older data on which the intraday legs can be built, would supply it. The daily fade's older windows lose gross, and say nothing about the two-leg book | 1.6 |
| G1 holding on data it has not seen, given that its 4R stop never fired in either window; and the three-leg row once recomputed | 2.2 |
| Live bid-ask marking (spread and swap charged to open legs) that leaves the cushion near 1.54 points | 1.3 |
| The concurrency cap holding on data it never saw. It is shallower only in 2020 today | 2.4 |

### Would move it toward the book not being fundable

| condition | where it comes from |
|---|---|
| The firm confirms Reading A (10% re-based each phase). Phase 2 room is 10%, not 18% | section 4 |
| The reclaim leg is a decade artefact or a short-side-only artefact. It reproduces (T747) but is EURUSD-specific (T647: eight of nine instruments fail, EURUSD misses its own shuffle at the 94th percentile) and short-only | 1.1, 2.5 |
| Live cost, spread and swap move the cushion from 1.54 to nearer the floor. The floor touches at 0.591% per R now | 1.3 |
| Forward record below zero on tick data. The only forward numbers so far are single-digit sessions on other books | section 5 |
| A start-date table that, rerun with phase 2 included, drops the reach rate materially. Phase 2 has not been simulated | section 4 |
| An older-window result for the **daily fade** below its line (2000-2004 line -0.1459, 2005-2015 line -0.0823) would falsify the daily fade. Both are above it today. This does not bear on the two-leg book directly | 1.6 |

### What does not move it

- Anything that rests on a struck figure (section 3).
- Widening the fade across pairs (settled: thin edge).
- Faster sampling of the same daily edge (settled: it reprices the edge, it does not create one).
- The concurrency cap alone (descriptive, one cluster of days).

*End of document. No recommendation is made either way. The decision is yours.*

---

## Appendix A. Full ledger (747 rows)

Columns: ID, family or request (as the row states it), instrument or scope, ledger status, claim or result text trimmed to about 200 characters. A trimmed cell is not the whole verdict. The mark column says "struck" only for rows T575 names (and T497 per T506); every other row carries the ledger's own wording and no mark of mine.

| ID | family / request | instrument / scope | status | claim or result | mark |
|---|---|---|---|---|---|
| T001 | trend breakout | EURUSD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T002 | trend breakout | GBPUSD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T003 | trend breakout | USDJPY | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T004 | trend breakout | AUDUSD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T005 | trend breakout | AUDCAD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T006 | trend breakout | EURCHF | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T007 | trend breakout | NZDCAD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T008 | trend breakout | XAUUSD | preregistered | 20d entry / 10d exit / 2N stop / skip-after-winner => |  |
| T009 | trend breakout | EURUSD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T010 | trend breakout | GBPUSD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T011 | trend breakout | USDJPY | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T012 | trend breakout | AUDUSD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T013 | trend breakout | AUDCAD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T014 | trend breakout | EURCHF | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T015 | trend breakout | NZDCAD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T016 | trend breakout | XAUUSD | preregistered | 55d entry / 20d exit / 2N stop => |  |
| T017 | failed-breakout fade | EURUSD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T018 | failed-breakout fade | EURUSD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T019 | failed-breakout fade | GBPUSD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T020 | failed-breakout fade | GBPUSD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T021 | failed-breakout fade | USDJPY | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T022 | failed-breakout fade | USDJPY | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T023 | failed-breakout fade | AUDUSD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T024 | failed-breakout fade | AUDUSD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T025 | failed-breakout fade | AUDCAD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T026 | failed-breakout fade | AUDCAD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T027 | failed-breakout fade | EURCHF | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T028 | failed-breakout fade | EURCHF | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T029 | failed-breakout fade | NZDCAD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T030 | failed-breakout fade | NZDCAD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T031 | failed-breakout fade | XAUUSD | preregistered | 20d low, prior low >=4 sessions, stop 1 tick under low, exit proxy P1 chandelier 2N => source exit is discretionary; P1 chosen to match project trail convention |  |
| T032 | failed-breakout fade | XAUUSD | preregistered | same entry, exit proxy P2 first close beyond 5-day MA => P2 is Connors' own exit convention elsewhere; counted as separate trial |  |
| T033 | failed-breakout fade | EURUSD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T034 | failed-breakout fade | GBPUSD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T035 | failed-breakout fade | USDJPY | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T036 | failed-breakout fade | AUDUSD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T037 | failed-breakout fade | AUDCAD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T038 | failed-breakout fade | EURCHF | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T039 | failed-breakout fade | NZDCAD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T040 | failed-breakout fade | XAUUSD | preregistered | day-2 re-entry at prior 20d extreme, partial at 3 bars, remainder chandelier 2N => bars 2 and 6 held as alternates, not counted unless primary clears gross screen |  |
| T041 | session time-of-day | EURUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T042 | session time-of-day | EURUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T043 | session time-of-day | EURUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T044 | session time-of-day | USDJPY | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T045 | session time-of-day | USDJPY | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T046 | session time-of-day | USDJPY | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T047 | session time-of-day | GBPUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T048 | session time-of-day | GBPUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T049 | session time-of-day | GBPUSD | preregistered | GMT 4-hour blocks as published (long USD 08-12 vs EUR/CHF/DEM; short USD 12-16 vs CHF/DEM/JPY and 16-20 vs EUR) => GBPUSD is an extension of the published pair set, counted |  |
| T050 | session time-of-day | EURUSD | preregistered | combined long-short restricted to Monday and Thursday => |  |
| T051 | session time-of-day | USDJPY | preregistered | combined long-short restricted to Monday and Thursday => |  |
| T052 | session time-of-day | GBPUSD | preregistered | combined long-short restricted to Monday and Thursday => |  |
| T053 | positioning / COT | XAUUSD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T054 | positioning / COT | EURUSD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T055 | positioning / COT | GBPUSD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T056 | positioning / COT | USDJPY | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T057 | positioning / COT | AUDUSD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T058 | positioning / COT | USDCAD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T059 | positioning / COT | NZDUSD | preregistered | commercial index (cur-min)/(max-min) over 156 weeks, long <20, flat/short >80 => alt: 3-year extreme (0/100) held, not counted unless primary clears |  |
| T060 | calendar / policy | XAUUSD | preregistered | long 24h before scheduled announcement to announcement (14:15 ET pre-2013, 14:00 ET after) => index leg blocked: only 1 year of US30/USTECH exists |  |
| T061 | month-end hedge flow | EURUSD | preregistered | calendar variant: position into the 16:00 London fix on the last business day, exit after the fix => |  |
| T062 | month-end hedge flow | GBPUSD | preregistered | calendar variant: position into the 16:00 London fix on the last business day, exit after the fix => |  |
| T063 | month-end hedge flow | USDJPY | preregistered | calendar variant: position into the 16:00 London fix on the last business day, exit after the fix => |  |
| T064 | month-end hedge flow | AUDUSD | preregistered | calendar variant: position into the 16:00 London fix on the last business day, exit after the fix => |  |
| T065 | volatility scaling | pooled FX trend book (S2 cells) | preregistered | scale exposure by c / previous-month realized variance => |  |
| T066 | volatility scaling | long XAUUSD | preregistered | scale exposure by c / previous-month realized variance => |  |
| T067 | carry | 8-ccy USD cross-section | preregistered | rank on 3m differential, long top third / short bottom third (k=2), monthly, equal weight in leg => primary; 327 months 1999-07..2026-10 |  |
| T068 | carry | 8-ccy USD cross-section | preregistered | same, k=3 (round n/3) => |  |
| T069 | carry | 8-ccy USD cross-section | preregistered | same, k=1 (top1 vs bottom1) => the 4-currency S14 shape, re-run on 8 names |  |
| T070 | carry | 8-ccy USD cross-section | preregistered | as T067 => cost-model sensitivity |  |
| T071 | cross-sectional momentum | 35-market panel (18 equity idx, 9 com... | preregistered | monthly 12-1 formation, long top third / short bottom third, equal weight => primary; 286 months 2003-01..2026-11 |  |
| T072 | cross-sectional momentum | 35 markets + DXY | preregistered | as T071 => DXY double-counts four FX legs |  |
| T073 | cross-sectional momentum | 35 markets | preregistered | as T071 => |  |
| T074 | cross-sectional momentum | 35 markets | preregistered | as T071 => cost-model sensitivity |  |
| T075 | cross-sectional momentum | 18 equity indices only | preregistered | as T071 => |  |
| T076 | cross-sectional momentum | 9 commodities only | preregistered | as T071 => |  |
| T077 | cross-sectional momentum | 3 crypto only | preregistered | as T071 => |  |
| T078 | cross-sectional momentum | 4 FX only | preregistered | as T071 => |  |
| T079 | cross-sectional momentum | 35 markets | run | 364-day financing on 100% gross => net -10.20/-15.62/-18.03 bp/mo, Sharpe -0.15/-0.22/-0.26 |  |
| T080 | cross-sectional momentum | 35 markets | run | rolling 36-month sign refit, 1-month gap => Sharpe -0.35 commission only, -0.49/-0.60 with financing; anti-predictive |  |
| T081 | CFTC positioning contrarian | am, 7 FX + gold | run | contrarian, lag Monday-after-release => net -6.81bp/wk t -3.18 Sharpe -1.03 |  |
| T082 | CFTC positioning momentum | am, 7 FX + gold | run | momentum, lag Monday-after-release => net -6.06bp/wk t -3.11 Sharpe -0.91 |  |
| T083 | CFTC positioning contrarian | dealer, 7 FX + gold | run | contrarian, lag Monday-after-release => net -2.66bp/wk t -1.03 Sharpe -0.33 |  |
| T084 | CFTC positioning momentum | dealer, 7 FX + gold | run | momentum, lag Monday-after-release => net 1.11bp/wk t 0.48 Sharpe 0.14 |  |
| T085 | CFTC positioning contrarian | lev, 7 FX + gold | run | contrarian, lag Monday-after-release => net -3.48bp/wk t -1.42 Sharpe -0.46 |  |
| T086 | CFTC positioning momentum | lev, 7 FX + gold | run | momentum, lag Monday-after-release => net -5.99bp/wk t -2.42 Sharpe -0.71 |  |
| T087 | CFTC positioning contrarian | am, 7 FX + gold | run | contrarian, lag no-lag => net -5.98bp/wk t -2.91 Sharpe -0.94 |  |
| T088 | CFTC positioning contrarian | am, 7 FX + gold | run | contrarian, lag plus-1w => net -7.12bp/wk t -3.37 Sharpe -1.09 |  |
| T089 | CFTC positioning momentum | am, 7 FX + gold | run | momentum, lag no-lag => net -5.55bp/wk t -2.80 Sharpe -0.82 |  |
| T090 | CFTC positioning momentum | am, 7 FX + gold | run | momentum, lag plus-1w => net -4.19bp/wk t -2.20 Sharpe -0.65 |  |
| T091 | CFTC positioning contrarian | dealer, 7 FX + gold | run | contrarian, lag no-lag => net -1.09bp/wk t -0.42 Sharpe -0.14 |  |
| T092 | CFTC positioning contrarian | dealer, 7 FX + gold | run | contrarian, lag plus-1w => net -2.47bp/wk t -0.96 Sharpe -0.31 |  |
| T093 | CFTC positioning momentum | dealer, 7 FX + gold | run | momentum, lag no-lag => net 0.99bp/wk t 0.43 Sharpe 0.12 |  |
| T094 | CFTC positioning momentum | dealer, 7 FX + gold | run | momentum, lag plus-1w => net -0.67bp/wk t -0.29 Sharpe -0.09 |  |
| T095 | CFTC positioning contrarian | lev, 7 FX + gold | run | contrarian, lag no-lag => net -3.89bp/wk t -1.59 Sharpe -0.52 |  |
| T096 | CFTC positioning contrarian | lev, 7 FX + gold | run | contrarian, lag plus-1w => net -3.16bp/wk t -1.34 Sharpe -0.43 |  |
| T097 | CFTC positioning momentum | lev, 7 FX + gold | run | momentum, lag no-lag => net -4.31bp/wk t -1.72 Sharpe -0.50 |  |
| T098 | CFTC positioning momentum | lev, 7 FX + gold | run | momentum, lag plus-1w => net -5.09bp/wk t -2.06 Sharpe -0.60 |  |
| T099 | TSMOM wide panel | equity, 31-market panel | run | lookback 1m, equal risk, 10% vol target => gross Sharpe 0.12, net -0.18, per-notional 0.93%, ratio 0.43 |  |
| T100 | TSMOM wide panel | commodity, 31-market panel | run | lookback 1m, equal risk, 10% vol target => gross Sharpe 0.18, net -0.02, per-notional 2.05%, ratio 0.95 |  |
| T101 | TSMOM wide panel | fx, 31-market panel | run | lookback 1m, equal risk, 10% vol target => gross Sharpe 0.11, net -0.31, per-notional 0.63%, ratio 0.29 |  |
| T102 | TSMOM wide panel | all, 31-market panel | run | lookback 1m, equal risk, 10% vol target => gross Sharpe 0.16, net -0.20, per-notional 1.02%, ratio 0.47 |  |
| T103 | TSMOM wide panel | equity, 31-market panel | run | lookback 3m, equal risk, 10% vol target => gross Sharpe 0.07, net -0.21, per-notional 0.58%, ratio 0.27 |  |
| T104 | TSMOM wide panel | commodity, 31-market panel | run | lookback 3m, equal risk, 10% vol target => gross Sharpe -0.07, net -0.25, per-notional -0.89%, ratio -0.41 |  |
| T105 | TSMOM wide panel | fx, 31-market panel | run | lookback 3m, equal risk, 10% vol target => gross Sharpe 0.35, net -0.06, per-notional 1.91%, ratio 0.88 |  |
| T106 | TSMOM wide panel | all, 31-market panel | run | lookback 3m, equal risk, 10% vol target => gross Sharpe 0.19, net -0.05, per-notional 1.80%, ratio 0.83 |  |
| T107 | TSMOM wide panel | equity, 31-market panel | run | lookback 6m, equal risk, 10% vol target => gross Sharpe 0.28, net 0.01, per-notional 2.36%, ratio 1.09 |  |
| T108 | TSMOM wide panel | commodity, 31-market panel | run | lookback 6m, equal risk, 10% vol target => gross Sharpe 0.08, net -0.11, per-notional 0.99%, ratio 0.46 |  |
| T109 | TSMOM wide panel | fx, 31-market panel | run | lookback 6m, equal risk, 10% vol target => gross Sharpe 0.35, net -0.09, per-notional 1.78%, ratio 0.82 |  |
| T110 | TSMOM wide panel | all, 31-market panel | run | lookback 6m, equal risk, 10% vol target => gross Sharpe 0.35, net 0.11, per-notional 3.25%, ratio 1.50 |  |
| T111 | TSMOM wide panel | equity, 31-market panel | run | lookback 9m, equal risk, 10% vol target => gross Sharpe 0.18, net -0.07, per-notional 1.62%, ratio 0.75 |  |
| T112 | TSMOM wide panel | commodity, 31-market panel | run | lookback 9m, equal risk, 10% vol target => gross Sharpe -0.03, net -0.23, per-notional -0.32%, ratio -0.15 |  |
| T113 | TSMOM wide panel | fx, 31-market panel | run | lookback 9m, equal risk, 10% vol target => gross Sharpe 0.26, net -0.14, per-notional 1.45%, ratio 0.67 |  |
| T114 | TSMOM wide panel | all, 31-market panel | run | lookback 9m, equal risk, 10% vol target => gross Sharpe 0.30, net 0.05, per-notional 2.67%, ratio 1.23 |  |
| T115 | TSMOM wide panel | equity, 31-market panel | run | lookback 12m, equal risk, 10% vol target => gross Sharpe 0.23, net -0.03, per-notional 1.96%, ratio 0.90 |  |
| T116 | TSMOM wide panel | commodity, 31-market panel | run | lookback 12m, equal risk, 10% vol target => gross Sharpe 0.12, net -0.06, per-notional 1.50%, ratio 0.69 |  |
| T117 | TSMOM wide panel | fx, 31-market panel | run | lookback 12m, equal risk, 10% vol target => gross Sharpe 0.06, net -0.34, per-notional 0.32%, ratio 0.15 |  |
| T118 | TSMOM wide panel | all, 31-market panel | run | lookback 12m, equal risk, 10% vol target => gross Sharpe 0.34, net 0.09, per-notional 3.01%, ratio 1.39 |  |
| T119 | TSMOM wide panel | equity | run | 36m refit, 1m gap => gross Sharpe 0.286 net 0.010 per-notional 2.30% ratio 1.07 |  |
| T120 | TSMOM wide panel | commodity | run | 36m refit, 1m gap => gross Sharpe 0.112 net -0.063 per-notional 1.40% ratio 0.66 |  |
| T121 | TSMOM wide panel | fx | run | 36m refit, 1m gap => gross Sharpe 0.070 net -0.327 per-notional 0.40% ratio 0.18 |  |
| T122 | TSMOM wide panel | all | run | 36m refit, 1m gap => gross Sharpe 0.347 net 0.091 per-notional 3.00% ratio 1.39 |  |
| T123 | pair conditioning | carry 0.722 + IBS 0.278 | run | VIX level gate => corr +0.024 t 0.50; high 12.56 vs low 0.79bp/wk t 1.80 |  |
| T124 | pair conditioning | carry 0.722 + IBS 0.278 | run | VIX 5-day change gate => corr -0.132 t -2.78; OOS gated 1.08 vs 1.04 |  |
| T125 | pair conditioning | carry 0.722 + IBS 0.278 | run | hold when VIX>15 => OOS Sharpe 1.10 vs 1.04 |  |
| T126 | pair conditioning | carry 0.722 + IBS 0.278 | run | hold when VIX>20 => OOS Sharpe 1.27 vs 1.04, threshold chosen in-sample |  |
| T127 | pair conditioning | carry 0.722 + IBS 0.278 | run | hold when VIX<25 => OOS Sharpe 0.92 vs 1.04 |  |
| T128 | trend | 27 eq+cmd | run | TSMOM 1m => 27-market subset, net Sharpe 2013+ -0.491 |  |
| T129 | trend | 27 eq+cmd | run | TSMOM 3m => 27-market subset, net Sharpe 2013+ -0.655 |  |
| T130 | trend | 27 eq+cmd | run | TSMOM 6m => 27-market subset, net Sharpe 2013+ -0.290 |  |
| T131 | trend | 27 eq+cmd | run | TSMOM 9m => 27-market subset, net Sharpe 2013+ -0.483 |  |
| T132 | trend | 27 eq+cmd | run | TSMOM 12m => 27-market subset, best cell, net Sharpe 2013+ -0.255 |  |
| T133 | cross-sectional momentum | 27 eq+cmd | run | 12-1 rank => 27-market subset, net Sharpe 2013+ -0.334 |  |
| T134 | short-term reversion | 27 eq+cmd | run | RSI(2)<10 above 200dma, exit 5d MA => first run outside FX; gross Sharpe 2013+ 0.092, net -0.248 |  |
| T135 | reversion | 27 eq+cmd | blocked | IBS 0.2/0.8 5-day cap => needs OHLC, xsec_daily_yahoo carries closes only |  |
| T136 | positioning | 27 eq+cmd | blocked | COT commercial index => positioning in store is 7 FX + gold only |  |
| T137 | calendar | 27 eq+cmd | blocked | pre-FOMC drift => no FOMC calendar in the bundle |  |
| T138 | trend | BTC ETH SOL | run | TSMOM 1m => 55 months 2022-04..2026-10, net Sharpe 0.320, t 0.69 |  |
| T139 | trend | BTC ETH SOL | run | TSMOM 3m => net Sharpe -0.192, halves 0.79/-1.08 |  |
| T140 | trend | BTC ETH SOL | run | TSMOM 6m => net Sharpe -0.019, halves 0.79/-0.85 |  |
| T141 | trend | BTC ETH SOL | run | TSMOM 9m => net Sharpe 0.138, halves 0.55/-0.25 |  |
| T142 | trend | BTC ETH SOL | run | TSMOM 12m => net Sharpe 0.161, halves 0.35/-0.03 |  |
| T143 | cross-sectional momentum | BTC ETH SOL | run | 12-1 tercile, k=1 => 95 months, gross Sharpe 0.268 (reproduces ledger 0.266), net 0.209, monthly t 0.59 |  |
| T144 | cross-sectional momentum | BTC ETH SOL | run | 12-1 1-vs-rest => sensitivity for the degenerate tercile, gross 0.261 net 0.188 |  |
| T145 | short-term reversion | BTC ETH SOL | run | RSI(2)<10 above 200dma exit 5d MA => 2171 days, 286 active in 78 episodes, net Sharpe 0.298, monthly t 1.06, top5 days 111% of net |  |
| T146 | session range breakout | AUDUSD | run | ASIA registered => n 2018 ASIA registered AUDUSD: gross +0.004R net -0.018R t -0.96 sharpe -0.34 maxdd -42.0R halves -0.02/-0.01 |  |
| T147 | session range breakout | EURUSD | run | ASIA registered => n 1608 ASIA registered EURUSD: gross +0.075R net +0.070R t 2.12 sharpe 0.84 maxdd -22.6R halves +0.09/+0.05 |  |
| T148 | session range breakout | GBPUSD | run | ASIA registered => n 1599 ASIA registered GBPUSD: gross +0.080R net +0.072R t 2.10 sharpe 0.83 maxdd -22.2R halves +0.08/+0.06 |  |
| T149 | session range breakout | USDJPY | run | ASIA registered => n 1532 ASIA registered USDJPY: gross +0.114R net +0.109R t 4.20 sharpe 1.70 maxdd -13.2R halves +0.13/+0.09 |  |
| T150 | session range breakout | XAUUSD | run | ASIA registered => n 1484 ASIA registered XAUUSD: gross +0.044R net -0.147R t -4.78 sharpe -1.97 maxdd -230.3R halves -0.15/-0.14 |  |
| T151 | session range breakout | AUDUSD | run | ORB r30 atr 2R => n 2116 ORB r30 atr 2R AUDUSD: gross -0.080R net -0.180R t -5.97 sharpe -2.06 maxdd -388.1R halves -0.15/-0.21 |  |
| T152 | session range breakout | EURUSD | run | ORB r30 atr 2R => n 1592 ORB r30 atr 2R EURUSD: gross -0.147R net -0.164R t -4.83 sharpe -1.92 maxdd -277.7R halves -0.20/-0.12 |  |
| T153 | session range breakout | GBPUSD | run | ORB r30 atr 2R => n 1586 ORB r30 atr 2R GBPUSD: gross -0.187R net -0.214R t -6.39 sharpe -2.55 maxdd -352.2R halves -0.27/-0.16 |  |
| T154 | session range breakout | USDJPY | run | ORB r30 atr 2R => n 1587 ORB r30 atr 2R USDJPY: gross -0.103R net -0.125R t -3.63 sharpe -1.45 maxdd -225.6R halves -0.09/-0.16 |  |
| T155 | session range breakout | XAUUSD | run | ORB r30 atr 2R => n 1504 ORB r30 atr 2R XAUUSD: gross -0.124R net -1.001R t -26.52 sharpe -10.85 maxdd -1506.6R halves -1.09/-0.91 |  |
| T156 | session range breakout | AUDUSD | run | ORB r30 atr time => n 2116 ORB r30 atr time AUDUSD: gross -0.082R net -0.181R t -3.50 sharpe -1.21 maxdd -440.1R halves -0.12/-0.24 |  |
| T157 | session range breakout | EURUSD | run | ORB r30 atr time => n 1592 ORB r30 atr time EURUSD: gross -0.164R net -0.181R t -2.84 sharpe -1.13 maxdd -304.4R halves -0.30/-0.06 |  |
| T158 | session range breakout | GBPUSD | run | ORB r30 atr time => n 1586 ORB r30 atr time GBPUSD: gross -0.088R net -0.115R t -1.67 sharpe -0.67 maxdd -249.6R halves -0.13/-0.10 |  |
| T159 | session range breakout | USDJPY | run | ORB r30 atr time => n 1587 ORB r30 atr time USDJPY: gross -0.042R net -0.063R t -0.97 sharpe -0.39 maxdd -190.7R halves +0.02/-0.15 |  |
| T160 | session range breakout | XAUUSD | run | ORB r30 atr time => n 1504 ORB r30 atr time XAUUSD: gross -0.092R net -0.970R t -13.54 sharpe -5.54 maxdd -1466.0R halves -1.04/-0.90 |  |
| T161 | session range breakout | AUDUSD | run | ORB r30 range 2R => n 2116 ORB r30 range 2R AUDUSD: gross +0.055R net -0.004R t -0.14 sharpe -0.05 maxdd -112.6R halves +0.08/-0.08 |  |
| T162 | session range breakout | EURUSD | run | ORB r30 range 2R => n 1592 ORB r30 range 2R EURUSD: gross +0.073R net +0.064R t 1.91 sharpe 0.76 maxdd -38.0R halves -0.01/+0.13 |  |
| T163 | session range breakout | GBPUSD | run | ORB r30 range 2R => n 1586 ORB r30 range 2R GBPUSD: gross +0.060R net +0.046R t 1.37 sharpe 0.55 maxdd -31.9R halves +0.03/+0.07 |  |
| T164 | session range breakout | USDJPY | run | ORB r30 range 2R => n 1587 ORB r30 range 2R USDJPY: gross +0.120R net +0.107R t 3.10 sharpe 1.24 maxdd -50.2R halves +0.18/+0.03 |  |
| T165 | session range breakout | XAUUSD | run | ORB r30 range 2R => n 1504 ORB r30 range 2R XAUUSD: gross +0.091R net -0.430R t -11.53 sharpe -4.72 maxdd -659.1R halves -0.45/-0.41 |  |
| T166 | session range breakout | AUDUSD | run | ORB r30 range time => n 2116 ORB r30 range time AUDUSD: gross +0.043R net -0.016R t -0.41 sharpe -0.14 maxdd -132.8R halves +0.05/-0.09 |  |
| T167 | session range breakout | EURUSD | run | ORB r30 range time => n 1592 ORB r30 range time EURUSD: gross +0.083R net +0.074R t 1.58 sharpe 0.63 maxdd -72.1R halves -0.05/+0.20 |  |
| T168 | session range breakout | GBPUSD | run | ORB r30 range time => n 1586 ORB r30 range time GBPUSD: gross +0.159R net +0.146R t 2.84 sharpe 1.13 maxdd -26.2R halves +0.14/+0.15 |  |
| T169 | session range breakout | USDJPY | run | ORB r30 range time => n 1587 ORB r30 range time USDJPY: gross +0.214R net +0.201R t 3.45 sharpe 1.38 maxdd -46.3R halves +0.27/+0.13 |  |
| T170 | session range breakout | XAUUSD | run | ORB r30 range time => n 1504 ORB r30 range time XAUUSD: gross +0.056R net -0.469R t -8.52 sharpe -3.49 maxdd -731.9R halves -0.47/-0.47 |  |
| T171 | session range breakout | AUDUSD | run | ORB r60 atr 2R => n 2141 ORB r60 atr 2R AUDUSD: gross -0.087R net -0.183R t -6.13 sharpe -2.10 maxdd -398.9R halves -0.13/-0.24 |  |
| T172 | session range breakout | EURUSD | run | ORB r60 atr 2R => n 1609 ORB r60 atr 2R EURUSD: gross -0.175R net -0.190R t -5.69 sharpe -2.25 maxdd -319.0R halves -0.25/-0.13 |  |
| T173 | session range breakout | GBPUSD | run | ORB r60 atr 2R => n 1596 ORB r60 atr 2R GBPUSD: gross -0.155R net -0.179R t -5.29 sharpe -2.10 maxdd -314.3R halves -0.21/-0.14 |  |
| T174 | session range breakout | USDJPY | run | ORB r60 atr 2R => n 1596 ORB r60 atr 2R USDJPY: gross -0.068R net -0.089R t -2.56 sharpe -1.02 maxdd -171.7R halves -0.07/-0.11 |  |
| T175 | session range breakout | XAUUSD | run | ORB r60 atr 2R => n 1537 ORB r60 atr 2R XAUUSD: gross -0.154R net -0.980R t -26.90 sharpe -10.89 maxdd -1506.0R halves -0.95/-1.01 |  |
| T176 | session range breakout | AUDUSD | run | ORB r60 atr time => n 2141 ORB r60 atr time AUDUSD: gross -0.096R net -0.192R t -3.96 sharpe -1.36 maxdd -423.1R halves -0.14/-0.24 |  |
| T177 | session range breakout | EURUSD | run | ORB r60 atr time => n 1609 ORB r60 atr time EURUSD: gross -0.166R net -0.181R t -3.02 sharpe -1.19 maxdd -304.2R halves -0.34/-0.03 |  |
| T178 | session range breakout | GBPUSD | run | ORB r60 atr time => n 1596 ORB r60 atr time GBPUSD: gross -0.109R net -0.133R t -2.18 sharpe -0.87 maxdd -305.1R halves -0.15/-0.11 |  |
| T179 | session range breakout | USDJPY | run | ORB r60 atr time => n 1596 ORB r60 atr time USDJPY: gross +0.016R net -0.004R t -0.07 sharpe -0.03 maxdd -182.1R halves +0.05/-0.06 |  |
| T180 | session range breakout | XAUUSD | run | ORB r60 atr time => n 1537 ORB r60 atr time XAUUSD: gross -0.146R net -0.974R t -14.70 sharpe -5.95 maxdd -1493.7R halves -0.94/-1.01 |  |
| T181 | session range breakout | AUDUSD | run | ORB r60 range 2R => n 2141 ORB r60 range 2R AUDUSD: gross +0.034R net -0.010R t -0.36 sharpe -0.12 maxdd -112.3R halves +0.05/-0.07 |  |
| T182 | session range breakout | EURUSD | run | ORB r60 range 2R => n 1609 ORB r60 range 2R EURUSD: gross -0.001R net -0.008R t -0.26 sharpe -0.10 maxdd -56.5R halves -0.05/+0.03 |  |
| T183 | session range breakout | GBPUSD | run | ORB r60 range 2R => n 1596 ORB r60 range 2R GBPUSD: gross +0.067R net +0.057R t 1.84 sharpe 0.73 maxdd -23.2R halves +0.07/+0.04 |  |
| T184 | session range breakout | USDJPY | run | ORB r60 range 2R => n 1596 ORB r60 range 2R USDJPY: gross +0.149R net +0.140R t 4.46 sharpe 1.77 maxdd -17.9R halves +0.17/+0.11 |  |
| T185 | session range breakout | XAUUSD | run | ORB r60 range 2R => n 1537 ORB r60 range 2R XAUUSD: gross +0.048R net -0.327R t -9.62 sharpe -3.90 maxdd -507.7R halves -0.34/-0.31 |  |
| T186 | session range breakout | AUDUSD | run | ORB r60 range time => n 2141 ORB r60 range time AUDUSD: gross +0.042R net -0.002R t -0.08 sharpe -0.03 maxdd -94.2R halves +0.05/-0.05 |  |
| T187 | session range breakout | EURUSD | run | ORB r60 range time => n 1609 ORB r60 range time EURUSD: gross +0.023R net +0.017R t 0.45 sharpe 0.18 maxdd -62.7R halves -0.05/+0.08 |  |
| T188 | session range breakout | GBPUSD | run | ORB r60 range time => n 1596 ORB r60 range time GBPUSD: gross +0.109R net +0.099R t 2.52 sharpe 1.00 maxdd -31.3R halves +0.11/+0.09 |  |
| T189 | session range breakout | USDJPY | run | ORB r60 range time => n 1596 ORB r60 range time USDJPY: gross +0.233R net +0.224R t 4.84 sharpe 1.92 maxdd -25.9R halves +0.24/+0.20 |  |
| T190 | session range breakout | XAUUSD | run | ORB r60 range time => n 1537 ORB r60 range time XAUUSD: gross +0.057R net -0.324R t -7.20 sharpe -2.91 maxdd -514.3R halves -0.33/-0.32 |  |
| T191 | pass simulation | USDJPY | run | ORB r60 range time FundingPips 2-Step risk 0.35% daily 5% => boot 5000 paths block 20: P1 99.7 both 99.7 static 0.3 |  |
| T192 | pass simulation | USDJPY | run | ORB r60 range time FundingPips 2-Step risk 1.00% daily 5% => boot 5000 paths block 20: P1 88.5 both 87.3 static 12.7 |  |
| T193 | portfolio | ORB+IBS+RSI2 | run | tangency weights 82.9/17.1/0 on 2018-2024 => dead 8.6% at 0.40%/sd, median 728 cal days; ORB alone 9.1%/724; equal risk 6.3%/1642; component study, not a new rule |  |
| T194 | portfolio | ORB+IBS+RSI2 | run | equal risk 3-way => dead 6.3% at 0.20%/sd median 1642; 11.0% at 0.25% median 1393; component study, not a new rule |  |
| T195 | reversion stop | IBS 3-sym | run | stop 0.5xATR20 => in-sample 2020-2026: sharpe -0.08, worst day -4.2sd, 527 of 873 stopped; component study, in-sample, best of five stop levels on one sample, NOT a tested rule until walk-forward |  |
| T196 | reversion stop | IBS 3-sym | run | stop 1.0xATR20 => in-sample: sharpe 0.41 t 1.22 worst day -5.7sd maxdd -6.39%; component study, in-sample, best of five stop levels on one sample, NOT a tested rule until walk-forward |  |
| T197 | reversion stop | IBS 3-sym | run | stop 1.5xATR20 => in-sample: sharpe 0.60 t 1.77 worst day -6.3sd maxdd -6.94% pass median 1177d at 5.3% dead; component study, in-sample, best of five stop levels on one sample, NOT a tested rule u... |  |
| T198 | reversion stop | IBS 3-sym | run | stop 2.0xATR20 => in-sample: sharpe 0.51 t 1.51 worst day -7.6sd maxdd -7.26%; component study, in-sample, best of five stop levels on one sample, NOT a tested rule until walk-forward |  |
| T199 | reversion stop | IBS 3-sym | run | no stop (3xATR) => in-sample: sharpe 0.50 t 1.46 worst day -11.1sd maxdd -8.24% pass median 1826d at 2.9% dead; component study, in-sample, best of five stop levels on one sample, NOT a tested rule... |  |
| T200 | trend | 42-market panel | run | tsmom 21/21 => 2005-2025 sharpe 0.073 t 0.34 ann 0.28% vol 3.86% maxdd -16.8% worst -7.2sd trades 16898 cost_bp 3651 |  |
| T201 | trend | 42-market panel | run | tsmom 21/21 => 2005-2025 sharpe 0.062 t 0.29 ann 0.24% vol 3.86% maxdd -17.0% worst -7.2sd trades 16898 cost_bp 7303 |  |
| T202 | trend | 42-market panel | run | tsmom 21/21 => 2005-2025 sharpe 0.040 t 0.19 ann 0.16% vol 3.86% maxdd -17.3% worst -7.2sd trades 16898 cost_bp 14606 |  |
| T203 | trend | 42-market panel | run | tsmom 63/21 => 2005-2025 sharpe 0.396 t 1.84 ann 1.55% vol 3.92% maxdd -9.3% worst -8.1sd trades 14507 cost_bp 2729 |  |
| T204 | trend | 42-market panel | run | tsmom 63/21 => 2005-2025 sharpe 0.388 t 1.80 ann 1.52% vol 3.92% maxdd -9.3% worst -8.1sd trades 14507 cost_bp 5459 |  |
| T205 | trend | 42-market panel | run | tsmom 63/21 => 2005-2025 sharpe 0.372 t 1.73 ann 1.46% vol 3.92% maxdd -9.3% worst -8.1sd trades 14507 cost_bp 10917 |  |
| T206 | trend | 42-market panel | run | tsmom 126/21 => 2005-2025 sharpe 0.281 t 1.31 ann 1.13% vol 4.01% maxdd -18.5% worst -8.2sd trades 13972 cost_bp 2389 |  |
| T207 | trend | 42-market panel | run | tsmom 126/21 => 2005-2025 sharpe 0.274 t 1.27 ann 1.10% vol 4.01% maxdd -18.6% worst -8.2sd trades 13972 cost_bp 4777 |  |
| T208 | trend | 42-market panel | run | tsmom 126/21 => 2005-2025 sharpe 0.260 t 1.21 ann 1.04% vol 4.01% maxdd -18.8% worst -8.2sd trades 13972 cost_bp 9555 |  |
| T209 | trend | 42-market panel | run | tsmom 252/21 => 2005-2025 sharpe 0.297 t 1.38 ann 1.22% vol 4.10% maxdd -16.9% worst -7.4sd trades 14201 cost_bp 2178 |  |
| T210 | trend | 42-market panel | run | tsmom 252/21 => 2005-2025 sharpe 0.291 t 1.35 ann 1.19% vol 4.10% maxdd -16.9% worst -7.4sd trades 14201 cost_bp 4356 |  |
| T211 | trend | 42-market panel | run | tsmom 252/21 => 2005-2025 sharpe 0.278 t 1.29 ann 1.14% vol 4.10% maxdd -17.1% worst -7.4sd trades 14201 cost_bp 8712 |  |
| T212 | trend | 42-market panel | run | donchian 20 => 2005-2025 sharpe 0.127 t 0.59 ann 0.45% vol 3.57% maxdd -13.2% worst -7.9sd trades 8358 cost_bp 4522 |  |
| T213 | trend | 42-market panel | run | donchian 20 => 2005-2025 sharpe 0.112 t 0.52 ann 0.40% vol 3.57% maxdd -13.7% worst -7.9sd trades 8358 cost_bp 9044 |  |
| T214 | trend | 42-market panel | run | donchian 20 => 2005-2025 sharpe 0.083 t 0.38 ann 0.29% vol 3.57% maxdd -14.6% worst -7.9sd trades 8358 cost_bp 18088 |  |
| T215 | trend | 42-market panel | run | donchian 55 => 2005-2025 sharpe 0.305 t 1.42 ann 1.06% vol 3.48% maxdd -9.9% worst -8.8sd trades 3981 cost_bp 2728 |  |
| T216 | trend | 42-market panel | run | donchian 55 => 2005-2025 sharpe 0.296 t 1.37 ann 1.03% vol 3.48% maxdd -10.0% worst -8.8sd trades 3981 cost_bp 5456 |  |
| T217 | trend | 42-market panel | run | donchian 55 => 2005-2025 sharpe 0.277 t 1.29 ann 0.96% vol 3.48% maxdd -10.1% worst -8.8sd trades 3981 cost_bp 10913 |  |
| T218 | trend | 42-market panel | run | donchian 100 => 2005-2025 sharpe 0.295 t 1.37 ann 1.00% vol 3.40% maxdd -10.7% worst -9.2sd trades 2581 cost_bp 2096 |  |
| T219 | trend | 42-market panel | run | donchian 100 => 2005-2025 sharpe 0.288 t 1.34 ann 0.98% vol 3.40% maxdd -10.8% worst -9.2sd trades 2581 cost_bp 4192 |  |
| T220 | trend | 42-market panel | run | donchian 100 => 2005-2025 sharpe 0.273 t 1.27 ann 0.93% vol 3.40% maxdd -10.9% worst -9.2sd trades 2581 cost_bp 8383 |  |
| T221 | trend | 42-market panel | run | ma 10/50 => 2005-2025 sharpe 0.160 t 0.74 ann 0.63% vol 3.93% maxdd -18.2% worst -7.2sd trades 5999 cost_bp 3871 |  |
| T222 | trend | 42-market panel | run | ma 10/50 => 2005-2025 sharpe 0.148 t 0.69 ann 0.58% vol 3.93% maxdd -18.7% worst -7.2sd trades 5999 cost_bp 7742 |  |
| T223 | trend | 42-market panel | run | ma 10/50 => 2005-2025 sharpe 0.126 t 0.58 ann 0.49% vol 3.94% maxdd -19.6% worst -7.2sd trades 5999 cost_bp 15483 |  |
| T224 | trend | 42-market panel | run | ma 20/100 => 2005-2025 sharpe 0.171 t 0.80 ann 0.68% vol 3.97% maxdd -12.9% worst -8.0sd trades 2950 cost_bp 2799 |  |
| T225 | trend | 42-market panel | run | ma 20/100 => 2005-2025 sharpe 0.163 t 0.76 ann 0.65% vol 3.97% maxdd -13.2% worst -8.0sd trades 2950 cost_bp 5598 |  |
| T226 | trend | 42-market panel | run | ma 20/100 => 2005-2025 sharpe 0.147 t 0.68 ann 0.58% vol 3.97% maxdd -14.0% worst -8.0sd trades 2950 cost_bp 11196 |  |
| T227 | trend | 42-market panel | run | ma 50/200 => 2005-2025 sharpe 0.174 t 0.81 ann 0.70% vol 4.03% maxdd -22.1% worst -8.1sd trades 1327 cost_bp 2212 |  |
| T228 | trend | 42-market panel | run | ma 50/200 => 2005-2025 sharpe 0.168 t 0.78 ann 0.68% vol 4.03% maxdd -22.3% worst -8.1sd trades 1327 cost_bp 4424 |  |
| T229 | trend | 42-market panel | run | ma 50/200 => 2005-2025 sharpe 0.155 t 0.72 ann 0.62% vol 4.03% maxdd -22.9% worst -8.1sd trades 1327 cost_bp 8848 |  |
| T230 | trend+ORB | trend alone, best cell, full sample | run | weight => risk 0.2%/sd dead 4.8% median 2400d |  |
| T231 | trend+ORB | trend alone, best cell, 2015-2025 | run | weight => risk 0.15%/sd dead 10.0% median 2655d |  |
| T232 | trend+ORB | ORB alone, 2015-2024 | run | weight => risk 0.45%/sd dead 8.9% median 595d |  |
| T233 | trend+ORB | ORB 85% + trend 15% | run | weight => risk 0.4%/sd dead 8.0% median 720d |  |
| T234 | trend+ORB | ORB 70% + trend 30% | run | weight => risk 0.35%/sd dead 8.4% median 892d |  |
| T235 | cross-sectional momentum | 42-market panel | run | xs 21 skip0 weekly => 2005-2025 sharpe 0.301 t 1.40 ann@10vol 0.19% worst -7.8sd maxdd -38.2% net 0.92bp/trade |  |
| T236 | cross-sectional momentum | 42-market panel | run | xs 21 skip0 monthly => 2005-2025 sharpe 0.026 t 0.12 ann@10vol 0.02% worst -7.8sd maxdd -58.2% net 0.30bp/trade |  |
| T237 | cross-sectional momentum | 42-market panel | run | xs 21 skip21 weekly => 2005-2025 sharpe -0.174 t -0.81 ann@10vol -0.11% worst -7.3sd maxdd -78.7% net -0.52bp/trade |  |
| T238 | cross-sectional momentum | 42-market panel | run | xs 21 skip21 monthly => 2005-2025 sharpe -0.005 t -0.02 ann@10vol -0.00% worst -8.7sd maxdd -83.7% net -0.06bp/trade |  |
| T239 | cross-sectional momentum | 42-market panel | run | xs 63 skip0 weekly => 2005-2025 sharpe -0.037 t -0.17 ann@10vol -0.02% worst -6.7sd maxdd -62.0% net -0.13bp/trade |  |
| T240 | cross-sectional momentum | 42-market panel | run | xs 63 skip0 monthly => 2005-2025 sharpe 0.150 t 0.70 ann@10vol 0.09% worst -8.3sd maxdd -51.4% net 1.91bp/trade |  |
| T241 | cross-sectional momentum | 42-market panel | run | xs 63 skip21 weekly => 2005-2025 sharpe -0.215 t -1.00 ann@10vol -0.14% worst -11.6sd maxdd -114.3% net -0.75bp/trade |  |
| T242 | cross-sectional momentum | 42-market panel | run | xs 63 skip21 monthly => 2005-2025 sharpe 0.041 t 0.19 ann@10vol 0.03% worst -6.9sd maxdd -59.9% net 0.50bp/trade |  |
| T243 | cross-sectional momentum | 42-market panel | run | xs 126 skip0 weekly => 2005-2025 sharpe 0.118 t 0.55 ann@10vol 0.07% worst -7.3sd maxdd -65.0% net 0.46bp/trade |  |
| T244 | cross-sectional momentum | 42-market panel | run | xs 126 skip0 monthly => 2005-2025 sharpe 0.263 t 1.22 ann@10vol 0.17% worst -8.6sd maxdd -56.7% net 3.78bp/trade |  |
| T245 | cross-sectional momentum | 42-market panel | run | xs 126 skip21 weekly => 2005-2025 sharpe 0.087 t 0.40 ann@10vol 0.05% worst -8.5sd maxdd -81.2% net 0.34bp/trade |  |
| T246 | cross-sectional momentum | 42-market panel | run | xs 126 skip21 monthly => 2005-2025 sharpe 0.287 t 1.33 ann@10vol 0.18% worst -8.8sd maxdd -46.4% net 4.01bp/trade |  |
| T247 | cross-sectional momentum | 42-market panel | run | xs 252 skip0 weekly => 2005-2025 sharpe 0.084 t 0.39 ann@10vol 0.05% worst -8.7sd maxdd -65.3% net 0.34bp/trade |  |
| T248 | cross-sectional momentum | 42-market panel | run | xs 252 skip0 monthly => 2005-2025 sharpe 0.052 t 0.24 ann@10vol 0.03% worst -8.8sd maxdd -79.7% net 0.80bp/trade |  |
| T249 | cross-sectional momentum | 42-market panel | run | xs 252 skip21 weekly => 2005-2025 sharpe -0.051 t -0.24 ann@10vol -0.03% worst -11.1sd maxdd -98.5% net -0.21bp/trade |  |
| T250 | cross-sectional momentum | 42-market panel | run | xs 252 skip21 monthly => 2005-2025 sharpe -0.097 t -0.45 ann@10vol -0.06% worst -10.7sd maxdd -122.0% net -1.49bp/trade |  |
| T251 | xsmom+ORB | ORB alone | run | weight => risk 0.45%/sd dead 8.9% median 595d |  |
| T252 | xsmom+ORB | ORB 85% + XS 15% | run | weight => risk 0.4%/sd dead 7.7% median 689d |  |
| T253 | xsmom+ORB | ORB 70% + XS 30% | run | weight => risk 0.4%/sd dead 9.4% median 692d |  |
| T254 | xsmom+ORB | ORB 50% + XS 50% | run | weight => risk 0.3%/sd dead 7.9% median 1098d |  |
| T255 | 52-week-high proximity | 27 eq+cmdty | run | h21 LO top10 => 2005-2025 sharpe 0.215 t 1.00 ann@10vol 0.14% worst -9.0sd maxdd -74.0% |  |
| T256 | 52-week-high proximity | 27 eq+cmdty | run | h21 LO top33 => 2005-2025 sharpe 0.374 t 1.74 ann@10vol 0.24% worst -8.6sd maxdd -78.1% |  |
| T257 | 52-week-high proximity | 27 eq+cmdty | run | h21 LS top10 => 2005-2025 sharpe -0.306 t -1.42 ann@10vol -0.19% worst -7.5sd maxdd -95.8% |  |
| T258 | 52-week-high proximity | 27 eq+cmdty | run | h21 LS top33 => 2005-2025 sharpe -0.029 t -0.14 ann@10vol -0.02% worst -5.6sd maxdd -26.3% |  |
| T259 | 52-week-high proximity | 27 eq+cmdty | run | h42 LO top10 => 2005-2025 sharpe 0.287 t 1.34 ann@10vol 0.18% worst -8.9sd maxdd -76.2% |  |
| T260 | 52-week-high proximity | 27 eq+cmdty | run | h42 LO top33 => 2005-2025 sharpe 0.375 t 1.75 ann@10vol 0.24% worst -9.2sd maxdd -73.6% |  |
| T261 | 52-week-high proximity | 27 eq+cmdty | run | h42 LS top10 => 2005-2025 sharpe -0.248 t -1.15 ann@10vol -0.16% worst -6.4sd maxdd -77.3% |  |
| T262 | 52-week-high proximity | 27 eq+cmdty | run | h42 LS top33 => 2005-2025 sharpe 0.028 t 0.13 ann@10vol 0.02% worst -6.1sd maxdd -22.5% |  |
| T263 | 52-week-high proximity | 27 eq+cmdty | run | h63 LO top10 => 2005-2025 sharpe 0.339 t 1.58 ann@10vol 0.21% worst -9.2sd maxdd -76.7% |  |
| T264 | 52-week-high proximity | 27 eq+cmdty | run | h63 LO top33 => 2005-2025 sharpe 0.422 t 1.96 ann@10vol 0.27% worst -10.0sd maxdd -72.7% |  |
| T265 | 52-week-high proximity | 27 eq+cmdty | run | h63 LS top10 => 2005-2025 sharpe -0.241 t -1.12 ann@10vol -0.15% worst -7.2sd maxdd -76.4% |  |
| T266 | 52-week-high proximity | 27 eq+cmdty | run | h63 LS top33 => 2005-2025 sharpe 0.109 t 0.51 ann@10vol 0.07% worst -5.9sd maxdd -18.8% |  |
| T267 | 52w+ORB | ORB alone 0.45 | run | weight => risk 0.45%/sd dead 8.9% median 595-606d |  |
| T268 | 52w+ORB | ORB alone 0.50 over budget | run | weight => risk 0.5%/sd dead 11.5% median 512-515d |  |
| T269 | 52w+ORB | ORB 80% + 52w 20% | run | weight => risk 0.5%/sd dead 8.8% median 500-504d |  |
| T270 | 52w+ORB | ORB 70% + 52w 30% | run | weight => risk 0.5%/sd dead 8.3% median 489-496d |  |
| T271 | 52w stress | baseline ORB alone (2015-2024) | run | stress arm => sharpe 0.78 lam 0.45%/sd median 600d dead 9.3% (n 2594) |  |
| T272 | 52w stress | 1. top10 hold21 @30% | run | stress arm => sharpe 0.72 lam 0.45%/sd median 638d dead 10.0% (n 2594) |  |
| T273 | 52w stress | 1. top33 hold21 @30% | run | stress arm => sharpe 0.85 lam 0.5%/sd median 496d dead 9.1% (n 2594) |  |
| T274 | 52w stress | 1. top10 hold42 @30% | run | stress arm => sharpe 0.8 lam 0.5%/sd median 515d dead 10.0% (n 2594) |  |
| T275 | 52w stress | 1. top33 hold42 @30% | run | stress arm => sharpe 0.85 lam 0.5%/sd median 497d dead 8.9% (n 2594) |  |
| T276 | 52w stress | 1. top10 hold63 @30% | run | stress arm => sharpe 0.82 lam 0.5%/sd median 509d dead 9.5% (n 2594) |  |
| T277 | 52w stress | 1. top33 hold63 @30% | run | stress arm => sharpe 0.87 lam 0.5%/sd median 487d dead 8.3% (n 2594) |  |
| T278 | 52w stress | 2. equities only @30% | run | stress arm => sharpe 0.89 lam 0.55%/sd median 427d dead 9.2% (n 2594) |  |
| T279 | 52w stress | 2. commodities only @30% | run | stress arm => sharpe 0.82 lam 0.4%/sd median 665d dead 7.7% (n 2594) |  |
| T280 | 52w stress | 3. 2015-2019 ORB alone | run | stress arm => sharpe 0.94 lam 0.4%/sd median 634d dead 7.4% (n 1295) |  |
| T281 | 52w stress | 3. 2015-2019 +52w @30% | run | stress arm => sharpe 0.97 lam 0.5%/sd median 488d dead 9.0% (n 1295) |  |
| T282 | 52w stress | 3. 2020-2024 ORB alone | run | stress arm => sharpe 0.6 lam 0.4%/sd median 766d dead 7.8% (n 1299) |  |
| T283 | 52w stress | 3. 2020-2024 +52w @30% | run | stress arm => sharpe 0.76 lam 0.5%/sd median 531d dead 8.7% (n 1299) |  |
| T284 | 52w stress | 4. ex-2020 ORB alone | run | stress arm => sharpe 0.69 lam 0.35%/sd median 905d dead 7.5% (n 2334) |  |
| T285 | 52w stress | 4. ex-2020 +52w @30% | run | stress arm => sharpe 0.78 lam 0.45%/sd median 611d dead 8.5% (n 2334) |  |
| T286 | 52w stress | 5. weight 10% | run | stress arm => sharpe 0.82 lam 0.5%/sd median 505d dead 9.9% (n 2594) |  |
| T287 | 52w stress | 5. weight 20% | run | stress arm => sharpe 0.85 lam 0.5%/sd median 498d dead 8.6% (n 2594) |  |
| T288 | 52w stress | 5. weight 30% | run | stress arm => sharpe 0.87 lam 0.5%/sd median 487d dead 8.3% (n 2594) |  |
| T289 | 52w stress | 5. weight 40% | run | stress arm => sharpe 0.87 lam 0.5%/sd median 483d dead 9.4% (n 2594) |  |
| T290 | 52w crash | eq-only 52w top33 hold63 | run | eq-only 52w, tail by year => 21 years; 7 years produce tail clusters; 2008 worst -8.40sd year total -59.4sd; 2020 worst -11.05sd year total +10.1sd |  |
| T291 | 52w crash | eq-only 52w top33 hold63 | run | tail vs ORB, overlap 2015-2024 => 52w worst 3% mean -2.74sd worst -11.05; ORB on those days mean +0.42sd worst -0.79 |  |
| T292 | 52w crash | eq-only 52w top33 hold63 | run | ORB tail vs 52w => ORB worst 3% mean -0.83sd worst -1.60; 52w on those days mean +0.09sd |  |
| T293 | 52w crash | eq-only 52w top33 hold63 | run | joint 70/30 on 52w tail days => mean -0.53 port sd, worst -2.65 -> -1.33% at 0.50%/sd |  |
| T294 | 52w crash | eq-only 52w top33 hold63 | run | 2008 substitution, w=20% => typical +0.50sd worst -2.20sd -> +0.25% / -1.10% of equity |  |
| T295 | 52w crash | eq-only 52w top33 hold63 | run | 2008 substitution, w=30% => typical +0.45sd worst -3.04sd -> +0.23% / -1.52% of equity; year ~-5.0% vs 10% floor |  |
| T296 | 52w+ORB hist | weight 0% | run | weight => sharpe 0.75 lam 0.45%/sd median 617d dead 8.7% ; worst day 2008 -0.36% 2011 -0.43% 2014 -0.96% 2020 -0.37% of equity |  |
| T297 | 52w+ORB hist | weight 15% | run | weight => sharpe 0.81 lam 0.5%/sd median 511d dead 9.0% ; worst day 2008 -1.11% 2011 -0.8% 2014 -1.1% 2020 -0.72% of equity |  |
| T298 | 52w+ORB hist | weight 30% | run | weight => sharpe 0.84 lam 0.5%/sd median 495d dead 8.4% ; worst day 2008 -2.02% 2011 -1.3% 2014 -1.08% 2020 -1.73% of equity |  |
| T299 | 52w+ORB hist | weight 50% | run | weight => sharpe 0.8 lam 0.4%/sd median 653d dead 9.3% ; worst day 2008 -2.63% 2011 -1.65% 2014 -0.75% 2020 -2.88% of equity |  |
| T300 | beta control | 1 beta18 equal-weight | run | weight 15% => port sharpe 0.806 lam 0.5%/sd median 513d dead 9.0% worst2008 -1.02% of equity |  |
| T301 | beta control | 1 beta18 equal-weight | run | weight 30% => port sharpe 0.839 lam 0.5%/sd median 493d dead 8.7% worst2008 -1.81% of equity |  |
| T302 | beta control | 1b beta18 inverse-vol | run | weight 15% => port sharpe 0.811 lam 0.5%/sd median 511d dead 8.9% worst2008 -1.03% of equity |  |
| T303 | beta control | 1b beta18 inverse-vol | run | weight 30% => port sharpe 0.85 lam 0.5%/sd median 487d dead 8.6% worst2008 -1.84% of equity |  |
| T304 | beta control | 3 SPX only | run | weight 15% => port sharpe 0.814 lam 0.5%/sd median 516d dead 8.1% worst2008 -1.07% of equity |  |
| T305 | beta control | 3 SPX only | run | weight 30% => port sharpe 0.857 lam 0.6%/sd median 385d dead 9.7% worst2008 -2.32% of equity |  |
| T306 | beta control | 2 52w eq-only | run | weight 15% => port sharpe 0.808 lam 0.5%/sd median 511d dead 9.0% worst2008 -1.11% of equity |  |
| T307 | beta control | 2 52w eq-only | run | weight 30% => port sharpe 0.844 lam 0.5%/sd median 495d dead 8.4% worst2008 -2.02% of equity |  |
| T308 | beta control | 4 random-9 control | run | weight 15% => port sharpe 0.808 lam 0.5%/sd median 513d dead 8.9% worst2008 -1.0% of equity |  |
| T309 | beta control | 4 random-9 control | run | weight 30% => port sharpe 0.842 lam 0.5%/sd median 491d dead 8.6% worst2008 -1.77% of equity |  |
| T310 | beta control | 1 beta18 equal-weight | run | vol-matched 14.75% => 2005-2024 ann 5.07% vol 14.75% sharpe 0.34 t 1.56 worst -10.4sd; corr to 52w book 0.85-0.94 |  |
| T311 | beta control | 1b beta18 inverse-vol | run | vol-matched 14.75% => 2005-2024 ann 5.48% vol 14.75% sharpe 0.37 t 1.69 worst -9.6sd; corr to 52w book 0.85-0.94 |  |
| T312 | beta control | 3 SPX only | run | vol-matched 14.75% => 2005-2024 ann 5.98% vol 14.75% sharpe 0.41 t 1.84 worst -10.7sd; corr to 52w book 0.85-0.94 |  |
| T313 | beta control | 2 52w eq-only | run | vol-matched 14.75% => 2005-2024 ann 5.31% vol 14.88% sharpe 0.36 t 1.62 worst -11.0sd; corr to 52w book 0.85-0.94 |  |
| T314 | beta control | 4 random-9 control | run | vol-matched 14.75% => 2005-2024 ann 5.16% vol 14.63% sharpe 0.35 t 1.6 worst -10.9sd; corr to 52w book 0.85-0.94 |  |
| T315 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 21 weekly => ann -0.34% vol 5.01% sharpe -0.067 t -0.31 worst -9.90sd maxdd -24.4% sel 0.103 oos -0.290 |  |
| T316 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 21 monthly => ann -0.86% vol 5.04% sharpe -0.170 t -0.78 worst -10.10sd maxdd -30.3% sel 0.085 oos -0.514 |  |
| T317 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 63 weekly => ann 0.44% vol 5.17% sharpe 0.084 t 0.39 worst -9.59sd maxdd -20.4% sel 0.349 oos -0.271 |  |
| T318 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 63 monthly => ann 0.42% vol 5.12% sharpe 0.083 t 0.38 worst -9.93sd maxdd -20.6% sel 0.304 oos -0.224 |  |
| T319 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 126 weekly => ann -0.07% vol 5.11% sharpe -0.014 t -0.06 worst -9.71sd maxdd -26.0% sel 0.175 oos -0.272 |  |
| T320 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 126 monthly => ann -0.22% vol 5.14% sharpe -0.043 t -0.20 worst -9.89sd maxdd -22.1% sel 0.085 oos -0.221 |  |
| T321 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 252 weekly => ann -0.56% vol 5.03% sharpe -0.111 t -0.51 worst -9.88sd maxdd -24.3% sel -0.245 oos 0.051 |  |
| T322 | currency-level momentum | 6 ccy USD-numeraire | run | ccy 252 monthly => ann 0.21% vol 5.05% sharpe 0.041 t 0.19 worst -8.86sd maxdd -23.4% sel -0.026 oos 0.122 |  |
| T323 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 0.2034 high => in-mkt 0.80 sel 0.397 oos 0.138 full 0.292 worst -11.58sd maxdd -8.1% |  |
| T324 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 0.2034 low => in-mkt 0.21 sel -0.064 oos -0.407 full -0.277 worst -13.44sd maxdd -28.6% |  |
| T325 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.139 high => in-mkt 0.66 sel 0.469 oos 0.086 full 0.330 worst -12.69sd maxdd -8.1% |  |
| T326 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.139 low => in-mkt 0.35 sel -0.205 oos -0.296 full -0.257 worst -11.44sd maxdd -28.5% |  |
| T327 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.328 high => in-mkt 0.50 sel 0.367 oos nan full 0.254 worst -13.37sd maxdd -8.1% |  |
| T328 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.328 low => in-mkt 0.51 sel 0.055 oos -0.271 full -0.140 worst -10.80sd maxdd -21.2% |  |
| T329 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.4871 high => in-mkt 0.36 sel 0.293 oos nan full 0.202 worst -14.85sd maxdd -7.5% |  |
| T330 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.4871 low => in-mkt 0.65 sel 0.148 oos -0.271 full -0.078 worst -9.78sd maxdd -20.4% |  |
| T331 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.7632 high => in-mkt 0.21 sel 0.299 oos nan full 0.206 worst -16.78sd maxdd -8.2% |  |
| T332 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD thr 1.7632 low => in-mkt 0.80 sel 0.166 oos -0.271 full -0.055 worst -9.15sd maxdd -20.4% |  |
| T333 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0491 high => in-mkt 0.80 sel 0.273 oos -0.173 full 0.089 worst -10.14sd maxdd -16.7% |  |
| T334 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0491 low => in-mkt 0.20 sel 0.317 oos -0.281 full -0.010 worst -14.23sd maxdd -8.0% |  |
| T335 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0571 high => in-mkt 0.65 sel 0.218 oos -0.003 full 0.129 worst -10.81sd maxdd -11.8% |  |
| T336 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0571 low => in-mkt 0.35 sel 0.405 oos -0.439 full -0.073 worst -10.04sd maxdd -18.6% |  |
| T337 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.066 high => in-mkt 0.51 sel 0.186 oos -0.063 full 0.092 worst -11.53sd maxdd -10.9% |  |
| T338 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.066 low => in-mkt 0.49 sel 0.407 oos -0.316 full 0.007 worst -8.34sd maxdd -17.0% |  |
| T339 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.074 high => in-mkt 0.35 sel 0.144 oos -0.089 full 0.062 worst -12.47sd maxdd -10.8% |  |
| T340 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.074 low => in-mkt 0.65 sel 0.420 oos -0.275 full 0.052 worst -7.23sd maxdd -17.3% |  |
| T341 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0868 high => in-mkt 0.20 sel 0.119 oos -0.417 full -0.007 worst -14.76sd maxdd -15.4% |  |
| T342 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV thr 0.0868 low => in-mkt 0.80 sel 0.395 oos -0.147 full 0.114 worst -9.92sd maxdd -17.2% |  |
| T343 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0115 high => in-mkt 0.81 sel 0.316 oos -0.262 full 0.079 worst -10.19sd maxdd -17.0% |  |
| T344 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0115 low => in-mkt 0.19 sel 0.137 oos -0.119 full -0.003 worst -13.68sd maxdd -8.4% |  |
| T345 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0148 high => in-mkt 0.66 sel 0.259 oos -0.270 full 0.054 worst -10.77sd maxdd -16.5% |  |
| T346 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0148 low => in-mkt 0.34 sel 0.275 oos -0.122 full 0.053 worst -10.15sd maxdd -9.8% |  |
| T347 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0182 high => in-mkt 0.52 sel 0.099 oos -0.291 full -0.040 worst -11.61sd maxdd -15.0% |  |
| T348 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0182 low => in-mkt 0.48 sel 0.548 oos -0.118 full 0.189 worst -8.21sd maxdd -9.2% |  |
| T349 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0224 high => in-mkt 0.32 sel 0.064 oos -0.249 full -0.033 worst -13.26sd maxdd -12.0% |  |
| T350 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0224 low => in-mkt 0.68 sel 0.489 oos -0.177 full 0.144 worst -7.07sd maxdd -18.0% |  |
| T351 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0287 high => in-mkt 0.20 sel -0.071 oos -0.076 full -0.065 worst -14.70sd maxdd -14.1% |  |
| T352 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | DISP thr 0.0287 low => in-mkt 0.80 sel 0.600 oos -0.267 full 0.160 worst -6.44sd maxdd -20.1% |  |
| T353 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD+CSV frozen => in-mkt 0.36 sel 0.405 oos 0.125 full 0.294 worst -9.04sd maxdd -5.7% |  |
| T354 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD+DISP frozen => in-mkt 0.49 sel 0.678 oos 0.084 full 0.469 worst -10.31sd maxdd -5.2% |  |
| T355 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | CSV+DISP frozen => in-mkt 0.59 sel 0.348 oos -0.309 full -0.010 worst -7.68sd maxdd -18.2% |  |
| T356 | currency-level momentum conditioning | 6 ccy USD-numeraire | run | AFD+CSV+DISP frozen => in-mkt 0.32 sel 0.393 oos 0.120 full 0.285 worst -9.29sd maxdd -6.4% |  |
| T357 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 1 original => 2015-2024 n=5159 mean +0.067R total +347.5R sharpe 0.78 maxdd -67.4R |  |
| T358 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 2 exclude 1 Very low => 2015-2024 n=3764 mean +0.171R total +642.2R sharpe 1.72 maxdd -41.4R |  |
| T359 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 2 exclude 2 Low => 2015-2024 n=3905 mean +0.135R total +525.3R sharpe 1.38 maxdd -44.6R |  |
| T360 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 2 exclude 3 Normal => 2015-2024 n=4168 mean +0.068R total +285.1R sharpe 0.74 maxdd -66.0R |  |
| T361 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 2 exclude 4 High => 2015-2024 n=4300 mean -0.005R total -20.1R sharpe -0.05 maxdd -125.9R |  |
| T362 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 2 exclude 5 Extreme => 2015-2024 n=4499 mean -0.009R total -42.6R sharpe -0.12 maxdd -138.2R |  |
| T363 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 3 only 1 Very low => 2015-2024 n=1395 mean -0.211R total -294.7R sharpe -2.79 maxdd -311.8R |  |
| T364 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 3 only 2 Low => 2015-2024 n=1254 mean -0.142R total -177.8R sharpe -1.61 maxdd -213.1R |  |
| T365 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 3 only 3 Normal => 2015-2024 n=991 mean +0.063R total +62.4R sharpe 0.63 maxdd -36.1R |  |
| T366 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 3 only 4 High => 2015-2024 n=859 mean +0.428R total +367.6R sharpe 3.71 maxdd -26.3R |  |
| T367 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 3 only 5 Extreme => 2015-2024 n=660 mean +0.591R total +390.1R sharpe 4.26 maxdd -20.5R |  |
| T368 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 4 only normal => 2015-2024 n=991 mean +0.063R total +62.4R sharpe 0.63 maxdd -36.1R |  |
| T369 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | 5 only high+extreme => 2015-2024 n=1519 mean +0.499R total +757.7R sharpe 4.09 maxdd -17.5R |  |
| T370 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | single cut at R=1.0 (no fitted parameters) => top group mean net R +0.432R fit / +0.517R val / +0.565R score; bottom -0.112 / -0.033 / -0.097; reproduces the gradient in all three periods without a... |  |
| T371 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | single cut at the fit-period median (no fitted parameters) => top +0.278 / +0.434 / +0.373; bottom -0.153 / -0.122 / -0.146; weaker but same sign in all three periods |  |
| T372 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | rolling 5y refit, top 1 => 2015-2024 n=1049 mean +0.553R sharpe 4.30 maxdd -17.9R; agrees with frozen selection on 89.4% of trades |  |
| T373 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | rolling 5y refit, top 2 => 2015-2024 n=2067 mean +0.393R sharpe 3.37 maxdd -28.1R |  |
| T374 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | rolling 10y refit, top 1 => 2015-2024 n=940 mean +0.579R sharpe 4.43 maxdd -21.7R; agrees with frozen selection on 92.1% of trades |  |
| T375 | ORB regime conditioning | GBPUSD+GBPJPY ORB | run | rolling 10y refit, top 2 => 2015-2024 n=1926 mean +0.400R sharpe 3.43 maxdd -28.1R |  |
| T376 | ORB winter decay | GBPUSD+GBPJPY ORB | run | season split of the filtered book => 2005-2024 n=3596: Oct-Mar +0.156R (1810) Apr-Sep +0.671R (1786); 2015-2024 trade-level +0.157 (768) vs +0.848 (751) |  |
| T377 | ORB winter decay | GBPUSD+GBPJPY ORB | run | outcome decomposition => 2015-2024 filtered: winter P(win) 0.402 E[R/win] +1.791 E[R/loss] -0.943; summer 0.509 / +2.638 / -1.005 |  |
| T378 | ORB winter decay | GBPUSD+GBPJPY ORB | run | control: stop-distance quintile => gap present in all five quintiles (q0 +1.296 vs +0.110; q4 +0.382 vs -0.035); not a stop-size artefact |  |
| T379 | ORB winter decay | GBPUSD+GBPJPY ORB | run | control: entry-delay quintile => gap present in all five (0.734 vs 0.246 ... 0.708 vs 0.083); not an entry-timing artefact |  |
| T380 | ORB winter decay | GBPUSD+GBPJPY ORB | run | control: prior_R quintile interaction => gap flips: q0-q1 winter >= summer (+0.490 vs +0.427), q2-q4 winter -0.033/-0.084 vs summer +1.166/+1.408 |  |
| T381 | ORB winter decay | GBPUSD+GBPJPY ORB | run | control: ATR20 tercile => gap in all three terciles (1.216 vs 0.052; 0.663 vs 0.208; 0.871 vs 0.236); not a vol-level effect |  |
| T382 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 2: favourable excursion => summer 2.819 (median 2.546) vs winter 1.735 (1.234); P(MFE>=4R) 27.4% vs 10.3% |  |
| T383 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 2: hold-to-close return => summer +0.605R (+14.1bp) vs winter -0.528R (-14.0bp): sign flip, not a scaling |  |
| T384 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 2: excursion by prior_R quintile => MFE summer 2.65/1.80/3.10/2.95/3.57 vs winter 1.91/1.86/1.61/1.41/1.84; cls summer +0.31/+0.01/+0.66/+0.75/+1.28 vs winter -0.31/-0.54/-0.56/-0.62/-0.64 |  |
| T385 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 1: breakout frequency => 46.4%-50.8% across all twelve months (Jan 0.464 low, Oct 0.508 high); no seasonal collapse |  |
| T386 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 3: clock natural experiment, autumn => step +0.829R se 0.395 t 2.09 (pre +0.232 n96 -> post +1.062 n81); positive, i.e. tracks the calendar not the clock |  |
| T387 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 3: clock natural experiment, spring => step +0.850R se 0.325 t 3.51 (pre +0.133 n112 -> post +0.983 n71); positive |  |
| T388 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 3: the 2021 late shift => Aug16-Oct31 2021 on the 08:00 clock +1.060R (n35) vs +0.270R (2022, n33) and +0.273R (2019, n38) on the 09:00 clock; 35 trades, the only evidence for the clock |  |
| T389 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 3: clock regimes inside Oct-Mar => +0.584R (n26) vs +0.123R (n204); the winter clock is not worse |  |
| T390 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 4: calendar clustering => Oct +0.488 Nov -0.035 Dec -0.071 Jan +0.141 Feb +0.247 Mar +0.216; Dec15-Jan10 +0.041 (n290) vs rest of Oct-Mar +0.178 (n1520) |  |
| T391 | ORB winter decay | GBPUSD+GBPJPY ORB | run | mechanism 4: leave-one-month-out => +0.099 (drop Oct) to +0.200 (drop Dec): no single month carries it |  |
| T392 | ORB winter decay | GBPUSD+GBPJPY ORB | run | small-sample test: year by year => winter below summer in 20 of 20 years, 2005-2024; sign test p=1e-6 |  |
| T393 | ORB winter decay | GBPUSD+GBPJPY ORB | run | the reframe: unfiltered book by season => winter +0.095R (n5160) vs summer +0.030R (n5215), gap +0.064R CI [-0.001,+0.127]; 2005-14 +0.115 vs -0.000; 2015-24 +0.074 vs +0.061 |  |
| T394 | ORB winter decay | GBPUSD+GBPJPY ORB | run | the reframe: slope of R on prior_R by season => winter +0.011R/unit (intercept +0.085), summer +1.242 (intercept -1.010); the filter has no slope in winter |  |
| T395 | ORB winter decay | GBPUSD+GBPJPY ORB | run | filter spread by season and pair => Oct-Mar +0.120R (GBPUSD +0.098, GBPJPY +0.142) vs Apr-Sep +1.106R (+1.117, +1.095); slopes winter -0.041/+0.013 vs summer +1.434/+1.288 |  |
| T396 | ORB winter decay | GBPUSD+GBPJPY ORB | run | monitoring protocol: does E1 fire in winter => E1<-0.03 3-in-a-row in 0.0% of Oct checks, 1.4% Nov, 1.7% Dec, 5.8% Jan, 26.1% Feb, 52.6% Mar, 38.4% Apr; STOP episodes onset Jan 2, Feb 7, Mar 12, Ap... |  |
| T397 | ORB winter decay | GBPUSD+GBPJPY ORB | run | geometry by season => winter risk 26.4bp vs 23.4bp; day range 88.8 vs 86.4bp; stop as share of day range 0.332 vs 0.301; delay 9 vs 5 min; winner hold 408 vs 415 min |  |
| T398 | ORB winter decay | GBPUSD+GBPJPY ORB | run | daily range environment by season => 0.930 vs 0.934; prior-day /C-O//range 0.0118 vs 0.0120; the range environment is identical |  |
| T399 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | M1 acquisition and coverage => 93.6%/93.2% of session days have >=470 of 480 bars; zero duplicate bars; 2023 is 55.4% complete for both pairs; 2026 not issued by the source |  |
| T400 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | M1 pipeline reconciliation => mean net R live +0.0733 engine +0.0720; mad 0.0058R p95 0.0179R corr 0.99988; 95.9% within 0.02R; dir/entry/stop/entry-minute/exit-reason 100% in every year except 202... |  |
| T401 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | 2023 coverage selection test => GBPUSD kept +0.048R vs dropped +0.040R (immaterial); GBPJPY kept +0.246R vs dropped -0.247R (material); frozen block without 2023 gives V0 +0.482 V1 +0.554, diff +0.... |  |
| T402 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: instrument => 2020-2024 GBPJPY +0.535 (352) GBPUSD +0.420 (357); 2005-2014 +0.271/+0.389; 2025 +0.087/+0.224; no instrument break |  |
| T403 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: direction => 2020-2024 short +0.526 (368) long +0.424 (341); 2005-2014 +0.303/+0.350; 2025 +0.091/+0.218; no direction break |  |
| T404 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: prior-day-range distribution => 2020-2024 +0.409/+0.290/+0.711/+0.414/+0.592 vs 2005-2014 +0.085/+0.147/+0.323/+0.341/+0.690; gradient intact; 2025 +0.095/+0.102/+0.162/-0.097/+0.483 |  |
| T405 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: extension and retracement => 2020-2024 MFE 2.019 median 1.546 gave back 1.325; 2005-2014 MFE 1.802 median 1.323 gave back 1.285; 2025 MFE 1.562 median 1.057 gave back 1.207 |  |
| T406 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: stop vs clock => 2020-2024 stop 47.0% clock 53.0%; 2015-2019 50.7/49.3; 2005-2014 46.0/54.0; 2025 46.6/53.4 |  |
| T407 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: costs => 0.039R per trade 2020-2024 vs 0.036R 2005-2014 (narrower stop 25.0bp vs 29.5bp); 3.6% of gross profit; not a driver |  |
| T408 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | era diagnostic: Nov-Dec => 2005-2014 +0.034 (308), 2015-2019 +0.067 (117), 2020-2024 -0.170 (129), 2025 -0.298 (37): negative in six consecutive years after fifteen flat-to-positive |  |
| T409 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V1 partial 50% at 2R, development => n=1866 mean +0.443R vs V0 +0.326R; paired diff +0.117R t 5.37 CI [+0.076,+0.155]; dd -10.0R vs -11.9R |  |
| T410 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V1 partial 50% at 2R, validation => n=739 mean +0.566R vs V0 +0.478R; paired diff +0.088R t 2.02 CI [+0.002,+0.181] |  |
| T411 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V1 partial 50% at 2R, frozen evaluation => n=709 mean +0.550R vs V0 +0.477R; paired diff +0.073R t 2.04 CI [-0.018,+0.159]; Nov-Dec -0.170R -> +0.001R; PF 2.29 vs 1.93; dd -11.3R vs -13.9R; sharpe ... |  |
| T412 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V1 partial 50% at 2R, independent confirmation => n=221 mean +0.163R vs V0 +0.158R; paired diff +0.005R t 0.11; dd -17.0R vs -19.1R; sharpe 2.08 vs 1.68; GBPJPY +0.087->+0.033, GBPUSD +0.224->+0.285 |  |
| T413 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V2 trail 1.5R activation / 1.0R trail, all periods => dev +0.242 val +0.286 frozen +0.343 2025 +0.096 against V0 +0.326/+0.478/+0.477/+0.158; paired diff -0.084/-0.192/-0.134/-0.061; rejected |  |
| T414 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V3 time exit 0.5R within 60 minutes, all periods => dev +0.256 val +0.398 frozen +0.318 2025 +0.115; paired diff -0.070/-0.080/-0.159/-0.043; rejected |  |
| T415 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | seasonal cut B: drop Nov-Dec => n 1273 vs 1519; mean +0.606R vs +0.499R; total +771.7R vs +757.7R; PF 2.17 vs 1.94; dd -17.2R vs -17.5R; would have cost money in 2005-2019 (+0.034/+0.067 in the ski... |  |
| T416 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | challenge simulation 60 calendar days, 0.50%/sd => P(pass) V0 1.2% V1 0.4% V2 0.0% V3 0.8% seasonal cut 1.2%; daily breach 0.0%; static breach 0.0% |  |
| T417 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | challenge simulation 60 calendar days, 0.75%/sd => P(pass) V0 11.6% V1 11.6% V2 1.6% V3 5.6% seasonal cut 11.6%; year-bootstrap CI V0 7.3-15.9, V1 7.3-15.5; median days 36/34; daily and static brea... |  |
| T418 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | challenge simulation by start month, 0.75%/sd => V0 Jan 0% Feb 4.8% Mar 0% Apr 19.0% May 9.5% Jun 14.3% Jul 28.6% Aug 28.6% Sep 33.3% Oct 0% Nov 0% Dec 0%; V1 differs by month but not in total |  |
| T419 | component study, not a new rule | GBPUSD+GBPJPY filtered ORB daily series | run | requirement frontier: what a second book must deliver => P(pass) 11.6% A alone; 11.6% at second-book Sharpe 1.0 (rho 0); 13.1% at 2.0; 17.5% at 3.0; 21.5% at 4.0; rho 0.3 column 11.6/9.2/9.6/11.6/1... |  |
| T420 | sweep and reclaim, pre-registered 18 cells | GBPUSD+GBPJPY M1 | run | 18 cells: 2 pairs x k{0.10,0.25,0.50} x exit{mid,time,opp} => pooled 18 cells: dev -0.065R (t -3.61), val -0.051 (t -2.01), frozen -0.092 (t -2.84), 2025 -0.284 (t -4.49); gross -0.012/+0.006/-0.03... |  |
| T421 | GBPUSD k0.10 time exit | GBPUSD M1 | run | dev-selected cell (highest dev mean, pre-declared rule) => dev n=400 gross +0.071 net +0.015 (t 0.18); val -0.072; frozen -0.051; 2025 n=29 -0.423. G1 fails on t, G2 and G3 fail on sign |  |
| T422 | GBPUSD signal construction audit | GBPUSD M1 | run | sessions 5290, sweep+reclaim events 2077, entry-gap skips 0, cost-cap skips 1254, traded 820 => cross-checked by two independent implementations (engine and funnel): dev n 399 vs 400, mean +0.0173 ... |  |
| T423 | high-sweep shorts vs low-sweep longs | GBPUSD+GBPJPY M1 | run | pooled 18 cells by side => dev long net -0.049 (gross +0.004), short -0.081 (gross -0.027); frozen long -0.133 (gross -0.078), short -0.047 (gross +0.008); 2025 long -0.164, short -0.451. No side p... |  |
| T424 | random entry, same direction, same R, same exit | GBPUSD M1 dev 2005-2014 | run | 500 placebo books => placebo mean -0.1895R, sd 0.0506, 95% [-0.288,-0.093]; real dev +0.0173 at the 100th percentile: the sweep-reclaim entry is worth about +0.21R versus a random minute, and still... |  |
| T425 | chained shapes, shuffled order, 100 paths | GBPUSD M1 dev 2005-2014 | run | 100 null paths => null mean +1.336R, sd 0.335, 97.5th pct +1.952 vs observed dev +0.017. The null is NOT usable: chaining preserves the day's total move so the exit price is the real close while R ... |  |
| T426 | 18 cells on development | both pairs | run | Bonferroni 2.99, max-/t/ bootstrap 4.31 => best dev cell t 0.175; 3 of 18 cells positive against 9 expected under the null; nothing within a factor of 17 of the bar |  |
| T427 | combined 60-calendar-day pass probability at 0.75%/sd | filtered ORB + candidate | run | weights proportional to daily Sharpe => P(pass) A alone 11.6%, combined 11.6% (optimal weights put -0.064 on the candidate), equal weight 10.0%, candidate alone 2.4%; bootstrap CI A [7.4,15.9] vs c... |  |
| T428 | same 18 cells, 8% exclusion disabled | GBPUSD+GBPJPY M1 | run | 18 cells, no cost cap => uncapped: dev -0.100R (t -7.03, n 13,812), val -0.046, frozen -0.124, 2025 -0.123; cost 0.098-0.118R. Selected cell dev +0.015 filtered vs -0.063 unfiltered: the only posit... |  |
| T429 | per pair-depth cell | both pairs | run | events vs excluded => GBPUSD k0.10 60.5% excluded, k0.25 45.0%, k0.50 22.2%; GBPJPY k0.10 76.8%, k0.25 65.0%, k0.50 44.2%; total 5,307 of 9,306 events = 57.0% |  |
| T430 | change in P(pass both phases) with CI | filtered ORB + candidate | run | 500 paired year-resamples => A 11.6%; optimal +0.0 points, CI [0.0,0.0] (weight on the candidate is -0.064); equal weight -1.6 points, CI [-5.6,+2.0], P(change>0) 0.15. Daily: no day at or below -2... |  |
| T431 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | OLD convention: one 10% floor across both phases => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 11.5% CI [7.7,15.4], daily breach 0.0%, static 0.0%, median 32.0d, dail... |  |
| T432 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | V0 baseline fresh-account 2 Step Standard (8/5, 10%, 3%) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.6% CI [5.3,12.2], daily breach 0.0%, static 0.0%, median 32.0... |  |
| T433 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 2 Step Flex (10/8, 12%, 4%) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 2.4% CI [0.3,4.8], daily breach 0.0%, static 0.0%, median 36.0d, daily Sharpe 2.472 |  |
| T434 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 1 Step Flex (12%, 12%, 3%) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 15.5% CI [10.7,19.5], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.472 |  |
| T435 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 1 Step Flex (12%, 12%, 2%) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 15.5% CI [10.7,19.5], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.472 |  |
| T436 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 2 Step Standard with 5% daily => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.6% CI [5.3,12.2], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.472 |  |
| T437 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | no time limit, 2 Step Standard (504d cap, median 110d) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 100.0% CI [100.0,100.0], daily breach 0.0%, static 0.0%, median 1... |  |
| T438 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | no time limit, 1 Step Flex (504d cap) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 100.0% CI [100.0,100.0], daily breach 0.0%, static 0.0%, median 93.0d, daily Sharp... |  |
| T439 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | A1 inverse-vol pairs (dev) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.7% CI [5.6,12.1], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.465 |  |
| T440 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | A2 tangency pairs (dev) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.0% CI [4.5,11.8], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.461 |  |
| T441 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | C1 half size when both pairs trade => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.8% CI [5.4,12.4], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.348 |  |
| T442 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | C2 half size when both same direction => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.9% CI [5.7,12.5], daily breach 0.0%, static 0.0%, median 34.0d, daily Sharpe 2.32 |  |
| T443 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | R2 size ~ prior_R^0.5 => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 9.1% CI [5.6,12.9], daily breach 0.0%, static 0.0%, median 33.0d, daily Sharpe 2.476 |  |
| T444 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | R1 High 1.0 / Extreme 2.0 => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.4% CI [4.9,12.2], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.413 |  |
| T445 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E1 commission $3.5/lot instead of $5 (+0.0045R/trade) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.7% CI [5.3,12.2], daily breach 0.0%, static 0.0%, median 32.0d, ... |  |
| T446 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E2 entry slippage +0.5bp (-0.0186R/trade) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 7.9% CI [4.7,11.4], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe... |  |
| T447 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E3 entry slippage +1.0bp (-0.0372R/trade) => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 7.6% CI [4.4,11.0], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe... |  |
| T448 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | D1 trailing-20d vol target, capped at ceiling => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 3.2% CI [1.2,5.4], daily breach 0.0%, static 0.0%, median 39.0d, daily Sha... |  |
| T449 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.25 buffer sizing, capped at ceiling => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.0% CI [4.8,11.6], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.472 |  |
| T450 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.5 buffer sizing, capped at ceiling => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 8.0% CI [4.8,11.6], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.472 |  |
| T451 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.75 buffer sizing, capped at ceiling => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 7.9% CI [4.7,11.5], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.472 |  |
| T452 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B1.0 buffer sizing, capped at ceiling => 0.75%/sd ceiling, fresh-account two-phase model, 250 monthly starts: pass 7.9% CI [4.7,11.5], daily breach 0.0%, static 0.0%, median 32.0d, daily Sharpe 2.472 |  |
| T453 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | OLD convention: one 10% floor across both phases => monthly starts (250), fresh-account phases, 0.75%/sd: pass 11.6% CI [7.6,15.9], daily breach 0.0%, static 0.0%, open 88.4%, median 33.0d, worst d... |  |
| T454 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | V0 baseline fresh-account 2 Step Standard (8/5, 10%, 3%) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.6% CI [4.0,11.5], daily breach 0.0%, static 0.0%, open 92.4%, median 33.0d, ... |  |
| T455 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 2 Step Flex (10/8, 12%, 4%) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 1.6% CI [0.0,3.6], daily breach 0.0%, static 0.0%, open 98.4%, median 30.0d, worst day -1.74%, max acco... |  |
| T456 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 1 Step Flex (12%, 12%, 3%) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 15.6% CI [10.9,19.8], daily breach 0.0%, static 0.0%, open 84.4%, median 34.0d, worst day -1.74%, max ac... |  |
| T457 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 1 Step Flex (12%, 12%, 2%) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 15.6% CI [10.9,19.8], daily breach 0.0%, static 0.0%, open 84.4%, median 34.0d, worst day -1.74%, max ac... |  |
| T458 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | CFG 2 Step Standard with 5% daily => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.6% CI [4.0,11.5], daily breach 0.0%, static 0.0%, open 92.4%, median 33.0d, worst day -1.74%, max a... |  |
| T459 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | no time limit, 2 Step Standard (504d cap, median 110d) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 100.0% CI [100.0,100.0], daily breach 0.0%, static 0.0%, open 0.0%, median 111.0... |  |
| T460 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | no time limit, 1 Step Flex (504d cap) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 100.0% CI [100.0,100.0], daily breach 0.0%, static 0.0%, open 0.0%, median 92.0d, worst day -1.74... |  |
| T461 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | A1 inverse-vol pairs (dev) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 8.0% CI [4.4,11.9], daily breach 0.0%, static 0.0%, open 92.0%, median 32.0d, worst day -1.82%, max account ... |  |
| T462 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | A2 tangency pairs (dev) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.6% CI [4.0,11.9], daily breach 0.0%, static 0.0%, open 92.4%, median 33.0d, worst day -1.61%, max account DD ... |  |
| T463 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | C1 half size when both pairs trade => monthly starts (250), fresh-account phases, 0.75%/sd: pass 8.8% CI [5.2,12.3], daily breach 0.0%, static 0.0%, open 91.2%, median 34.0d, worst day -2.03%, max ... |  |
| T464 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | C2 half size when both same direction => monthly starts (250), fresh-account phases, 0.75%/sd: pass 8.8% CI [4.9,12.4], daily breach 0.0%, static 0.0%, open 91.2%, median 34.0d, worst day -2.0%, ma... |  |
| T465 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | R2 size ~ prior_R^0.5 => monthly starts (250), fresh-account phases, 0.75%/sd: pass 9.2% CI [5.2,12.7], daily breach 0.0%, static 0.0%, open 90.8%, median 33.0d, worst day -2.05%, max account DD -8... |  |
| T466 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | R1 High 1.0 / Extreme 2.0 => monthly starts (250), fresh-account phases, 0.75%/sd: pass 8.0% CI [4.1,11.6], daily breach 0.0%, static 0.0%, open 92.0%, median 32.0d, worst day -2.09%, max account D... |  |
| T467 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E1 commission $3.5/lot instead of $5 (+0.0045R/trade) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.6% CI [4.0,11.5], daily breach 0.0%, static 0.0%, open 92.4%, median 33.0d, wor... |  |
| T468 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E2 entry slippage +0.5bp (-0.0186R/trade) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.76... |  |
| T469 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | E3 entry slippage +1.0bp (-0.0372R/trade) => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.78... |  |
| T470 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | D1 trailing-20d vol target, capped at ceiling => monthly starts (250), fresh-account phases, 0.75%/sd: pass 2.8% CI [0.4,5.7], daily breach 0.0%, static 0.0%, open 97.2%, median 38.0d, worst day -1... |  |
| T471 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.25 buffer sizing, capped at ceiling => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.74%, ... |  |
| T472 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.5 buffer sizing, capped at ceiling => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.74%, m... |  |
| T473 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B0.75 buffer sizing, capped at ceiling => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.74%, ... |  |
| T474 | ceiling optimisation | GBPUSD+GBPJPY, 2005-2025, filtered bo... | run | B1.0 buffer sizing, capped at ceiling => monthly starts (250), fresh-account phases, 0.75%/sd: pass 7.2% CI [3.6,10.8], daily breach 0.0%, static 0.0%, open 92.8%, median 33.5d, worst day -1.74%, m... |  |
| T475 | sizing basis diagnostic | GBPUSD+GBPJPY filtered book at cut 0.... | run | V0 baseline 2 Step Standard 8/5, 10% static, 3% daily, 43 business days => 2005-2025: 3596 trades, 5478 days, 250 monthly starts, sd 1.7366R, cap 0.4319%/R, pass 7.6% CI [4.0,11.5], median 33 days |  |
| T476 | sizing basis diagnostic | GBPUSD+GBPJPY filtered book at cut 0.... | run | V0 baseline 2 Step Standard 8/5, 10% static, 3% daily, 43 business days => 2005-2024: 3596 trades, 5217 days, 238 monthly starts, sd 1.7784R, cap 0.4217%/R, pass 7.6% CI [4.2,11.7], median 34 days |  |
| T477 | sizing basis diagnostic | GBPUSD+GBPJPY filtered book at cut 0.... | run | V0 baseline 2 Step Standard 8/5, 10% static, 3% daily, 43 business days => 2015-2024: 1519 trades, 2609 days, 118 monthly starts, sd 1.7860R, cap 0.4199%/R, pass 8.5% CI [4.2,12.7], median 30 days |  |
| T478 | sizing basis diagnostic | GBPUSD+GBPJPY filtered book at cut 0.... | run | V0 baseline 2 Step Standard 8/5, 10% static, 3% daily, 43 business days => 2005-2014: 2077 trades, 2608 days, 118 monthly starts, sd 1.7712R, cap 0.4234%/R, pass 6.8% CI [1.7,13.3], median 34 days |  |
| T479 | big-figure barrier | GBPUSD | run | fade approach, delta 10 pips, stop 2 delta, exit 16:00 => dev 2005-2013 net -0.1288R t -3.49, n 2621; placebo -0.0645R |  |
| T480 | big-figure barrier | GBPJPY | run | fade approach, delta 10 pips, stop 2 delta, exit 16:00 => dev 2005-2013 net +0.0813R t +1.87, n 2848; placebo +0.0472R |  |
| T481 | big-figure barrier | GBPUSD | run | follow the break, delta 10 pips, stop 1 delta, exit 16:00 => dev 2005-2013 net -0.0279R t -5.52, n 4628; placebo -0.0320R |  |
| T482 | big-figure barrier | GBPJPY | run | follow the break, delta 10 pips, stop 1 delta, exit 16:00 => dev 2005-2013 net +0.0038R t +0.74, n 4642; placebo -0.0023R |  |
| T483 | session range breakout | GBPUSD | run | ORB r60 stop-at-range exit 16:00, corrected clock => rebuild engine: old clock +0.0582R t 2.53 n 5290 (2005-2025) -> corrected +0.0836R t 3.87 n 5285; 2018-2025 +0.0531 t 1.44 -> +0.0556 t 1.60. Ve... |  |
| T484 | session range breakout | GBPUSD | run | ORB r30 stop-at-range exit 16:00, corrected clock => old +0.0222R t 0.73 n 4770 -> corrected +0.1110R t 3.81 n 4998 (2005-2025); 2018-2025 +0.0618 t 1.27 -> +0.1330 t 2.76. Largest clock effect fou... |  |
| T485 | session range breakout | GBPUSD | run | ORB r30 stop-at-range exit 2R, corrected clock => old +0.0234R t 1.16 -> corrected +0.0409R t 2.10 (2005-2025); 2018-2025 +0.0302 -> +0.0287 |  |
| T486 | session range breakout | GBPUSD | run | ORB r60 stop-at-range exit 2R, corrected clock => old +0.0310R t 1.76 -> corrected +0.0702R t 4.02 (2005-2025); 2018-2025 +0.0288 -> +0.0258 |  |
| T487 | ORB winter decay | GBPUSD+GBPJPY ORB | run | season split of the unfiltered book, corrected clock => old clock reproduces T393: winter +0.0943R (n 5051) summer +0.0347R (n 5026) gap +0.0596R (ledger +0.095/+0.030/+0.064). Corrected: winter +0... |  |
| T488 | ORB regime conditioning | GBPUSD+GBPJPY ORB | blocked | prior_R quintile conditioning, corrected clock => NOT RUN: spec not reproducible. m1_lib.py is absent from the bundle; my prior_R (prior-day range / 20-day mean) keeps 51.5% of pair-days at the 0.9... | struck (T575) |
| T489 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | blocked | V1 partial 50% at 2R, corrected clock => NOT RUN: neither reading reproduces the ledger. Stop unchanged: dev -0.0063R t -0.88; stop to breakeven: dev -0.0092R t -1.09. Ledger T409 has dev +0.117R t... |  |
| T490 | ORB exit logic | GBPUSD+GBPJPY ORB M1 | run | V2 trail 1.5R/1.0R and V3 time-0.5R-60min, corrected clock => V2 and V3 stay worse than V0 in every period on both clocks: V2 paired diff -0.021R t -2.12 (old) -0.016R t -1.75 (corrected); V3 -0.04... |  |
| T491 | big-figure barrier | GBPUSD | run | fade approach, reconstruction, corrected clock => RECONSTRUCTION, counted as a new trial. Old clock -0.1189R t -2.57 (ledger T479 -0.1288 t -3.49, close enough to accept the reading) -> corrected -... |  |
| T492 | big-figure barrier | GBPJPY | run | fade approach, reconstruction, corrected clock => RECONSTRUCTION. Old clock +0.0190R t 0.36 (ledger T480 +0.0813 t 1.87: same sign, weaker) -> corrected -0.0075R t -0.14. The one near-miss in this ... |  |
| T493 | big-figure barrier | GBPUSD | run | follow the break, reconstruction, corrected clock => RECONSTRUCTION, does NOT reproduce the ledger cell: my first-event rule gives n 826 against T481 n 4628, so the ledger traded every crossing. Ol... |  |
| T494 | big-figure barrier | GBPJPY | run | follow the break, reconstruction, corrected clock => RECONSTRUCTION. Old -0.0660R t -0.53 -> corrected -0.0233R t -0.18. Dead both |  |
| T495 | session range breakout | GBPUSD+GBPJPY ORB | run | base book V0, both clocks (engine anchor) => engine anchor. Old clock 2015-2024 unfiltered +0.0731R n 4935 sh 0.84 maxdd -67.6R against ledger T357 +0.067R n 5159 sh 0.78 maxdd -67.4R. Corrected: +... |  |
| T496 | sweep and reclaim | GBPUSD+GBPJPY M1 | blocked | sweep and reclaim, corrected clock => NOT RUN: the sweep level is not stated in the ledger row and the family is cost-dominated (gross -0.012/+0.006/-0.037 across periods, cost 0.054-0.059R = the w... |  |
| T497 | own retest, 9 Dec 2026, programme exit engine on the corr... | GBPUSD+GBPJPY ORB M1 | run | ORB exit logic => exit_engine.py on m1_lib_fixed, minbars 470, n 10190. V0 +0.0849R sh 1.07 t 4.90; V1 +0.2043R sh 2.83 t 12.96; V2 +0.0688R; V3 +0.0571R. Paired V1-V0 +0.1194R t 14.70 (dev +0.1350... | struck (T506) |
| T498 | own retest, 9 Dec 2026, condition-4 pass simulation | GBPUSD+GBPJPY ORB M1 | run | ORB exit logic => V1 clears condition 4 both ways. Own ceiling: V0 26.59% V1 50.79%. Fixed risk at V0 0.3720%: V0 26.59% V1 44.05% (year-bootstrap CI 35.71-51.98). Zero-edge baseline 9.52%. Path: V... |  |
| T499 | own retest, 9 Dec 2026, sweep_engine on the corrected clock | GBPUSD+GBPJPY M1 | run | sweep and reclaim => sweep_engine.py on the corrected panel, MIN_BARS_RANGE 400, signal window 16:00-19:00 London, flat 21:00, n 9,479 trades. Every one of the 18 cells is negative: GBPUSD -0.083 t... |  |
| T500 | own retest, 9 Dec 2026, prior_R conditioning on the corre... | GBPUSD+GBPJPY ORB | blocked | ORB regime conditioning => BLOCKED pending the stored column, not a failed reproduction. My prior_R rebuild is not the book's variable: it keeps 51.5% of pair-days at the 0.9074 cut against the led... | struck (T575) |
| T501 | own retest, 9 Dec 2026, stored prior_R column, 2025 slice | GBPUSD+GBPJPY ORB, 2025 universe 514 ... | run | ORB regime conditioning => The conditioning survives and is stronger on the corrected clock. All 514: old +0.0213R, corrected -0.0247R. Kept 144: old +0.2815R, corrected +0.4199R. Excluded 370: old... | struck (T575) |
| T502 | own retest, 9 Dec 2026, stored prior_R full period, corre... | GBPUSD+GBPJPY ORB, 10,808-row correct... | run | ORB regime conditioning => REPRODUCES AND HOLDS. 2015-2024 quintile means -0.1950 / -0.1202 / +0.0618 / +0.4321 / +0.6419 against ledger T363-T367 -0.211 / -0.142 / +0.063 / +0.428 / +0.591: monoto... | struck (T575) |
| T503 | own test, 9 Dec 2026, parent request (he asked about Nasd... | NAS100 (HistData NSXUSD M1), 2010-11-... | run | opening range breakout => DEAD. n 3,391 sessions, net V0 -0.0118R t -0.77; gross +0.0225R against mean cost 0.0342R, so the round turn alone kills it. Filtered prior_R>0.9074 (1,786 trades, 53% of ... |  |
| T504 | own test, 9 Dec 2026, same mapping, 30-minute range | NAS100 (HistData NSXUSD M1), 2010-11-... | run | opening range breakout => DEAD. n 3,497, net V0 +0.0065R t +0.31; gross +0.0510R against mean cost 0.0446R. Filtered (1,839 trades): -0.0066R t -0.24. V1 2R partial +0.0052R unfiltered, -0.0129R fi... |  |
| T505 | own diagnostic, 9 Dec 2026: is it the hour or the instrument | NAS100 (HistData NSXUSD M1), 2010-11-... | run | opening range breakout => DEAD, and it says the instrument is the problem, not the hour. n 3,799, net V0 -0.0119R t -0.37, gross +0.0747R against mean cost 0.0865R (the London pre-US range is narro... |  |
| T506 | own audit, 9 Dec 2026, after the other two engines reconc... | GBPUSD+GBPJPY ORB, corrected book | blocked | exit variant (50% partial at 2R) => MY V1 ENGINE IS WITHDRAWN; the V1 numbers in T497 do not stand. The identity half-at-2R = (clock + full-at-2R)/2 holds on 9,786 of 10,190 rows and fails on 404 (... |  |
| T507 | YouTube: Algobot, "New York FVG Window Strategy: Exact 10... | GBPUSD and GBPJPY, 2005-2025, correct... | run | fair value gap continuation in a fixed hour => DEAD AT THE FIRST GATE, gross against its own round turn. flat at 16:00 NY: GBPUSD n 408 gross -0.0434R cost 0.1733R net -0.2167R t -3.13; GBPJPY n 36... |  |
| T508 | Reddit r/InnerCircleTraders, u/Individual_Fall3049, 1pncl... | XAUUSD, 2009-03-15 to 2025-12-31, cor... | run | opening range breakout with fair value gap => DEAD AT THE FIRST GATE. Train 2009-2016 n 1,971 gross -0.0297R cost 0.0746R net -0.1043R t -4.17. VALIDATION 2017-2025 n 2,224 gross +0.0019R cost 0.06... |  |
| T509 | Reddit r/InnerCircleTraders, u/Individual_Fall3049, 1pncl... | XAUUSD, 2009-03-15 to 2025-12-31, cor... | run | opening range breakout with fair value gap => DEAD AT THE FIRST GATE. Train n 1,902 gross -0.0254R cost 0.0593R net -0.0847R t -3.95. VALIDATION n 2,133 gross +0.0238R cost 0.0546R net -0.0309R t -... |  |
| T510 | Reddit r/InnerCircleTraders, u/Individual_Fall3049, 1pncl... | XAUUSD, 2009-03-15 to 2025-12-31, cor... | run | opening range breakout with fair value gap => DEAD AT THE FIRST GATE. Train n 1,936 gross -0.0323R cost 0.0683R net -0.1006R t -4.33. VALIDATION n 2,159 gross +0.0157R cost 0.0630R net -0.0474R t -... |  |
| T511 | Reddit r/InnerCircleTraders, u/Individual_Fall3049, 1pncl... | XAUUSD, 2009-03-15 to 2025-12-31, cor... | run | opening range breakout with fair value gap => DEAD AT THE FIRST GATE. Train n 1,593 gross -0.0234R cost 0.0659R net -0.0893R t -3.42. VALIDATION n 1,756 gross +0.0085R cost 0.0609R net -0.0524R t -... |  |
| T512 | Reddit r/InnerCircleTraders, u/Individual_Fall3049, 1pncl... | XAUUSD, 2009-03-15 to 2025-12-31, cor... | run | opening range breakout with fair value gap => DEAD AT THE FIRST GATE. Train n 1,569 gross -0.0301R cost 0.0634R net -0.0936R t -3.69. VALIDATION n 1,720 gross +0.0226R cost 0.0590R net -0.0363R t -... |  |
| T513 | own correction, 9 Dec 2026: target-hit bug in my harness | GBPUSD and GBPJPY, 2005-2025 | run | fair value gap continuation in a fixed hour => CORRECTS T507. The target test read the HIGH for both directions, so short trades could never register a 2R target; they all died on the stop or the c... |  |
| T514 | own correction, 9 Dec 2026: same target-hit bug | XAUUSD, 2009-03-15 to 2025-12-31 | run | opening range breakout with fair value gap => CORRECTS T508-T512. Corrected validation 2017-2025, gross / cost / net: 15m base n 2,224 +0.0194 / 0.0683 / -0.0489 t -2.14; 30m base n 2,133 +0.0333 /... |  |
| T515 | documented family, own test, 9 Dec 2026 | GBPUSD, GBPJPY, EURUSD, USDJPY, USDCH... | run | sweep and reclaim of a prior session extreme => DEAD AT THE FIRST GATE. Train 2005-2015 n 24,798 gross -0.1790R cost 0.1832R net -0.3621R t -40.59. VALIDATION 2016-2025 n 23,418 gross -0.0489R cost... |  |
| T516 | own audit, 9 Dec 2026: two more bugs in my own walk | all families run tonight | blocked | harness => CORRECTS T513, T514 AND T515, AND SUPERSEDES T507. Two further defects, both found by checking the exit mix rather than trusting the totals. (1) The stop test read the LOW for both direc... |  |
| T517 | documented family, stop fine-tuned, 9 Dec 2026 | GBPUSD, GBPJPY, EURUSD, USDJPY, USDCH... | run | opening range breakout with a volatility stop => DEAD, AND IT ANSWERS THE QUESTION THE OTHER WAY. Train 2005-2015 n 22,410 gross -0.0161R cost 0.0958R net -0.1119R t -11.81. VALIDATION 2016-2025 n ... |  |
| T518 | documented family, own test, 9 Dec 2026 | GBPUSD, GBPJPY, EURUSD, USDJPY, USDCH... | run | gap behaviour => DEAD AS AN EXECUTABLE IDEA, and the reason is the interesting part. Entering at the Sunday open: train n 2,044 gross +0.0438R cost 0.0053R net +0.0385R t +4.10; VALIDATION n 1,489 ... |  |
| T519 | own diagnostic, 9 Dec 2026: is the FVG condition the killer | XAUUSD, 2009-2025 | run | opening range breakout => NO CELL CLEARS, AND THE FVG IS NOT THE PROBLEM. Validation 2017-2025: FVG + range stop n 2,221 gross +0.0251 cost 0.0682 net -0.0431 t -1.92; FVG + ATR stop n 2,221 gross ... |  |
| T520 | documented family, own test, 9 Dec 2026 | NDX100, SPX500, GER40, FTSE100, JP225... | run | day-of-week effect => DEAD. Pooled across the six indices, 17,242 sessions: Monday gross +1.99bp against a 2.00bp round turn, net -0.01bp t -0.01; Friday gross -0.15bp net -2.14bp t -1.60. Both hal... |  |
| T521 | documented family, own test, 9 Dec 2026 | 8 FX majors 2005-2025, XAUUSD 2009-20... | run | short-term reversal => DEAD, AND THE NULL IS VERY CLEAN. 8,381 signals. Fade: train n 3,800 gross +0.0010ATR cost 0.0119 net -0.0109 t -0.51; VALIDATION n 4,581 gross +0.0009ATR cost 0.0113 net -0.... |  |
| T522 | documented family, own test, 9 Dec 2026 | AUDUSD vs NZDUSD, EURUSD vs GBPUSD, 2... | run | relative value / pairs => DEAD, SIGN UNSTABLE. AUDUSD/NZDUSD: train n 67 gross -26.63bp net -28.23bp t -1.50; VALIDATION n 73 gross -2.11bp net -3.71bp t -0.32. EURUSD/GBPUSD: train n 76 gross -1.8... |  |
| T523 | own test, 9 Dec 2026: does the cable regime gate travel | XAUUSD 15-minute 09:30 NY opening ran... | run | regime conditioning => THE GATE DOES NOT TRAVEL, AND IF ANYTHING IT INVERTS. Validation 2017-2025 n 1,945: kept prior_R>0.9074 n 991 gross -0.0118R cost 0.0652 net -0.0770R t -2.36; excluded n 954 ... |  |
| T524 | documented family, own test, 9 Dec 2026 | NDX100, SPX500, GER40, FTSE100, JP225... | run | calendar effect => DEAD. Train 2010-2016: window n 370 gross -6.14bp cost 2.55 net -8.69bp t -0.67, rest of month n 365 gross +96.79bp net +94.23bp t +4.78. Validation 2017-2025: window n 535 gross... |  |
| T525 | own test, 9 Dec 2026 (baseline of the gate test) | USDJPY, GBPJPY, EURUSD, USDCHF, USDCA... | alive (candidate) | opening range breakout => ALIVE ON THE TWO YEN PAIRS ONLY. Validation 2016-2025 net R per trade: USDJPY n 2452 gross +0.1691 cost 0.0461 net +0.1230 t 3.49 hit 40.7% max DD -41.7R +301.7R total; GB... |  |
| T526 | own test, 9 Dec 2026 | EURUSD, USDJPY, USDCHF, USDCAD, AUDUS... | dead | regime filter => DEAD. The gate does not transfer: on no pair does the kept cell beat the excluded cell in validation. USDJPY kept +0.1036 vs excluded +0.0107 (kept better, the one positive), EURUS... | struck (T575) |
| T527 | own test, 9 Dec 2026 | USDJPY, GBPJPY | alive (candidate) | cost restatement => COST RESTATEMENT, T525 UNCHANGED. Mean risk 17.8bp USDJPY and 26.3bp GBPJPY, so the modelled cost (0.82bp and 1.12bp) was close to the real one, not optimistic. At the live quot... |  |
| T528 | own test, 9 Dec 2026 | GBPUSD | screen only, noth... | parameter screen on the live book => SCREEN. Validation 2016-2025 net R per trade, range width by exit hour: 30m 15:00 +0.0897 t 2.35, 30m 16:00 +0.1070 t 2.57, 30m 17:00 +0.0852 t 2.02; 45m 15:00 ... | struck (T575) |
| T529 | own test, 9 Dec 2026 | USDJPY, GBPJPY | dead (the screen ... | out-of-instrument check of the T528 screen => The range-width gradient does not appear on the yen pairs. Validation net R: USDJPY 30m +0.1126 t 2.56, 45m +0.1229 t 3.22, 60m +0.1230 t 3.49, 90m +0.... | struck (T575) |
| T530 | own test, 9 Dec 2026 | GBPUSD | confirms the live... | single preregistered gate-cut test => POSITIVE, AND ABOUT THE BOOK RATHER THAN A NEW SETUP. Validation 2016-2025 net R per trade: unfiltered +0.0581 t 1.87 (n 2459); kept prior_R>0.9074 +0.5508 t 7... | struck (T575) |
| T531 | own test, 9 Dec 2026 | GBPUSD | dead as a trade, ... | single preregistered second-session test => The gate transfers to a second session but the session is not worth trading. Validation 2016-2025 net R per trade: unfiltered +0.0007 t 0.03 (n 2352); ke... | struck (T575) |
| T532 | reconciliation, 9 Dec 2026 | USDJPY, GBPJPY | open, attribution... | engine disagreement on USDJPY => RECONCILIATION. Panel: raw HistData zips, naive stamp localised to America/New_York then converted to Europe/London, verified on every pair by the Friday stamp test... |  |
| T533 | reconciliation closed, 9 Dec 2026 | USDJPY, GBPJPY | alive (candidate)... | engine agreement and skip-rule check => RECONCILIATION CLOSED. The recorder found the defect on its side: its npz panel is stamped London wall clock but labelled UTC, so its yen session ran 07:00-0... |  |
| T534 | correction and risk profile, 9 Dec 2026 | USDJPY, GBPJPY, GBPUSD | alive (candidate)... | headline restatement => HEADLINE CORRECTED. The yen figure is USDJPY unfiltered net +0.1072R per trade, t 3.14, n 2571, total +275.7R over 2016-2025. The +0.1230R in T525 is the 470-of-480-bar cove... |  |
| T535 | retrospective, 9 Dec 2026 | GBPUSD, USDJPY, GBPJPY | record | drawdown table for every survivor => DRAWDOWN BASIS, validation 2016-2025, one trade a day. cable gated prior_R>0.9074 n 724 net +0.5508R total +398.8R maxDD -23.1R (17.3% at 0.75%, 0.43% for a 10%... | struck (T575) |
| T536 | correction, 9 Dec 2026 | GBPUSD, USDJPY, GBPJPY | record | annual figure convention and sweep conclusion => CONVENTION FIXED: annual figures are compounded. T535 reported 17.3%/yr for gated cable, which was the linear figure; the compounded figure for the ... | struck (T575) |
| T537 | published ideas, 9 Dec 2026 | NDX100, SPX500, gold | screen | pre-screen only => PRE-SCREEN, ratios of median opportunity to round turn. RSI(2)<10 with a 3-day hold: NDX100 31.7bp against 1.1bp = 29x, SPX500 27.1bp against 3.3bp = 8.2x, gold 10.9bp against 1.... |  |
| T538 | published idea, Connors RSI(2), 9 Dec 2026 | NDX100, SPX500 | alive (candidate) | mean reversion => FIRST PUBLISHED IDEA TONIGHT TO SURVIVE. Validation 2017-2025: NDX100 n 424 mean +87.0bp net per trade t 8.31 median +91.2bp hold 3.0 days maxDD -1687bp (16.9% of index, return-to... |  |
| T539 | stress test, 9 Dec 2026 | Nasdaq Composite daily 1971-2025 (FRE... | alive but regime ... | regime and crash test on the index itself => STRESS TEST. On the Nasdaq Composite daily back to 1971 the rule survives every crash in the record and fails an entire era. Crash years: 2000 +160.8bp ... |  |
| T540 | published idea, Moskowitz-Ooi-Pedersen time-series moment... | Nasdaq Composite 1971-2025, NDX100, S... | dead | trend following => DEAD ON THE BENCHMARK, NOT ON ITS OWN MEAN. Nasdaq Composite 1971-2025: +75.0bp a month t 3.20 over 658 months, ret/DD 8.50, and positive in every era (1971-89 +67.6 t 1.76, 1990... |  |
| T541 | retrospective, 9 Dec 2026 | GBPUSD, USDJPY, GBPJPY | record | long share and benchmark on every survivor => LONG SHARE AND BENCHMARK, validation 2016-2025. cable gated prior_R>0.9074: n 724, long share 47.2%, long +0.5793R, short +0.5252R, both +0.5508R, and ... | struck (T575) |
| T542 | overnight drift, 9 Dec 2026 | NDX100, SPX500, gold | dead | pre-screen only => PRE-SCREEN FAIL, and the failure is instructive. NDX100 overnight +5.06bp a day t 3.38 against 1.16bp of cost, ratio 4.4 to 1, so it clears the ratio screen. But buy-and-hold on ... |  |
| T543 | opening-range grid, 9 Dec 2026 | GBPUSD, EURUSD, USDJPY, USDCHF, USDCA... | dead as a family,... | opening range breakout, systematic family => GRID COMPLETE, 126 CELLS, ROWS NOT FINDINGS. Stated before running: 14 instruments x range width 30/60/90 minutes x exit 15:00/16:00/17:00 London = 126 ... |  |
| T544 | best alternative found so far, 9 Dec 2026 | USDJPY | research result, ... | opening range breakout, alternative to the book => BEST ALTERNATIVE FOUND SO FAR, and the evidence is the plateau rather than the peak. Nine of nine USDJPY cells are positive in both halves of the ... |  |
| T545 | cost model correction, 9 Dec 2026 | NDX100, SPX500, GER40, FTSE100, JP225... | record | standing flag on index and gold rows => COST IS AN UPPER BOUND ON EVERY INDEX ROW AND EVERY GOLD ROW IN THIS LEDGER. The sweep charges one index point round turn: NAS100 0.67bp at 15,000, SPX500 2.... |  |
| T546 | instrument coverage, 9 Dec 2026 | 21 FX crosses, WTIUSD, BCOUSD, DJI30,... | record | what the sweep can and cannot see => INSTRUMENT COVERAGE, checked live 9 Dec 2026. FETCHED: the 21 FX crosses (AUDCAD AUDCHF AUDJPY AUDNZD CADCHF CADJPY CHFJPY EURGBP EURAUD EURCAD EURCHF EURJPY EU... |  |
| T547 | panel coverage, 9 Dec 2026 | 21 FX crosses, WTIUSD, BCOUSD | record | what each new panel actually spans => PANEL COVERAGE FOR THE 23 INSTRUMENTS ADDED TODAY, built from the HistData zips with the corrected New York local stamp, every file zip-tested. AUDCAD 2007-09-... |  |
| T548 | market intraday momentum, Gao-Han-Li-Zhou, 9 Dec 2026 | SPX500, NDX100, GER40, FTSE100, JP225... | dead as a family,... | intraday momentum and reversal => DEAD AS A FAMILY ON MAGNITUDE, AND THE SIGN OF THE EFFECT IS CONFIRMED. Grid stated before the run: 6 instruments each anchored on its own cash session in its own ... |  |
| T549 | opening-range grid extended to the full instrument set, 9... | 37 instruments: 8 majors, 21 FX cross... | dead as a family ... | opening range breakout, systematic family => GRID COMPLETE, 333 CELLS, 37 INSTRUMENTS, ROWS NOT FINDINGS BUT ONE LEAD. Stated before the run: 37 instruments (8 majors, 21 FX crosses, GBPJPY, gold, ... |  |
| T550 | fade of the London opening-range breakout on the FX cross... | 21 FX crosses | dead | opening range breakout, mirror arm => dead, and the mirror is dead for the cost-per-R reason rather than the absence of an effect"DEAD, AND IT KILLS THE ONE LEAD T549 PRODUCED. Grid stated before t... |  |
| T551 | the blend: gated cable book plus the USDJPY arm, 9 Dec 2026 | GBPUSD gated prior_R>0.9074, USDJPY 9... | not a survivor; e... | portfolio construction against the challenge target => NOT A SURVIVOR, AND IT PRODUCES THE ARITHMETIC OF THE TARGET RATHER THAN A CANDIDATE. Grid stated before the run: the gated cable book plus th... | struck (T575) |
| T552 | first-passage view, weights x risk, 9 Dec 2026 | GBPUSD gated prior_R>0.9074, USDJPY 9... | not a survivor; e... | portfolio construction against the challenge target => FIRST-PASSAGE VIEW OF THE WEIGHT AND RISK GRID, 20 CELLS, AND A DEFECT FOUND IN THE CLOSED FORM. Stated before the run: weights 0/25/50/100 pe... | struck (T575) |
| T553 | training-chosen cell reported blind on validation, 9 Dec ... | GBPUSD gated prior_R>0.9074, USDJPY 9... | the target is rea... | portfolio construction against the challenge target => DISCIPLINE RUN: THE CELL WAS CHOSEN ON TRAINING AND REPORTED BLIND ON VALIDATION, AND IT HOLDS. Stated before the run: weights 0/0.25/0.50/0.7... | struck (T575) |
| T554 | three-arm grid, training-first, 9 Dec 2026 | GBPUSD gated, USDJPY 90m/16h, plus GE... | the third arm add... | portfolio construction against the challenge target => THREE-ARM GRID, 24 CELLS, TRAINING-FIRST, AND THE THIRD ARM DOES NOT MOVE THE TARGET. Stated before the run: base is the book at 1.00 plus USD... | struck (T575) |
| T555 | gate audit, 9 Dec 2026 | GBPUSD | record | standing flag on the cable gate and on every row that rests on it => STANDING FLAG ON THE CABLE GATE AND ON EVERY ROW THAT RESTS ON IT. The prior_R series /downloads/prior_R_2005_2025-59000922.csv ... | struck (T575) |
| T556 | gate audit, 9 Dec 2026 | GBPUSD, USDJPY | record | standing flag corrected: the gate rule is known, the substitute-filter evidence is withdrawn | struck (T575) |
| T557 | gate audit, 9 Dec 2026 | GBPUSD, USDJPY | run | does the target survive the a priori cut of 1.0 instead of the fitted 0.9074 | struck (T575) |
| T558 | sweep, 9 Dec 2026 | 8 majors | dead as a family,... | overnight reversal, fade an outsized intraday move and hold 1-3 days => OVERNIGHT REVERSAL, DEAD AS A FAMILY, AND THE FIRST FAMILY RUN UNDER THE RESTATED OBJECTIVE. The objective is now the highest... |  |
| T559 | sweep, 9 Dec 2026 | 8 majors | no candidate; USD... | intraday mean reversion at a fixed clock, fade an outsized hourly move |  |
| T560 | sweep, 9 Dec 2026 | USDCAD | record | correction of the correlation figures in T559 => CORRECTION TO THE THREE CORRELATIONS QUOTED IN T559, WHICH STANDS AS WRITTEN. T559 quoted the daily correlations of the USDCAD k2.5 s1.0 exit-17:00 ... |  |
| T561 | sweep, 9 Dec 2026 | USDCAD, GBPUSD, USDJPY | no acceptable lif... | marginal test of the USDCAD lead against the two-arm book => MARGINAL TEST ON THE USDCAD LEAD, AND THE GUARD EARNS ITS KEEP: NO ACCEPTABLE LIFT. Stated before the run: add the USDCAD k2.5 s1.0 exit... | struck (T575) |
| T562 | sweep, 9 Dec 2026 | USDCHF, CADCHF, CADJPY, AUDCAD, GBPCA... | dead as a family;... | neighbour check on the USDCAD corner; family closed => NEIGHBOUR CHECK ON THE USDCAD CORNER: IT DOES NOT SURVIVE, AND THE FAMILY CLOSES. Grid stated before the run: the same construction (fade an h... |  |
| T563 | slippage work, 9 Dec 2026 | GBPUSD | record; the 17.3 ... | how much slippage the cable gate can absorb before the target moves => SLIPPAGE ON THE LIVE TAPE, AND HOW MUCH COST THE 17.3 CAN ABSORB. Two measurements. FIRST, THE FILL RULE ALREADY IN THE BOOK. ... | struck (T575) |
| T564 | sweep, 9 Dec 2026 | EURAUD, GBPAUD, AUDCHF, NZDJPY, CHFJP... | dead in both dire... | continuation mirror of the hourly-excess construction, on untouched instruments |  |
| T565 | sweep, 9 Dec 2026 | FX panel | dead on the drawd... | daily Donchian continuation across the FX panel, and the status of the harness GBPJPY claim |  |
| T566 | sweep, 9 Dec 2026 | FX panel | dead on the bar; ... | mechanical proxy for the Elliott wave-3 claim the user sent => ELLIOTT WAVE-3 CLAIM, MECHANICAL PROXY, DEAD ON THE BAR AND ON FREQUENCY. Source: a self-reported Reddit post the user sent, 13 points... |  |
| T567 | sweep, 9 Dec 2026 | 8 majors run, 21 crosses stated and u... | dead on the major... | overnight and intraday session split, the first family chosen for frequency rather than for edge |  |
| T568 | sweep, 9 Dec 2026 | 29 FX pairs | dead on the drawd... | Donchian 55/20, the a priori second set for the T565 family => DONCHIAN 55/20, THE FORMALITY SET FOR T565, SAME ANSWER. Grid stated before the run as its own cell with its own bar: Donchian 55-day ... |  |
| T569 | user statement, 9 Dec 2026 | XAUUSD | dead: does not be... | gold session momentum in the US-morning block, against its mirror and against buy-and-hold |  |
| T570 | challenge rules verified, 9 Dec 2026 | GBPUSD, USDJPY | the no-deadline c... | the same cells with no time limit, as a second scenario beside the 60-day one | struck (T575) |
| T571 | challenge rules verified, 9 Dec 2026 | AUDNZD, GBPJPY | neither flips: bo... | unclocked re-run of the two families killed on frequency => DO THE FREQUENCY CLOSURES FLIP WITHOUT THE CLOCK? NO, AND THE ESTIMATE IN T570 WAS TOO KIND TO THEM. Rebuilt the two best per-trade serie... |  |
| T572 | "parent instruction, 9 Dec 2026: measure the cross-sectio... | 29 FX pairs | dead: no cell has... | one simultaneous z-score rule across the whole 29-pair FX panel => MULTI-PAIR PANEL, ONE RULE ACROSS 29 FX PAIRS: NO CELL HAS AN EDGE, AND THE FREQUENCY THE COUNT PROMISED IS ABOUT TWO INDEPENDENT ... |  |
| T573 | "parent instruction, 9 Dec 2026: the sequential non-overl... | GBPUSD, USDJPY | the headline fram... | the challenge process itself, run sequentially on the actual trade sequence | struck (T575) |
| T574 | "parent instruction, 9 Dec 2026: write the closing row fo... | GBPUSD, USDJPY, and the families clos... | the cable book al... | the night closed: which configuration stands, and why every other family is dead | struck (T575) |
| T575 | independent rebuild finding, 9 Dec 2026, plus the provena... | GBPUSD, GBPJPY | the gate is quara... | the stored cable gate is withdrawn as a look-ahead artefact, and every row that rests on it |  |
| T576 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD+GBPJPY ORB | WITHDRAWN, see T575 | flag on T488: ORB regime conditioning => T488 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the S38 quintile conditioning measured on ... |  |
| T577 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD+GBPJPY ORB | WITHDRAWN, see T575 | flag on T500: ORB regime conditioning => T500 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the S38 row blocked pending the stored col... |  |
| T578 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD+GBPJPY ORB, 2025 universe 514 ... | WITHDRAWN, see T575 | flag on T501: ORB regime conditioning => T501 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the quintile and cut at 1.0 on the stored ... |  |
| T579 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD+GBPJPY ORB, 10,808-row correct... | WITHDRAWN, see T575 | flag on T502: ORB regime conditioning => T502 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the quintiles fitted on 2005-2014 and repo... |  |
| T580 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | EURUSD, USDJPY, USDCHF, USDCAD, AUDUS... | WITHDRAWN, see T575 | flag on T526: regime filter => T526 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the gate transferred to the other majors. The stored... |  |
| T581 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD | WITHDRAWN, see T575 | flag on T528: parameter screen on the live book => T528 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the parameter screen on the live... |  |
| T582 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | USDJPY, GBPJPY | WITHDRAWN, see T575 | flag on T529: out-of-instrument check of the T528 screen => T529 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the out-of-instrument c... |  |
| T583 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD | WITHDRAWN, see T575 | flag on T530: single preregistered gate-cut test => T530 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the preregistered single cut at... |  |
| T584 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD | WITHDRAWN, see T575 | flag on T531: single preregistered second-session test => T531 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the second-session gate t... |  |
| T585 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY, GBPJPY | WITHDRAWN, see T575 | flag on T535: drawdown table for every survivor => T535 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the drawdown table for every sur... |  |
| T586 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY, GBPJPY | WITHDRAWN, see T575 | flag on T536: annual figure convention and sweep conclusion => T536 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the annual figure co... |  |
| T587 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY, GBPJPY | WITHDRAWN, see T575 | flag on T541: long share and benchmark on every survivor => T541 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the long-share and benc... |  |
| T588 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD gated prior_R>0.9074, USDJPY 9... | WITHDRAWN, see T575 | flag on T551: portfolio construction against the challenge target => T551 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the first blen... |  |
| T589 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD gated prior_R>0.9074, USDJPY 9... | WITHDRAWN, see T575 | flag on T552: portfolio construction against the challenge target => T552 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the blend fron... |  |
| T590 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD gated prior_R>0.9074, USDJPY 9... | WITHDRAWN, see T575 | flag on T553: portfolio construction against the challenge target => T553 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the blend row ... |  |
| T591 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD gated, USDJPY 90m/16h, plus GE... | WITHDRAWN, see T575 | flag on T554: portfolio construction against the challenge target => T554 IS WITHDRAWN, AND THE ORIGINAL ROW STANDS UNEDITED BELOW IT AS THE RECORD OF WHAT WAS BELIEVED. It rested on the three-arm ... |  |
| T592 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD | WITHDRAWN, see T575 | flag on T555: standing flag on the cable gate and on every row that rests on it |  |
| T593 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY | WITHDRAWN, see T575 | flag on T556: standing flag corrected: the gate rule is known, the substitute-filter evidence is withdrawn |  |
| T594 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY | WITHDRAWN, see T575 | flag on T557: does the target survive the a priori cut of 1.0 instead of the fitted 0.9074 |  |
| T595 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | USDCAD, GBPUSD, USDJPY | WITHDRAWN, see T575 | flag on T561: marginal test of the USDCAD lead against the two-arm book |  |
| T596 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD | WITHDRAWN, see T575 | flag on T563: how much slippage the cable gate can absorb before the target moves |  |
| T597 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY | WITHDRAWN, see T575 | flag on T570: the same cells with no time limit, as a second scenario beside the 60-day one |  |
| T598 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY | WITHDRAWN, see T575 | flag on T573: the challenge process itself, run sequentially on the actual trade sequence |  |
| T599 | gate withdrawal, 9 Dec 2026, on the parent instruction to... | GBPUSD, USDJPY, and the families clos... | WITHDRAWN, see T575 | flag on T574: the night closed: which configuration stands, and why every other family is dead |  |
| T600 | parent instruction, 9 Dec 2026, to correct the direction ... | none | correction, record | correction: the flag rows T576 to T599 point at the original row above them, not below |  |
| T601 | FXCM public M1 2023 pull, 9 Dec 2026, on the parent instr... | GBPUSD, USDJPY | record, baseline ... | 2023 hole patch and the ungated baseline it defines => THE 2023 HOLE IS PATCHED AND THE UNGATED BOOK IS RE-MEASURED ON THE PATCHED DATA. The clock is at offset 0: against the HistData August 2023 o... |  |
| T602 | repair of a quoting defect in the T550 row, 9 Dec 2026 | none | correction, record | record integrity, no number and no status touched => REPAIR OF A QUOTING DEFECT IN T550, DISCLOSED BECAUSE THE FILE WAS TOUCHED. The T550 note carried one unescaped double quote, which split that r... |  |
| T603 | parent instruction, 9 Dec 2026, to establish what pass ra... | GBPUSD | control, record | control, not a strategy => WHAT THE PASS RATE OF A NO-EDGE BOOK IS, IN THIS ENGINE, ON THE PATCHED BOOK HELD OUT 2016-2025. The real book: 57 started, 27 passed, 29 floor, 0 daily, 1 censored, 48.2... |  |
| T604 | parent instruction, 9 Dec 2026, to test the auditor's cla... | GBPUSD | diagnostic, record | diagnostic on the existing book, not a strategy => THE AUDITOR'S FEED EXPLANATION IS QUANTITATIVELY PLAUSIBLE AT THE MAGNITUDE THEY NAME, AND THAT IS THE PROBLEM. Exit price reconstructed from g0 a... |  |
| T605 | prereg_fix_reversal.md, written 9 Dec 2026 before any run... | GBPUSD, EURUSD, USDJPY | dead | 16:00 London fix reversal => DEAD. ALL 54 CELLS HAVE NEGATIVE MEAN NET R. The reversal side is positive GROSS in every cell, from +0.0141R to +0.0307R, but the round turn is 0.0280R to 0.0462R of R... |  |
| T606 | parent instruction, 9 Dec 2026, to test whether the book'... | GBPUSD | diagnostic, record | diagnostic on the existing book => THE EDGE IS NOT A CLOCK ARTIFACT AND IT DECAYS SLOWLY. Held out 2016-2025, 2,569 trades, exit minute then win rate then mean net R: -60 41.49 percent +0.0489R; -3... |  |
| T607 | parent instruction, 9 Dec 2026, to test a realistic rando... | GBPUSD | diagnostic, record | diagnostic on the existing book => THE BOOK SURVIVES REALISTIC EXECUTION AND DOES NOT SURVIVE THREE PIPS ON THE STOPS. Held out 2016-2025. Random spread 0.5 to 1.5 pips, 200 repetitions: on short e... |  |
| T608 | parent instruction, 9 Dec 2026, after the platform's deal... | GBPUSD | diagnostic, record | diagnostic, execution against implementation => T |  |
| T609 | parent instruction 9 Dec 2026 05:46-05:47, EA source read... | GBPUSD | confirmed | diagnostic, clock input and implementation fidelity => MIRROR CONFIRMED, and the confirmation is quantitative, not narrative. On the 554 days where his side differs from the intended 08:00-09:00 Lo... |  |
| T610 | derived from T608 and T609 for the corrected build | GBPUSD | forecast | forecast, not a trial => WHAT A CORRECTED RERUN SHOULD PRODUCE, stated as a range because a single number would be false precision. Per trade: +0.045R to +0.068R after cost, win rate 38% to 40%, ab... |  |
| T611 | found 9 Dec 2026 while running T612, before any cell was ... | EURUSD, GBPUSD, USDJPY | disclosed and fixed | disclosure, code defect => DEFECT FOUND AND FIXED BEFORE ANY NUMBER WAS USED. The first run of the reclaim builder printed 100.00% win rates with mean net +0.97R and +1.97R at the 1R and 2R exits a... |  |
| T612 | prereg_sweep_reclaim.md, written before the run; amended ... | EURUSD, GBPUSD, USDJPY | one live cell, fa... | liquidity, prior-session sweep and reclaim => THE FAMILY IS DEAD ON TWO OF THREE PAIRS AND TOO SLOW ON THE THIRD. GBPUSD reclaim: every cell is negative after cost at both 1R and 2R (best is k20 1R... |  |
| T613 | prereg_roundnumber.md, written before any number was comp... | GBPUSD, EURUSD, USDJPY | dead | liquidity, round-number sweep and reclaim => DEAD, NO CELL PASSES. Not one reclaim cell is positive on both halves with a held-out mean above the patched book +0.0678R. The nearest miss is GBPUSD w... |  |
| T614 | prereg_vwap.md, written before any number was computed | GBPUSD, EURUSD, USDJPY | dead on cost, two... | mean reversion, session time-weighted average deviation => DEAD ON ITS OWN COST GATE, AND TWO DEFECTS IN MY BUILDER. With the stop at the entry bar extreme, median cost was 0.5044R on GBPUSD, 0.462... |  |
| T615 | prereg_vwap_v2.md, written after v1 and before any v2 number | GBPUSD, EURUSD, USDJPY | not evaluable, on... | mean reversion, session time-weighted average deviation => THE VWAP-TOUCH EXIT IS DEGENERATE AND THE OTHER TWO EXITS ARE FLAT TO NEGATIVE. The defect check flagged 13 cells above 95% win or with ze... |  |
| T616 | direct request from main 9 Dec 2026 06:06, after he asked... | GBPUSD; GBPUSD + 0.50 x USDJPY blend | current | validation, frame provenance and risk ladder => TWO BOARDS WERE BEING QUOTED AS ONE. The file built at 05:09 (cable at 1.25 percent: 26 starts, 24 passed, 96.0 percent unclocked, 4.0 percent floor-... |  |
| T617 | direct request from main 9 Dec 2026 06:14, his question a... | GBPUSD; GBPUSD + 0.50 x USDJPY blend | current, this is ... | validation, sequential chain and forward survival => THE CHAIN AND THE FORWARD CURVE, patched ungated book, 3,649 calendar days, cable and blend. Cable: 0.75 percent 28 challenges 14 funded 2.00 pe... |  |
| T618 | direct request from main 9 Dec 2026 06:18, his reading of... | GBPUSD; GBPUSD + 0.50 x USDJPY blend | current, no resol... | validation, risk granularity => THE 0.05 STEPS ARE NOISE. Sixty-day cells hold 59 to 68 terminated attempts and unclocked cells 24 to 43, so the 95 percent intervals are 10 to 14 points wide and ev... |  |
| T619 | prereg_bracket.md, written before any number was computed | GBPUSD, EURUSD, USDJPY | dead, and it dies... | mean reversion, stretched five-minute close in ATR units => EVERY CELL IS NEGATIVE AFTER COST AND THE GROSS IS ALREADY FLAT TO NEGATIVE, so this family fails on the trigger, not on the gates that k... |  |
| T620 | prereg_fix4pm.md, written before any number was computed;... | GBPUSD, EURUSD, USDJPY | dead | flow, 16:00 London fix reversal => DEAD. Every fade cell is negative after cost except three that are barely positive and fail the bar. The best is GBPUSD 1R at k1.5 with +0.0119R on 1,624 trades (... |  |
| T621 | prereg_daily_fade.md, written before any number was computed | GBPUSD, EURUSD, USDJPY | not promoted, one... | mean reversion, daily fade of an L-day extreme => NOT PROMOTED, AND THE NEAR MISS IS A REGIME ARTIFACT RATHER THAN A LEAD. Twenty-four of 27 fade cells are positive on the full sample and 12 of 27 ... |  |
| T622 | direct request from main 9 Dec 2026 06:23: attack the fre... | EURUSD only | both gates clear,... | mean reversion, pooled EURUSD => FREQUENCY IS A PROPERTY OF THE CONSTRUCTION, NOT A HIDDEN FILTER, AND POOLING IS THE ONLY LEGITIMATE WAY THROUGH IT. In both constructions the count and the edge mo... |  |
| T623 | main challenge 9 Dec 2026 06:29: 22.5 against 13.2 per 60... | all cells previously reported with a ... | blocked | frequency clock audit, every per-60 number in the ledger => CLOCK DEFECT, MINE, AND THE FREQUENCY GATE FAILS ON THE CORRECT CLOCK. Every per-60 number I have reported, T622 included, divides the tr... |  |
| T624 | follow-on from T623, on the corrected calendar clock | EURUSD pooled (fade L10 + reclaim k10) | edge-positive, fa... | deadline frontier, how far the pooled EURUSD book is from the 60-calendar-day objective |  |
| T625 | direct request from main 9 Dec 2026 06:31: what happens i... | GBPUSD, USDJPY, EURUSD | passes the freque... | three-arm book: cable patched ungated + yen leg at 0.5 + pooled EURUSD reversion |  |
| T626 | direct request from main 9 Dec 2026 06:33: full risk tabl... | GBPUSD, USDJPY, EURUSD at 1.0 / 0.5 /... | risk ceiling foun... | three-arm book risk table and sequential chain => Held out 2016-2025, calendar days throughout, 2,608 business days. 60-CALENDAR-DAY frame, pass rate with floor and daily fail shares: 0.50% 2/59 3.... |  |
| T627 | main 9 Dec 2026 06:54: the owner read the yen leg as the ... | GBPUSD, USDJPY, EURUSD | allocation does n... | allocation test, delivered 1.0/0.5/1.0 against yen-heavy 0.5/1.0/1.0 => Arm validation first: his tester runs and my R series agree to the decimal. At 0.80% a trade my cable arm compounds +230.0% w... |  |
| T628 | main 9 Dec 2026 07:05: the MT5 EA agent could not find th... | EURUSD | documentation, wi... | definition audit of the pooled EURUSD arm => THE RECLAIM LEG IS SHORT-ONLY AND NOBODY HAD SAID SO. The pool filter is depth_bp > 10 where depth_bp = (extreme - H1)/entry*1e4 for an upside sweep and... |  |
| T629 | owner asked 9 Dec 2026 07:26 whether the 34 percent is th... | GBPUSD, USDJPY, EURUSD | the two-leg books... | every two-of-three combination against the delivered three-arm book => Holdout, sequential 60-calendar-day frame, pass / floor / daily. EURUSD 1.0 / yen 0.5: 0.80% 1.7/0.0/0.0, 1.00% 6.9/0.0/0.0, 1... |  |
| T630 | own audit of T629 and of the three_arm_books.csv delivere... | GBPUSD, USDJPY, EURUSD | correction | corrections to the two-leg row and to a delivered file => TWO CORRECTIONS. (1) The cable+yen row in T629 says 4,405 trades, 72.4 per 60 calendar days and a weighted edge of 0.0548R. The right figur... |  |
| T631 | owner asked 9 Dec 2026 07:27 for all risk and days-to-fun... | GBPUSD, USDJPY, EURUSD | descriptive grid,... | one grid over seven books and six risk levels plus the no-deadline row per book |  |
| T632 | owner dropped the 60-day deadline, Telegram 9 Dec 2026 07... | GBPUSD, USDJPY, EURUSD | descriptive grid,... | no-deadline ladder over seven books and six risk levels => NO-DEADLINE LADDER, seven books, risk 0.50 to 1.75 percent in 0.25 steps, sequential frame, holdout 2016-2025, unclocked attempts, fee $32... |  |
| T633 | owner asked 9 Dec 2026 07:33 for average days to funded o... | GBPUSD, USDJPY, EURUSD | descriptive grid,... | mean and median days to funded, attempt convention and chain convention, seven books and six risk levels |  |
| T634 | follows T549, which found the London opening-range breako... | AUDNZD, CHFJPY, EURCHF, USDCAD | run, one candidate | mirror of the opening range breakout: fade the break, same extreme entry, same opposite-extreme stop |  |
| T635 | main mandate 9 Dec 2026 07:35, a fourth independent leg t... | USDCAD | clears the raw ga... | fade of the London opening-range break on USDCAD, 90m range, 16:00 London exit |  |
| T636 | main mandate 9 Dec 2026 07:35, the fade pays 3 pips at Lo... | EURUSD | run, edge hour-in... | entry hour of the frozen EURUSD daily fade => COST EXPERIMENT, PRE-REGISTERED BEFORE RUN (fade_hour.py header). Mandate from main 9 Dec 2026 07:35: his tester shows the fade pays about 3 pips a tra... |  |
| T637 | main asked 9 Dec 2026 07:40 whether the FundingPips sprea... | EURUSD (FundingPips via myfxbook prop... | record, one sample | live FundingPips EURUSD spread, first forward sample and the reading mechanism |  |
| T638 | owner SpreadByHour run on his own MT5, supplied by main 9... | EURUSD (FundingPips MT5 server, GMT+2) | record, ground truth | FundingPips EURUSD spread by London hour, ground truth for every cost in this project |  |
| T639 | main 9 Dec 2026 07:54, resolving the 3.0-pip cost against... | EURUSD | correction, arm a... | the frozen fade enters at hour 23 of the London day, not hour 00, so the 3.0-pip cost was right and the corrected cost is 3.26 pips |  |
| T640 | own construction defect found while re-running the fourth... | AUDNZD, CHFJPY, EURCHF, USDCAD | correction, arm w... | the fourth leg was an artefact of a stop placed on the profit side; corrected, all 36 pre-registered cells are negative and the arm is dead |  |
| T641 | main 9 Dec 2026 08:01, put the whole ledger on one cost b... | GBPUSD, USDJPY, USDCAD | recheck, book cos... | the clock-blind cost was two defects, commission-blind everywhere and hour-blind only for the fades |  |
| T642 | main 9 Dec 2026 08:01, repeat the concentration test on t... | EURUSD, GBPUSD, USDJPY, USDCAD | test, concentration | the EURUSD arms are not tail-dependent, the opening-range legs are: 82 to 109 percent of their profit sits in the top 1 percent of trades |  |
| T643 | main 9 Dec 2026 08:05, build the daily series on one cost... | GBPUSD, USDJPY, EURUSD | restatement, one ... | the three-arm book is +5.37R per 60 calendar days on the measured cost basis against +8.42R on the old flat basis, a 36 percent reduction |  |
| T644 | main 9 Dec 2026 08:05, carry the concentration finding in... | GBPUSD, USDJPY, EURUSD | test, sequential ... | at the measured cost the book does not beat a zero-edge stream of its own distribution at any risk level; the pass rate is barrier geometry plus the tail, and the tail no longer lifts it |  |
| T645 | main 9 Dec 2026 08:07, the new mandate replaces the old one | all | screen, fixed bef... | the promotion bar is now: positive median, edge survives deleting the best 1 percent, measured cost on every fill, held out decides, pre-registered before running, and the candidate must beat its o... |  |
| T646 | main 9 Dec 2026 08:07, does anything we already have earn... | all families in the inventory | audit, ordinary day | only the two EURUSD mean-reversion arms earn on the ordinary day, and both are too slow; everything that supplies frequency earns on a handful of trend days |  |
| T647 | main 9 Dec 2026 08:08, pre-register the frozen reclaim ac... | GBPUSD, USDJPY, AUDUSD, USDCHF, USDCA... | run, family does ... | the EURUSD reclaim is instrument specific: eight of nine instruments fail the median outright, EURUSD is the only positive cell and it misses its own shuffle at the 94th percentile |  |
| T648 | main 9 Dec 2026 08:08, primary set requires complete 2023 | AUDUSD, USDCHF, USDCAD, NZDUSD, GBPJP... | data, blocker rem... | 2023 is now patched for nine instruments from FXCM public minute data, clock verified at offset 0 |  |
| T649 | main 9 Dec 2026 08:08, secondary set with 2023 excluded, ... | EURGBP, EURJPY, GBPJPY, AUDUSD | run, secondary, c... | no verdict disagreement with the primary; EURGBP is the only positive and it decays by 84 percent after 2019, and the only cell clearing the bar is a context cell |  |
| T650 | main 9 Dec 2026 08:15, direction one, one cell before any... | EURUSD | run, family dead ... | displacement reversal has a positive median GROSS trade and is killed by cost at the one-minute horizon; no grid opened |  |
| T651 | main 9 Dec 2026 08:15, does enlarging the risk unit rescu... | EURUSD | test, mechanism r... | no: the gross edge is flat in the size of the move, so cost falls but never below the edge, and net is negative in every risk decile |  |
| T652 | main 9 Dec 2026 08:16, does the gross edge in pips scale ... | EURUSD | test, scaling cur... | no: the gross edge is a flat 1.5-2.8 percent of the move and turns negative above 50 pips of displacement, so there is no size at which the cell works |  |
| T653 | main 9 Dec 2026 08:32, the clock-free risk sweep, pre-reg... | three-arm book at measured cost | run, clock-free s... | with the clock free the book passes 65 to 88 percent of attempts but takes 1,207 median days at 0.10 percent and 300 at 0.40, and the floor never binds below 0.40 percent |  |
| T654 | main 9 Dec 2026 08:32, confirm or refute the two expectat... | three-arm book at measured cost | record, path stat... | the floor stops binding below 0.33 percent as expected; the daily rule cannot bind below 0.77 percent, which refutes the expectation that it would bite at low risk |  |
| T655 | main 9 Dec 2026 08:33, the two nulls are doing each other... | three-arm book at measured cost | record, framing c... | the drift is real against a zero-drift control and carries the clock-free pass rate; the path is irrelevant once time is unlimited; the fragility is that the drift sits in 41 days, which is a separ... |  |
| T656 | main 9 Dec 2026 08:33, the funding decision record on the... | three-arm book at measured cost | record, funding d... | 0.40 percent risk per 1R is the operating point, the top of the usable window: 84.2 percent of 120 rolling starts pass, median 300 calendar days, worst 584, floor 3.3 percent, and the floor is what... |  |
| T657 | main 9 Dec 2026 08:33, the 41 days that carry the book, t... | three-arm book at measured cost | record, concentra... | the longest gap with no carrying day is 374 calendar days but it was a profitable stretch (+38.2R); the stretch that would have made him quit is the -29.6R drawdown over 260 days, which is -11.8 pe... |  |
| T658 | main 9 Dec 2026 08:38, the platform day boundary and the ... | three-arm book at measured cost | record, frame cor... | the boundary was wrong: the fade lands on its exit server day, not its decision day, and correcting it raises the 60-day baseline to 15.0 / 22.5 / 29.2 percent at 0.75 / 1.00 / 1.25 percent risk |  |
| T659 | main 9 Dec 2026 08:38, self-imposed daily stops and soft ... | three-arm book at measured cost | run, path caps, f... | no cell clears the pre-registered 10-point bar: the best is +7.5 points at 1.25 percent with the floor nearly doubled, and at 0.75 percent nothing moves at all |  |
| T660 | main 9 Dec 2026 08:38, the joint outcome of N simultaneou... | three-arm book at measured cost | run, multiple acc... | N accounts on the same signals are the same path, so P(at least one passes) is unchanged at every N; only staggered starts raise it, and that is just more tickets over a longer calendar |  |
| T661 | main 9 Dec 2026 08:38, does FundingPips permit multiple e... | FundingPips terms | research, externa... | permitted on their own help centre pages, with a $400K shared allocation cap that bounds N by account size, so the lever is legal and arithmetically useless |  |
| T662 | main 9 Dec 2026 08:41, the intraday mark-to-market engine... | three-arm book at measured cost | run, engine and b... | the mark-to-market baseline is 22.5 / 33.3 / 29.2 percent pass at 0.75 / 1.00 / 1.25 percent risk, higher than the realised-only baseline because the target is checked intraday, and it is the like-... |  |
| T663 | main 9 Dec 2026 08:41, flatten at the cap on the M1 intra... | three-arm book at measured cost | run, flatten at c... | fails the pre-registered bar on the floor clause: best cell adds 15.8 points of pass rate at 1.25 percent and triples the floor share, and total failure falls from 70.8 to 55.0 percent, so the bar ... |  |
| T664 | main 9 Dec 2026 08:41, does the forced close cut recoveri... | three-arm book at measured cost | record, the two f... | forced closes cut trades that were already losing (21.0 percent would have recovered, mean cost +0.0086R), and the cap mostly postpones: 46.6 percent of cap-fired attempts at 1.25 percent still die... |  |
| T665 | main 9 Dec 2026 08:41, standing rule on multi-account pro... | none | record, standing ... | any N-account proposal must report P(at least one passes) rather than expected funded accounts, staggered starts are not a lever, and EA proof of ownership has to be the user own source and history |  |
| T666 | main 9 Dec 2026 08:45, the pass bar is amended after seei... | three-arm book at measured cost | record, bar amend... | the old floor clause treated two total failures as different; the new bar is plus ten points of P(pass) with P(total failure) not rising, and on the cell that prompted it both metrics move the same... |  |
| T667 | main 9 Dec 2026 08:45, bound the cap result against the s... | three-arm book at measured cost | run, error bar | one-minute and five-minute marks give identical results on the capped cell (45.0 pass, 40.0 floor, 0.0 daily, 15.0 open) and under two points apart on the uncapped one, so the gain is not a samplin... |  |
| T668 | main 9 Dec 2026 08:45, the soft guard on top of the cap o... | three-arm book at measured cost | run, guard on top... | cap 2.5 + guard 7 at 1.25 percent gives 44.2 pass and 12.5 floor against 29.2 and 13.3 uncapped, so it clears the original bar as written and the guard is what removes the floor |  |
| T669 | main 9 Dec 2026 08:45, the same cell with the clock remov... | three-arm book at measured cost | run, no-clock com... | cap 2.5 + guard 7 with no deadline passes 57.5 percent with a 15.0 floor and a median 21 calendar days, against the 0.40 percent route 84.2 percent, 3.3 floor and a median 300 days, so the choice i... |  |
| T670 | main 9 Dec 2026 08:45, record the mechanism behind the ca... | three-arm book at measured cost | record, mechanism | skipped trades are net positive and closed trades are net negative, so a cap used as an entry filter destroys expectancy while the same cap used as an exit rule is close to free, and any future pat... |  |
| T671 | main 9 Dec 2026 08:45, the risk sweep on the capped cell,... | three-arm book at measured cost | run, risk sweep, ... | 1.00 percent with cap 2.5 and guard 7 carries less floor risk than the 0.40 percent route (2.5 against 3.3) at a median 28 days instead of 300, giving up 31.7 points of eventual pass rate, so the m... |  |
| T672 | main 9 Dec 2026 08:47, the zero-edge control and the guar... | three-arm book at measured cost | run, correction, ... | RETRACTION: the guard floor benefit I reported at 08:47 was an artefact of checking the guard once per daily close; checked intrabar the 60-day floor is 40.0 at 1.25 percent and 32.5 at 1.00 percen... |  |
| T673 | main 9 Dec 2026 08:47, does the guard prevent the floor b... | three-arm book at measured cost | run, guard, floor... | the guard postpones: it moves 4.2 and 2.5 points of floor into unresolved-at-deadline attempts and costs 0.8 and 2.5 points of pass rate, so it earns nothing |  |
| T674 | main 9 Dec 2026 08:47, his own arithmetic that a driftles... | zero-mean book, per-trade gross demea... | run, null, analyt... | his 10 over 18 is right for phase one only; the pass condition is two phases and the driftless benchmark for the full pass is 37.0 percent, which the engine reproduces at 36.7 to 43.3 |  |
| T675 | main 9 Dec 2026 08:47, the zero-edge control next to the ... | three-arm book at measured cost, thre... | run, null, contro... | against a true zero-mean null the book is 51.7 against 41.7 at 1.25 percent (gap 10.0, paired p 0.023) and 55.0 against 33.3 at 1.00 percent (gap 21.7, paired p 8.7e-7); against the zero-edge-plus-... |  |
| T676 | main 9 Dec 2026 08:47, whether the cap and guard raise th... | three-arm book and zero-mean null | run, cap, decompo... | yes, the cap raises the zero-mean null from 21.7 to 42.5 at 1.25 percent and from 28.3 to 40.0 at 1.00 percent, so most of the cap gain is rule arbitrage against the 3 percent daily rule and only 2... |  |
| T677 | main 9 Dec 2026 08:47, define open in the no-clock frame,... | three-arm book at measured cost | run, guard semant... | open means still alive at the grid end on 2025-12-31 and is now 0 of 120 at 1.25 and 2 of 120 at 1.00; the guard is an entry freeze for three business days that re-arms while equity stays below pha... |  |
| T678 | main 9 Dec 2026 08:47, widen the no-clock rows and say wh... | three-arm book at measured cost | run, interval, ba... | widened to 120 monthly starts the two risks are 55.0 against 51.7, McNemar 14 against 10, p 0.54, so the earlier 5-point ordering was the 40-start sample; the bar amendment is recorded as a mis-spe... |  |
| T679 | main 9 Dec 2026 08:52, the guard is out, record the remov... | three-arm book at measured cost | decision, guard r... | THE GUARD IS REMOVED from every candidate config; it is an entry freeze that fires 6 to 8 times and pauses 11 to 16 business days per attempt, converting a bounded death into an unresolved attempt ... |  |
| T680 | main 9 Dec 2026 08:52, the cap is rule arbitrage not edge... | three-arm book and zero-mean null | framing, rule arb... | THE DURABLE LESSON OF THE CAP: it works by removing the 3 percent daily rule from the game rather than by improving the book, since of its 23.3 points at 1.25 percent 20.8 is the null rising and on... |  |
| T681 | main 9 Dec 2026 08:52, exact no-clock medians and worsts ... | three-arm book at measured cost | run, medians, int... | NO CLOCK, 120 monthly starts, EURUSD proxy: 1.00 percent cap 2.5 no guard is 61.7 pass, 37.5 floor, 0.8 open, median 32 business days with interval 28 to 41, 95th percentile 130, worst 194, 1.62 ex... |  |
| T682 | main 9 Dec 2026 08:52, measure cable and yen spreads by h... | FXCM 2023 minute bid and ask, 368,000... | run, spread, meas... | THE PROXY WAS NOT HARMLESS: on measured spreads the 1.00 percent capped cell falls from 61.7 pass and 37.5 floor to 50.0 and 50.0 on the additive transfer or 44.2 and 55.8 on the proportional one, ... |  |
| T683 | main 9 Dec 2026 08:52, whether a one-minute equity path i... | three-arm book at measured cost, addi... | run, one-minute, ... | A ONE-MINUTE PATH IS FEASIBLE and moves the floor by 1.7 points at 1.00 percent and 0.8 at 1.25, with the 0.40 percent route identical, so the five-minute sampling caveat is bounded at plus or minu... |  |
| T684 | main 9 Dec 2026 08:52, write the mechanism note so it sta... | the day's measurements | note, standalone,... | MECHANISM NOTE WRITTEN: /downloads/systems/mechanism_note.md, six sections, covering the three kinds of path rule, the sign of the skipped trade, the entry freeze as worst of the three, the intraba... |  |
| T685 | main 9 Dec 2026 08:55, the complete no-deadline grid at 0... | three-arm book, additive measured spr... | run, grid, no dea... | THE FULL NO-DEADLINE GRID ON MEASURED COSTS: pass falls with risk on the uncapped path (68.3, 45.8, 33.3, 23.3) and the cap 2.5 recovers it to (68.3, 56.7, 50.0, 47.5) while the floor rises to (24.... |  |
| T686 | main 9 Dec 2026 08:55, the same grid on the EURUSD proxy ... | three-arm book, EURUSD proxy cost bas... | run, grid, proxy ... | THE PROXY FLATTERS THE FLOOR BY THREE TO FIVE TIMES: on the proxy the same nine cells read 0.40 83.3 pass and 5.0 floor, 1.00 cap 2.5 61.7 and 37.5, 1.25 cap 2.5 53.3 and 46.7, against 71.7 and 16.... |  |
| T687 | main 9 Dec 2026 08:55, his check that the 3 percent daily... | three-arm book, additive measured spr... | run, daily rule, ... | HIS PRIOR IS WRONG BY 15 POINTS OF ATTEMPTS: at 0.75 percent the daily rule kills 15.0 percent of uncapped attempts, because four legs at minus 1R sum to exactly minus 3.0 percent, so a four-leg lo... |  |
| T688 | main 9 Dec 2026 08:56, the zero-edge control on the actua... | three-arm book and three nulls, addit... | run, null, contro... | THE CANDIDATE SURVIVES THE CONTROL AND ITS CAP GAIN IS MOSTLY REAL, NOT THE NULL RISING: at 0.75 percent capped the book is 56.7 against a 39.2 driftless null (gap 17.5, paired p 1.9e-5) and uncapp... |  |
| T689 | main 9 Dec 2026 08:56, expected calendar days to a funded... | three-arm book, additive measured spread | run, expected tim... | EXPECTED CALENDAR DAYS TO FUNDED, counting failures and restarts: 1.00 percent cap 2.5 is 104 days at 2.00 challenge fees, 0.75 percent cap 2.5 is 179 days at 1.76 fees, 0.75 percent uncapped 186 d... |  |
| T690 | main 9 Dec 2026 08:56, the 0.40 percent floor, confirm it... | three-arm book, additive measured spread | audit, floor, 0.4... | THE 0.40 PERCENT FLOOR IS 18.8 PERCENT ON THE 96 STARTS WITH FULL RUNWAY, NOT 3.3 PERCENT, and it is reached by a slow grind rather than the 2024-10-14 drawdown: zero of 20 breaches fall in the 202... |  |
| T691 | main 9 Dec 2026 08:56, quantify the rollover-hour clock m... | three-arm book, additive measured spread | run, clock defect... | THE ROLLOVER CLOCK MISMATCH IS CLOSED: correcting it moves the mean cost by plus 0.0005 R per trade and the candidate cells by at most 1.7 points, 0.75 percent capped 56.7 to 55.0 pass, 0.40 percen... |  |
| T692 | main 9 Dec 2026 09:00, the sequential on the real calenda... | three-arm book, corrected measured sp... | run, sequential, ... | THE SEQUENTIAL FUNDS 95.8 PERCENT AT 0.75 PERCENT CAPPED, 100 PERCENT AT 1.00 PERCENT CAPPED AND 88.3 PERCENT AT 0.40 PERCENT UNCAPPED, and every unfunded sequence is one that ran out of calendar r... |  |
| T693 | main 9 Dec 2026 09:00, the gap between the sequential and... | three-arm book, corrected measured sp... | run, independence... | THE DEPENDENCE PENALTY IS SMALL FOR THE FAST CELLS AND MATERIAL ONLY FOR THE SLOW ONE: gap to the independent ceiling minus 1.1 points at 0.75 percent, plus 1.9 at 1.00 percent and minus 7.1 at 0.4... |  |
| T694 | main 9 Dec 2026 09:00, failure clustering by year and whe... | three-arm book, corrected measured sp... | run, clustering, ... | DEATHS ARE SPREAD ACROSS ALL TEN YEARS AT 0.75 AND 1.00 PERCENT BUT CONFINED TO FOUR YEARS AT 0.40 PERCENT, and a death does not predict a worse forward 60 days, so immediate restart needs no waiti... |  |
| T695 | main 9 Dec 2026 09:06, Sharpe, Sortino, drawdown and Calm... | three-arm book, daily R by exit serve... | run, Sharpe, draw... | THE CORRECTED SHARPE IS 0.57, NOT 0.97, AND THE PROXY WAS CARRYING A THIRD OF THE RATIO: Sortino falls 1.81 to 1.03, max drawdown deepens from 30.5 to 37.7 R, and the longest underwater stretch dou... |  |
| T696 | main 9 Dec 2026 09:06, the 60-day grid on corrected costs... | three-arm book, corrected additive me... | run, 60-day clock... | THE 60-DAY PASS RATE SATURATES AT ABOUT 49 PERCENT AND NO SIZE FIXES IT: capped pass runs 25.0, 39.2, 41.7, 45.8, 49.2 from 0.75 to 2.00 percent on 60 business days, so doubling the risk from 1.00 ... |  |
| T697 | main 9 Dec 2026 09:06, whether the raw 60-day window ceil... | three-arm book, corrected additive me... | run, ceiling chec... | THE RAW-WINDOW CEILING IS NEARLY TRUE ONLY AT 0.75 PERCENT AND FICTION ABOVE 1.00: 27 against 24.2 at 0.75, 36 against 29.2 at 1.00, 43 against 23.3 at 1.25, 47 against 13.3 at 1.50, 52 against 13.... |  |
| T698 | main 9 Dec 2026 09:07, median trade by leg on held out da... | three-arm book, held out 2016-2025, c... | run, gate, median... | THE EURUSD LEGS HAVE POSITIVE MEDIANS AND THE TWO BREAKOUT LEGS DO NOT: fade median plus 0.078R at a 55.9 percent win rate and reclaim plus 0.119R at 53.7, against cable minus 0.297R at 42.8 and ye... |  |
| T699 | main 9 Dec 2026 09:07, the EURUSD-only book as a book aga... | held out 2016-2025 daily R by exit se... | run, book, Sharpe... | THE EURUSD-ONLY BOOK CLEARS THE GATE AND THE TAIL TEST AND IS A BETTER BOOK BY SHARPE, 0.78 AGAINST 0.57, AND BY DRAWDOWN, 14.4R AGAINST 37.7R, BUT IT MAKES 49.6R AGAINST 192.1R AND TRADES 13.4 TIM... |  |
| T700 | main 9 Dec 2026 09:07, what the narrower book costs once ... | held out 2016-2025, realised max draw... | run, normalisatio... | ON A DRAWDOWN-NORMALISED BASIS THE TWO BOOKS ARE CLOSE, 4.96 PERCENT A YEAR FOR THE THREE-ARM AGAINST 3.40 FOR EURUSD ONLY, SO THE NARROW BOOK IS BETTER BY EVERY GATE AND NO BETTER BY THE ONLY MEAS... |  |
| T701 | main 9 Dec 2026 09:09, cost relative to typical range per... | measured spreads now exist for all tw... | cost as a share o... | EURUSD IS THE CHEAPEST OF TWELVE BY COST PER UNIT OF RANGE BUT ONLY BY 11 PERCENT AGAINST CABLE AND 18 AGAINST YEN, THE WHOLE LADDER IS 3.25 TO 5.50 PERCENT OF A HALF ATR, AND EURUSD IS NO MORE MEA... |  |
| T702 | main 9 Dec 2026 09:09, three families pre-registered with... | file /downloads/systems/prereg_three_... | prereg, three fam... | THREE FAMILIES PRE-REGISTERED ON THE SIX CHEAPEST INSTRUMENTS WITH R DEFINED FROM ATR SO COST IS 3.3 TO 4.0 PERCENT OF R BY CONSTRUCTION, AND TWO IDEAS DROPPED ON COST ARITHMETIC WITHOUT A BACKTEST |  |
| T703 | main 9 Dec 2026 09:09, the floor normalisation is now the... | method, applies to every candidate re... | method, standing ... | STANDING MEASURE FROM HERE: THE LARGEST RISK AT WHICH A BOOK OWN REALISED MAX DRAWDOWN EQUALS 10 PERCENT, AND THE ANNUAL RETURN AT THAT SIZE. FIRST APPLICATION T700: THREE ARM 0.265 PERCENT AND 4.9... |  |
| T704 | family A, displacement reversion ported, pre-registered a... | held out 2016-2025, R = 0.5 ATR14 at ... | As pre-registered... | FAMILY A IS DEAD ON ALL 24 CELLS AND THE ONE SUBSTANTIVE FINDING IS THE SIGN: A TWO SESSION MOVE ABOVE 2 ATR CONTINUES OVER THE NEXT THREE TO SIX DAYS ON ALL SIX INSTRUMENTS IN BOTH HALVES, SO THE ... |  |
| T705 | family B, two leg cross sectional reversion among the maj... | held out 2016-2025, long the laggard ... | Median net R by c... | FAMILY B IS DEAD ON ALL FOUR CELLS AND TWO OF THE FOUR SHOW THE ORB SHAPE IN A SPREAD TRADE, A POSITIVE MEAN WITH A NEGATIVE MEDIAN |  |
| T706 | family C, round number barrier reversion, pre-registered ... | held out 2016-2025, poke of b pips th... | Band 5 pips: 0 of... | FAMILY C FAILS ITS OWN PRE-REGISTERED PASS BAR AT THREE OF SIX, WITH ONE CELL POSITIVE IN BOTH HALVES AND TOO SLOW TO MATTER, SO NOTHING CLEARS AND THE ANSWER IS THAT NOTHING CLEARS |  |
| T707 | reading the fade leg actual pre-registration after family... | source /downloads/systems/prereg_dail... | The fade in the b... | FAMILY A WAS NOT A PORT OF THE FADE LEG AT ALL: THE FADE TRIGGERS ON A CLOSE BEYOND THE PRIOR L-DAY EXTREME WITH A TWO ATR STOP AND A FIVE DAY TIME EXIT, AND I TESTED A TWO ATR DISPLACEMENT WITH A ... |  |
| T708 | the median gate has a hole that has to be closed before i... | simulation, 200,000 driftless paths, ... | method, gate, med... | THE MEDIAN TRADE CAN BE MANUFACTURED BY EXIT GEOMETRY ALONE: ON A DRIFTLESS RANDOM WALK WITH A 1R TARGET AND A 4R STOP THE MEDIAN TRADE IS PLUS 1.00R AND THE WIN RATE 74 PERCENT WITH A MEAN OF MINU... |  |
| T709 | family D, displacement continuation, and the level-break ... | held out 2016-2025 and training 2005-... | Constraint check ... | FAMILY D IS DEAD, POSITIVE IN ONE HALF AND NEGATIVE IN THE OTHER IN ALL FOUR CELLS, AND THE CONTROL SETTLES THE ORB QUESTION: A LEVEL-BREAK CONTINUATION IS NEGATIVE ON ALL SIX PAIRS IN BOTH HALVES,... |  |
| T710 | the true fade construction transferred to the six cheapes... | close beyond the prior L-day extreme,... | Book cell L10 fiv... | THE FADE DOES TRANSFER IN THE DECADE WE HOLD OUT, FIVE OF SIX PAIRS AT THE 1R EXIT AND TWO AT THE BOOK OWN FIVE-DAY EXIT, AND IT DOES NOT HOLD IN 2005-2015 ON ANY OF THEM, SO IT IS NOT EURUSD-SPECI... |  |
| T711 | correction to the driftless baseline rule, found while ap... | method, from the fade transfer cells ... | method, gate, med... | THE MEDIAN IS ONLY A VALID GATE FOR TIME EXITS: AT A TARGET-BASED GEOMETRY THE MEDIAN IS A STEP FUNCTION OF THE WIN RATE, SO A 2R TARGET AGAINST A 1R STOP HAS A DRIFTLESS MEDIAN OF MINUS 1.00R AND ... |  |
| T712 | main 9 Dec 2026 09:21, the six-pair fade book against the... | held out 2016-2025, daily R by exit s... | Six-pair L10 1R: ... | THE SIX-PAIR FADE IS THREE TIMES WORSE THAN THE EURUSD-ONLY FADE ON THE MEASURE THAT DECIDES THE BOOK: 0.83 PERCENT A YEAR AT ITS OWN SURVIVABLE SIZE AGAINST 2.95, BECAUSE SIX PAIRS BUY 50 PERCENT ... |  |
| T713 | why the six-pair book fails: the correlation is low, so i... | per-pair daily R series over the held... | Mean pairwise cor... | THE PAIRS ARE ALMOST UNCORRELATED, MEAN PAIRWISE 0.05, SO DIVERSIFICATION WORKS AND STILL DOES NOT HELP, BECAUSE FOUR OF THE SIX CELLS HAVE NO EDGE TO DIVERSIFY; AND THE SIX-PAIR 5D BOOK FAILS THE ... |  |
| T714 | main 9 Dec 2026 09:36, the funding terms confirmed from t... | https://help.fundingpips.com/hc/en-us... | Phase 1 target 8 ... | THE 8 PERCENT IS PHASE ONE OF THE 2 STEP STANDARD, PHASE TWO IS 5 PERCENT, THE 10 PERCENT FLOOR IS STATIC AND NEVER MOVES, AND THERE IS NO TIME LIMIT ON EITHER PHASE: ANY PACE WORKS SUBJECT ONLY TO... |  |
| T715 | main 9 Dec 2026 09:36, how long the EURUSD-only book take... | EURUSD-only book, 802 trades, daily R... | Book: 802 trades,... | THE BOOK FUNDS AT A SIZE ITS WORST DRAWDOWN SURVIVES, IN A MEDIAN 613 CALENDAR DAYS AT 0.65 PERCENT RISK WITH THE FLOOR NEVER TOUCHED ON ANY START DATE IN TEN YEARS, AND BUYING SPEED IS PURELY A FR... |  |
| T716 | main 9 Dec 2026 09:37, the exact floor wording and whethe... | https://help.fundingpips.com/hc/en-us... | Verbatim: Max Los... | THE TERMS SAY THE MAX LOSS IS 10 PERCENT OF THE STARTING ACCOUNT SIZE AND THAT IT NEVER MOVES, WHICH DOES NOT SETTLE WHETHER PHASE TWO IS RE-BASED TO ITS OWN OPENING BALANCE OR SHARES ONE FIXED LEV... |  |
| T717 | main 9 Dec 2026 09:37, is the zero floor share arithmetic... | EURUSD-only book, all 2,548 business-... | Largest excursion... | AT 0.65 PERCENT THE BOOK GOES 0.02 POINTS THROUGH THE FLOOR ON ITS WORST START-RELATIVE EXCURSION, SO THE MARGIN IS ZERO AND 0.65 IS THE BREACH LINE RATHER THAN A SURVIVABLE SIZE; AT 0.50 PERCENT T... |  |
| T718 | two pre-registered EURUSD clock constructions, gap revers... | entry at the server-day open against ... | G1 overnight gap ... | THE OVERNIGHT GAP CONSTRUCTION CLEARS THE GATE IN BOTH HALVES AND IS FAR TOO RARE TO MATTER, THE FIRST-SESSION CONSTRUCTION IS DEAD, AND THE PATTERN SAYS THESE STRUCTURALLY DIFFERENT EURUSD CLOCK F... |  |
| T719 | main 9 Dec 2026 09:38, G1 admitted to the book as a third... | fade plus reclaim plus G1 gap reversi... | TWO-LEG at 0.50 p... | G1 IS GENUINELY ADDITIVE ON RETURN BUT IT WIDENS THE DRAWDOWN, TAKING THE WORST START-RELATIVE EXCURSION FROM 7.71 TO 9.43 PERCENT OF EQUITY AT 0.50 PERCENT RISK AND CUTTING THE MARGIN TO THE FLOOR... |  |
| T720 | main 9 Dec 2026 09:42, honest ceiling on the return-to-dr... | r60 = return per 60 days divided by t... | REQUIREMENT, thre... | THE SIXTY-DAY TARGET REQUIRES A CALMAR OF 3.36 AND A NET SHARPE OF 1.3 TO 2.7, THE BEST PRODUCT ACHIEVED ACROSS 266 MEASURED CELLS IS 0.44 AGAINST THE 6.96 REQUIRED, AND CUTTING THE ROUND TURN TO 0... |  |
| T721 | main 9 Dec 2026 18:02, the owner asked to try mean revers... | T521 fade of a 1.0 ATR14 close to clo... | scope check, repe... | MEAN REVERSION ACROSS ALL PAIRS IS ALREADY MEASURED TWICE ON WIDER PANELS THAN TODAYS SIX PAIR TEST, ONCE WITHOUT A STOP ON 8 MAJORS AND ONCE WITH ONE ON 29 FX PAIRS, AND BOTH ARE DEAD WITH THE GRO... |  |
| T722 | main 9 Dec 2026 18:03, twelve pair cross-sectional rank r... | signal = return over L server days in... | Cells W5 L5 H5, W... | THE RANK FORM IS POSITIVE AND BEATS THE RANDOM SELECTION NULL IN THE HELD OUT DECADE BUT NEGATIVE IN TRAINING IN THREE OF FOUR CELLS, SO IT FAILS THE BOTH HALVES GATE AND IS NOT A CANDIDATE; ITS FA... |  |
| T723 | main 9 Dec 2026 18:04, does the ledger already hold a mul... | the three nearest rows are T636 (the ... | T636 is the only ... | NO ROW TESTS A HIGHER TIMEFRAME SETTING DIRECTION WITH A LOWER ONE TIMING THE ENTRY ON THE COSTED FX SET, SO THAT FORM IS UNTESTED; THE SAME CONSTRUCTION READ AT SEVERAL TIMEFRAMES IS EFFECTIVELY C... |  |
| T724 | main 9 Dec 2026 18:04, multi timeframe form (a), the same... | EURUSD, fade of a close beyond the pr... | 1H L10 n 11,376 n... | THE GROSS EDGE IS NEARLY FLAT ACROSS BAR SIZES WHILE COST FALLS WITH THE BAR, SO MULTI TIMEFRAME CREATES NO EDGE AND ONLY THE DAILY BAR CLEARS; THE 4H AND 1H VERSIONS ARE DEAD IN BOTH HALVES |  |
| T725 | main 9 Dec 2026 18:04, multi timeframe form (b), daily di... | EURUSD, direction = daily close again... | Exit 24h: n 1,326... | FORM (b) IS DEAD IN BOTH HALVES ON BOTH EXITS AND IT DIES AS A STOP OUT MACHINE, WITH A MEDIAN TRADE OF MINUS ONE R BECAUSE THE ENTRY CHASES A THREE HOUR EXTENSION INTO A TWO ATR STOP |  |
| T726 | main 9 Dec 2026 18:19, reconcile the five of six positive... | per pair trade files from the fade tr... | PER PAIR held out... | THE TWO STATEMENTS ARE BOTH ROUGHLY TRUE BUT THE FIRST IS THE LOOSE ONE: AT THE CELL THE BOOK ACTUALLY USES IT IS FOUR OF SIX NOT FIVE, AND ONLY EURUSD HAS A T STATISTIC ABOVE TWO, SO A SIGN COUNT ... |  |
| T727 | main 9 Dec 2026 18:19, what pre 2005 data exists before a... | span check across all 38 m1 npz files... | Earliest start in... | THE LOCAL STORE BEGINS 2005-01-03 AND NOTHING BEFORE IT EXISTS, SO THE DECADE QUESTION CANNOT BE ANSWERED FROM WHAT IS ON DISK; A FREE M1 FETCH FROM 2000 IS THE ONLY ROUTE THAT PRESERVES THE CONSTR... |  |
| T728 | main 9 Dec 2026 18:19, re-audit the rows killed before th... | rows before T634 whose verdict rested... | THE TEST. The R g... | NO PRE T634 ROW FLIPS UNDER THE CORRECTED TEST, AND THE REASON IS A TEST THAT CAN BE APPLIED WITHOUT RE-RUNNING: A ROW KILLED BY ITS R GEOMETRY ONLY FLIPS IF ITS GROSS EDGE IN PIPS EXCEEDS THE ROUN... |  |
| T729 | main 9 Dec 2026 18:28, HistData pre 2005 fetch approved, ... | daily high and low rebuilt from HistD... | reproduction, no ... | THE HISTDATA PANEL REPRODUCES THE STORED FADE BOOK EXACTLY, 1414 OF 1414 TRADES IDENTICAL ON ENTRY EXIT AND NET R, SO A 2000-2004 PANEL BUILT THIS WAY IS THE SAME OBJECT AS THE BOOK |  |
| T730 | main 9 Dec 2026 18:28, step 1b, is a New York day panel c... | same minutes, same fade, 2016-2025, d... | boundary sensitiv... | THE DAY BOUNDARY MOVES THE POOLED SIX PAIR RESULT BY 0.005R A TRADE, 0.19 STANDARD ERRORS, WHICH IS NOISE; IT MOVES INDIVIDUAL PAIRS BY UP TO 0.070R AND FLIPS TWO SIGNS, SO THE POOLED BOOK IS COMPA... |  |
| T731 | main 9 Dec 2026 18:39, run the 2000-2004 decade test of t... | HistData free 1-minute ASCII, New Yor... | tested, no verdic... | THE FADE IS NOT FALSIFIED ON 2000-2004: POOLED SIX PAIR MEAN MINUS 0.0534R AGAINST A LINE OF MINUS 0.0602R, 1.77 STANDARD ERRORS, BUT IT LOSES MONEY BEFORE COST AND EVERY YEAR EXCEPT 2001 AND 2004 ... |  |
| T732 | main 9 Dec 2026 18:40, can the pre 2005 panel be built on... | the chain naive stamp, tz America/New... | method note, no run | YES, AND MY EARLIER STATEMENT THAT PRE 2005 CAN ONLY BE BUILT ON THE NEW YORK DAY WAS WRONG: THE NAIVE STAMP IS NEW YORK WALL CLOCK, SO LOCALISING TO AMERICA/NEW_YORK RECOVERS TRUE UTC EXACTLY AND ... |  |
| T733 | main 9 Dec 2026 18:48, three descriptive additions, no ve... | pooled six-pair fade mean on a cluste... | descriptive, no v... | BOOK B IS DESCRIPTIVE ONLY; THE 2016-2025 MINUS 2000-2004 DIFFERENCE IS +0.0758R AT 2.16 STANDARD ERRORS; AND THE CUSHION FIGURE IS A STATEMENT ABOUT THE FAVOURABLE DECADE, SINCE THE FADE LEG ALONE... |  |
| T734 | main 9 Dec 2026 18:49, correct the cushion reading in T733 | correction of the item 3 reading, no ... | correction, descr... | THE CUSHION SENTENCE IN T733 WAS BACKWARDS AND COMPARED TWO DIFFERENT BOOKS; THE CORRECT STATEMENT IS THAT ON THE FADE LEG ALONE NO WINDOW BREACHES THE FLOOR BUT 2005-2015 DREW TWICE AS DEEP AS THE... |  |
| T735 | main 9 Dec 2026 18:51, four descriptive corrections, the ... | clustered pair-month means and standa... | descriptive, no v... | THE HISTORY SIGNAL IS 2000-2004 ONLY AND THE MIDDLE DECADE CANNOT BE SEPARATED FROM EITHER; EURUSD ALONE IS POSITIVE ONLY IN 2016-2025 AT t +1.98 AND THE TWO OLDER WINDOWS ARE NOISY AND CARRY NO VE... |  |
| T736 | main 9 Dec 2026 18:52, clean rebuild of the per-start-dat... | per-start-date rebuild from scratch o... | descriptive, fund... | THE RECORDED GRID IS CORRECT AND REPRODUCES TO WITHIN ONE DAY AT EVERY LEVEL, 63 PERCENT AT 793 DAYS AT 0.50 PERCENT, SO THE FUNDING HEADLINE STANDS; THE 21 PERCENT WAS MY ERROR AND CAME FROM A DRI... |  |
| T737 | main 9 Dec 2026 18:53, fix the live landmine in eurusd_bo... | per-start-date routine rewritten to a... | fix, verified | THE DOUBLE DIVISION IS FIXED AND THE SCRIPT NOW PRINTS 63 PERCENT AT 793 DAYS AT 0.50 PERCENT; THE DAILY SERIES IT WRITES IS UNCHANGED |  |
| T738 | main 9 Dec 2026 18:53, rebuild the G1 series so the three... | search for the G1 generator and serie... | descriptive, one ... | THE THREE-LEG ROW IS STRUCK: THE G1 SERIES EXISTS IN NO SCRIPT AND NO FILE, THE ONLY GAP GENERATOR ON DISK IS A DIFFERENT CONSTRUCTION AND GIVES -0.95R AGAINST +14.7R; AND THE DAILY-RULE CAVEAT IS ... |  |
| T739 | main 9 Dec 2026 18:55, apply his three record corrections... | record corrections, no computation | correction, descr... | THE FLOOR LINE IS REALISED-EQUITY ONLY, THE START-DATE MEDIANS ARE CONDITIONAL AND BIASED SHORT, AND G1 EDGE FIGURES ARE STRUCK AS UNVERIFIED ALONGSIDE THE THREE-LEG ROW |  |
| T740 | main 9 Dec 2026 18:55, rebuild the minute-level equity pa... | minute-level equity path over the 802... | measured floating... | THE 2.29 POINT CUSHION DOES NOT SURVIVE INTACT: COUNTING FLOATING DRAWDOWN INSIDE OPEN TRADES TAKES THE WORST START-RELATIVE EXCURSION FROM -15.41R TO -16.92R AND THE CUSHION AT 0.50 PERCENT FROM 2... |  |
| T741 | main 9 Dec 2026 18:58, record corrections from his review... | record correction only, no computation | record | THE CUSHION LINE NOW READS 1.54 POINTS AT 0.50 PERCENT, MARKED ON MID PRICES, WITH SPREAD AND SWAP NOT CHARGED TO OPEN LEGS; THE 2.29 IN T733 AND T734 IS STRUCK |  |
| T742 | main 9 Dec 2026 18:58, rerun the start-date table on the ... | per-start-date table, 2548 starts, th... | per-start-date ou... | THE 0.50 PERCENT ROW AND EVERY ROW BELOW IT ARE UNCHANGED ON THE FLOATING PATH; ABOVE 0.50 PERCENT THE FLOOR SHARES RISE AND THE REACH RATES FALL, ENTIRELY FROM FLOATING DRAWDOWN RATHER THAN FROM G... |  |
| T743 | main 9 Dec 2026 18:58, measure the worst floating day fro... | worst single day loss measured from t... | daily-rule measur... | THE WORST FLOATING DAY IS 3.76R ON 2020-07-27 WITH FOUR LEGS OPEN, WHICH IS 1.62 PERCENT OF THAT DAY OPENING AT 0.50 PERCENT AGAINST A 3 PERCENT LIMIT, SO THE DAILY RULE DOES NOT BIND AT 0.50 PERCE... |  |
| T744 | main 9 Dec 2026 18:58, measure a concurrent-open-risk cap... | rule: a leg opened while at least one... | descriptive only,... | HALVING EVERY LEG OPENED WHILE ANOTHER IS ALREADY OPEN BUYS 2.58 POINTS OF CUSHION FOR 12.11R OF RETURN, SLIGHTLY BETTER PER UNIT OF RETURN THAN A UNIFORM CUT, BUT THE ENTIRE GAIN IS IN 2016-2020 A... |  |
| T745 | main 9 Dec 2026 7:13, the daily-rule row mixed its denomi... | restatement of the worst-day row on b... | daily-rule measur... | THE WORST FLOATING DAY IS 1.62 PERCENT OF THAT DAY OPENING BASELINE AGAINST A 3 PERCENT ALLOWANCE ON THE SAME BASELINE, 54 PERCENT OF THE ALLOWANCE; THE 1.88 PERCENT AGAINST 6R COMPARISON IN T743 P... |  |
| T746 | main 9 Dec 2026 7:13, EURUSD-only across the three window... | HistData 1-minute, naive New York sta... | registered falsif... | EURUSD ALONE IS NOT FALSIFIED IN ANY OF THE THREE WINDOWS, BUT IT IS NEGATIVE BEFORE COSTS IN BOTH OLDER WINDOWS, SO IT DOES NOT CHANGE WHAT THE BOOK IS: THE EDGE IS A 2016-2025 PHENOMENON AND ON E... |  |
| T747 | main 9 Dec 2026 7:20, is the reclaim leg a stored list wh... | re-ran the EURUSD section of build_in... | provenance | THE PREMISE IS WRONG AND THE CORRECTION MATTERS: THE EURUSD BOOK IS 515 FADE LEGS AND 287 RECLAIM LEGS, BOTH GENERATED FROM M1 SIGNALS, AND ALL 802 RE-DERIVE EXACTLY WHEN THE ORIGINAL INPUTS ARE RE... |  |
