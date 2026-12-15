# Research state, 9 December 2026 (written 19:30 Cairo)

Requested at Telegram 85868092. One document, read end to end.

## How to read this

- Every figure below was taken from tonight's reports and ledger rows as they were sent. I could not open the ledger file, METHOD_NOTES.md, the audit files or the CSVs from where this was written, so **nothing here was re-run for this document.** "Reproduced" below means the research agent reported reproducing it (stated with its ledger row). I did not reproduce anything myself.
- Ledger rows (T-numbers) are cited where I saw them. The ledger is at least 746 rows long. This document covers the tests that were reported tonight. It is not a full dump of the ledger, and a test I did not see a verdict for is listed as unresolved, not inferred.
- Where a number is conditional or a lower bound, the same line says so.
- Nothing here is a recommendation to buy or not to buy. Nothing is funded, nothing is live, no money has moved, no order has been placed.

---

## 1. Where the book stands after tonight (corrected numbers only)

### 1.1 The book

| item | value | note |
|---|---|---|
| Book | EURUSD only, two legs (fade plus reclaim) | |
| Trades | 802 | 2016-2025 |
| Total | +49.6R | in-sample decade; mid-priced, 2023 spread table |
| Rate | 4.79R a year | |
| Sharpe | 0.77 | as recorded; I did not see it recomputed tonight |
| Frequency | 13.4 trades per 60 days | two legs, not 15.3 (the 15.3 included the struck third leg) |

Scope limit on "verified". The research agent reproduced the **fade leg** (236 of the 802 legs) trade by trade, to 1e-9, from HistData minutes (T729). The **other 566 legs (the reclaim leg) were not rebuilt from signals.** The floating-path work (T740) mapped 800 of 802 stored legs to minute data and reproduced the stored -15.41R realised excursion exactly. So the stored trade list is internally consistent. The reclaim leg's signal generation has not been independently rebuilt.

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
- **Basis caveat, same line:** 3.76R at 0.50% is 1.88% of the *starting* balance (63% of the 3% allowance). You raised this at 19:12. The 1.62% figure divides by that day's opening baseline (higher of balance or equity, per the firm's wording as the research agent read it). The ratio 1.88 / 1.62 implies a baseline about 16% above the starting balance on that day, which is my arithmetic. I did not see which start date that day belongs to, and a path 16% above start would already have passed the +8% target. I could not close that question from what I saw. On either basis the day is under the 3% allowance. Whether it is 54% or 63% used depends on the basis.
- The daily-rule failure count is a lower bound wherever it came from an exit-day realised series. The 0.0% at 0.50% is from the floating path.
- Above 0.50% the rule does bind (3% limit, share of starts failing): 0.0% up to 0.75%, 13.2% at 0.80%, 18.3% at 1.00%, 50.0% at 1.25%. Against a 5% limit nothing in the table breaches.

### 1.6 EURUSD-only across three windows (T745, T746), registered rules

Same chain as the pre-2005 test: HistData 1-minute, New York stamp to UTC to EET server day, 600-bar day filter, ATR14, fade L10, 1R target, 5-day hold, 20% spike filter, cost 2 spreads plus 0.6 pip. Falsified if the 1x uncut mean is below minus two clustered SE.

| window | n | mean (R) | clustered SE | t | line (-2 SE) | verdict |
|---|---|---|---|---|---|---|
| 2000-2004 | 96 | -0.0621 | 0.0729 | -0.85 | -0.1459 | not falsified |
| 2005-2015 | 263 | -0.0281 | 0.0412 | -0.68 | -0.0823 | not falsified |
| 2016-2025 | 235 | **+0.0850** | 0.0449 | +1.89 | -0.0898 | not falsified |

Breakeven cost multiplier (descriptive, no label): 2000-2004 none exists (gross -0.0520 before cost 0.0101); 2005-2015 none exists (gross -0.0185, cost 0.0096); 2016-2025 6.81x (gross +0.0996, cost 0.0146).

What it says: EURUSD alone does not rescue the older decades. Both older windows lose **before** costs. The only window that pays is 2016-2025, and its t of +1.89 is under 2. **A 2016-2025 edge that older data does not falsify, and does not support.** The test could have changed what the book is, and it did not. Note also that "not falsified" is a label for sitting above the line, not a pass. The older windows are underpowered: 2000-2004 has 96 trades.

Caveats: the pre-2005 costs use the 2023 spread table, which flatters older windows (spreads were wider then). A negative result is therefore not rescued by that, and a positive one would not have been proof.

---

## 2. Every test run and its verdict

Marks: **dead** (failed its gate), **descriptive** (reported, no verdict carried), **live** (still standing or running), **struck** (withdrawn, see section 3), **open** (not concluded).

### 2.1 EURUSD funding book and its checks

| test (ledger) | what was done | result | mark |
|---|---|---|---|
| Fade reproduction (T729) | rebuilt fade leg from HistData minutes, 2016-2025, six pairs | 1414 of 1414 trades match to 1e-9; reclaim leg not rebuilt | live (fade leg reproduced only) |
| Day-boundary sensitivity (T730) | EET day vs New York day, six-pair, 2016-2025 | pooled shift 0.005R a trade, 0.19 SE; two pairs change sign (GBPUSD moves more than its own edge) | descriptive |
| Pre-2005 falsification, Book A (T731) | six pairs, EET day, 2000-2004, 480 trades | mean -0.0534, clustered SE 0.0301, line -0.0602, t -1.77. **Not falsified** (label, not a pass). Gross -0.0331R, -4.64 pips against a 4.44 pip round turn. 2003 alone -18.4R; two of five years positive | not falsified; edge absent before cost |
| Pre-2005 unlabeled numbers | tail cut -0.0644, 2x cost -0.0737, 3x -0.0940, breakeven none | registered as numbers with no label | descriptive |
| Day-convention correction (T732) | agent had said pre-2005 could only be built on the NY day; wrong | both conventions buildable; EET one counts | correction |
| Book B (T733) | three full pairs, 2000-2004 | -0.0956, SE 0.0416, line -0.0832, t -2.30, below its line | **descriptive only**: not the registered book, a second look at a panel where the registered look did not cross; leans on EURJPY (+0.1318, the only positive pair) |
| History comparison (T733) | pooled six-pair, clustered pair-month | 2000-2004 -0.0534 (t -1.77), 2005-2015 -0.0112 (t -0.66), 2016-2025 +0.0224 (t +1.24); 2016-2025 minus 2000-2004 +0.0758, t +2.16; minus 2005-2015 +0.0337, t +1.35 | descriptive; three windows cannot tell a trend from three draws; the 2.16 is early panel vs late panel |
| Cushion check across windows (T733, T734) | fade leg only, realised equity | excursions at 0.50%: 2000-2004 -9.29R, 2005-2015 -13.55R, 2016-2025 -6.86R. Two-leg book exists only for 2016-2025 | descriptive, realised basis only (floating not measured for fade-only windows); the 2.29-point line in these rows is struck |
| Start-date table rebuild (T736, T737) | two-leg book, 2548 starts | recorded table reproduced to within one day at every level; the 21% / 2253-day figure was a script defect, fixed | live (see 1.4) |
| Minute-level floating rebuild (T740) | 800 of 802 legs | -16.92R, cushion 1.54 | live |
| Start-date table on floating path (T742), worst floating day (T743) | see 1.4, 1.5 | 0.50% row unchanged; higher rows worse | live |
| Concurrency cap (T744) | half size on any leg opened while another is open | see 2.4 below | descriptive, not in the funding case |
| EURUSD-only three windows (T745, T746) | see 1.6 | all three not falsified | live (as a label) |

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
| **Clock-family search** (EURUSD constructions firing on different days from the fade and reclaim) | the one that cleared the gate fired 1.9 times per 60 days. 15.3 minus 13.4 is 1.9, so this appears to be the overnight gap leg, which is now **struck as unverified** (3.3). Four of the last five attempts failed the gate outright. The square-root law was reported to need seven to nine times the current rate (90-120 trades per 60 days) | **open, no surviving addition**; "no fast route" stands as a descriptive statement, but its 1.9 per 60 days refers to the struck leg |
| Closed earlier in the day (from the bench todo, not re-read) | three-arm breakout book (fails the gate); level-break continuation (negative on all six pairs in both halves); displacement continuation (positive in training, negative held out in every cell); two-leg cross-sectional reversion and round-number barrier reversion (under the bar); first-session overreaction (dead in both halves); any family whose R comes from the pattern's own extreme | dead |
| History: decade question (T726-T728) | no pre-2005 data on disk. Re-audit of rows killed by R geometry: none flips, because gross pips edge is below the round turn in pips (T605: 0.45-0.98 pip against 0.9). Target-exit cells judged on a median before T634 (T548, T559, T566, T605, T619, T620, T621): mean also negative in every verdict-carrying cell | dead, re-audit closed |

### 2.3 Other books touched tonight (read from the research agent's reports of about 00:05 to 00:40; not re-read later and not reproduced by me)

| item (ledger) | result as reported | mark |
|---|---|---|
| Clock defect on the GBP opening-range book (T483-T496) | the old panel read the clock an hour late; corrected +0.0837R per trade against +0.0623R, Sharpe 1.07 against 0.75. Rebuilt engine, not the programme engine | live, corrected |
| V1 partial exit at 2R (T497, T506) | the agent's first result (+0.1194R paired, t 14.70, pass rate 44.1% against 26.6%) came from an engine that booked a partial on trades already stopped out. Engine retired | **struck**, T497 superseded, T506 records the withdrawal. Do not quote any V1 figure from it. The other side's figure (-0.0794R paired, fixed risk) was not reconciled |
| S42 sweep and reclaim (T499) | all 18 cells negative on the corrected clock | dead |
| S38 prior_R regime filter (T500-T502) | not reproduced from a rebuilt variable; reproduced on the stored column: quintiles -0.1950, -0.1202, +0.0618, +0.4321, +0.6419 against the ledger -0.211 to +0.591; filter worth +776.36R on the corrected clock against +864.20R published | live; the agent's earlier 2025-only reading ("not monotone") was wrong and is recorded as such (T501, superseded by T502) |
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

---

## 3. Everything struck, and why

Nothing in this table stands. Do not quote the left column.

| # | struck figure | why | replacement |
|---|---|---|---|
| 3.1 | **2.29 points of cushion** at 0.50% | computed on realised equity; the floating path is deeper (-16.92R against -15.41R) | **1.54 points**, mid-priced, spread and swap not charged (T739, T741) |
| 3.2 | **Three-leg row: 73% reach, 18.86R excursion, 0.57 points** | rests on the G1 series, which could not be found. The rebuild from weekend_gap_trades.csv gave +51.64R against the recorded +64.3R, so that file is not the G1 leg | none until G1 is rebuilt and re-gated from scratch. Book is two legs |
| 3.3 | **G1: +14.7R, 55.3% wins, +11.3R after the tail cut** (overnight gap reversion, k = 0.15, held out 114 trades, mean +0.129R) | no script on disk builds an ATR gap threshold; the only gap generator filters on a fixed 0.10% of price with a 1.5 ATR stop and a 2R target, and its EURUSD held-out total is -0.95R on 260 fires. No stored CSV carries the leg. Struck as **unverified**, not shown to be false | none; G1 stays paper, and it was never part of the two-leg case |
| 3.4 | **0.65% row: "0% floor hit, 73% reach"** | realised-basis. Floating path at 0.65% reaches 11.00% of equity | 71.0% reach, 2.6% floor, 26.4% open, median 601 days |
| 3.5 | **Deeper rows: 1.00% floor 9.4%, 1.25% floor 21.2%** | realised-basis, understate floor risk | 13.5% and 26.9% (0.80% floor 6.9%, was 6.0%) |
| 3.6 | **FAST and SLOW routes** (1.00% at 62% pass, 0.40% at 84.2% pass) | priced on the three-arm book whose edge was a missing cost, or on figures since corrected | none |
| 3.7 | **Fee ladders ($32 / $37 / $48 / $99), days-to-funded tables, the no-deadline risk grid** | same reason as 3.6 | none |
| 3.8 | **EURUSD +0.0888 (2016-2025)** | the 2015 warm-up leaked in; n 236 | **+0.0850**, n 235, t +1.89 (T745). Under the asymmetric rule the middle window moves to -0.0324; the table above uses the uniform rule and no verdict moves. **I did not see the six-pair per-pair table (T735 source of 3.9) or its EURUSD t of 2.10 rerun**, so those still carry +0.0888 and should not be quoted until they are |
| 3.9 | **"Five of six pairs positive"** | that was a sign count at another cell; at the traded cell it is four of six, and only EURUSD is more than 2 SE from zero | four of six, one distinguishable |
| 3.10 | **"21% reach, median 2253 days"** at 0.50% | defect in eurusd_book_clock.py (thresholds divided by r twice, demanding 32R instead of 16R). Fixed and confirmed against an independent rebuild (T736, T737). The script's own pre-fix output is what is struck | 63.4%, 792 days |
| 3.11 | **"Floor never touched" statements** | the floor is exactly touched at 0.591% per R | at 0.50% it is not touched on either basis |
| 3.12 | **"No start reaches the floor ... floating unmeasured"** line | floating is now measured | 3.1 |
| 3.13 | **15.3 trades per 60 days** | included G1 | 13.4 |
| 3.14 | **Median days read as time to funded** | median among reached starts, biased short; reaching +8% is phase 1 only | quote the share not yet reached next to every median |
| 3.15 | **Agent's V1 partial-exit results** (other book) | look-ahead: a partial credited after the stop was already touched. Engine retired (T506) | none |
| 3.16 | **"Six to eight months"** as a timeline | a projection on a book that does not exist yet, never tested | none |
| 3.17 | **The 2.25x scaling (about 30R, about 15% of equity) for the two-leg book in 2005-2015** | extrapolation from one window (2016-2025), labelled as such; the older windows cannot measure the two-leg book | the measured statement: the fade leg alone drew -13.55R in 2005-2015 against -6.86R in 2016-2025. Not a measurement of the two-leg book |
| 3.18 | **A mix-up in T733** (compared the fade leg in one window against the two-leg book in another) | corrected as T734, appended not edited | see 2.1 |

---

## 4. What is still open

| item | state |
|---|---|
| **Firm's written answer on the 10% drawdown at the phase boundary** | **Not sent. No answer exists.** Reading A: re-based to each phase's account, phase 2 starts 10% below the new balance. Reading B: one fixed level at 90% of the original size, leaving 18% of room after phase 1 (10% under Reading A). Draft written; support route is support@fundingpips.com (published on their help centre and in section 23 of their terms), ticket form at https://help.fundingpips.com/hc/en-us/requests/new as fallback. Needed from you: approval of the words and the email address your FundingPips account is registered to (Gmail and Outlook are not connected here). The firm's 2 Step Standard article, as the research agent reported it, says "Max Loss Limit: 10% of the starting account size. This is a static floor; it never moves." (https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard). That wording supports both readings because "starting account size" can mean the size at purchase or at the start of each phase. I did not fetch it myself. **Do not pick one.** |
| **30-day inactivity rule** | Named in the funding todo as the only thing that binds timing. **I have not seen its wording, source or consequence in anything I could read tonight.** Unverified. |
| Phase 2 | not simulated. The 63.4% is phase 1 only; phase 2 floor handling is unresolved (above) |
| Reclaim leg | signals not independently rebuilt (566 of 802 legs); stored list reproduces |
| The 36.6% of starts not yet at +8% | 931 of 932 are in profit but have not reached the target |
| Cost model | 2023 FXCM hourly spread table in the backtest. Live FundingPips spread samples exist (below) but are one reading per hour, not a table |
| Concurrency cap | descriptive; needs data it did not see |
| Daily-rule basis | 54% against 63% of allowance; which start date the 27 July 2020 day belongs to was not checked (1.5) |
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
| A reclaim-leg rebuild from signals reproduces the 566 legs | scope limit in 1.1 |
| A forward record on tick data in which the EURUSD fade and reclaim keep a positive mean over a real number of trades. The only registered thresholds I saw are 60 sessions for the cable arms and 50 appearances for the log; I saw no registered threshold for the EURUSD book | sections 1.6, 5 |
| A third decade of evidence that is not negative: the older windows would have to turn positive in future data or on another instrument set | 1.6 (both older windows lose before cost) |
| A second construction that fires on different days from the fade and reclaim, clears the five-part gate, and is rebuilt from scratch (the G1 route again) | 2.2 clock-family row |
| Live bid-ask marking (spread and swap charged to open legs) that leaves the cushion near 1.54 points | 1.3 |
| The concurrency cap holding on data it never saw. It is shallower only in 2020 today | 2.4 |

### Would move it toward the book not being fundable

| condition | where it comes from |
|---|---|
| The firm confirms Reading A (10% re-based each phase). Phase 2 room is 10%, not 18% | section 4 |
| The reclaim leg fails to reproduce, or is a decade artefact | 1.1 |
| Live cost, spread and swap move the cushion from 1.54 to nearer the floor. The floor touches at 0.591% per R now | 1.3 |
| Forward record below zero on tick data. The only forward numbers so far are single-digit sessions on other books | section 5 |
| A start-date table that, rerun with phase 2 included, drops the reach rate materially. Phase 2 has not been simulated | section 4 |
| The "not falsified, not supported" status resolving the other way: any older-window EURUSD result below its line (2000-2004 line -0.1459, 2005-2015 line -0.0823) would falsify under the registered rule. Both are above it today | 1.6 |

### What does not move it

- Anything that rests on a struck figure (section 3).
- Widening the fade across pairs (settled: thin edge).
- Faster sampling of the same daily edge (settled: it reprices the edge, it does not create one).
- The concurrency cap alone (descriptive, one cluster of days).

*End of document. No recommendation is made either way. The decision is yours.*
