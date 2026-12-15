# Rejected-rules register

Built 2026-12-11 for the trading research programme. One row per rule that has been tested and
rejected, with the rule, the panel, the number, the reason, and the document it came from. The
purpose is to stop the same ground being covered twice.

Rule level, not cell level. A rule appears once with its decision cell; the 6,670 individual cells
live in the trial ledger. Where a rule has no document it is marked **transcript only**.

Sources: the write-ups in `/downloads` from 9-11 December, the programme's trial ledger
(`trial_ledger-3111c0ea.csv`, 763 rows, T001-T763, last written 9 Dec 23:39, predates 10-11 Dec),
and the programme's own reports in the conversation record. Nothing in this register was re-derived
except where it says so. The numbers are the ones the documents report.

---

## 0. Holdout reads, by panel

A holdout is evidence because it was unread. This is the ledger of which ones have been spent, so that a
reader can see it before reading any number that came from one. The count is per panel, because a holdout
is spent one panel at a time and a single total would hide which tape is used up.

| Panel | Tape and window | Reads | What that means |
|---|---|---|---|
| NDX 100 | the wave-one tape, 1,804 holdout sessions, 1994-2025 | **43** | Wave one 1, the F2 cluster test 18, wave two 24. A pass from here is worth materially less than one from an unread panel, and rows R03-R13, R23 and R-F2c carry that discount |
| FX, modern | five pairs, 1999-2025 | **3** | The carry wave returned a holdout best of 1.27 here. Not spent to the NDX degree, and not unread either |
| FX, old | five pairs, 1971-1999 | **2** | Holdout best 1.34. Read the same way |
| S&P 500 | wave-six tape, 1988-2026, dividends constructed from the total-return index | **0** | Fetched, validated and searched for 144 cells, and the holdout was left unopened on purpose: reading it to confirm a null would have spent the only virgin tape in the programme for no information (5.4) |
| Nasdaq 100 | wave-six replication leg | **0** | Unread, used as replication only |
| Gold | `gold_panel.csv` 94a96cc0, 14,871 sessions, 1968-01-02 to 2026-12-10, LBMA AM fixing, validated 8811acef | **0** | **The only first-read tape in the programme**, and it stays unread because a holdout is spent on a cell that clears the bar rather than on one that explains why it did not |

**The NDX tape's 43 is the number that matters and it does not move.** Wave one read it once, the F2
cluster test eighteen times, wave two twenty-four times: forty-three reads of one holdout on one tape. A
pass from it from this point on is worth materially less than one would have been before those reads,
because a holdout is evidence only while it is unread, and forty-three looks at the same 1,804 sessions is
a multiple-comparisons problem that no per-cell bar repairs. The selection is across looks, not only
across cells.

**The repair is a fresh tape, not a different split.** Re-splitting the same sessions, or moving the
boundary, does not restore the property that has been spent. Rows R03 to R13, R23 and R-F2c come from that
tape and carry the discount; any future row from it states the count in its window cell.

**What counts as a read, stated so the numbers mean something.** A read is any evaluation whose output
was looked at, including a wall measurement over the full tape. On that basis the modern FX panel has been
read three times and the old panel twice. The wave-three reads of the four majors are **not** in these two
numbers: they were spent on wave-three price cells and are counted with wave three, not with carry. A
count whose rule is unstated is not a count, which is why the rule is here rather than in a footnote to a
number.

---

## 1. The register

Gross and net are in R per trade unless the row says otherwise. "Fails" means it fails the
programme's own pre-stated bar, not that it is worthless.

### Nasdaq / NDX100 books, 9-11 December

**A gold row carries its fix in the row.** The gold tape is close-only, the LBMA AM fixing, so a gold
number is a 10:30 London print and a rule measured on it has not been shown to be executable at that price.
Every gold row states that in the row itself, before its number, and not in a note underneath the table. It
is the difference between a measurement and a trade.

| ID | Rule as specified | Instrument and panel | Window | n | Gross | Net | t | Why it failed | Source |
|---|---|---|---|---|---|---|---|---|---|
| R01 | ORB, 90-minute range, stop at opposite extreme, exit at the bell | USDJPY, three tapes: HistData M1; MT5 FundingPips build 6380 on generated ticks; an independent rebuild from raw data | 2005-2025 (HistData), 2016-2025 (MT5) | 3,974 / 2,560 / 9 cells | +0.1131R HistData, +0.0844R MT5 before commission | +0.0783R HistData, +0.0523R MT5 at the spread its history charged | 3.87 HistData best cell, 1.84 MT5 | **Rejected on selection, cost and tail. The verdict does not move and the third tape makes it stronger.** The MT5 cell is faithful to the rule (mean risk 27.04 pips against 26.5, 56 of 2,560 fills off the level by a mean of 0.010 pips, 1,495 of 1,497 clock exits at 16:00 London) and it does not corroborate the edge: +0.0523R at the spread its bar history charged, +0.0213R floored at 1.0 pip, +0.0052R at 1.3, -0.0109R at 1.6, break-even at 1.40 pips round trip. Selection: 3.87 and 1.84 against the 4.53 family-wide bar in force (4.5249 carried up, at 8,274 trials), or 4.3 for the 126-cell grid it came from. Tail: the top 1% carries 62.8% of total R on HistData, and on the MT5 tape the best 26 trades sum +194.21R against a total of +134.01R, so the other 2,534 average -0.0238R at t -1.02, and one trade on 2024-07-11 carries 15% of the total. Tail-dependent on every tape. The rebuild landed within 0.03R of its own placebo and is carried as a defect candidate, not a result (2.1); its conclusion stands even though its number does not | `results_rsi2_ndx_and_orb_10dec.md`, `orb_rsi2_audit_9dec.md`, MT5 report and `ORB_USDJPY_90_16.csv` 11 Dec, ledger T525/T534/T640-T642 |
| R02 | ORB grid, 14 instruments x 3 widths x 3 exits | 14 instruments, M1 | 2005-2025 | 126 cells | - | - | 3.87 best | No cell clears the pre-stated bar. Five cells cleared 3.3 and all five are USDJPY; the yen leg was already in the ledger at T525 an hour before the grid ran, so the grid re-derived a known result rather than confirming it | ledger T543/T544 |
| R03 | ORB 90/16, transposed: 09:30-11:00 ET range, first break, stop at opposite extreme, exit 16:00 ET | NDX100 CFD M1 (his broker) | 2019-2025, 1,804 sessions | 1,589 | +0.0422R | +0.0214R | 1.13 | Fails 3 of 5 bar items. The best 1% of trades (16) sum to +54.2R against a total of +34.0R; remove them and the mean is -0.0128R. Zero-crossing at 1.03 index points of slippage per fill, against a spread of 1.0 point | `NDX100_registered_books_11dec.md` |
| R04 | ORB 90/16 on the second feed | QQQ M1 RTH | 2014-2024, 2,523 sessions | 2,312 | -0.0169R | -0.0592R | -4.08 | Negative before cost. 2014-2017, which the CFD panel never saw, are -0.06 to -0.11R gross every year. Clears 1 of 6 bar items | `QQQ_second_feed_11dec.md` |
| R05 | Reclaim k=10bp: prior cash-session range, first sweep, close back inside, stop at the extreme, 1R target, else the bell | NDX100 CFD M1 | 2019-2025, 1,804 sessions | 455 | +0.0715R | **+0.0349R** | **0.86** | **Rejected on size, significance and slippage, not as a loss.** It sits 3 of 6 on the bar: it passes median (+0.0558R), best-1%-removed (+0.0242R) and frequency, and fails size (+0.0349R against a +0.0678R bar), a shuffle test at p 0.07, and twice the spread, where it is -0.0017R. Break-even comes at 1.95 index points a fill in total, which is 0.95 points of slippage **on top of** the 1-point spread it already pays: the entire edge is about two spreads wide, so it needs fills at the touch and never through it. Win rate 0.516, positive in six of seven years, drawdown 14.6R on the closed-trade curve and 15.3R on the floating path (the producer reports 16.2R; a path-convention difference of about 1R, named and not chased). Context cells, reissued on the corrected sign: k=5 630 trades +0.0058R at t 0.16, k=20 319 trades -0.0007R at t -0.01, so the k choice was never the issue. Every figure published for this book before 06:00 on 11 Dec was computed on an inverted R and is superseded | `NDX100_registered_books_11dec.md`, trade list `reclaim_k10_ndx_trades_audited.csv` |
| R06 | Reclaim k=10bp on the second feed | QQQ M1 RTH | 2014-2024, 2,523 sessions | 666 | **+0.0412R** | **-0.0371R** | **-1.07** | **A cost statement, not an edge statement.** The gross edge is real and larger than the index book's; the ETF's spread eats it whole, 0.0783R a round trip being 7.8% of 1R. Break-even needs fills at 0.53 of the spread actually charged, which the ETF cannot give. Median -0.0084R, positive in five of eleven years, drawdown 30.7R on the closed-trade curve and 31.3R floating (the producer reports 32.3R). Context cells: k=5 979 trades -0.0975R, k=20 439 trades -0.0361R. Superseded: the -0.1196R at t -3.41 published before 06:00 on 11 Dec was the same inversion, not a result | `QQQ_second_feed_11dec.md`, trade list `reclaim_k10_qqq_trades_audited.csv` |
| R07 | Close book v1.0 transposed: short 14:00-16:00 ET, stop 1x ATR20, flat at the cash close | NDX100 CFD M1 | 2019-2025 | 1,723 | -0.0029R | -0.0120R | -1.75 | Gross is a coin flip and the spread is 307% of it. One positive year in seven. The registered 15:00-17:00 block does not exist in this feed, so this is a weakened version of the rule and is labelled as such | `NDX100_registered_books_11dec.md` |
| R08 | Close book on the second feed | QQQ M1 RTH | 2014-2024 | 2,492 | -0.0106R | -0.0335R | -5.39 | Negative before cost, and cost makes it worse. Clears 1 of 6 | `QQQ_second_feed_11dec.md` |
| R09 | Overnight drift: long cash close to next cash open, every night, no filter | NDX100 CFD M1 | 2019-2025, 1,625 nights | 1,625 | +5.457bp | +1.143bp | 0.48 | Gross is real and replicates; his carry eats 79% of it. 1.526bp spread + 2.788bp swap against 5.457bp gross. At 2x spread it is -0.38bp before swap. Break-even swap 10.34% against his 7.33%. 2 of 5 bar items | `overnight_drift_11dec.md`, `REGISTER_overnight_11dec.md` |
| R10 | Overnight drift on the second feed | QQQ M1 RTH | 2014-2024, 2,522 nights | 2,522 | +3.783bp | +0.741bp | 0.45 | Net of spread only, no swap. Break-even swap on the ETF is 1.86%, so the ETF is a worse home for this trade, not a better one. 1 of 5 bar items | `overnight_drift_11dec.md` |
| R11 | Overnight drift restricted to two weekdays | NDX100, three documents, three different picks | 2018-2026 | 2,305 / 2,199 | +12.84bp traded vs +1.76bp others | - | 2.72 | Three documents picked three different pairs of nights from overlapping data. See section 2.3. No weekday filter is a candidate | `nas100_overnight_strategy.md`, Round 13 report, `overnight_drift_11dec.md` |
| R12 | RSI(2) < 10 at the cash close, exit first close above the 5-day MA or 10 days | NDX100 daily cash closes | holdout 1985-2005, 5,111 days | 546 | +23.1bp per trade | -0.351bp/day vs benchmark | -0.27 | Failed its own pre-registered holdout against a bar of 4.3, under three standard errors (plain, Newey-West 5, month-block bootstrap). Pre-registration hash 890fc325...ca55a | `prereg_rsi2_ndx_10dec.md`, `results_rsi2_ndx_and_orb_10dec.md` |
| R13 | RSI(2) as first reported (the "t 8.31" lead) | NDX100 / SPX500 daily | 2017-2026 | 547 | +79.9bp | +87.0bp as stored | 9.35 reproduced | Superseded by R12. Overlapping 2.99-day holds mean the t divides by sqrt(2.99); non-overlapping it is +46.9bp at t 3.85, and about half the mean is unconditional index drift (+23.0bp over 3 days) | `orb_rsi2_audit_9dec.md` |
| R14 | OpenStrats USDJPY Trend4: 48-bar z, \|z\|>=1.5, 3-hour hold, 12:00-19:00 UTC | USDJPY H1, HistData M1 | 2008-2024, 2025-26 untouched | 5,375 (publisher) | +3.0% full history | - | 2.15 (2014-24 daily mean) | Rejected for portfolio fit. Full history +3.0% with a -61.7% drawdown and Sharpe 0.07; the edge exists only in the window the publisher selected. 2008-2013 is -54% | `results_rsi2_ndx_and_orb_10dec.md`, replication report 8 Dec |
| R15 | Frozen Strategy A: prior_R > 0.9074 | GBPUSD / GBPJPY | 2005-2014 fit | - | - | - | - | Not tested on the index and should not be. The threshold is the 60th percentile of a 2005-2014 FX distribution, and the rule as held states no intraday entry, so reproducing it means inventing the entry. It stays frozen as the live book | `NDX100_registered_books_11dec.md` |
| R16 | 15-minute ORB, 09:30-09:45 box, 1:2 target, one trade a day | NAS100, Dukascopy 15m | 2015-2026, 3,550 sessions | 2,938 | +0.216R | -0.021R at 2.6bp; -0.325R at 6bp | 8.02 gross | Real gross edge, entirely inside the cost band. Break-even 4.9bp round trip. A random-box null puts the actual t at the 53rd percentile, so the 09:30 box carries no information: it is generic range-breakout continuation | Round report 6 Dec |
| R17 | Mirror fade 90/16: sweep the range extreme, trade the opposite way, stop 1R | USDCAD, AUDNZD, CHFJPY, EURCHF M1 | pre-registered 4x9 | 36 cells | all negative | USDCAD 90/16 -0.0099R | -0.32 | Every cell negative train and held out, at the flat and the corrected cost. The first version of this leg was defective (stop placed on the profit side) and everything from that batch was withdrawn | ledger T640-T642 |
| R18 | Pre-FOMC announcement drift: long for the 48h into the 14:00 NY announcement, no filter, no stop. Original run on a seven-instrument basket; re-run on the NAS100 leg alone on his own feed | US500, US30, NAS100, DAX, gold, silver, WTI (original); NAS100 only (11 Dec tape) | 85 events (original), 55 scheduled announcements 2019-2025 (NAS100) | 85 / 55 | +63.98bp NAS100 gross | +39.8bp original after cost, **+58.42bp** NAS100 after cost | 3.48 original, **2.51** NAS100 | **Not dead as an effect, not a candidate, and on his own tape it now fails the evidence bar too.** The original run is the only cost-net positive result in the programme: +41.6bp discovery (t 2.85), +37.1bp holdout (t 1.99), seven of seven instruments positive, null p<0.003 on the pre-specified test. The NAS100 re-run on his feed at his cost reproduces the sign and a larger number, and still misses: +58.42bp at t 2.51 against a 3.3 bar, where this dispersion would need +76.8bp. The difference from the original is window and instrument count, not contradiction: 85 events across seven instruments against 55 on one. About a quarter of the gross is ordinary index drift (control +15.47bp at t 1.83 over 515 non-overlapping 48-hour pairs), leaving an event excess of +42.95bp at Welch 1.74. Cost is 8.7% of gross, 5.57bp of which 1.55 is spread and 4.02 is two nights of long swap, so the effect does survive cost comfortably. It fails the 45-day objective regardless: 8 events a year cannot reach +8% inside 60 days. **This is the same instrument on a different feed, not an independent draw** (2.5). The QQQ leg is R23, and it came back a draw rather than a confirmation. **It would not clear 4.53 either**: the 3.3 it passed was the single-cell bar in force when it was registered, and under the family-wide bar now in force (4.5249 carried up to 4.53 at 8,274 trials), its 3.48 falls short, so read this row as a fail against the current bar that was a pass against the bar it was run under | Round report 6 Dec; `REGISTER_prefomc_11dec.md`, `prefomc_drift_11dec.md`, `prefomc_events.csv` |
| R19 | G10 carry, rank on 3-month rates, long top 1-3 / short bottom 1-3, monthly | 8 currencies, FRED | 2015-2026, 144 months | 144 | -2.7 to -5.9bp/month | -2.8 to -6.0bp/month | Sharpe -0.07 to -0.15 | No G10 carry premium in spot on this sample. Gross is already negative, so this is not a cost problem | Round 12b report |
| R20 | Sweep and reclaim of a prior-session extreme, FX | GBPUSD, GBPJPY, EURUSD, USDJPY + 4 | 2005-2025 | 18-72 cells | -0.065 to -0.36R | - | -3.61 pooled | Dead at the first gate, then dead again on the corrected clock, then dead on frequency (29 trades a year against a 15-per-60-days gate). One cell (EURUSD k10 1R) survives at +0.1071R held out and cannot reach +8% in 60 days | ledger T420, T499, T515, T612, T613 |
| R21 | IBS mean reversion: buy Monday/Tuesday when IBS <= 0.10, exit first close above the prior high | Nasdaq daily | not run | - | - | - | - | Declined before running. About seven trades a year, under a hundred on either panel; no plausible bar can be cleared at that count. Recorded so it is not run later as a discovery | `REGISTER_overnight_11dec.md` section 7 |
| R22 | Breadth / regime trend: hold the index when breadth, MA trend or vol regime is positive | Nasdaq | not run | - | - | - | - | Declined. Needs constituent-level breadth the programme does not have; the moving-average-only form switches once or twice a year, the same sample problem | `REGISTER_overnight_11dec.md` section 7 |
| R23 | Pre-FOMC announcement drift, the same rule as R18, run on the QQQ tape against a pre-registration frozen before the first number: long 48h into the 14:00 ET announcement, no filter, no stop | QQQ M1 RTH | 2014-2024, 79 events, of which 2014-2018 (40) were unspent | 79 / 40 | +58.66bp whole, +33.37bp unspent | +55.70bp whole, **+29.28bp unspent** | 3.42 plain whole, 1.82 plain unspent, **0.92 excess (Welch)** | **A draw, not a win, and the plain t of 3.42 is not a pass.** The bar is on the net excess over ordinary drift, and on the excess the whole window is 2.43. The five genuinely new years give +29.28bp net at t 1.82 against an unconditional 48-hour drift of +13.33bp, so the excess is +15.95bp at 0.92 on 40 events: nothing. Removing the already-spent years removes most of the effect, which is the opposite of what an extension should do: 2019-2023 alone is +82.80bp at t 2.94, 2014-2018 is +29.28bp at 1.82. Positive on 25 of 40, median +39.10bp; 51 of 79 and median +63.50bp over the whole window. Cost 4.09bp in 2014-2018 at 1.48bp a fill, no swap. Two per-year negatives, 2016 -18.9bp and 2021 -31.3bp, against 2018 +90.1, 2020 +212.2 and 2022 +170.7. It neither overturns R18 nor confirms it: 40 events cannot resolve a 30bp effect against 160bp of dispersion, and if the effect were robust five independent years should not shrink to t 0.92. One note recorded and not a cell: the window ends at 13:59 and still carries +33bp gross in the unspent years, so the mass is not obviously concentrated on the announcement day | `REGISTER_prefomc_qqq.md`, `prefomc_qqq_drift_11dec.md`, `prefomc_qqq_events.csv` |
| R24 | Turn of the month: long from the last session of a month to the third session of the next | NDX daily 1994-2025 | 1994-2025 | 383 trades | +41.92bp | +21.31bp | 1.31 | Rejected. The excess over a random three-session hold is +21.77bp at Welch 1.27 against a 4.53 bar, about a quarter of what the bar needs, and cost is 20.62bp, half the gross. The entry mix is 43% Friday against 20% in the control, so it is partly a weekday bet, and the weekday bet was ruled out of scope. The interval on the excess runs from -12 to +55bp: uninformative, not negative | `screen_r24_result_11dec.md`, `screen_r24_summary.csv` |
| R25 | The session before a market closure, 287 closures in the tape including 9/11 and Hurricane Sandy | NDX daily 1994-2025 | 1994-2025 | 287 trades | +12.60bp | -0.38bp | -0.04 | Rejected on cost before any control is applied: 12.99bp of cost against 12.60bp of gross, so the net is zero before the control exists. Excess +7.05bp at Welch 0.78. Entry mix 54% Friday against 20% in the control, the same weekday bet as R24 | `screen_r24_result_11dec.md`, `screen_r24_summary.csv` |
| R26 | Twelve-month time-series momentum: long the index in the month after a positive twelve-month return | NDX daily, monthly holds 1994-2025 | 1994-2025 | 304 long months of 383 | +164.95bp | +94.46bp | 2.74 | Rejected. The control, a random month over the same window, is +131.24bp gross and +58.98bp net, so four fifths of the gross is unconditional beta and the timing contributes +35.48bp at Welch 0.72. Cost is 70.49bp, 43% of the gross. The plain t of 2.74 is against zero and is not the test | `screen_r24_result_11dec.md`, `screen_r24_summary.csv` |
| R27 | New 52-week high at a month end, hold the next month | NDX daily 1994-2025 | 1994-2025 | 34 trades | +99.19bp | +27.44bp | 0.34 | Rejected on sign and on sample. The excess is -31.54bp at Welch -0.36, so the candidate is worse than a random month. 34 trades in 32 years proves nothing either way and the row is recorded as uninformative, not as a negative | `screen_r24_result_11dec.md`, `screen_r24_summary.csv` |
| R-F2c | The F2 cluster test: eighteen cells across the F2 feature set, each with its own in-sample and holdout split | NDX100 CFD M1, the holdout tape that has been read 43 times | 2019-2025, holdout per cell | 18 cells | median holdout excess 64% of the in-sample size | 16 of 18 positive out of sample | median holdout Welch 1.18 | **Real but unresolvable.** The sign and the size survive: 16 of 18 cells keep their sign out of sample and the median holdout excess is 64% of the in-sample size, which is the shrinkage a real effect gives rather than the collapse a fitted one gives. What the holdout cannot do is resolve it, at a median Welch of 1.18 against a 4.53 bar. **Not a rejection as absent**, and not a candidate either, since no single cell clears. Any pass from this tape is now worth materially less than it would have been before the 43 reads (section 0), and the repair for that is a fresh tape rather than a different split | F2 cluster report, 11 Dec; wave two report, 11 Dec |

### The earlier December rounds (3-8 December)

Compact, because these are family-level searches whose cell-level record is the ledger. Counts are
variants, all counted against the trial budget.

| Round | Families tested | Variants | Best result | Verdict | Source |
|---|---|---|---|---|---|
| 1 | MA cross, Donchian, TSMOM, RSI MR, Bollinger MR, vol-regime trend, day-of-week, short-term momentum, inside-day | 54 | MA30/120 in-sample Sharpe 0.51; holdout 0.16 (t 0.35) | Inside the best-of-54 luck distribution (null 0.45). Walk-forward -0.14 | Round 1 report |
| 2 | Gold trend, intraday session ideas | 16 | Gold MA50/200 holdout Sharpe 0.83 vs buy-and-hold 0.85 | Earns less than holding gold. Every 4-market intraday portfolio negative in-sample | Round 2 report |
| 3 | COT positioning, calendar rules | 19 | COT z104 momentum, in-sample 0.25, holdout -0.26 | 0 of 19 passed the screen; best is below the luck median (p 0.84) | Round 3 report |
| 4 | Babypips/DailyFX/Investopedia taught rules | 27 | Parabolic SAR in-sample 1.53, holdout 2.53 | Fails validation: the edge lives in same-bar flip execution, and Yahoo FX data is corrupted pre-2019 (lag-1 autocorrelation -0.18 vs -0.01 on ECB). Best clean candidate, golden cross, p 0.16 | Round 4 report |
| 5 | Arabic blog (bermaa.com), 20 daily + 12 intraday | 32 | - | Nothing survives. The blog's own "markets are random" lesson is what the tests reproduce | Round 5 report |
| 7 | 12 pre-specified configs incl. EMA pullback H4, Donchian, RSI(2) H1, NR6 | 12 | EMA pullback H4: 17.6% pass both phases, net Sharpe -0.23 | All 12 net Sharpes negative. A 70% pass rate needs about +0.77 net Sharpe; a coin flip already passes 39% | Round 7 report |
| 8 | FX carry, XS momentum, value, trend; futures trend; diversified | 8 | Diversified: discovery 0.53, holdout 0.43, p 0.045 | Only significant row, and Sharpe 0.5 against a 0.77 bar. Pass rates 31-44% against a 14% coin flip | Round 8 report |
| 9 | Reddit / Forex Factory posted rules | 6 | 2MA + RSI(2) daily: Sharpe 0.25, PF 1.11 | None clears. Three lose significantly after cost | Round 9 report |
| 10-11 | YouTube/Reddit/FF/X/TradingView and free intraday data | 8 + 8 | - | Nothing holds up | Round 10-11 reports |
| 12 / 12b | Academic anomalies, 107 fixed specs, carry | 11 + 107 | Long-everything-on-Monday Sharpe 0.62 (43.5th pct of null) | 3 of 107 positive net; best sits below the luck median | Round 12 reports |
| 13 | 4 published anomalies on his own NAS100 CFD | 4 | Overnight weekday concentration (see R11) | One survivor, and it is a weekday selection. See section 2.3 | Round 13 report |

---

## 2. Contradictions, supersessions, and one reconciliation

Where two documents disagree, both numbers are recorded here. Picking one silently is how a register
becomes a story.

### 2.1 USDJPY ORB: three tapes, and none of them positive once cost is honest

**Tape 1, the ledger.** +0.0783R a trade net on 3,974 held-out trades (T642), HistData M1 2005-2025.
Gross +0.1131R, t 3.87 at the best of 126 grid cells.

**Tape 2, his broker's tester, with the per-trade file read.** MT5 FundingPips build 6380, M1,
generated ticks, history quality 98%, 2016-2025, $10,000. 2,560 trades, 255 to 259 a year. 1,063
stops and 1,497 clock exits, and 1,495 of those 1,497 exit at 16:00 London, so the clock is the rule's
clock. Mean risk 27.04 pips against the Python cell's 26.5. The bracket fills on the level: 56 of
2,560 entries sit off it at all, by a mean of 0.010 pips, median 0.000, worst 5.6.

As charged, net of his $0.50 commission: mean **+0.0523R**, sd 1.436, **t 1.84**. Before commission
+0.0844R at t 2.97. Win rate 0.430, stop exits mean -1.037R, clock exits +0.826R. The money figures
from the earlier read, $0.7525 a trade at t 1.47, are the same result on a worse basis: dollars mix
wide and narrow range days, R does not. The deals table nets $1,923.94 and the trades sum to $1,926.28;
$2.34 on 2,560 trades is rounding or a swap line counted once, and the row quotes the trade sum.

**The spread is what kills it, and the tester undercharged it.** The spreads the run actually paid:
mean 0.44 pips, median 0.30, tenth percentile 0.10, ninetieth 0.90. By year the mean runs 0.94 in
2016, 0.68, 0.46, 0.58, 0.30, **0.12 in 2021**, 0.37, 0.35, 0.33, 0.26. No retail USDJPY account
quotes a 0.12 pip spread, and his broker's is a constant today, not in 2016. The bar history is
thinner than the live market by a factor of two to four, so the run is flattered even though it was
not free.

Cost curve on the per-trade R series, his commission kept throughout, flooring the round-trip spread:

| Round-trip spread | Mean net R | t |
|---|---|---|
| as charged (0.88) | +0.0523 | 1.84 |
| floored at 1.0 | +0.0213 | 0.75 |
| floored at 1.3 | +0.0052 | 0.18 |
| floored at 1.6 | -0.0109 | -0.39 |
| floored at 2.0 | -0.0325 | -1.14 |
| flat 1.0 | +0.0217 | 0.76 |
| flat 1.3 | +0.0055 | 0.19 |

Break-even is **1.40 pips round trip**. Per year at a 1.3 floor: 2016 +0.028, 2017 -0.020, 2018
-0.037, 2019 -0.142, 2020 +0.098, 2021 -0.005, 2022 +0.090, 2023 -0.113, 2024 +0.061, 2025 +0.087.
Five up, five down. The cell is not a positive that survives cost; it is a coin flip whose sign is
decided by the spread assumption.

One mechanics note, because it changes the arithmetic and it applies to every MT5 export from him.
In this file `gross_R_fills` equals the raw fill-to-fill price move to 5e-5, and `net_R_money` is
gross minus the commission and nothing else: the implied commission is 0.616 pips, which at $0.81 a
pip is his $0.50. So the spread is not itemised in the accounting at all; it is already inside the
fill prices, and a round trip through a bid-ask pays **one** spread, not two. A floor adjustment must
therefore add the difference once per round trip. Charging it per side, which is the easy mistake,
doubles the cost of every sensitivity row above and turns a break-even at 1.40 into a break-even at
2.8.

**The tail.** The best 26 trades of 2,560 sum **+194.21R** against a total of **+134.01R**, so the
other 2,534 average -0.0238R at t -1.02. The top 1% is 145% of the total. One trade, 2024-07-11, a
clock exit, is +19.58R on its own, 15% of everything the cell ever made. Remove it and the book is
gone. This is the same shape as the NDX100 ORB row, on a different instrument and a different feed.

**Tape 3, the rebuild.** -0.51 to -0.57R across all nine cells, t -10 to -33, with a random-direction
placebo at -0.492R against the rule's -0.523R.

**What the three together say.** Tapes 1 and 2 corroborate the construction: same clock, same bracket,
same order of magnitude on commission. Neither corroborates the edge. Tape 1 is 3.87 on selection and
tail-dependent; tape 2 is 1.84 as charged, zero at any realistic spread, and 145% tail. Tape 3 agrees
with neither and lands within 0.03R of its own placebo, which is what a broken implementation looks
like rather than a null, so it is carried as a **defect candidate** and no longer balances the positive
tapes as an equal. What would settle it is one hand-traced trade from the rebuild against the same
trade on tape 2. Its conclusion stands even though its number does not: the rule has no edge on three
tapes, and the two positive ones disagree about magnitude, not about verdict.

### 2.2 The QQQ cross-check that passed

On the 1,263-session overlap the two feeds agree on all three books on trade count, win rate and
mean R inside tolerances fixed before the run (10% count, 5pp win rate, 0.05R mean). This is a
positive result, recorded because it licenses using either panel, not because it promotes a rule.

### 2.3 The overnight weekday row, reconciled by recomputation

Three documents disagree about which nights the drift sits on:

- Round 13 (6 Dec), his NAS100 CFD 2018-2026: "the night that ends Wednesday" is the strongest cell,
  Tue 12.7bp / Wed 12.0bp discovery, 9.0 / 15.6 holdout. Net Sharpe 1.06 at 2bp financing.
- `nas100_overnight_strategy` (before tonight), 8-year file, 2,305 nights: Monday and Tuesday nights
  (labelled by entry day) at 12.84bp against 1.76bp for the other three, t 2.72, net Sharpe 1.13.
- Tonight's run, 1,625 nights: Monday -9.88bp against Tuesday +10.63bp, reported as a forbidden
  variant because a weekday filter is fitted after the fact.

**Recomputed from the parquet tonight, by this register, not taken from any document:**

| Weekday table on the 2019-2025 CFD file | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| gross bp, nights labelled by **entry** day | +14.52 | +8.27 | +4.12 | +0.86 | -1.04 |
| gross bp, nights labelled by **exit** day | -2.44 | +14.30 | +7.91 | +4.51 | +2.38 |
| tonight's document, net bp | -9.88 | +10.63 | +4.47 | +0.80 | -0.98 |

Tonight's table is **exit-day labelled**: its "Monday" is Friday's close to Monday's open. Read that
way, all three documents agree that the drift is concentrated in the nights that end on Tuesday and
Wednesday, and Round 13's "night ending Wednesday" and the 8-year note's "Monday and Tuesday nights"
are the same two nights under different labels. On entry-day labels the two feeds give:

- CFD 2019-2025: Mon +14.52, Tue +8.27, Wed +4.12, Thu +0.86, Fri -1.04 bp.
- QQQ 2014-2024: Mon +11.89, Tue +8.11, Wed -0.73, Thu +1.86, Fri -1.63 bp.

So the effect the earlier documents describe is present on both feeds and is not an artefact of one
file. What does not survive is the claim that it is a discovery: it is a weekday filter, each
document picked a different pair of nights, and on tonight's file the Monday+Tuesday book nets
+7.70bp a night at t 2.28 over 665 nights, below the single-cell 3.3 bar that applied when it was
recorded and far below the 4.53 bar in use now. **Recorded as forbidden,
not as a candidate.** If it is ever to be tested it must be registered as its own rule on data not
yet seen.

### 2.3b The reclaim sign inversion

The reclaim trade lists recorded `gross_R` as the exact negation of the R implied by their own entry,
stop and exit: every stop +1.000R, every target -1.000R. 454 of 455 rows on the index and 666 of 666
on the ETF. The audit found it by recomputing R from the price columns; the producer then found the
line, `gross = (entry - exit_p) / risk * side` where it should be `side * (exit_p - entry) / risk`,
and it had come in with the recovered code rather than being introduced tonight. So the original
-0.1081R was wrong at source.

Corrected: NDX100 +0.0349R net at t 0.86, QQQ -0.0371R at t -1.07, against the published -0.1081R
and -0.1196R. The producer re-ran the stop-sign test over all twenty of its trade lists: the ORB and
the close book came back bit-identical, and the reclaim was the only family affected, at every k and
on both feeds. The construction itself was never in doubt once the four branches were written down;
an independent implementation reproduced the funnel counts and all 455 and 666 trade dates exactly.

### 2.3c The defect log: fifteen defects, and the test for each

**These are defects in instruments and accounting, not verdicts on rules.** A row in this section says
a number was computed wrongly; it does not say a strategy failed. The register keeps the two apart on
purpose, because one needs fixing before any further number from that source is worth reading, and the
other needs no further work at all. Four of the thirteen are sign or arithmetic errors in how a price
becomes a return; one is a cost line charged at a fraction of the live market; one is a measurement taken on
the wrong segment; two are designs that could not discriminate, a state true on 99.8% of days and a control
that did not match the cells subtracted from it; and five are process, which are the ones most likely to
recur, because nothing in a set of results reveals that the artefact behind them never existed, that a
column was mislabelled, or that a table was replaced. **The last one added is the most serious in the log,
because it is in the instrument every other number was measured with.**

| Class | Instance | How it showed | The test |
|---|---|---|---|
| Swapped target and stop | T611, 9 Dec: a short's target sits below, and the test used the long's condition, so the target registered as touched on the first bar after entry. 100% win rates on shorts | A win rate near 1.0 with no losing trade in a panel that should lose sometimes | Print the win rate beside the target and stop hit rates. If wins exceed the bars where the target was reachable, the conditions are swapped |
| Inverted R accounting | Reclaim, 11 Dec: `(entry - exit)` where `(exit - entry)`. Every stop booked +1.000R, every target -1.000R | Aggregate means of the right size and the wrong sign, with a clean cost line | `python3 audit/trade_list_sign.py <trade list>`: recomputes R from the row's own prices and compares signs. Gross R positive on stops and negative on targets is an inversion, in one second, over any list |
| A segment flag that wrote the wrong table | Wave three, 11 Dec: the run was invoked with the wrong segment flag, so the file labelled in-sample computed the holdout segment, and the holdout table existed before the in-sample table had closed | A holdout that was read before its in-sample table existed. The numbers were deterministic and unchanged when recomputed byte for byte, which proves the run was not steered and does not give the read its authority back | Assert the segment flag against the output filename before any write. The wave's holdout is **descriptive only and carries no out-of-sample weight**, and the in-sample table was recomputed and hashed after the fix |
| A state variable that cannot discriminate | Wave two V4, 11 Dec: the variance risk premium was defined as VIX minus realised volatility, tested with positive against negative. VIX sits above realised almost always, so the state was true on 8,031 of 8,051 sessions and the off side produced four trades | A test that reads as a null on the premium, when the sample could not have shown anything either way | Print the state's true rate and the count on each side before testing. A condition true on 99.8% of days is not a filter, and the repair is ranking the premium against its own history, which is a different definition and therefore forbidden after the fact |
| A short-side flag that never negated anything | Wave six, 11 Dec: wall.py's short-side flag left the price return and the carry with their long signs, so every wall printed with it was a long wall wearing a short label. Fixed. The producer states no delivered artefact is affected, because walls files carrying short rows show short rows differing from their long rows | Nothing in a long wall looks wrong. The label is the only thing that would have to be read, and it was wrong | Re-derive one short wall from a raw tape and compare against his file. **Status: asserted, not verified.** My re-derivation on the two tapes I hold gives WTI short **none** (-25.56 at one session, t -5.61) and UST10 short **none** (-6.60, t -12.85), against long walls of 21s and 63s. Until a file carrying short rows is in hand the claim stays an assertion, and if it disagrees every wall with a side column is restated. **The reassurance that followed was wrong, and it is the tenth entry: the short rows did differ from the long rows, because the sign had been applied, to the wrong quantity.** The wave-six file that followed does carry a side column and it is correctly signed: on all 30 venue-spread-horizon cells short net equals minus the long gross less cost to within 0.01, no cell has short equal to long, and none has short equal to minus long, so neither the missing-sign nor the whole-net failure is present there |
| A table replaced instead of reported | Wave six, 11 Dec: the first in-sample table was discarded because the NDX builder left in 64 sessions from late 1985 that the register's start date excludes and the validation does not cover. The hash is recorded and the table is not silently replaced | A sample that starts earlier than the register says it does, with the extra sessions outside the validation's reach | Record the hash of any discarded table and say why it was discarded. A replaced table with no hash is indistinguishable from a table that was tuned |
| A clause added after the table was seen | Wave six, 11 Dec: the register had no 200-window qualification floor and it was added after the producer saw the table | A rule that arrives in time to reject something. Acceptable only because it can reject and never promote, and because it was declared in the same breath as the table | **Any clause added after a table is seen is declared with the table and can only tighten.** A clause that could promote is a new search and needs its own cells |
| A sign applied to the whole expression instead of to the price return | Wave five FX, 11 Dec: the short row was computed as minus the entire net-of-carry-and-cost long expression, so the short side was **credited the carry and credited the cost** instead of charged both. Modern USDJPY at five sessions: the delivered short net is -3.26, and minus gross plus carry plus cost reproduces it to the penny, while the correct minus gross minus carry minus cost is -8.92 | Short rows that differ from the long rows. The difference was taken as proof that the sign had been applied. It had been applied, to the wrong quantity, and a wrong quantity produces a difference just as convincingly as a right one | Compare a short net against minus the long gross less twice the cost. A correct short satisfies short = -long - 2 x cost; a whole-net negation gives short = -long; a missing sign gives short = long. One line per cell separates all three, and the wave-six file passes it at a maximum deviation of 0.01 across 30 cells |
| A live snapshot used as a parameter, changed silently between issues | Five-minute line, 11 Dec: the USD conversion rate for GBPJPY sizing was the last close of a one-minute JPY series taken at build time, so the same code produced 161.473 at 08:21 and 161.462 at 08:27 and applied either one backwards over 59 sessions. Neither issue declared the change, and the second moved five columns besides the constant | R did not move, so no table showed it; lot sizes were overstated by up to about 3% in the months where the rate had travelled furthest, and a 0.007% move in the rate was a 2.4% move in lot size | **A constant that moves between two issues of the same file is a snapshot, not a parameter.** The test is reproducibility: build the file twice on different days and diff it. If a number changes, it needs a declared source and per-row provenance, not a value in the code. Fixed at source by taking the rate at each trade's own entry (7.3b) |
| A pre-registered condition that could not bite | Gold, wave seven, 11 Dec: qualification was made conditional on a 10bp-per-fill conservative panel, and the condition is vacuous because the spread is charged to the cell and to its control alike, so raising it shifts both means equally and leaves the excess and its t unchanged. Recorded as **disclosed, not patched**: replacing a pre-registered condition after seeing the run is forbidden, and an empty condition is a fact about the registration rather than a licence to edit it | Nothing. The condition prints, passes, and means nothing; the numbers either side of it are identical | **Any condition applied identically to a cell and its control cannot change an excess.** A cost-robustness condition has to be expressed as a change in the cell's own net or as a breakeven cost, or it is decoration. Before registering one, write down which of the two means it moves |
| A control that was not side-matched | 11 Dec, found by asking directly: the random-entry control pooled long and short equally for a both-side cell, while the cells ran 59% to 84% long in an index that rose many-fold, so the mix difference sat inside every excess. Found by the producer when asked whether the control was matched, and confirmed by re-running the four both-side F3 cells against a control matched to each cell's own mix | Nothing. An excess is a difference of two means and both look plausible; the mismatch is in the composition of one of them, which no single number shows | **Print the cell's side mix beside every excess number and draw the control from the same distribution.** F3 under the matched control: +72.37 to +55.94 at t 1.99, +71.64 to +66.36 at t 1.55, and the other two go to -22.95 at t -0.90 and -6.26 at t -0.14. Two positive, two negative, best t 1.99 |
| Rows under a panel label they do not belong to | Wave five FX, 11 Dec: 18 rows labelled panel M for USDJPY, GBPUSD and USDCAD carry 7,139 sessions whose long values do not reproduce from the panel-M tapes, so they are a different tape under the wrong label. **Vintage undeterminable, and deleted rather than relabelled**: they reproduce the old panel, not the modern one, since the modern file's USDJPY low short row prints -0.62 and the old file's USDJPY low long row prints the same -0.62, and their 7,139 sessions match no tape on disk, the modern tapes being 6,645 rows and the old panel's 7,140, 7,146 and 7,152 | Session counts that fit no panel, and long values that do not reproduce from the panel's own tape | Print the tape path and its session count in every row and check the count against the panel before use. The restated file carries a tape column for exactly this reason. A row whose vintage cannot be determined is deleted, not relabelled |
| No pre-registration artefact on disk before the run | Carry wave, 11 Dec: the design was frozen in a conversation message and the file was written after the run. Its own section 10 says so rather than pretending otherwise | A design that exists only in chat. Nothing about the numbers looks wrong, which is why it is only visible by asking where the artefact is | **Standing fix: no run starts without a hashed artefact on disk first.** A design approved in conversation is not a pre-registration, and a conversation cannot be hashed |
| A measurement taken on the wrong segment and reported as a property of the venue | Wave three, 11 Dec: every wall was computed on that venue's search window, the 2/3 split segment, and reported without saying so. Sterling's 63s/63s/252s becomes none/none/none on the full tape | A wall that exists only on the segment where the cells were found. Not visible in any single number: the arithmetic was right on every row | Print the sample's first and last date beside any statistic claimed about an instrument, and rerun on the full tape before the wall is used to flag anything. A right number about the wrong window is an artifact, not a correction |
| Spread undercharged by the tester | R01 tape 2, 11 Dec: MT5 generated ticks charge the spread held in the symbol's bar history, which ran 0.94 pips in 2016 down to 0.12 in 2021 against a live market two to four times wider | A cost line that looks real, 0.44 pips on average, rather than free, which is why it survived several readings | Print the spread charged, by year, beside the live spread. A generated-tick run's net is an upper bound until the symbol's spread is set to a realistic constant (method 6.2b) |

The general rule these fifteen give: a book's headline is not evidence that the book's arithmetic is
right. Recompute the smallest unit, one trade, from prices the author did not supply, and check what
the cost line actually charged before believing any net figure from a tester.

### 2.3d The register's own guards, and which of them has been shown to fire

Method 9.4 makes this a requirement: a guard names the worst input it exists to refuse, and carries one test
showing that input refused by that guard rather than by something upstream. A guard with no such test is
**untested**, which is a different and honest state from working. This is that audit for the register itself.

| Guard | The worst input it exists to refuse | What is actually on record | Status |
|---|---|---|---|
| Window floor (65 on gold, 50 on F3, 200 as a weak flag) | a cell with a handful of windows and a large excess | **Tested, 11 Dec, on a scratch copy of `wave3_walls_with_counts` (30 rows).** A synthetic cell at 4 windows with excess +600.00bp and t 9.99 passes every upstream check and is refused by the floor, with the floor named on its row. The same cell at 400 windows clears the bar, so the refusal is attributable to the floor and nothing else | **Tested.** The rows are in 2.3d below, verbatim |
| nan discipline (a zero is never substituted for an unknown) | a cell whose control row is nan, or a control that errors before it exists | Three wave-six F3 cells were nan in the 32-cell sweep and were printed as nan, not as zero. **And tested, 11 Dec:** a synthetic cell whose control window set is empty is printed as **ERROR** with the exception named and no number in the control column, not as zero and not as nan | **Tested.** Two paths exercised: the nan cell printed as nan, and the error printed as an error |
| Hashed artefact first | a run that starts from a file that exists but is stale | It **failed once**, on the first wave it governed: the register recorded a hash for bytes it did not hold, because the copy on disk was the pre-amendment issue | **Failed, then caught.** The retained superseded issues are the evidence that the catch is possible |
| Holdout discipline (a holdout is read once, and only for a cell that clears the bar) | reading a holdout to confirm a null | Wave six and gold both sit at 0 reads by decision. The NDX tape sits at 43 | **Not enforced before wave one; compliant since.** It was a convention before it was a guard, and the 43 is what that costs |
| Side-matched control | a both-side cell whose control pools long and short equally | The F3 four-of-four collapsed to a best of 1.99 under the matched control, and the 32-cell sweep recomputed every extreme-mix cell from the tape | **Tested, and it caught a real failure.** The only guard in the register with a test that has fired |
| Cost-robustness panel (10bp a fill) | a cell that only survives on thin cost | It is vacuous: the spread is charged to the cell and its control alike, so it cannot move an excess | **Cannot fire.** Fourteenth defect; recorded as decoration rather than a test |
| The bar (4.53) | a cell that sits just under it, where a rounding error or a mis-copied threshold would let it through | The bar **has refused, twice**: 4.38 and 3.68 against 4.53. What it has not been shown to do is refuse a cell **close** to it. The nearest miss on record is **4.38, at 0.15 below** | **Exercised in the direction that matters, untested at its edge.** A cell between 4.38 and 4.53 has never been put to it |

**The two guard tests, verbatim, from `audit/guard_tests.py`.** Run 11 Dec against a scratch copy of
`wave3_walls_with_counts` (30 rows, WTI and UST10 walls), so the columns and the floor arithmetic are the
real ones. **Both cells are synthetic. They exist to exercise a guard, they are not trials, and they are not
in the 8,337.** The run prints which check fired on each row, so a refusal from upstream cannot be mistaken
for a refusal by the guard under test.

```
| Cell | Windows | Excess bp | t | Status | Refused by | Control | Note |
|---|---|---|---|---|---|---|---|
| SYNTHETIC sub-floor, all upstream checks pass | 4 | +600.00 | 9.99 | REFUSED | window floor |  | window floor 50 refused this cell: 4 windows < 50. Excess and t are present and were not consulted |
| SYNTHETIC sub-floor control, same cell at 400 windows | 400 | +600.00 | 9.99 | QUALIFIES | none | 0.0000 |  |
| SYNTHETIC control-error, upstream and floor pass | 400 | +12.00 | 1.50 | ERROR | control computation |  | ValueError: control window set is empty: no control mean exists. No number is printed: not zero, not nan |
```

The first row is the case the recorder's guard failed: a cell that would qualify on its own number, refused
by the guard by name. The second row is its control, and it is what makes the first one evidence rather than
an assertion: the same cell at 400 windows reaches the bar, so the refusal is the floor and not something
upstream. The third row is the error path, printed as an error with the exception named and the control
column empty.

**And the failure mode has a live instance on a second record, now corrected.** The five-minute line's
coverage requirement could not fire: 767 of 767 rows had the counted bars equal to the required bars, so no
session was ever refused, and the coverage column printed the rule back rather than a measurement (7.3). It was
inert because the tape is a complete grid, which is a fact about the tape and not a fault in the guard. What
made it a defect was that the inertness was **undeclared**, so a column printing the rule looked exactly like
a column measuring compliance. It is now declared on every row with `coverage_inert = 1`, which is the form
every inert requirement should take.

Four of the seven have now been exercised and one of those failed. That is the state of the register's
protection, and it is written here so that no reader takes the guards for working because they are listed.

### 2.4 Superseded numbers

- The ORB's "+0.0214R" is a zero-slippage reference. At one index point per fill it is +0.0007R.
  Any document quoting +0.0214R without the slippage line is quoting the wrong number.
- RSI(2) t 8.31 → 3.85 non-overlapping → failed holdout. The first number is the one that travels;
  it is wrong.
- The 30/16 ORB cell (+0.0638R, t 2.17) is context, never a decision. Adopting it after seeing the
  grid is the exact selection step that killed the USDJPY ORB.
- The close book's FX version is untouched by the index rejection. Different instrument, different
  block, different result.

---

### 2.5 R18 on his tape: same sign, weaker number, and not an independent draw

The NAS100 leg alone, 2019-2025, 55 scheduled announcements, pre-registered and hashed at 06:28 before
any return was computed. Gross **+63.98bp** an event at t 2.75, cost 5.57bp (1.55 of spread at two
fills of 1.00 index point, 4.02 of long swap on two nights at 7.33%), net **+58.42bp at t 2.51**.
Positive on 33 of 55, median +30.16bp, five of seven years positive, worst -252bp and best +733bp.

It fails the bar, and that is new. R18 previously failed the 45-day objective rather than the
evidence: +39.8bp at t 3.48 on 85 events across seven instruments. On his window and his feed the same
rule gives a larger mean and a smaller t, because 55 events on one instrument carry a wider standard
error. Both statements belong in the row: not dead as an effect, and not clearing the bar on this
tape either. The gap from 3.48 to 2.51 is the window and the instrument count, not a contradiction
between two runs of the same thing.

**The beta share is measured now, not assumed.** A long-only 48-hour hold in an index that rose over
the sample picks up drift. The registered control, an unconditional 48-hour hold on non-overlapping
pairs over the same window, pays +15.47bp at t 1.83 over 515 pairs, so about a quarter of the gross is
ordinary drift and the event excess is +42.95bp at Welch t 1.74. My own recomputation of that control
on the same feed gives +17.84bp at t 2.74 over 870 pairs: the mean agrees to 2.4bp, the pair count does
not, and the beta share is 25 to 28% either way with the excess short of the bar under both. The row
quotes the registered control; this note records the difference rather than smoothing it.

**It is not an independent draw, and the row must not read as one.** NAS100 was one of the seven
instruments in the original basket, so this is the same instrument on a different feed. It is a feed
check and a cost check. The programme does not now have a corroborated result.

**Two checks I ran on the inputs.** The event list is right: re-fetched the Fed's own calendar pages
on 11 Dec and all 55 dates are the second day of a scheduled two-day meeting, with the unscheduled
actions (October 2019, 2 and 15 March 2020) and the notation votes correctly excluded, and 2020
correctly carrying seven rather than eight. The cost line is right: the feed's own spread column,
where it is live from 2023-07-17, has a median of 1.00 index point and a mean of 1.03, so the
constant 1.00 per fill is measured rather than assumed.

**Descriptive, not registered.** Dropping the single largest event (2020-11-05, +733bp) leaves
+45.93bp at t 2.30; dropping the three largest leaves +29.69bp at t 1.74; a 10% trimmed mean is
+44.06bp. None of these was registered as a variant and none can rescue the bar.

- **A corrected assumption, not a bug: carry does not cancel in the excess of a one-sided cell.** Block A
  was approved on the producer's statement that it does. It does not: 28 of 307 cells flip the sign of
  their excess when carry is added, and the excess moves by up to 113bp. The mechanism is not noise.
  Trend and breakout entries cluster exactly when the rate differential is at an extreme, so carry is
  correlated with the signal rather than orthogonal to it, and a one-sided cell is exactly the case where
  the correlation has nowhere to cancel. Nothing was computed wrongly. A premise was wrong, and it was the
  producer's and mine equally, which is why it is recorded as an assumption corrected and not as a defect.
- **The wave-five FX wall files are superseded, with their hashes, so no one quotes them by accident.**
  `walls_carry.csv` (sha256 73364a26) and `walls_carry_O.csv` (sha256 3475f9c3) are replaced by
  `walls_carry_v3_restated.csv` (sha256 97397eaf), which carries one row per real pair and level, a tape
  column and the arithmetic it was computed with. The two old files carry a whole-expression sign error on
  every short row (defect log, tenth entry) and 18 rows under a panel label they do not belong to (eleventh
  entry).

## 3. Forbidden variants, written down so they are not rediscovered

Each of these was found by looking at a table after the fact. Each would look like a discovery. None
is a candidate.

1. ORB 30-minute range instead of 90 (NDX100 +0.0638R, t 2.17; falls to +0.0114R with 1% trimmed).
2. Overnight drift on Tuesday nights only (+10.63bp vs Monday -9.88bp, difference t 2.53).
3. Overnight drift on Monday+Tuesday entry nights (+7.70bp net, t 2.28).
4. Any gap-size, regime or "only after a down day" filter on the overnight leg.
5. Reclaim at k=5 or k=20 (both already computed; neither is better than the decision cell and
   choosing between them after the fact is the same error).
6. Any re-run of RSI(2) on 2019-2025. It is a closed direction and that window is the regime where
   it was already known to look best.
7. **Break the previous session's high, exit at the session close, on the CME euro FX future.** A candidate
   that arrived from outside on 11 December, in a thread sent to him, with the poster claiming about 70% of
   such days close green. It is a parameter variation on the intraday breakout family the record has already
   closed: the only thing it changes is the reference level, from today's opening range to the previous
   session's high, which moves the entry later in the session while the round-turn cost stays the same, so
   the arithmetic that killed T503 gets worse rather than better.

   What the record already holds on that family, cited so this is a closing entry rather than an opinion:

   | Cell | What it ran | What it found |
   |---|---|---|
   | T146 to T190 | 45 named cells of session range breakout, five instruments, 1,500 to 2,100 trades a cell | the family's named variants, all rejected |
   | T543, T549, T550 | the systematic grid to 189 cells | the family is dead |
   | T503 | gross +0.0225R against a mean cost of 0.0342R | **the round turn alone kills it** |
   | T517 | the wide stop | cut the round turn from 0.26R to 0.11R while gross went to zero: **there is no gross edge in the breakout for the stop to protect** |
   | T515 | a sweep and reclaim of a prior session extreme, 23,418 validation observations | -0.0489R gross |
   | T725 | the closest structural match, fixed-time exit, held out, 1,369 trades | mean -0.0785R, win rate 37.2% |

   **It is not to be run unless he reopens the family.** Nothing was run for it, no cell was spent and no
   number was adopted.

   **Two facts from it, kept because they will outlast the candidate.** The programme's own comparable cells
   measure close-above-entry at **35.9% to 37.2%**, so a claimed 70% is almost certainly close-above-open,
   which is nearly definitional: a day that rallies from the open is more likely both to break the previous
   high and to close above the open. If a 70% close-above-entry is ever claimed on a tape this programme can
   read, that is a discrepancy needing an explanation before the number is used. And the poster put retail cost
   at **2 to 3 pips** against the **0.44 pips** measured on cable, which is the size of the error carried by any
   cost assumption imported from a retail source rather than measured here.

---

## 4. Trial accounting

- Trial ledger: 763 rows, T001-T763, 295 families, last written 9 Dec 23:39. It predates everything
  from 10-11 December, so R03-R11 above are **not** in it.
- Programme total before tonight, as recorded in the QQQ register: about 6,654 cells, plus 126 for
  the ORB grid, plus 1 for the RSI(2) holdout, plus 3 for tonight's NDX100 books.
- Tonight added: 3 on QQQ full file, 3 on the NDX100 overlap window, 2 on the overnight family
  (one per feed), plus the weekday table which is descriptive and cannot pass anything.
- The NAS100 pre-FOMC re-run on his feed adds **1** (registered and hashed before the run, one cell, no
  variants: the per-year and drop-the-largest tables are descriptive and cannot pass anything).
- The QQQ pre-FOMC cell (R23) adds **1** more, frozen and hashed before the run.
- The screen run at 06:38 added **4** (R24-R27, frozen and hashed before the run, nothing varied).
- The count, written out so it can be checked: **6,678** to the end of the R24-R27 screen, **plus 609**
  for wave one, **plus 24** for wave two, **plus 630** for wave three.
- The total to the end of wave three was 7,941 cells. The 18 F2 cells are a subset of the 609 rather than new cells; what F2 adds
  separately is holdout reads, which section 0 counts.
- The carry wave adds **153** cells, taking the count to **8,094**. The 315 Block A cells are counted as a
  restatement of wave-three price cells and not as new trials; the second look is recorded here so nobody
  has to reconstruct whether it was counted.
- Wave six adds **144** cells on the S&P 500 and Nasdaq 100, and F3 adds **36** on the same two venues.
- Wave seven adds **63** on gold. **Total now: 8,337 cells.**
- The 767 forward rows on the five-minute line are **not trials** and are not in this count (7).
- **The bar, derived from the count, and printed with its derivation so nobody re-derives it wrongly.**
  At 8,337 trials it is 0.05 / 8,337 = 5.997e-6 a trial, which is **|t| 4.5265, carried up to 4.53**. The
  rule is round up, never to nearest: rounding down hands back leniency the moment the count moves, which
  is the drift this section exists to prevent. **4.53 is the bar in force.** The cheaper route,
  sqrt(2 ln N) = 4.24, is 0.29 too lenient and is not used. The number has moved with the count five times,
  4.48 at 6,678, 4.50 at 7,311, 4.516 at 7,941, 4.5240 at 8,238, 4.5249 at 8,274 and 4.5265 at 8,337, and
  every move was
  upward, which is what the rule guarantees. Earlier rows here were quoted against 4.6, from carrying
  4.516 up to the next tenth; no cell in any wave lies between 4.53 and 4.6, the highest in wave six is
  2.55 and the highest in the carry wave is 3.77, so **the change moves no verdict** and each row keeps the
  bar it was judged under.
- Wave three alone is 630 cells: 0.05 / 630 = 7.94e-5, which is |t| 3.95. **The 4.0 registered for that wave
  was therefore right and marginally conservative**, which is the one place in this register where a bar was
  set by hand and landed on the correct side.
- **The 3.3 quoted against the earlier rows was a single-cell bar and is superseded for any new
  search.** The 4.3 for the 126-cell ORB grid was a family bar for that grid alone. Every rejection in
  this register is still a rejection under 4.53, so no verdict changes; what changes is that the margins
  are wider than they looked when they were written. R18 at 3.48 on its original basket passed the 3.3
  single-cell bar it was registered under and would not pass 4.53, which is why its row says what it says
  and why R23 was run.

---

## 4b. What the waves and 8,337 trials actually say

> Across every wave and 8,337 trials, effects repeatedly keep their sign out of sample and repeatedly
> fail to keep enough size to pay the spread.

The bar beside that count is **4.53**: 0.05 / 8,337 = 5.997e-6 a trial, which is |t| 4.5265, carried
up, never to nearest.

**The programme maximum, stated once so that it does not have to be assembled: 4.3812.** F6_n21|1|rev, the
609-cell sweep, NDX/QQQ pair, 5,348 windows, excess +3.92bp a window at a standard error of 0.894bp. It is
0.15 short of the bar. A register whose maximum has to be assembled by the reader is a register that will be
assembled wrongly: this one was, in the same morning, by generalising a wave-seven figure into a programme
one.

**That was written as the programme's conclusion, and 4d has since contradicted half of it.** The earlier
wording said no formula beats a matched control by more than noise on daily bars. With the power calculation
in hand that is too strong. The search was too broad to distinguish a real edge from noise: at 0.6
annualised Sharpe not one of 1,694 cells had the power to see an edge of that size, so the honest conclusion
is that **this programme could not tell either way**, not that the edge is absent. A sign that survives a
holdout and a size that does not pay the spread are both real observations. "Nothing beats noise" is not,
because noise was never the alternative being tested against.

The two things that do recur are a sign that survives a holdout and a size that does not, and the two are
not in tension: an effect can be real and still smaller than the cost of harvesting it. What 4d adds is that
the search was never powered to separate the two.

| ID | Rule as specified | Instrument and panel | Window | n | Gross | Net | t | Why it failed | Source |
|---|---|---|---|---|---|---|---|---|---|
| R-F1_50 | Wave three cluster F1_50, both h5: the one cluster whose excess held its sign across venues | Ten non-equity venues on fresh FRED tapes, each with its own wall, split and holdout | wave three, in sample and out of sample per venue | 10 venues | positive excess on 8 of 10 venues in sample | **net negative on 6 of 10 venues** | every \|t\| under 0.9 | **The sign survives and the size does not.** Positive excess in sample on eight of ten venues and out of sample on seven of ten, which is what a real effect looks like, and every t under 0.9 with the net negative on six of ten, which is what an effect smaller than the spread looks like. Not a rejection as absent, and not a candidate: it is the clearest instance of the sentence above. Wave three's holdout is descriptive only (defect five), so its out-of-sample column carries no weight yet | wave three report, 11 Dec |
| R-F3 | Compression filter, F3: enter only when the compression ratio sits below a threshold taken from the ratio's own distribution | S&P 500 primary and Nasdaq 100 replication, F3 wave | search segment to 2013-12-09; holdout untouched | 36 cells | best excess 2.57 pooled, **1.99 matched** | — | **1.99** | **Zero qualifiers, and a null that survives its own repair.** The 0.5 threshold was a specification error, below the ratio's own first percentile, so before the run it was replaced by the fifth percentile of the measured distribution, 0.6654 at 21 sessions and 0.7500 at 63, applied unchanged to Nasdaq. The window floor was 50 and **nine of the 36 cells reached it; the other 27 are printed and are evidence in neither direction.** Best is SPX n=63 h=5 both: 2.57 excess t under the pooled control and **1.99 under the side-matched control, which is the number that stands**, on 69 windows over 9 distinct entry years, 2.54 short of 4.53. Holdout untouched and no holdout read added to any count | `REGISTER_f3_compression.md` 85ac272a; `RESULT_f3_compression.md` 115148c6; `f3_insample.csv` f26fb2c0 |

**F3 under the matched control: the shape collapses.** The first reading of this wave found all four
both-side h=5 cells positive on excess, +72.37, +17.38, +71.64 and +0.08bp, and it was reported as the first
consistent sign in the programme. **That reading was wrong**, in two ways that are worth keeping.

The control was not side-matched: for a both-side cell it pooled long and short equally, while the cells
ran 59% to 84% long in an index that rose many-fold, so the mix difference sat inside the excess. Re-run
against a control matched to each cell's own mix:

| Cell | Pooled control | Matched control |
|---|---|---|
| SPX n=63 h=5 both | +72.37 | **+55.94, t 1.99** |
| NDX n=21 h=5 both | +71.64 | **+66.36, t 1.55** |
| third both cell | +17.38 | **-22.95, t -0.90** |
| fourth both cell | +0.08 | **-6.26, t -0.14** |

Two positive, two negative, best t 1.99 against 4.53. **F3 is a null on this evidence.** The earlier
statement of four-of-four positive was also wrong in a second way: one of the four numbers belonged to a
long-only cell, and the both-side cell at that setting was -8.74. A number quoted from the wrong cell is not
a rounding difference.

The long share of those cells, 0.73 to 1.00, was recorded beside the numbers when they were first written,
and that is the only reason this was caught by asking rather than by surprise: a both-side cell that is
mostly long in an index that rose many-fold has an obvious candidate explanation, and it turned out to be
the explanation.

**The floor's provenance, because it was replaced rather than loosened.** 200 came from the walls
weak-claim convention, where it labels a wall thin, and was never a qualification floor for a return test.
This family's largest cell is 114 windows, so a 200 floor would have excluded all 36 cells and bought
nothing but 36 trials. The floor is 50, and the reason it is legitimate is that it was **declared before
the run**: the rule that a clause arriving after a table is seen can only tighten does not cover a clause
that admits, so the only protection for an admitting clause is that it is frozen in advance. It was.

**Provenance, checked against the bytes rather than against anyone's word.** I hashed the frozen F3
register myself and it is **85ac272a**, and I read its section 6: it carries the corrected rounding with the
rule beside it and no longer contains the withdrawn "4.5240, which rounds to 4.52" line. The copy I first
held, **8fbf717e**, is the pre-amendment issue, and it is the one carrying that line; it is retained and
labelled as a draft rather than deleted, which is why the two can be told apart at all. The parent hashed
all nine F3 and audit artefacts in the workspace and all nine match the producer's claims, which is a
third-party check and not the producer marking its own work.

| Artefact | sha256 | Role |
|---|---|---|
| `REGISTER_f3_compression.md` | 85ac272a… | **Frozen, in force.** The bytes the run used |
| `REGISTER_f3_compression.md`, first issue | 8fbf717e… | **Superseded draft, retained.** Carries the withdrawn 4.52 line; that line is the reason to keep it |
| `RESULT_f3_compression.md` | e594f557… | **In force** |
| `RESULT_f3_compression.md`, first issue | 115148c6… | **Superseded by the control correction.** Its numbers must not be quoted |
| `f3_insample.csv` | f26fb2c0… | The 36 cells |
| `side_matched_control.csv` | 0c6a5b14… | The matched-control re-run |
| `audit_control_side_matching.md` | 4ab1000e… | **In force.** The wave-by-wave audit in 4c, including the 32-cell extreme-mix sweep |
| `audit_extreme_share_cells.csv` | 654e5a32… | The 32 extreme-mix cells, recomputed from the tape |
| `audit_control_side_matching.md`, first issue | 74016453… | **Superseded, retained.** The audit before the extreme-mix sweep |
| `audit_control_side_matching.csv` | cccfab8c… | Its per-cell table |
| `PREREG_TEMPLATE.md` | 696b9e9c… | **In force.** The template, including the cost-robustness rule |
| `PREREG_TEMPLATE.md`, first issue | 098a02be… | **Superseded, retained.** The template before the cost-robustness rule, with the mix-matched control |
| `VALIDATION_gold_11dec.md` | 8811acef… | **In force.** Gold validation, including the short-side property |
| `VALIDATION_gold_11dec.md`, first issue | d65d7dbe… | **Superseded, retained.** Before the short-side property |
| `BOUND_programme_11dec.md` | 354c2245… | **In force.** The power calculation in 4d, with the R floors per cell and the escaped cell names |
| `BOUND_programme_11dec.md`, second issue | 0231974d… | **Superseded, retained.** Before the R floors were stated per cell rather than as a single range |
| `BOUND_programme_11dec.md`, first issue | 106095ad… | **Superseded, retained.** The first power issue |
| `bound_power_11dec.csv` | a2ce7f94… | The 1,694 cells and their floors |
| `audit/guard_tests.py` | 62211353… | **In force.** The two guard tests in 2.3d, with the upstream-checks-first ordering that makes the refusal attributable |
| `audit/guard_tests_out.txt` | 0f5d727d… | Their output, as quoted in 2.3d |
| `audit/scratch_walls.csv` | 214a8623… | The scratch copy the tests ran on, from `wave3_walls_with_counts` |

**And the hashed-artefact-first rule was tested here, on the first wave it governed, and it failed once.**
This register briefly recorded a hash for bytes it did not hold, because the copy on disk was the
pre-amendment issue while the frozen hash was the re-issued one. The record caught it, which is the rule
working, but the rule was written to prevent exactly this: a hash that names bytes nobody can produce is
the same failure as an artefact that never existed, one step further along. The correction is in the table
above rather than in a note, and the draft is kept so the mismatch can be checked rather than believed.

## 4c. The control audit, wave by wave

**The bias, as a formula.** `bias = (w - 0.5) x (L - S)`, with w the cell's long share and L and S the
unconditional long and short control means over the same segment. Positive bias means the cell is more
exposed to the control's **better side** than the control is, so its excess is **overstated** and its null
is **conservative**. Negative means more exposed to the worse side, the excess is **understated** and the
null is **less safe**. Long-only and short-only cells are matched by construction in every wave, because the
side is the same on both sides of the subtraction. Only both-side cells are exposed.

**The second factor is the sign of L - S, and that is not the direction of the market.** The two come apart
whenever carry is in the arithmetic, and "more long in a market that rose" is a shorthand for the case where
L - S happens to be positive. The case that proves it: EURUSD on the modern panel, where w - 0.5 is minus a
half and L - S is negative, so the bias is **positive** and the printed excess was the **flattering** one,
in a segment where the carry-adjusted long side lost money. Read the formula, not the shorthand, or the sign
comes out backwards in exactly the family where carry is doing the work.

| Wave | Exposure | Counts | Direction |
|---|---|---|---|
| Wave one, and the R24-R27 screen | Long-only against an unconditional long control | No exposure | None |
| The 609-cell sweep | Mix-matched per cell, using the cell's own trade mix | 609 matched, 0 unmatched | None, and it is the model the template now follows |
| Wave two | Long-only | Matched by construction | None |
| Wave three | 210 both-side cells, all exposed | Long share 0.00 to 1.00, median 0.51; **106 overstated, 91 understated, 20 materially understated above 5bp** | Null conservative. Best excess t among the understated **1.79**; top cell 3.22 at w 0.51, bias 0.0, measured fairly. Holdout: 113 overstated, 84 understated, 30 materially understated, best t among them **2.08**, top cell 3.02 at w 0.50, bias 0.0 |
| Wave four | Random-weight control over the same legs, side mix carried by the leg set | No exposure of this kind | None |
| Wave five | 153 both-side cells, all exposed | The near miss that matters is the **3.77 USDCAD cell at w 0.48, bias 0.0** | Measured fairly; the number stands as quoted |
| Wave six | 48 both cells | Median long share 0.58; **22 overstated, 13 understated, 10 materially understated** | Null conservative. Best t among the understated **1.59** |
| F3 | 12 both cells | **11 overstated, none understated** | Which is why the mix-matched re-run moved every cell down |

**The sentence, with its ceiling.** A cell more exposed than its control to the control's better side shows
excess that is too high, so its null is conservative. The cells where the bias runs the other way were
counted and every one of them was recomputed from the tape, and **the closest any cell in the programme now
comes to 4.53 on a matched control is 2.13**, then 2.08. So every zero-qualifier verdict in waves one to six
stands, and stands on a slightly wider margin than the first audit gave it. The ceiling is in the sentence
because a statement that the direction is reassuring, without the number that bounds it, is a comfort rather
than a finding.

**The identity that turns these counts into a verified instrument.** F3 was measured twice, and the formula
predicted the change exactly. SPX n=63 h=5 both at w 0.84 predicted +16.43bp of bias, and the observed
change was 72.37 to 55.94, which is -16.43. The same held on the other three cells. A formula that predicts
a re-measurement to the hundredth is not a story about direction; it is the instrument, tested.

**The one cell that could not be computed, now computed.** The both cell in `A_carry_holdout`, panel M,
EURUSD, F2_n10_k2.0, hold 63, all short on **3 windows**: printed **138.40bp excess at t 3.04**, matched
**129.45bp at t 2.13**, a correction of 8.96bp running down. It was the highest printed t among the 32
extreme-mix cells and it corrects to the **highest corrected t in the programme**, which is where the
ceiling above comes from.

**It cannot qualify, and both facts belong in the same sentence as the number:** the tape is spent, and the
cell sits in its own holdout. Three windows is also not a sample, whatever the t.

**The extreme-mix sweep, 32 cells, all now computed from the tape.** 29 of the 32 already matched the
unconditional recomputation to the penny. Three were nan, all wave-six F3 one-sided cells whose control row
was nan: SPX F3_n21 both h5 at +22.11bp, NDX F3_n21 both h5 at -30.12bp, NDX F3_n21 both h21 at -125.94bp.
None was treated as zero and none was given a number from an absent side.

**The second-highest corrected cell, and why it is not a statistic.** A four-window NDX cell whose corrected
excess rises from 455.99 to **486.11bp**, under both the 50-window floor and the 200-window flag. A large
excess on four windows is exactly what a reader will quote, so the window count belongs in the same sentence
as the number, every time.

## 4d. What the programme could have detected, and what that makes the null mean

**This is the programme's real conclusion, and it is not the one the register was written around.**

**The method, and it is the producer's.** `BOUND_programme_11dec.md` (354c2245), `bound_power_11dec.csv`
(a2ce7f94). For every cell with a usable excess and t, the standard error is **|excess / t|**. The minimum
detectable excess at z 4.5265 with 80% power is **5.3681 standard errors**. In R the floor is
**5.3681 / sqrt(n)**; annualised it is **5.3681 / sqrt(years)**. 1,694 cells, every in-sample table on disk.

**The subset that could see a realistic edge is empty.** At a threshold of **0.6 annualised Sharpe, zero of
1,694 cells**. Not one cell in the programme could have detected an edge of that size at the bar. **So the
nulls are blind, not clean, and a blind null rules nothing out.** This programme never had the power to
answer the question at all. Any language in an earlier draft of this register that says the tests had power
and came back clean is contradicted here and is withdrawn.

**At 0.8 the band is six cells, 0.4% of the programme, and all six are one family on one tape:** gold
both-side trend, F1_50 and F1_200 at holds 5, 21 and 63.

| Cell | Windows | Excess | t | Floor in R | Floor, annualised Sharpe |
|---|---|---|---|---|---|
| F1_50 both h5 | 2,312 | +18.12bp | +3.14 | 0.112 | 0.79 |
| F1_50 both h21 | 550 | +90.77bp | +3.68 | 0.229 | 0.79 |
| F1_50 both h63 | 183 | +142.94bp | +1.74 | 0.397 | 0.79 |
| F1_200 both h5 | 2,282 | +19.34bp | +3.27 | 0.112 | 0.80 |
| F1_200 both h21 | 543 | +69.87bp | +2.61 | 0.230 | 0.80 |
| F1_200 both h63 | 181 | +281.17bp | +3.35 | 0.399 | 0.80 |

Two things a reader must not miss. **These are six correlated cells from one family on one tape, not six
independent tests.** And **every one of them is short of the bar**: the largest t in the band is 3.68.

**The R floor nearly quadruples from h5 to h63 while the annualised floor does not move.** That is the same
point as the flat Sharpe floor seen from the other side. A reader who compares the h63 cell's +281.17bp with
the h5 cell's +18.12bp without the floor beside it will conclude the opposite of what the table says: the
longer hold needs 0.399R a trade to be seen at all, the short hold needs 0.112R, and both are the same 0.79
of annualised Sharpe.

**The best-powered cell in the programme, named.** Gold F1_50 both h5: **2,312 windows, excess +18.12bp,
t +3.14, long share 0.519**. Its floor is **0.112R a trade, 0.79 annualised Sharpe**, which means it needed
**31.0bp of excess a window to clear the bar**, and it returned 18.12bp. That is the cleanest test in the
programme and it still could not have cleared.

**At 1.0 the band is 57 cells, 3.4% of the programme, largest absolute t 3.68.** Every cell that could have
seen an edge that large is still below the bar, and the largest t among them is the same 3.68.

**The floor is set by the test count, not by the length of the tape.** The bp floor rises with the hold, as it
must, while the Sharpe floor stays flat: **2.21, 2.08, 1.94, 2.26, 1.60, 1.97 and 1.84** across 1, 2, 3, 5,
10, 21 and 63 sessions. The floor is 5.3681 / sqrt(years); the years are fixed by the tape, and what moves it
is the multiplicity inside that constant. So the answer is not more history. **Ten pre-registered families
instead of eight thousand cells buys power at the same sample length**, and nothing else available to him
will.

**The verdict, in the terms he can act on.** A genuine daily-bar edge net of costs is worth roughly **0.3 to
0.5 annualised Sharpe**, and every floor in this programme sits above that band, most of them **two to seven
times** above it. The programme could only ever have detected an implausibly large effect at these window
counts. The null does not say no edge exists; it says any edge present is smaller than the floor, and the
floor is far larger than a real edge would be.

**The producer's caveat, kept.** The standard error is the **unpaired Welch** form the tables specify, so
these floors are the conservative reading of the test as actually run; a paired test would be more powerful.
Which cuts against the register, not for it: the floors are, if anything, overstated.

## 5. The cost wall, measured

**One session is below the wall on every venue at the middle and high spreads, and on nine of ten at the
low spread.** It is the single fact that retires a whole class of proposals before they are made, and it
should be read before any table below: a single-session hold is uneconomic on every venue and every tape
the programme has looked at, on the search window and on the full tape alike. Anything that enters and
exits inside a day starts from that position.

Two caveats, both now measured rather than suspected. The one-session figure is **weak on natural gas**,
the one venue that also produced the low-spread exception: on the full tape gas at the middle spread is
-6.03 at t -0.56, which is zero, and at the tightest spread +12.72 at t 1.17, which is also zero. One
venue producing both exceptions is a pattern, not two coincidences. And the walls themselves are measured
on each venue's **search window**, not on the full tape, which is defensible and now stated: seven of the
thirty move when the full tape is used and one venue's wall disappears entirely. That is 5.1.

The cost-model question that used to sit here is closed: the cost floats with the price at each entry, and
the recomputation below reproduces the producer's file to the hundredth on WTI and UST10, on the search
window and on the full tape.

Random holds on the NASDAQ-100 over 1994-2025, on the same tape as R24-R27, at his spread and his swap:

| Random hold | n | gross | cost | net | t |
|---|---|---|---|---|---|
| one session | 8,055 | +6.65bp | 14.08bp | -7.43bp | -3.85 |
| three sessions | 2,685 | +19.45bp | 19.91bp | -0.46bp | -0.09 |
| one month | 383 | +131.24bp | 72.26bp | +58.98bp | 1.70 |

This is the most useful table in the register, because it converts every rejection here into one
measured sentence, and because it is now the first question asked of any new candidate: **which side of
this wall does its holding period sit on?** That is stated before the cell is run, not after. **At this broker's spread and swap, a single session in the index is a certain loss
of about 7.4bp** (t -3.85, the only number in the table far from zero, and it is negative). **Three
sessions are exactly consumed by cost**, +19.45bp of drift against 19.91bp of charge. **Only holds of a
month or more clear it**, and they clear it because the index rose about 25-fold over the sample, not
because the hold has an edge.

The wall is a property of this venue and this instrument, not of trading. A tape with a much lower cost
per unit of notional, which is what an FX feed from the same broker would be, moves it far to the left,
and nothing in this section may be carried across to it by analogy. Re-measure it there.

### 5.1 The wall by venue, wave three

Ten non-equity venues, each on its own fresh FRED tape, each with its own cost model, split and holdout,
nothing pooled. Thirty rows in the producer's file: every venue at the low, middle and high registered
spread, with net and t at 1, 5, 21, 63 and 252 sessions, and the wall defined as the shortest hold with a
positive expected net at that spread. This is the summary at the middle spread.

**The wall is measured on the search window, and that is now stated rather than implied.** The producer's
write-up says it: wall.py runs each venue on its search window, and the end date passed is the 2/3 split
date from section 1. That is why WTI stops at 2013-07-16 with 6,217 of 9,326 rows and UST10 at 2004-09-13
with 10,656 of 15,984. Nothing venue-specific chose those dates; one rule chose all ten. A wall is a claim
about the segment where cells are found, so measuring it on that segment is defensible, and the register
now says which segment rather than leaving a reader to assume 2025.

**What it costs, measured on the full tapes.** He reran all thirty walls on full history. Seven move. Four
by one notch: WTI low 5s to 21s, gas high 21s to 5s, CAD low 21s to 5s, CAD high 63s to 21s. Three
materially, and all three are sterling: GBP 63s/63s/252s on the search window becomes **none/none/none** on
the full tape, because the pound's post-2007 drift is negative and the search window missed it.

**The GBP wall is an artifact row, not a correction of arithmetic.** The number was right for the window it
was measured on and wrong as a claim about the venue, and those are different failures. It also settles the
thin-sample flag: GBP was one of the two venues I marked as a weak wall, and it was weak for a reason I had
not identified. The window count was small, and the window itself was the search segment.

**I verified the full-tape column for the two venues I hold tapes for.** WTI full tape: walls 21s/21s/21s,
one-session net -11.34 (-2.49), -23.64 (-5.20), -48.24 (-10.60). UST10 full tape: walls 21s/63s/63s,
one-session net -3.00 (-5.83), -6.20 (-12.05), -12.60 (-24.50). Both match his file on every cell. The
other eight full-tape columns are producer-reported.

| Venue | Mid spread | One session, search | One session, full | Wall, search (low/mid/high) | Wall, full (low/mid/high) |
|---|---|---|---|---|---|
| WTI | 0.04 points | -24.25 (-7.08) | -23.64 (-5.20) | 5s / 21s / 21s | 21s / 21s / 21s |
| BRENT | 0.04 points | -22.97 (-7.17) | -18.86 (-6.79) | 5s / 5s / 21s | 5s / 5s / 21s |
| GAS | 0.005 points | -14.43 (-1.54) | **-6.03 (-0.56)** | 1s / 5s / 21s (174 w) | 1s / 5s / 5s |
| JPY | 0.01 points | -2.33 (-3.52) | -1.89 (-3.49) | none / none / none | none / none / none |
| GBP | 0.0001 points | -1.19 (-1.97) | -1.48 (-2.93) | **63s (145 w) / 63s (145 w) / 252s (36 w)** | **none / none / none** |
| CAD | 0.0001 points | -1.53 (-4.76) | -1.34 (-3.85) | 21s / 21s / 63s (145 w) | 5s / 21s / 21s |
| CHF | 0.0001 points | -2.32 (-3.08) | -2.48 (-4.20) | none / none / none | none / none / none |
| USDX | 0.04 points | -8.26 (-18.30) | -8.74 (-22.69) | none / none / none | none / none / none |
| UST10 | 3.2 bp | -6.17 (-9.26) | -6.20 (-12.05) | 21s / **63s (169 w)** / **63s (169 w)** | 21s / 63s / 63s |
| UST30 | 6.4 bp | -9.28 (-3.94) | -10.19 (-5.75) | 5s / 5s / 21s | 5s / 5s / 21s |

A wall past 21 sessions carries its window count in the cell, and "w" is windows, not sessions. Bold marks
where the full tape changes the reading: gas's one-session figure becomes zero, sterling's wall disappears,
and UST10's long walls are the thinnest claims in the table.

**The weak-claim rule is standing: a wall past 21 sessions prints its window count or does not print.**
Seven of the thirty walls are weak under 200 windows: gas high (174), GBP low and mid (145), GBP high (36),
CAD high (145), UST10 mid and high (169). Three of those seven are the three that moved most, which is the
rule earning its keep on its first outing.

The 200-window floor was added after the producer saw the table, and it is acceptable for exactly one
reason: **it can reject and never promote, and it was declared in the same breath as the table.** That is
now the rule for every such clause. A clause added after a table is seen is declared with the table and
can only tighten. A clause that could promote is a new search, not a correction, and it needs its own
cells in section 4.

**The samples, both windows.** Windows at the wall horizon, and the file's window as dates:

| Venue | Sessions, search | Sessions, full | Windows at wall | Tape rows | File window |
|---|---|---|---|---|---|
| WTI | 6,217 | 9,326 | 296 | 9,326 | 1986-01-02 to 2013-07-16 |
| BRENT | 5,939 | 8,908 | 1,187 | not supplied | not stated |
| GAS | 3,675 | 5,511 | 734 | not supplied | not stated |
| JPY | 9,190 | 13,784 | n/a | not supplied | not stated |
| GBP | 9,194 | 13,790 | 145 | not supplied | not stated |
| CAD | 9,198 | 13,796 | 437 | not supplied | not stated |
| CHF | 9,194 | 13,790 | n/a | not supplied | not stated |
| USDX | 7,889 | 11,833 | n/a | not supplied | not stated |
| UST10 | 10,656 | 15,983 | 169 | 15,984 | 1962-01-02 to 2004-09-13 |
| UST30 | 8,143 | 12,213 | 1,628 | not supplied | not stated |

The search window is roughly two-thirds of each tape, as the split rule implies. Where I hold the tape, the
row count is verified; where I do not, the session count is all the file says about coverage.

**This section is background from here.** The programme is scoped by him to four instruments: FX, Nasdaq,
S&P 500 and gold. The ten-venue wall is the record of what was measured and why, and nothing in it should be
built on.

**Qualifiers the table needs, not footnotes.**

- The measurement is **long-side with zero carry**. So "none" for JPY, CHF and USDX means the long side
  has no positive expected net at any horizon on that venue with carry at zero. It does not mean the venue
  is untradeable in both directions, and no row here should be read as saying so. Carry moves two of those
  three rows and it is worth stating exactly how: **long USDJPY clears at five sessions at one pip and at
  one session at half a pip** once its carry is charged, and **long USDCHF earns 1.75% a year of carry and
  still has no wall at any horizon**, because the franc's price fell faster than the carry paid. That pair
  of facts is the honest summary of what carry does: it moves the wall, and it does not create an edge.
- **UST10 is the only venue whose 63-session hold still sits at the middle-spread wall on the full tape**,
  with 5 and 21 sessions inside it (-5.05 and -0.04 on the search window). It is the one venue where "which
  side of the wall" is a near miss rather than a chasm, and its wall sits on the thinnest column in the
  table: the 63-session number is 169 non-overlapping windows, so the wall is a claim about a hundred and a
  half observations. Read it as weaker than the 1 and 5 session walls on the same row. GBP had the same
  shape on the search window and has no wall at all on the full tape.
- Every one-session figure is negative and the two largest are also the most precisely measured: USDX
  -8.26 at t -18.30 and WTI -24.25 at t -7.08. A large, precisely estimated negative measures the cost, it
  is not a failed strategy.

**What I could check without the tapes, and what I could not.** The file carries the spread grid, so the
cost line can be tested for internal consistency with no price series in hand. It passes: for all ten
venues and all five horizons, net is exactly linear in spread with a per-venue constant, so one cost
coefficient explains all three levels. Two venues chosen for the check, one from each unit type: **WTI**
(points) and **UST10** (basis points). For UST10 the implied gross one-session return is +0.23bp at all
three spread levels, identical to two decimals, and the coefficient is exactly 2.00, which is one spread
per fill and one per exit. For WTI the three levels imply the same gross one-session return, 5.97 to
0.01, once the per-venue coefficient of 755.5 is removed. The wall column is consistent with the net
columns on all thirty rows: every wall is the first horizon whose net turns positive, no exceptions.

That alone did not verify any gross return against the tape. It has since been verified against the tapes,
below, and the coefficient reading was half right: the coefficient is real, but the level it implies is not
a price.

**The constant-price question is closed, and it was my inference that was wrong.** I recovered a constant
price per venue from the linearity of net in spread and read it as a fixed level in the cost model. It is
not. The cost is time-varying: 2 x spread / the entry price of that window x 1e4, so the basis-point cost
floats with the price on the day. The levels I recovered are **harmonic means of the entry prices**, which
is what dividing a mean cost by a spread returns when the cost is a reciprocal. A ratio averaged is not a
level, and a distribution looked like a constant.

Two proofs, both in the data rather than in the argument. The per-window cost at the middle spread runs
**5.51 to 78.05bp, median 32.27, on 6,216 WTI windows**, a fourteen-fold range that no constant produces.
And the cost column differs across horizons on the same venue, 30.21 at one session against 30.84 at 252,
because the longer holds sample different entry prices. No wall moves as a result: a wall is a test on the
mean net, and the mean cost is the same under either convention.

**The recomputation, from raw closes.** Two venues, one from each unit type: WTI (points) and UST10 (basis
points), at the middle spread, run on the tapes rather than on the file's summary. The construction
reproduces: gross is the price ratio over the horizon in basis points, cost is 2 x spread / entry price x
1e4 for the price venues and 2 x spread directly for the Treasury venues, the one-session column uses every
window, and longer horizons use **non-overlapping** windows stepping h sessions.

| WTI mid, 0.04 points | n | net | t | file net | file t |
|---|---|---|---|---|---|
| 1 session | 6,216 | -24.25 | -7.08 | -24.25 | -7.08 |
| 5 sessions | 1,243 | -3.00 | -0.19 | -3.00 | -0.19 |
| 21 sessions | 296 | +81.38 | +1.21 | +81.38 | +1.21 |
| 63 sessions | 98 | +273.53 | +1.47 | +273.53 | +1.47 |
| 252 sessions | 24 | +878.44 | +1.29 | +878.44 | +1.29 |

| UST10 mid, 3.2bp | n | net | t | file net | file t |
|---|---|---|---|---|---|
| 1 session | 10,655 | -6.17 | -9.26 | -6.17 | -9.26 |
| 5 sessions | 2,131 | -5.05 | -1.39 | -5.05 | -1.39 |
| 21 sessions | 507 | -0.04 | -0.00 | -0.04 | -0.00 |
| 63 sessions | 169 | +17.31 | +0.32 | +17.31 | +0.32 |
| 252 sessions | 42 | +67.90 | +0.31 | +67.90 | +0.31 |

Both venues match the file at every horizon, on the net and on the t. The table stops being
producer-reported for these two venues. The other eight stay producer-reported until they are run.

**What the recompute exposed: the samples are prefixes of the tapes, and it is deliberate.** WTI is
measured on the first 6,217 rows of 9,326 and UST10 on the first 10,656 of 15,984, so their windows end at
2013-07-16 and 2004-09-13. That is not a stale tape. wall.py measures each venue on its search window, the
end date being the 2/3 split date from section 1, applied identically to all ten venues. The cost of it is
measured above: seven of thirty walls move on the full tape and sterling's disappears.

For the one-session result the search window does not matter, and I tested that instead of assuming it. On
the years the file did not use, one session at the middle spread is **WTI -22.66, t -1.85, over 2014-2025**,
and -23.64 at t -5.20 on the full tape, against -24.25 at t -7.08 on the file's window; and **UST10 -6.23,
t -7.96, over 2005-2025**, and -6.20 at t -12.05 on the full tape, against -6.17 at t -9.26 on the file's
window. Both hold. The one venue where the full tape weakens the claim is gas, at -6.03 t -0.56.

**A second thing the reconstruction shows: the long-horizon t rests on very few windows.** Because horizons
step by h, the 63-session column is 98 WTI windows and the 252-session column is 24; for UST10 it is 169 and
42. A wall quoted at 63 or 252 sessions is a claim about a hundred observations or fewer. GBP and UST10,
the two venues whose 63-session hold sits at the middle-spread wall, are in exactly that position: read
those two as weaker than the 1 and 5 session walls on the same row.

**A relay correction, so the record is clean.** The middle-spread one-session nets quoted in an earlier
hand-off differ from this file by up to 0.06 units on seven of the ten venues (Brent -23.03 against
-22.97, USDX -8.30 against -8.26, UST30 -9.31 against -9.28, GBP -1.16 against -1.19, CAD -1.49 against
-1.53, CHF -2.34 against -2.32, JPY -2.30 against -2.33). The hand-off had quoted the producer's prose
summary rather than the file. **The file governs and those figures are superseded.**

**Wave four's panel is much shorter than any of this.** The ranking portfolio runs across the ten venues,
and the panel only overlaps 1997-01-07 to 2019-12-31, 3,582 sessions, because Henry Hub starts in 1997
and the broad dollar index ends in 2019. That intersection is the panel, and any row from wave four states
it in the window cell rather than borrowing the venue-by-venue sample lengths above.

Wave three moves off equities onto fresh FRED tapes, and each venue gets its own wall, its own split and
its own holdout. Nothing is pooled across venues: a wall measured on one cost model and one drift says
nothing about another, which is the mistake this section exists to prevent.

So the minimum viable holding period on a long NASDAQ-100 position at this venue is measured in weeks,
and the drift available at that horizon is beta. Everything tonight that traded often died against the
same wall, and everything that held longer died against the control, which is the same statement from
the other side.

### 5.2 What every wave found, so that nobody reads this as an empty search

**Something was found, and it was not a working rule.** Across every wave and 8,337 trials the same two
things happened over and over: an effect kept its sign out of sample, and it failed to keep enough size
to pay the spread. It is not a null result. It is also not, as an earlier version of this subsection had it,
a demonstration that the search was sound: 4d shows the programme could not have detected a realistic edge
at these window counts, so what follows is a description of what the tapes showed at the resolution they
were examined at, not a clean bill for the search itself. It is a measurement of the
distance between the effects that exist on these tapes and the cost of harvesting them, and the distance
came out the same every time it was measured, on equities and on ten non-equity venues (wave three's
walls are measured on the search window, and one of the ten does not survive the full tape: 5.1).

Read the rows in this register with that in mind. "Rejected" here almost never means the effect is not
there. It means the effect is smaller than the spread, or the sample cannot resolve it, or the size that
survived was carried by a handful of trades. Those are three different failures and every row marks
which one applies. The effects are there and they are smaller than the spread: that is the finding, and
it is worth more than a candidate that passed a 3.3 bar would have been.

### 5.3 The carry wave: carry moves the wall, and it does not create an edge

**What ran.** Five currency pairs, carry charged per calendar day, on two panels: modern 1999-2025 and old
1971-1999. 307 one-sided pair cells; the wave adds **153** new trials to the count, because the 315 Block A
cells are counted as a restatement of wave-three price cells. Cell-level detail lives in his carry files;
this register carries the wave's verdicts and the rows that change a decision, as it did for the earlier
waves.

| Panel | Best cell | Excess t | Bar |
|---|---|---|---|
| Modern, 1999-2025, five pairs, carry block | best cell | **1.19** | 4.53 |
| Wave-three price cells restated with carry | best cell | **2.90** | 4.53 |
| Old, 1971-1999 | USDCAD both, h5, 692 trades | **3.77** | 4.53 |
| Holdout, modern | best | **1.27** | 4.53 |
| Holdout, old | best | **1.34** | 4.53 |

**Nothing clears, and the best number is the shape of a search rather than a find.** 3.77 on USDCAD over
692 trades is 0.76 short of 4.53, and it is the single best of five pairs across two panels chosen from
several cells each. The restated wave-three price cells reach 2.90, which is a restatement and not a new
draw. The holdouts come back at 1.27 and 1.34, so the effect that survived the panels does not survive the
holdout either.

**The wave-five tables were restated, and this is what moved.** `walls_carry_v3_restated.csv` (sha256
97397eaf) replaces both old files, one row per real pair and level, with a tape column and the arithmetic
written into each row. Fourteen short walls change: modern EURUSD 5s/5s/21s become none, modern USDCAD
1s/5s/5s become none, modern USDCHF none becomes 21s/21s/63s, old USDJPY none becomes 252s at the low and
mid levels, old USDCAD 1s/5s/5s become none. All 15 genuine panel-M long rows and all 9 old-panel long rows
reproduce exactly. Eighteen rows labelled panel M for USDJPY, GBPUSD and USDCAD turned out to be a different
tape under the wrong label, 7,139 sessions of it, and they are gone.

The cause is the tenth defect: the short row was computed as minus the whole net-of-carry-and-cost long
expression, so the short side was credited the carry and credited the cost instead of charged both. The
cleanest illustration is CHF, where the delivered file showed no wall on either side and the restated file
shows a long side with no wall and a short side clearing at 21, 21 and 63 sessions. The error made a short
book look worse than it was, everywhere.

**No verdict moves.** Nothing cleared 4.53 before the restatement and nothing clears it after, and the long
rows this subsection quotes are unchanged, which is why the conclusions below still read as they did. The
two long rows quoted here are verified against the restated file: USDJPY long clears at five sessions at
1.0 pip and at one session at 0.5, and USDCHF long has no wall at any of the three levels.

**The wave-five short side now says something it did not say before.** Short USDCHF on the modern panel
clears at 21 sessions on 316 windows, and short USDJPY on the old panel clears at 252. Neither is a
qualifier, both are far below the bar, and no verdict moves. No line in this register stated the wave-five
short side as having no viable holding period (5.5), so there was nothing to correct; the fact is recorded
because the restated file says it and the old file could not.

**Carry is 6% to 36% of the return on the cells that matter.** So these are price bets with a carry
tailwind, and any row of them described as a carry trade is misdescribed. That distinction is the useful
thing in the wave: it is the difference between a currency strategy and a directional bet that happens to
be paid a little to hold.

**Two rows that say what carry actually does.**

- **Long USDJPY had no positive expected net at any horizon with carry at zero, and now clears at five
  sessions at one pip and at one session at half a pip.** Carry moves the wall from "none" to a tradable
  horizon on that pair.
- **Long USDCHF earns 1.75% a year of carry and still has no wall at any horizon**, because the franc's
  price fell faster than the carry paid. Carry did not rescue it and no horizon was short enough to hide
  that.

Read together they are the honest statement: **carry moves the wall, and it does not create an edge.**

**Nothing here transfers by analogy.** These are FX cells on FX tapes, with a rate differential that exists
because there are two currencies. The next wave is equity and gold tapes, and no number in this subsection
is evidence about them.

**The premise the wave rested on was wrong, and it was mine as much as his.** Block A was approved on the
statement that carry cancels exactly in the excess of a one-sided cell. It does not: 28 of 307 cells flip
the sign of their excess when carry is added and the excess moves by up to 113bp, because trend and
breakout entries cluster exactly when the rate differential is at an extreme, so carry is correlated with
the signal (2.4). Nothing was computed wrongly and no verdict changes; a premise was wrong.

**The artefact that did not exist.** There was no register artefact on disk before this run. The design was
frozen in a conversation message and the file was written afterwards, and the file says so in its own
section 10 rather than pretending otherwise. It is the seventh entry in the defect log, and the standing
fix is written there: **no run starts without a hashed artefact on disk first.** A design approved in
conversation is not a pre-registration, because a conversation cannot be hashed and cannot be shown to
predate the numbers.

**Next wave** fetches fresh public tapes for the S&P 500, Nasdaq and gold, and validates them against series
already trusted here before any of them is used.

### 5.4 Wave six: the S&P 500, and a holdout that was protected

**What ran.** S&P 500 as the primary leg, 1988-2026, with dividends **constructed** as the total-return
index minus the price index rather than taken from a vendor yield table; Nasdaq 100 as the replication
leg. 144 cells. **Zero qualifiers**: nothing in the wave cleared 4.53, and 4.53 is the derived bar at 8,238
trials, which is the bar in force.

**Both holdouts are untouched, and that is a decision in the record rather than an absence.** Reading them
to confirm that nothing is there would have spent the only virgin tape in the programme for no
information. That is the first time in this programme a tape has been protected rather than spent, and it
should read as a choice: the holdout is worth more unread than it is as a second confirmation that a
failed search failed.

**Dividends constructed, not assumed.** Total-return minus price index is the only honest dividend series
available without a vendor's yield table. A constant yield would have been the same error as the constant
price in 5.1: a level where there is a distribution.

**Three defects came out of the wave and all three are in the log.** The short-side flag that never
negated the price return or the carry, so every wall printed with it was a long wall wearing a short
label; the first in-sample table discarded for 64 late-1985 sessions the register excludes and the
validation does not cover, with its hash recorded rather than the table quietly replaced; and the
200-window floor added after the table was seen, which is acceptable only because it can reject and never
promote and was declared with the table.

**On the short-side flag, the claim is asserted and not verified.** The producer says no delivered
artefact is affected because walls files carrying short rows show short rows differing from their long
rows, which would mean those came from a path that applied the sign. I have re-derived the correct short
walls for the two tapes I hold: **WTI short is none**, -25.56 at one session and t -5.61; **UST10 short is
none**, -6.60 and t -12.85; against long walls of 21s and 63s on the same venues. That is the reference a
short-row file has to match, and it cannot be matched until one is in hand. If it disagrees, every wall
carrying a side column is restated and the affected rows are named.

### 5.5 The sweep: does any conclusion rest on a wave-five short wall?

**Zero rows.** No row, sentence or table line in this register cites a wave-five FX short wall, so nothing
had to be restated and nothing had to be struck. How I looked, because a zero is only worth the search
behind it:

- Grepped every occurrence of "short" and of "wall" across the whole document, 93 lines in all, 31 of them
  containing "short", and read each in place rather than in the grep output.
- The five wall-adjacent hits outside the defect log are R07, R19, section 5's opening, 5.1 and 5.4. R07 is
  the NDX close book, a short-side book with no wall in it. R19 is a separate G10 carry book on FRED,
  2015-2026 monthly, which reports gross and net and no wall at all. Section 5 and 5.1 are wave three,
  which is long-side by construction and says so in its qualifiers. 5.4's short references are the defect
  entries, not results.
- In 5.3, the only two walls quoted are the long USDJPY and long USDCHF rows, both explicitly long-side,
  and both verified against the restated file above.
- The venue table in 5.1 is long-side with zero carry and states that; no row of it carries a side column.

**The producer's sweep, and the test that makes it reusable.** He ran the same question over every
delivered table and the answer is narrow: the bug was confined to wall.py's short path and the two wave-five
wall files it produced. The clean tables split into two kinds, and they are different strengths of evidence.

- **Clean by construction:** no side column, or no short rows at all. sweep609 in-sample and holdout,
  cluster_f2 holdout, wave3_walls_with_counts, wave4 in-sample, holdout and breakeven, every prefomc table,
  wave2_insample (side column, but only long and both rows), the 24 QQQ trade files and the two
  reclaim_k10 audited files (side column, zero short rows).
- **Clean by verified identity, which is the part to keep:** in every table carrying short rows, the short
  row satisfies net = gross + carry - cost to within 0.01bp with gross and carry already side-signed. The
  bug shape puts the short row at minus the whole expression, which deviates by exactly twice the cost, and
  in these tables that deviation is 60 to 9,000bp. So the identity separates the two possibilities with no
  ambiguity and no reference to anyone's memory of what the code did. It holds on 210 short rows in each
  wave-three table, on seven fx5 return tables with 105, 105, 105, 30, 30, 18 and 18 short rows, and on 48
  short rows in wave6_insample.

The identity cannot see one thing: a carry sign wrong in the same direction on both sides. The fx5 tables
close that separately, and the mirror is there where the carry is big enough to tell: USDJPY +4.14 against
-3.50, GBPUSD +2.10 against -1.95, USDCHF +2.75 against -2.11, USDCAD -0.28 against +0.32, per five-session
window.

**Two numbers in 5.3 are not wall citations but could still move with the restatement, and neither can be
settled from the files I hold.** The count of 28 cells of 307 that flip sign when carry is added was
computed on the delivered tables; if any of those 28 were short cells the count changes, and the mechanism
does not. And the best-cell excesses, 1.19, 2.90, 3.77, 1.27 and 1.34, are quoted without a side; if any of
them came from a short cell it must be recomputed from the restated file. Both stay flagged until the
producer states the side of each best cell, and neither is a wall claim, so neither changes what the walls
in 5.1 say.

### 5.6 Gold: a new tape, and a wave measured on it

> Across 8,337 pre-registered cells the largest matched excess t is 4.38, against a bar of 4.53. That is
> the size of result noise alone produces across this many tests. No cell clears the bar.

**And dependence makes the expected-maximum route the weaker of the two arguments.** Cells are correlated
within families and across tapes, so the effective test count is below 8,337, and the expected maximum under
that dependence is below 4.2493. That makes the expected-maximum comparison the weaker of the two
multiplicity arguments, not the stronger one. **Bonferroni is the one that decides**, because the bar of 4.53
is 0.05 / 8,337 and it does not move with dependence. Said explicitly, because the expected-maximum argument
read alone supports the opposite conclusion.

**And 4d decides how this null should be read.** At 0.6 annualised Sharpe, zero of 1,694 cells had the power
to detect an edge of that size, so gold's zero qualifiers is a blind null rather than a clean one, and this
section does not claim the edge is absent.

**The correction, with its cause.** This section first reserved that headline on a different claim: that the
programme's best cell sat below the expected maximum t under the null, 3.68 against 4.2493. That was wrong
twice. 3.68 is the best cell in wave seven, not the best in the programme; the largest matched excess t
anywhere is **4.3812**, on F6_n21|1|rev in the 609-cell sweep, NDX/QQQ pair, 5,348 windows, excess +3.92bp
a window at a standard error of 0.894bp. That sweep's control is weighted by each cell's own long share, so
its cells were side-matched from the start and 4.38 is a legitimate maximum: the 4c table already records
609 matched and 0 unmatched. 4.38 sits above 4.2493, not below it, and the first reading had assumed a
pooled control where there was a matched one.

The cause is recorded because it is the part that transfers: **a wave-seven maximum was generalised into a
programme maximum without checking the other tables**, which is the same class of error as the producer's
mis-listing this morning, and it was made by the reader rather than the producer. The withdrawn version is
kept here rather than deleted, since a reservation that was withdrawn is part of how the number was arrived
at.

**The tape is the asset here, and it is the first one in this programme built to be checked.** `gold_panel.csv`
(sha256 94a96cc0), 14,871 sessions, 1968-01-02 to 2026-12-10, **close-only, the LBMA AM fixing, so every
number below is a 10:30 London print and none of them has been shown to be executable at 10:30.** It comes from
the Internet Archive's 2026-09-28 capture of LBMA's own published JSON rather than from a re-typed copy, and
its last 28 rows from the World Gold Council API, which republishes the same series. Validation is recorded
at `VALIDATION_gold_11dec.md`, now **8811acef** after the short-side property was added, which supersedes
d65d7dbe.

**Three same-series routes, scored.** The FRED course-mirror copy overlaps 12,315 sessions and is identical
on 12,058, with a worst difference of half a cent. The WGC copy overlaps 354 days and is identical on all of
them. The 2023 capture of the same LBMA file overlaps 14,066 rows and is identical on all of them.

**An independent instrument, tested in the form that makes it evidence.** GC=F over 6,425 overlapping
sessions gives a same-day return correlation of **0.4182**, a shift of -1 gives **0.6047**, and the
correlation rises with horizon to **0.8796 weekly, 0.9654 monthly and 0.9863 quarterly**, with a level ratio
median of **1.00062** and a 5th to 95th range of **0.9866 to 1.0154**.

The low same-day number is not a defect: it is the **10:30 London fix against a 13:30 New York close**, and
the shift test plus the horizon ladder is what separates a timing offset from a bad series. A bad series
does not correlate at 0.99 quarterly and it does not have a level ratio of 1.0006. That reasoning is
reusable and it is the reason this tape is admissible where a bare correlation would have condemned it.

**Its integrity profile, including the part that constrains future work.** No nulls, no duplicates, no
non-positive values; minimum 34.78 in 1970 and maximum 5,501.70 on 2026-01-29. There are **242 runs of
identical consecutive values covering 534 rows**, concentrated before 1980, the longest 22 sessions at 35.20
in March 1968 when the Gold Pool held the price and the market shut for the rest of the month. That is
history rather than a defect, and it has a consequence: the early sample contains long zero-return
stretches and **F2 z-scores are undefined there**, so any family using F2 on gold must state how it handles
them before it runs.

**A property of the instrument, not of the search.** With DFF financing the **short side of gold loses at
every horizon**, from **-4.95bp at one session to -598.50bp at 252**. Short-only gold cells were arithmetic
losers before they were run, and this is recorded so a reader meets the closed door rather than inferring it
from a table.

**The wave.** `REGISTER_gold_wave7.md` (69523770) was frozen before the first number; in-sample c89fe9ad;
result fcdf2efa. Seven close-based signals as wave five defined them, holds 5/21/63, three sides, **63
cells**; search 1968-01-02 to 2013-12-09, holdout 2013-12-10 to 2026-12-10, **unread**. Trials 8,274 to
8,337, bar 4.53 with 4.5265 printed beside it. Floor 65, from the fifth percentile of the 42 one-sided
window counts, and a cell below it cannot qualify. Cost 1.5bp a fill and 3bp round trip plus dollar
financing at DFF, long paying and short receiving.

**No gold file is in my hands, and this subsection says so once.** Every figure in it is as the producer
reported it: the tape, its validation, the wave register and the result. It is admissible on that basis and
it is not verified on that basis, and it stays labelled until I recompute a headline number from the tape
itself.

**The result: zero qualifiers, holdout unread.** The best positive excess is **F1_50 both h21 at +90.77bp,
t 3.68, on 550 windows, long share 0.536**, which is 0.85 short of 4.53.

**The defect: a pre-registered condition that could not bite.** The register made qualification conditional
on a 10bp-per-fill conservative panel, and the run shows the condition is **vacuous**: the spread is charged
to the cell and to its control alike, so raising it shifts both means equally and leaves the excess and its
t unchanged. It is recorded as **disclosed rather than patched**, because replacing a pre-registered
condition after seeing the run is forbidden, and a condition that turned out to be empty is a fact about the
registration rather than a licence to edit it. Fourteenth entry in the defect log.

## 6. What this register cannot tell you

**The programme is data-blocked, not method-blocked.** The FX tapes on disk are close-only, with no high and
no low. The index tapes are spent, one of them 43 times over. Gold now has a validated tape (5.6) and is no
longer part of the block, which leaves the block narrower and unchanged in kind. So the FX
discriminator that F3's shape would have gone to cannot run as specified, and it has been **dropped rather
than redefined**: a different range measure is a different family, and it would inherit the name without
the definition. What the programme needs next is a tape, not a test.

**Gold validated, and it is the only first-read tape in the programme.** It went into section 0's table at
zero before anything ran on it, and it is still at zero, because wave seven produced no qualifier and a
holdout is spent on a cell that clears the bar rather than on one that explains why it did not. What the
programme needs next is another tape of that quality, and there is none among his four instruments on daily
bars.

- **Fills.** Not one row here rests on his broker's live fills. The closest is R01's tape 2, a
  generated-tick tester run on a 2016-2025 window, and its spread came from bar history that is two to
  four times thinner than his live market. Every other row is bar data replayed in Python with a cost
  line attached. A book that fails on cost here could pass on real fills, and a book that passes here
  has still never been filled.

- **The daily tape's own defects.** The 1994-2025 index series is a price index, so the long side
  understates total return by the dividend yield, about 1.8% a year, and every net level in R24-R27 is
  conservative for a long position. It carries 292 weekday non-sessions, which include 9/11 and
  Hurricane Sandy. It is daily closes only, so every fill is a bell print and no intraday execution is
  represented. The 1994-1999 portion was not independently reconciled; the only feed check is the
  2019-2025 overlap against his own tape, which agrees at 0.9911 on daily returns.
- **The gold tape's own limits.** Close-only, the LBMA AM fixing, so every gold number in 5.6 is a 10:30
  London print and a rule measured on it has not been shown to be executable at that price. Its early
  sample contains 242 flat runs covering 534 rows, which makes any z-scored family undefined there. It is
  one instrument, so nothing in it is cross-sectional, and the DFF financing that makes its short side a
  guaranteed loser is a rate history rather than a market one.
- **It cannot tell you the edge is absent, and that is now the main limit.** At 0.6 annualised Sharpe, zero
  of 1,694 cells had the power to detect an edge of that size (4d). The nulls in this register are blind
  rather than clean: they rule out effects large enough to be implausible and they say nothing about the
  0.3 to 0.5 band a real daily-bar edge would sit in.
- It cannot tell you a rule works. Every row here is a rejection or a non-result, and the two rows
  that are not (R18 pre-FOMC, R11's underlying drift) are recorded with the reason they are not
  candidates.
- It cannot tell you the 6,670 cells are independent. They are not: the same panels were reused, and
  the true number of independent bets is far smaller than the count.
- It cannot substitute for the ledger. If a rule is not in this register and not in the ledger, it
  was not tested.
- Rows marked transcript only have no write-up behind them. They are the weakest rows in the file.

---

## 7. The five-minute line: a second basis, and a guard that cannot fire

A second forward record of the same thirteen arms, on Yahoo five-minute bars, written by `line5m.py` to
`forwardA_5m_log.csv`. It exists because HistData's 2026 one-minute file is not issued until January and the
tick feed has not completed a session. 767 rows, 13 arm labels, 59 sessions, 2026-09-21 to 2026-12-10.

**These are not trials.** They are forward rows on a separate record, and none of the 767 enters the 8,337.

### 7.1 A second basis, not a second reading of the same thing

The tick line measures what a fill would have got. This one measures where the price went and **assumes the
cost**: 0.47bp round trip on cable, 0.58 on sterling-yen and 0.89 on dollar-yen, printed on every row. The
two lines are reported side by side and are **never pooled, summed or reconciled into one figure**, because a
combined number would hide which basis produced it.

**The construction change is a units change, and the arithmetic shows it.** The frozen book requires 45 of
60 one-minute bars, which is 75%. The same window is 12 five-minute bars and the same 75% is 9. The recorder
scales the requirement by the tape's own bar size, `required = round(0.75 * range_minutes * 60 / bar_sec)`
with round-half-to-even, and on a one-minute tape it returns 45 of 60 unchanged.

**Four arms do not land at exactly 75%, and they are declared rather than rounded away.** Integer rounding at
small counts:

| Arms | Range bars | Required | Coverage | Against the frozen book |
|---|---|---|---|---|
| bench, gbpjpy_gate, usdjpy_gate, gbpusd_nogate, gbpjpy_nogate, usdjpy_nogate, gbpusd_x15, gbpusd_x17 | 12 | 9 | 75.0% | The same admission rule on a coarser tape |
| gbpusd_r30, gbpjpy_r30, usdjpy_r30 | 6 | 4 | 66.7% | **Looser**: a range can form on four of six bars |
| gbpusd_r15 | 3 | 2 | 66.7% | **Looser**: two of three bars |
| usdjpy_r90 | 18 | 14 | 77.8% | **Tighter**: refuses sessions the book would take |

So the comparability classes are fixed before the rows accumulate. **Comparable in admission:** bench, both
gate arms, both nogate arms, x15 and x17. **Comparable in direction only, and labelled when quoted:**
usdjpy_r90. **Not comparable as admission at all, comparable only to each other:** gbpusd_r15 and the three
r30 arms.

**The consequence, in the recorder's words and mine.** The highest cell in this window is gbpusd_r15 at
**+1.0692R gross on 19 gated trades, t +1.52**, and it is **the loosest admission rule in the book**. Read
against bench it is a looser rule against a stricter one, and any part of that gap that comes from admission
rather than range length is invisible in the number. It is not a promotion candidate and it is not evidence
that a 15-minute range is better. I reproduced the +1.0692R and the t from the CSV myself.

### 7.2 Thirteen labels, ten trade sets

bench and gbpusd_nogate hold identical trades; gbpjpy_gate and gbpjpy_nogate identical; usdjpy_gate and
usdjpy_nogate identical. I checked this by keying every row on date, pair, direction, entry, exit, gross R and
status: **ten distinct trade sets from thirteen labels.**

That is the control construction and not a defect, because an ungated arm that differed from its gated twin
would not be a control. But **no report may count the thirteen as independent evidence**, and the effective
count in this window is ten.

### 7.3 The coverage requirement: inert on this line, now declared, and closed

**It opened as a defect and it is closed on a number.** The finding was that the coverage requirement could
not fire: on all 767 rows `n_range_bars` equalled `range_bars_expected`, so no session was ever refused, and
`range_cov_pct` was a constant per arm, 75.0 on the 472 twelve-bar rows and 66.7 on the 177 six-bar rows, which
is the rule printed back rather than a measured coverage. I checked those myself and they were true.

**The answer is that the Yahoo five-minute series is a complete grid.** Counted bars per session equal the
expected count on all 59 sessions at every window length: 3 of 3, 6 of 6, 12 of 12, 18 of 18. No session
fails, so no session can be refused. Bar density is 708 a clock hour, and 283.4 bars a session against a
maximum of 288. **The requirement is inert on this line, and section 18 now says so in one line**, with
`coverage_inert = 1` on all 767 rows.

**Why a complete grid is not the same thing as a padded series**, which is the part worth keeping. A series
padded with carried prices would show open equal to the previous close almost always. It does not: open equals
the previous close on **8.6% of GBPUSD bars, 28.8% of GBPJPY and 21.5% of USDJPY**. The grid is dense and the
prices are not carried, so the tape measures a real market at five-minute resolution and the missing-coverage
question does not arise on it.

**The transferable rule, and it is not the one the defect was first written under.** The failure was never
that the requirement was inert. It was that the inertness was **unstated**, so a column that prints the rule
back looked exactly like a column that measured compliance. An inert requirement declared inert on the row is
honest; the same requirement left to look like a pass is the guard failure in method 9.4. Every requirement
that cannot bite on a given tape now says so on the row.

**My own reading of the feed columns was wrong and is withdrawn.** I said `feed_zero_range_pct` and
`feed_flat_pct` were defaulting because they read 0.0 while the same feed validated at 0.2% zero-range on
GBPUSD. The two are consistent: 0.2% is the rate across the full 24 hours, and **0 of 5,664 bars inside the
08:00-16:00 construction window** are zero-range, because the zero-range bars sit in the thin 21:00-23:00
hours. The cause of my error is recorded because it is the common one: I compared a full-day rate with a
session-window column and read the difference as a fault in the column rather than as a difference in scope.
A rate and a count must be compared on the same window or not at all.

### 7.3b The conversion rate: opened as a defect, closed on a fix at the source

**It opened as one rate for fifty-nine sessions and it closed on a change of method rather than a change of
number.** A single conversion rate was applied to every session for GBPJPY sizing: 161.473 in the first issue,
161.462 in the second. The file's own USDJPY spot at entry ran **156.739 on 2026-10-23 to 161.24699 on
2026-12-09**, monthly means 157.67, 157.86, 158.95 and 160.77, so the constant sat **3.01% above the window's
low** and for September and October was an end-of-window rate applied backwards. GBPJPY lot sizes were
overstated by up to about 3% there. R was unaffected, because R is in risk units and cost enters as basis
points of notional, and that is why it survived: every R in the file was right while the size was not.

**The cause was a live snapshot, and the two constants are the proof.** The recorder called a one-minute JPY
series at build time and took the last close: **161.473 at 08:21 and 161.462 at 08:27**, the same code
producing two constants six minutes apart and applying either one backwards over 59 sessions. That is not a
number that was wrong. It is a parameter that was never a parameter.

**The fix is at the source, which is why it closes.** The recorder now takes the USD/JPY five-minute close at
or before each trade's own entry instant, and every GBPJPY row carries **`usdjpy_source`**.

**What I verified, v3 against v2, from the bytes.** Six columns move and **no trade-bearing field moves at
all**: `gross_R`, `entry_level`, `stop`, `exit_px`, `dir`, `status`, `entry_utc`, `exit_utc` and `exit_reason`
are identical on all 767 rows. The rate takes **109 distinct values between 156.668 and 161.199**. `lots` fell
on all **164** rows that moved, mean fall 0.0025, and `net_R_worst` moved on 177 rows with a largest single
move of **0.001677R** and a mean of 0.000527R. All thirteen arm means and t reproduce v2 exactly.

**The monthly shape of the error, with both denominators, because they disagree.** The mean fall in lot size
is **2.43% in September, 2.32% in October, 1.64% in November and 0.94% in December** across the rows that
moved. December has 24 GBPJPY rows and only **11** of them moved, because rounding landed the same size on the
other 13, so averaged over all December rows the fall is **0.43%**. September, October and November moved every
row. A reader comparing months must compare like with like, and the two figures for December differ by the
denominator rather than by the data.

**The general lesson, which is the part worth keeping.** A constant that moves between two issues of the same
file is **a snapshot, not a parameter**, and the tell is that the change looks small, undeclared and
directionless until you check what it multiplies. Here it multiplied a position size, so a **0.007% move in a
conversion rate was a 2.4% move in lot size** in the months where the rate had travelled furthest.

**The two pending tidies are done, and both were verified rather than accepted.** The tick line's GBPJPY row
carried the same snapshot and now takes the rate at its own entry: **160.548 with `usdjpy_source` 5m-at-entry**,
and its own arithmetic closes inside the row, 1.134067 gross less 0.068940 worst cost equals 1.065127 net. The
GBPUSD row of the same day closes the same way, -1.088957 less 0.058666 equals -1.147623. And the 590
non-GBPJPY rows now read **`n/a`** rather than blank: v4 against v3 differs in **one column, `usdjpy_source`, on
exactly 590 rows, every one of them non-GBPJPY, with no numeric column moving at all.** 177 rows read
5m-at-entry, 590 read n/a, none blank.

**The tick row also carries the honest label, and it is the right one to keep.** Its 2026-12-08 GBPUSD row is
`data_ok` 0 with the note that the feed is 100% flat bars, that the fill is measured at the first print and the
within-minute remainder is unmeasured. **That is an unmeasured day stated as unmeasured rather than as a quiet
one**, which is the distinction the preregistration asked for.

**And it settles 7.3 from the other side.** The same `feed_zero_range_pct` column reads **100.0** on that
tick/one-minute row, because that feed really was all flat bars. The column computes. Its 0.0 on the
five-minute line was therefore a fact about a complete grid and not a defaulting field, which is the closure
in 7.3 confirmed by an independent row rather than by argument.

### 7.3c The tick file held no tick rows: closed on a basis split

**It opened as an item and it closed on structure, not on a label.** `forwardA_log.csv`, named for the
Dukascopy tick line with a real bid and ask at each fill, held two rows that were both `feed=yahoo-1m` with
`bar_sec` empty. A reader seeing a row for 8 December could have counted the day as measured on the tick basis,
which is the benchmark the whole record is scored against.

**Now the file is header only and the rows are somewhere else.** The tick file is **one line, its header, and
nothing else**. The two rows live in `forwardA_substitute_log.csv`, and each carries in its own note
**"SUBSTITUTE ROW, not a tick row: feed yahoo-1m"** with the price and cost flags that apply to it. **No count
of measured tick days may include 8 December**, and until a real tick day closes the tick line stays empty.

**Why it closes as a fix rather than as a rename, which is the part worth keeping.** The recorder renamed the
file **and** changed `append()` to route by feed: a row whose feed begins with `dukascopy` goes to the tick
file, anything else goes to the substitute file. **The name was wrong once; the code now cannot reproduce the
error.** A rename alone would have left the same hole open for the next substitute row, which is the difference
between fixing a file and fixing the thing that writes it.

**`in_book` was wrong on the same row, and the fix was checked rather than assumed.** The gate is `prior_R`
above a cut near **0.9074**. On the **531 gated rows** every `in_book` 1 has `prior_R` **0.9080 or higher** and
every `in_book` 0 has **0.9014 or lower**, with no exceptions, and `in_book` equals `filter_qualified` on
**every one of the 531**. On the four ungated arms `in_book` is 1 on every trade, 59, 59, 59 and 58 of 58. On
usdjpy_r90 it is 1 on every trade and its single 0 is the 2026-09-28 `no_trade` row, which has no trade to
score. **So there is no second instance of the tick row's bug in the five-minute log**, and that sentence is
here rather than an assurance that the fix was applied.

**`price_ok` and `cost_ok` close the `data_ok` ambiguity, and the definition goes on the row.** `price_ok` is
price completeness; `cost_ok` is whether the cost source was reachable; **`data_ok` is their conjunction.** On
8 December the GBPJPY substitute row now reads **`price_ok` 1, `cost_ok` 0, `data_ok` 0**, where it previously
read `data_ok` 1 and looked measured on a day whose spread column says no bid/ask source was reachable. One
field was doing two jobs; two fields with a printed definition do one each.

**Two tidy items on the `no_trade` row, recorded as tidy rather than as findings.** `in_ungated` is empty while
`gate` reads off, so a join on `in_ungated` drops that row; and it carries `in_book` 0 on a day with no trade,
which is correct and reads like a gate refusal.

### 7.3d Two schema facts, so nobody joins the bases wrongly

- **The tick file has 76 columns and no `arm_id`.** It carries `arm` and `in_ungated`, and on the two rows I
  hold **both are empty**, so no field in the tick rows names the arm a row belongs to. A join between the
  bases has to be built on `date`, `pair` and the construction columns (range minutes, exit hour, gate), not on
  a label, or it will match nothing and look like an absent day.
- **`bar_sec` is empty on tick rows** because the tick basis has no bar size. That is correct and it reads as
  missing to a checker that expects the field everywhere, so a checker must treat empty as not-applicable on
  the tick basis and as a value on the five-minute one.

Both are the blank-means-unavailable problem that 7.3b has just closed on the other file, and they are recorded
here rather than fixed, because the empty `arm` column is a schema decision and not a number.

**And the two schemas differ on the flags, which is a decision rather than a gap.** The tick and substitute
files carry `price_ok` and `cost_ok`; the five-minute log does not. **That is correct and it will not be
changed.** On the tick line `cost_ok` asks whether a real bid and ask was reachable, because the cost there is
either observed or the row is unmeasured. On the five-minute line the cost is **modelled by construction on
every row**, so `cost_ok` would be 0 on all 767 rows and `price_ok` 1 on all of them, and neither would tell a
reader anything the feed column does not already say. Adding them would mean a fifth issue of a file that is
clean, and the register's own rule forbids changing the schema under the data.

**The distinction worth keeping: a field missing because it does not apply is a fact about the basis; a field
missing because nobody wrote it is a defect.** This one is the first, and it is recorded here so that the next
reader does not add two empty columns to a clean file and call it a fix.

### 7.4 The basis-comparison protocol, kept

On the day both lines cover the same session, report side by side and never combined: gross R per trade on
each basis, the difference per trade, and **the count of trades that differ**. A day where one tape breaks and
the other does not is a different trade, not a different fill. That count is the only thing that lets either
basis speak for the other, and it is a number rather than an assurance.

### 7.5 Hashes, and a convention that would otherwise cause a false alarm

All six hashes were verified against the bytes by the parent before the files reached me, and I verified them
again here:

| Artefact | sha256 | Role |
|---|---|---|
| `line5m.py` | 6ab8c4b6… | The five-minute recorder |
| `forwardA_5m_log.csv` | c0ea609a… | 767 rows, append-only from here |
| `forwardA.py` | ab595bc2… | The recorder both lines share |
| `PREREGISTRATION.md` | 16b748d8… | The thirteen arms, hashed before any line had a row |
| `HASH_REGISTER.md` | e46881e9… | The hash register itself |
| `METHOD_NOTES.md` | a76e9c99… | Sections 1 to 18 |

**The second issue, hashed and compared here rather than taken on report.**

| Artefact | sha256 | Role |
|---|---|---|
| `forwardA_5m_log.csv` v4 | b96de414… | **In force.** 767 rows, 768 lines, `usdjpy_source` complete on every row |
| its header line | 5cea71be… | Unchanged from v3, since v4 added no column |
| `forwardA_5m_log.csv` v3 | 42f3ee94… | **Superseded, retained.** The rate taken at each trade's own entry |
| `forwardA_log.csv` (tick line) v3 | e645c9e5… | **In force, header only.** One line, no tick row has closed |
| `forwardA_log.csv` v2 | af6f00ed… | **Superseded, retained.** Held two substitute rows under the tick name |
| `forwardA_substitute_log.csv` | 66ffe4ae… | **In force.** The two 2026-12-08 rows, labelled SUBSTITUTE ROW on the row |
| `forwardA_5m_log.csv` v2 | 451f2258… | **Superseded, retained.** Adds `coverage_inert`, carries the snapshot rate |
| v2 header line | d67dc4b7… | With the trailing newline; **16c4e2b7** without |
| `forwardA_5m_log.csv` v1 | c0ea609a… | **Superseded, retained.** The first written block |
| `forwardA.py` v5 | 482be016… | **In force.** Routes by feed: dukascopy to the tick file, everything else to the substitute file |
| `forwardA.py` v4 | 8765f590… | Superseded, retained |
| `forwardA.py` v3 | 0de8a165… | Superseded, retained |
| `forwardA.py` v2 | c7e2f5bb… | Superseded, retained |
| `HASH_REGISTER.md` v5 | 3c0f19ac… | In force |
| `HASH_REGISTER.md` v4 | 1af58d48… | Superseded, retained |
| `HASH_REGISTER.md` v3 | c913d7a4… | Superseded, retained |
| `HASH_REGISTER.md` v2 | f6f3d23b… | Superseded, retained |
| `METHOD_NOTES.md` v5 | 55f176b2… | **In force**, sections 1 to 18 |
| `METHOD_NOTES.md` v4 | d64241fd… | Superseded, retained |
| `METHOD_NOTES.md` v3 | 5fd00234… | Superseded, retained |
| `METHOD_NOTES.md` v2 | 43a86d04… | Superseded, retained |
| `line5m.py` | 6ab8c4b6… | **Unchanged across both issues** |

**v1 to v2, column by column, recomputed by me.** The issues are **not byte-identical** and no claim that they
are belongs in this register. Six columns differ, and the rows they differ on are the 177 GBPJPY rows:

| Column | Rows differing | Largest change |
|---|---|---|
| `usdjpy` (the conversion constant) | 177, all GBPJPY | 161.473 → 161.462 |
| `cost_R_worst` | 173, all GBPJPY | 5e-6 R, smallest 1e-6 R |
| `net_R_worst` | 173, all GBPJPY | the same |
| `cost_bp_worst` | 1 (2026-12-03, gbpjpy_r30) | 0.915 → 0.914 |
| `lots` | 1 (2026-12-09, gbpjpy_r30) | 0.224 → 0.223 |
| `lots_ownsd` | 2 (2026-11-18, gbpjpy_gate and gbpjpy_nogate) | 0.040 → 0.039 |

**`gross_R`, `entry_level`, `stop`, `exit_px`, `dir` and `status` are identical on all 767 rows**, and every
arm's gross mean and t reproduces exactly between the issues. So no result moved, three cost columns and two
size columns did, and **none of them was declared in the issue note**. A silent change to a column is a silent
change whatever its magnitude: the 1e-6 R deltas are harmless, and the `lots` deltas are the defect in 7.3b
showing up in the same edit.

**The header-line convention, because a future check will otherwise call a clean file a rewrite.** The header
line of the log hashes to **cf4085d0** only when its trailing newline is included; without the terminator it is
**9d7272a2**. Both are correct hashes of different byte strings, and the register states which one is being
compared.

**The window, and a description that was a day wider than the file.** The log covers **2026-09-21 to
2026-12-10: 59 weekday sessions, none missing.** I checked the arithmetic rather than taking it: 21 September
2026 is a Monday, 10 December 2026 is a Thursday, and there are exactly 59 weekdays between them inclusive,
which is the row count. The recorder's earlier description said 2026-09-20, a Sunday and a day wider than the
file; it has been asked to correct `HASH_REGISTER.md` and section 18, and this note records the correction
rather than leaving it as an open question.

### 7.6 What I verified and what I took on report

Verified from the bytes: all six hashes; the header convention; 767 rows, 13 labels, 59 sessions; ten distinct
trade sets and which labels pair; the four coverage requirements and their row counts (472, 177, 59, 59); the
guard's three symptoms as first found; the ambiguity counts per arm, which match section 18 exactly; the gated
counts and means for every arm, including gbpusd_r15 at +1.0692R on 19 trades at t 1.52, bench at +0.1197R on
19 at t 0.41, and usdjpy_gate at -0.3191R on 17 at t -1.47; and the single-valued conversion constant on all
177 GBPJPY rows.

Verified from the v2 bytes as well: all six v2 hashes and both header conventions; `coverage_inert = 1` on all
767 rows; the six differing columns and the 177 rows they fall on; the 173 `cost_R_worst` and `net_R_worst`
rows and their deltas between 1e-6 and 5e-6 R; the single `lots` row and the two `lots_ownsd` rows; that
`gross_R`, `entry_level`, `stop`, `exit_px`, `dir` and `status` are identical on all 767 rows; all thirteen
arms' gross means and t on v2; and the USDJPY spot path behind 7.3b.

Verified from the v3 bytes: all five v3 hashes and the header convention; the six columns that move and the
177 GBPJPY rows they fall on; that nine trade-bearing fields are identical on all 767 rows; 109 distinct rates
between 156.668 and 161.199; `lots` falling on all 164 rows that moved with a mean fall of 0.0025; the
`net_R_worst` largest move of 0.001677R and mean 0.000527R; the monthly falls and both December denominators;
and all thirteen arms' means and t reproducing v2.

Verified from the v4 bytes: all five v4 hashes; that v4 differs from v3 in one column on 590 non-GBPJPY rows
with no numeric column moving; 177 rows at 5m-at-entry, 590 at n/a, none blank; the tick file's 76 columns, its
two rows, both arithmetic identities inside those rows, and that `arm` and `in_ungated` are empty on both.

Verified from the v5 bytes: all five v5 hashes; the tick file is one line and it is the header; the substitute
file's two rows and the SUBSTITUTE ROW label in each note; the price and cost flags on both rows; and the whole
`in_book` audit — 531 gated rows, 165 at in_book 1 with a minimum prior_R of 0.9080, 366 at in_book 0 with a
maximum of 0.9014, zero disagreements with `filter_qualified`, the four ungated arms at 59, 59, 59 and 58 of 58,
and r90's single 0 on the `no_trade` row.

Taken on report and not recomputed: **the recorder's `resize()` test** — applied to all 177 GBPJPY rows it
reproduces `usdjpy`, `lots`, `lots_ownsd`, `cost_bp_worst`, `cost_R_worst`, `net_R_worst` and `usdjpy_source`
with zero cell mismatches. That is the right kind of test for a refactor, because a second implementation of the
same formula proves nothing while a single path reproducing every cell proves the path is the one that produced
the file. I have not reimplemented the sizing arithmetic, so it is recorded as the recorder's claim and not as
a verified fact. Also taken on report: the frozen one-minute book's verify result (5,159 reference trades, 0
mismatches) and the tick line's own rows, neither of which can be run from the files I hold; the counted bars
per session that closed the coverage question; and the open-equals-previous-close shares.

Written 2026-12-11. Nothing here is deployed, no orders, no money.
