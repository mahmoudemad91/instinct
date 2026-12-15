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

## 1. The register

Gross and net are in R per trade unless the row says otherwise. "Fails" means it fails the
programme's own pre-stated bar, not that it is worthless.

### Nasdaq / NDX100 books, 9-11 December

| ID | Rule as specified | Instrument and panel | Window | n | Gross | Net | t | Why it failed | Source |
|---|---|---|---|---|---|---|---|---|---|
| R01 | ORB, 90-minute range, stop at opposite extreme, exit at the bell | USDJPY, three tapes: HistData M1 2005-2025; MT5 FundingPips build 6380 on generated ticks 2016-2025; an independent rebuild from raw data | 3,974 (HistData), 2,560 (MT5), 9 cells (rebuild) | +0.1131R HistData, +0.0870R MT5 (derived, see 2.1) | +0.0783R HistData with commission, +0.0523R MT5 | 3.87 HistData best cell, 1.47 MT5 | **Rejected on selection and tail. The verdict does not move; the third tape moves the record of why.** Best of 126 grid cells needs \|t\| 4.3 family-wide; the original is 3.87 and the MT5 tape is 1.47. Top 1% of trades carries 62.8% of total R on HistData, and on the MT5 tape 26 trades of 2,560 sum to $2,901.46 against a total of $1,926.28, so the other 2,534 lose $975.18 and the mean without them is -$0.3848 at t -0.83. Tail-dependent on every tape it has run on. The MT5 tape corroborates the original sign and contradicts the rebuild; the rebuild landed within 0.03R of its own placebo and is carried as a defect candidate, not a result (2.1). **Open:** the tester's per-trade CSV, which shows the spread actually charged by year, has not arrived. If the early years came through at zero spread this tape is flattered and the +0.0523R is an upper bound | `results_rsi2_ndx_and_orb_10dec.md`, `orb_rsi2_audit_9dec.md`, MT5 report 11 Dec, ledger T525/T534/T640-T642 |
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
| R18 | Pre-FOMC announcement drift: long a 7-instrument basket for the 48h into the 14:00 NY announcement | US500, US30, NAS100, DAX, gold, silver, WTI | 85 events | 85 | - | +39.8bp per event | 3.48 | **Not rejected on evidence.** It is the only cost-net positive result in the programme: discovery +41.6bp (t 2.85), holdout +37.1bp (t 1.99), all seven instruments positive, null p<0.003 on the pre-specified test. It fails the 45-day objective: 8 events a year cannot reach +8% inside 60 days. Not a candidate for the challenge, not dead as an effect | Round report 6 Dec |
| R19 | G10 carry, rank on 3-month rates, long top 1-3 / short bottom 1-3, monthly | 8 currencies, FRED | 2015-2026, 144 months | 144 | -2.7 to -5.9bp/month | -2.8 to -6.0bp/month | Sharpe -0.07 to -0.15 | No G10 carry premium in spot on this sample. Gross is already negative, so this is not a cost problem | Round 12b report |
| R20 | Sweep and reclaim of a prior-session extreme, FX | GBPUSD, GBPJPY, EURUSD, USDJPY + 4 | 2005-2025 | 18-72 cells | -0.065 to -0.36R | - | -3.61 pooled | Dead at the first gate, then dead again on the corrected clock, then dead on frequency (29 trades a year against a 15-per-60-days gate). One cell (EURUSD k10 1R) survives at +0.1071R held out and cannot reach +8% in 60 days | ledger T420, T499, T515, T612, T613 |
| R21 | IBS mean reversion: buy Monday/Tuesday when IBS <= 0.10, exit first close above the prior high | Nasdaq daily | not run | - | - | - | - | Declined before running. About seven trades a year, under a hundred on either panel; no plausible bar can be cleared at that count. Recorded so it is not run later as a discovery | `REGISTER_overnight_11dec.md` section 7 |
| R22 | Breadth / regime trend: hold the index when breadth, MA trend or vol regime is positive | Nasdaq | not run | - | - | - | - | Declined. Needs constituent-level breadth the programme does not have; the moving-average-only form switches once or twice a year, the same sample problem | `REGISTER_overnight_11dec.md` section 7 |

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

### 2.1 USDJPY ORB: three tapes, and which of them is now the suspect one

**Tape 1, the ledger.** +0.0783R a trade net on 3,974 held-out trades (T642), from HistData M1
2005-2025. Gross +0.1131R, t 3.87 at its best of 126 grid cells.

**Tape 2, the broker's own tester.** MT5 FundingPips build 6380, M1, generated ticks, history quality
98%, 2016-2025, $10,000. 2,560 trades, net $1,923.94 on the deals table and $1,926.28 summed from the
trades, profit factor 1.08, 1,063 stop exits and 1,497 clock exits, max equity drawdown 11.44%. Eight
of ten years positive; 2019 -$53.83 and 2023 -$527.26 are the losers. Mean net $0.7525 a trade, sd
25.98, **t 1.47**. Gross of the $0.50 a trade commission, mean $1.2525 at **t 2.44**. The EA's own
OnTester figure, mean net R a trade, is **+0.0523** against the Python cell's +0.1130.

Derived, and it hangs together: mean net $0.7525 over mean net R 0.0523 puts one R at $14.39, so the
$0.50 commission is 0.0347R and gross is +0.0870R. That 0.0347R commission is within 0.0001 of the
0.0348R gap between gross and net on the Python cell, which is why the two tapes are being compared
on the same footing rather than across two conventions.

Two things this tape is not. It is a 2016-2025 window, so it shares only nine years with the
HistData panel and is corroboration of sign, not an independent replication of the same window. And
it is generated ticks, so the fills are modelled, not his.

**Tape 3, the rebuild.** -0.51 to -0.57R across all nine cells, t -10 to -33, with a random-direction
placebo at -0.492R against the rule's -0.523R.

**What the three together say.** Tapes 1 and 2 agree on sign, on size order, on the cost of
commission and on the fact that the edge is small. Tape 3 agrees with neither, and it lands within
0.03R of its own placebo, which is the signature of a broken implementation rather than of a null:
a null would put the rule and the placebo at the same place by coincidence, but a rebuild whose rule
is 0.03R from random has not reproduced the rule at all. It is carried here as a **defect candidate,
not a result**, and it no longer balances the positive tapes as an equal. What would settle it is one
hand-traced trade from the rebuild against the same trade from tape 2.

**The verdict is unchanged and was never the issue.** It fails on selection: 3.87 at the best of 126
cells against a 4.3 family-wide bar, and 1.47 on the MT5 tape. It fails on tail: the top 1% carries
62.8% of total R on tape 1, and on tape 2 the best 26 trades of 2,560 sum to $2,901.46 against a total
of $1,926.28, leaving the other 2,534 at -$975.18, mean -$0.3848 at t -0.83.

**One reconciliation left open, $2.34.** The deals table nets $1,923.94; the trades sum to $1,926.28.
A difference that size on 2,560 trades is rounding or a swap line counted once, not a defect, but the
row quotes the deals-table net and the tail arithmetic uses the trade sum, so the two are stated
rather than smoothed.

**And the spread, which is the open item that matters.** The tester's per-trade CSV has not arrived.
Generated-tick modelling takes the spread from history, and the broker's spread is a constant 1.00
index point today, not in 2016. If the early years were modelled at zero or at a modern spread, tape 2
is flattered and +0.0523R is an upper bound. The row is marked open on this and the sentence is not
final until the CSV is read.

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
+7.70bp a night at t 2.28 over 665 nights, below the programme's 3.3 bar. **Recorded as forbidden,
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

### 2.3c Two defect classes, and the one-second test for each

Both of tonight's real defects were of one kind: the arithmetic that turns prices into R, not the
test that picks trades. Both are invisible in aggregate, because they only swap winners for losers
and leave the trade count, the dates and the cost line untouched.

| Class | Instance | How it showed | The test |
|---|---|---|---|
| Swapped target and stop | T611, 9 Dec: a short's target sits below, and the test used the long's condition, so the target registered as touched on the first bar after entry. 100% win rates on shorts | A win rate near 1.0 with no losing trade in a panel that should lose sometimes | Print the win rate beside the target and stop hit rates. If wins exceed the bars where the target was reachable, the conditions are swapped |
| Inverted R accounting | Reclaim, 11 Dec: `(entry - exit)` where `(exit - entry)`. Every stop booked +1.000R, every target -1.000R | Aggregate means of the right size and the wrong sign, with a clean cost line | `python3 audit/trade_list_sign.py <trade list>`: recomputes R from the row's own prices and compares signs. Gross R positive on stops and negative on targets is an inversion, in one second, over any list |

The general rule these two give: a book's headline is not evidence that the book's arithmetic is
right. Recompute the smallest unit, one trade, from prices the author did not supply.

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

---

## 4. Trial accounting

- Trial ledger: 763 rows, T001-T763, 295 families, last written 9 Dec 23:39. It predates everything
  from 10-11 December, so R03-R11 above are **not** in it.
- Programme total before tonight, as recorded in the QQQ register: about 6,654 cells, plus 126 for
  the ORB grid, plus 1 for the RSI(2) holdout, plus 3 for tonight's NDX100 books.
- Tonight added: 3 on QQQ full file, 3 on the NDX100 overlap window, 2 on the overnight family
  (one per feed), plus the weekday table which is descriptive and cannot pass anything.
- Approximate total now: **6,672 cells.**
- The bar that follows from that count: for a single pre-registered cell, |t| 3.3; for the best of a
  126-cell grid, 4.3 family-wide. Nothing in this register reached either.

---

## 5. What this register cannot tell you

- **Fills.** Not one row here rests on his broker's live fills. The closest is R01's tape 2, a
  generated-tick tester run with modelled fills and a modelled spread, on a 2016-2025 window. Every
  other row is bar data replayed in Python with a cost line attached. A book that fails on cost here
  could pass on real fills, and a book that passes here has still never been filled.

- It cannot tell you a rule works. Every row here is a rejection or a non-result, and the two rows
  that are not (R18 pre-FOMC, R11's underlying drift) are recorded with the reason they are not
  candidates.
- It cannot tell you the 6,670 cells are independent. They are not: the same panels were reused, and
  the true number of independent bets is far smaller than the count.
- It cannot substitute for the ledger. If a rule is not in this register and not in the ledger, it
  was not tested.
- Rows marked transcript only have no write-up behind them. They are the weakest rows in the file.

---

Written 2026-12-11. Nothing here is deployed, no orders, no money.
