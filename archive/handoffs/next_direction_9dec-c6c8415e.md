# The next research direction

Written 9 December 2026, Cairo. Read for this document: the full trial ledger T001 to T759 (759 rows,
append only), METHOD_NOTES.md, and tonight's closure document for the RSI(2) and opening-range
candidates. Every figure below is taken from a named ledger row or from the firm's own published rules
read today. Nothing was run. No backtest, no parameter search, no strategy blend, no pre-registration
filed, no test started.

**How to read the labels.** [record] means established in the ledger, with the row cited. [external]
means a published fact from a named source. [hypothesis] means mine, untested, and not to be treated as
evidence. Where the ledger row and my reading of it disagree, the row governs and I say so.

---

## Summary for the decision

1. **The record is broad, not thin.** 759 rows cover trend, breakout, failed breakout, sweep and
   reclaim, round-number barriers, session and calendar effects, COT positioning, carry, cross-sectional
   momentum, time-series momentum, 52-week-high proximity, volatility scaling, index mean reversion,
   intraday momentum, VWAP deviation, opening ranges on 37 instruments, and four exit variants. Almost
   every family is dead, and most died on the basis that decides rather than on their own mean.

2. **Three of the rejections do not survive their own reason, and one of them is the biggest open
   question in the project.** The cable `prior_R` regime gate, which produced the best
   return-to-drawdown this programme has ever measured (17.3), was withdrawn because the stored series
   carried look-ahead. It was never tested on a valid series. It is unproven, not dead.

3. **The one thing that genuinely is untested is cross-market transmission.** No row in 759 conditions
   an FX position on a non-FX price. Every signal in the record is computed from the instrument being
   traded, or from a positioning series on the same instrument, or from an FX-internal cross-section.

4. **Recommendation: one cycle on cross-asset transmission, specified in Part 4, with the sample size
   and the rejection criteria fixed before the run.** It is the only candidate that clears the cost
   gate, the frequency gate, and the independence gate at once, and it is testable without a parameter
   grid.

5. **The 60-day objective is not reachable on this evidence bar, and the account size does not change
   that.** At $5,000 the arithmetic is identical in percentage terms. The routes that do reach 30 to 50
   percent inside 60 days are a tail-dependent breakout book whose median trade is negative and a
   sizing trick that escapes the daily loss rule. Both are gambles with a negative median, not edges.
   This is stated as a finding in Part 5, not as a reason to lower the bar.

---

# Part 1. Audit of the research record

## 1.1 What the ledger contains

Of 759 rows: 438 carry the status `run`, 78 `preregistered`, 24 are `WITHDRAWN, see T575`, and the
remaining 219 are corrections, records, diagnostics, blocked rows and method notes whose status field
holds the finding itself. The append-only convention holds: no row was edited or deleted, withdrawn
originals stand in place with a flag appended above them (T600 corrects the wording of that flag from
"below" to "above").

The record is strongest where it was hardest: the last third is almost entirely self-correction. Rows
T601 to T759 are the data patch, the clock defects, the gate withdrawal, the ledger repair, the
reproduction gates, the tail tests, and the two rejections.

## 1.2 Every family tested, and why it died

Grouped by mechanism rather than by row. Where a family has several parameter sets, the row cited is
the one that carries the verdict.

| Family | Rows | Verdict | The reason that decided it |
| --- | --- | --- | --- |
| Turtle / Donchian trend breakout | T001-T016, T212-T220, T565-T568 | Dead | Drawdown depth and frequency. 19 of 29 Donchian cells draw deeper than the book's -23.1R (T565); 1.7 trades per 60 days per pair. |
| Moving-average trend | T221-T229 | Dead | Net Sharpe 0.05 to 0.17 on a 42-market panel. |
| Time-series momentum | T099-T127, T200-T211, T540 | Dead | Loses to buy-and-hold on the same days. T540: +75.0bp a month against +98.2bp, excess -23.2bp at t -0.82, negative on four of five instruments. |
| Cross-sectional momentum | T071-T080, T235-T250, T722 | Dead | Net Sharpe -0.34 to +0.30. T722 is the sharpest case: all four FX cells positive held out and negative in training. |
| Currency-level momentum conditioning | T315-T356 | Dead | Every out-of-sample cell negative across three conditioning variables. |
| 52-week-high proximity and its blends | T255-T314 | Dead | Sharpe 0.8 to 0.9 but a median 487 to 650 calendar days to pass, and the beta control shows the return is the equity premium. |
| Carry | T067-T070 | Preregistered, no outcome on the row | Family verdict absent from the ledger (see 1.5). |
| COT positioning, institutional | T053-T059, T081-T098 | Dead | 18 cells, three populations, three lags, both directions. Best cell t 0.48. |
| Month-end hedge flow, session time-of-day, volatility scaling | T050-T066 | Preregistered, no outcome on the row | Family verdict absent from the ledger (see 1.5). |
| Calendar effects: turn of month, weekday, 16:00 fix | T520, T524, T605, T620 | Dead | T520: every weekday within 1bp of zero gross against a 2bp cost. T605: gross +0.45 to 0.98 pip against a 0.9 pip round turn, so the edge is smaller than the cost in absolute terms (T728). |
| Opening range breakout, FX and 37 instruments | T146-T190, T483-T486, T543-T544, T549, T634-T635 | Dead except the yen plateau | 126 cells then 333 cells. Best cell t 3.87 against a 4.3 bar, and the nine yen cells are one instrument's slice of fourteen, already in the ledger an hour earlier (T543, T755). |
| Opening range exits: partial, trail, time | T409-T418, T490, T497, T506 | Dead except V1, which is unverified | V2 trail and V3 time exit worse than the base in every period on both clocks (T490). V1 partial at 2R is withdrawn, see 1.3. |
| Opening range on NAS100, gold, NY fair value gap | T503-T519 | Dead at the first gate | Gross edge zero or negative on both sides of the split against a 0.05 to 0.17R round turn. |
| Opening range fade, 21 crosses | T550, T634, T640 | Dead | 0 of 189 cells positive in both halves (T550), on the correct stop geometry. |
| Sweep and reclaim | T420-T430, T499, T515, T612, T622, T647, T649 | One instrument, one depth | EURUSD k10 1R held out +0.1071R on 287 trades, short-only (T628). Eleven of thirteen instruments negative (T649). |
| Round-number barrier reversion | T613 | Dead | 0 of 6 cells positive at the 5-pip band; the one positive cell trades 1.2 times per 60 days. |
| Intraday reversion at a fixed clock | T559-T562 | Dead | The USDCAD corner was killed by the neighbour check: 1 of 24 cells on six other pairs, and AUDCAD and CADJPY significantly negative (T562). |
| Displacement reversion | T650-T652, T704, T709 | Dead | Gross +0.0135R against 0.05 to 0.20R of cost; net negative in all ten risk deciles (T651). |
| Cross-sectional and relative-value FX | T705, T706, T713, T722 | Dead | Negative medians in both halves; the pairs are nearly independent (mean correlation 0.05), so diversification adds variance and no return. |
| VWAP deviation | T614-T615 | Not fairly tested | Builder defects, see 1.3. |
| ATR bracket, five-minute | T619 | Dead | Every one of 36 cells negative after cost and the gross already flat to negative. |
| Hourly-excess reversion and continuation | T564, T724 | Dead | The gross edge is flat at 0.013 to 0.046R across a 24-fold change in bar size while cost falls from 0.052 to 0.008R (T724). |
| Higher-timeframe direction with lower-timeframe entry | T725 | Dead | Median -1.02R: the entry sits at the top of the extension and the stop inside the noise. |
| Overnight reversal, weekend gap, overnight/intraday split | T518, T521, T542, T558, T567 | Dead as executable ideas | The weekend gap is positive at the Sunday open (+0.0444R held out, t 3.78) and dead at the Monday 08:00 open (+0.0005R). T521's gross effect is 8 to 9 percent of the round turn. |
| Index and gold intraday momentum | T548, T569 | Dead | 0 of 108 cells clear 3.2; gold session momentum loses to its own mirror. |
| Index mean reversion, RSI(2) | T134, T145, T538-T539, T754-T759 | Failed under its registered metric | Incremental -0.351bp a day at t -0.27 against a 4.3 bar, and -49.5bp a year for the twenty-nine years before 2000 (T539). |
| Elliott wave proxy | T566 | Dead | 2.6 trades per 60 days at 0.05 to 0.13R. |
| Portfolio, allocation, blending, risk ceilings | T193-T199, T230-T234, T251-T254, T267-T314, T419, T427-T478, T551-T554, T625-T633, T653-T697 | Descriptive, no new edge | The blend work answers how to size a book that exists. It does not create one. |

Two structural findings sit above the family table and matter more than any single row:

- **Every breakout and sweep family has a negative median in every cell** (T646). The 16 cells out of
  112 that keep a positive mean after deleting the best 1 percent are almost all daily-horizon
  reversion: ten fade cells, four weekend-gap cells, two multiday reversal cells.
- **Across 266 cells measured in this project the mean of means is -0.097R, the median -0.029R, and 86
  of 266 are positive** (T720). The best cell ever measured reached a product of 0.44 against the 6.96
  the 60-day target requires, and it failed the gate held out.

## 1.3 Rejections that do not survive their own reason

This is the valuable part of the audit. A family rejected for a bad reason has not been rejected, and
the ledger has eleven of them. For each: what was wrong, and whether the rejection survives.

**1. The cable `prior_R` regime gate. UNPROVEN, NOT DEAD. Highest priority in the record.**
The stored series `/downloads/prior_R_2005_2025-59000922.csv` carried look-ahead: in 2015-2025 its
numerator was the trade day's own full-day London range, a bar labelled by its closing date (T575). On
that series the gated book showed +0.5508R a trade, a -23.1R drawdown, return-to-drawdown 17.3, and a
96.0 percent sequential pass rate. Twenty-four rows were withdrawn (T576-T599), including the headline.
The attempted reconstruction in T556 was itself invalid: it used M1-derived daily bars and its own
30th to 40th percentiles, which keep 60 to 70 percent of days where the gate keeps a third to two
fifths. So the record contains no valid test of the gate in either direction. **The rejection does not
survive because there was never a rejection. The status is unknown.** What would settle it: rebuild
`prior_R` point-in-time (the prior day's range over the mean of the prior twenty ranges, both known
before the trade day opens) from the patched M1 panel, and re-run the single frozen cut at 0.9074 with
the same four checks. That is a re-test of an existing result, not a new family, and it should be done
before any new mechanism is funded.

**2. Opening-range V1, partial 50 percent at 2R. UNVERIFIED, NOT DEAD.**
The engine credited a target reached after the stop had already been hit: `exit_engine.py` line 41
guarded the target bar against also taking the stop, but the excursions were per-bar rather than
cumulative, so a trade whose stop was hit earlier still booked half at +2R (T506). The identity check
failed on 404 of 10,190 rows, 4.0 percent, worth +0.0668R across the book. Removing the look-ahead
moves V1 from +0.2043R to +0.1375R and the paired V1-V0 from +0.1194R to +0.0526R, which still
disagrees with two other engines. T489 could not reproduce the ledger spec under either reading. **The
V1 number does not stand and the exit variant has not been tested.** The rejection of the ORB itself
(T755) rests on selection and tail dependence of the base book, which is separate and does survive.

**3. VWAP deviation. NOT FAIRLY TESTED.**
T614: the entry threshold was hard-coded at 3.0, so all four k cells selected the identical 4,593
trades, and a one-pip minimum-risk filter let the R series be dominated by near-zero denominators.
T615: the reversion arm entered a few pips from its stop with a far target, so it booked -1R almost
always and its mirror booked +1R at a 100 percent win rate. Both rows say so themselves. **Neither row
is a statement about whether deviation from the session VWAP reverts.** T619 tested an adjacent
construction (a stretched five-minute close with a 2 ATR stop) and died on the edge, which is contrary
evidence but not the same test.

**4. The opening-range fade grid on four crosses. WITHDRAWN, BUT THE REJECTION SURVIVES ELSEWHERE.**
T634 and T635 built the fade with the stop at the opposite range extreme, which for a fade is the
profit side, so the engine booked +1R whenever the fade was wrong (T640). Withdrawn. The mechanism is
still dead, because T550 tested the fade of the London break on all 21 crosses with the correct
geometry: 0 of 189 cells positive in both halves.

**5. The gold and NY fair-value-gap opening ranges. INVALID BEFORE CORRECTION, DEAD AFTER.**
T513, T514 and T516: the stop test read the low for both directions, so shorts were only stopped when
the whole bar sat above the stop, and the forward walk started at the signal bar's open rather than its
close. Corrected, every variant is still dead at the first gate: gross 0.02 to 0.04R against 0.05 to
0.17R of cost. **The rejection survives the correction.**

**6. Displacement reversion as pre-registered. INVALID DESIGN, REJECTION SURVIVES.**
T704: a 0.5 ATR stop stops 75 percent of random entries within six days, so a median of -1R was
arithmetic rather than a result. The corrected-stop diagnostic (3R) was also negative in all 24 cells
and negative in training. **Survives.**

**7. G1 overnight gap reversion reported missing. THE ROW WAS NEVER WRONG.**
T738 struck the row because a filename search found no gap generator; the threshold was inside
`eurusd_clock.py`, in a loop over k, in a file whose name does not contain the word gap (T748). The
reloaded series reproduces the struck row to the decimal: 114 fires, +14.66R, 55.3 percent win, +11.27R
after the top 1 percent cut. **The rejection does not survive; it was never a rejection, it was a
failure to look.**

**8. "The book is not falsified on older data". WRONG OBJECT.**
The window tests ran on the daily six-pair fade, which holds one position at a time. The book's fade
leg is the same signal but enters every breakout day regardless of an open position, which is why it
has 515 legs against 236 (T749). **The claim is withdrawn. The two-leg intraday book has no
out-of-sample evidence at all**, which is a scope fact that should travel with every statement about
it.

**9. Frequency measured on the wrong clock. NOT A REJECTION, A CORRECTION THAT CHANGED ONE.**
Every per-60 figure up to T622 divided by the daily index's row count, so those numbers were per 60
trading days and overstated the calendar rate by 1.58x (T623, T750). The pooled EURUSD book therefore
sits at 14.3 trades per 60 calendar days, not 22.5, and does not clear the 15 gate. **Several frequency
arguments in the record were wrong in the book's favour.** The correction made the rejections
stronger, not weaker.

**10. The external audit of the USDJPY opening range. THE AUDIT WAS THE DEFECT.**
Its driftless control came out at -0.54R, the same as its finding, where a driftless walk entered at a
range extreme with a symmetric stop must average about zero (T753). A control that misses zero by the
same amount as the finding has measured the auditor's own bias. The stored number reproduces on a
close independent rebuild: 35,994 trades, +0.1506R gross, +0.1052R net, all nine cells positive. **The
ORB rejection does not rest on the audit and survives on selection and tail dependence.**

**11. The three inference figures in the RSI(2) rejection. MISLABELLED, VERDICT UNCHANGED.**
0.27, 0.27 and 0.25 were t-statistics, not standard errors. The standard errors are 1.281612,
1.281890 and 1.392962bp a day on a -0.351294bp mean, and the bootstrap figure is the standard deviation
of 2,000 resampled means over 243 monthly blocks, used as a bootstrap standard error (T759). **The
rejection survives: t -0.2741 against a 4.3 bar.**

Three further defects changed how results must be read rather than whether they stand:

- **The median gate was defective in both directions** (T708, T711). A tight target with a wide stop
  manufactures a positive median with no edge, and a wide target with a tight stop manufactures a
  negative one. The gate is now paired with the geometry-implied null, and target-exit cells are judged
  on the mean against zero and the win rate against target over target plus stop.
- **A date permutation is not an edge test** (T655). Shuffling keeps the mean, so it tests ordering
  only. The edge test is the zero-mean null. The book passes 51.7 percent against a 41.7 percent
  zero-mean null at 1.25 percent, and 55.0 against 33.3 at 1.00 percent (T675).
- **A cap works by escaping a rule, not by predicting** (T676, T680). Of the 23.3-point cap gain at
  1.25 percent, 20.8 points is the driftless null rising because the 3 percent daily rule no longer
  kills it. That framing has to travel with every capped pass rate.

## 1.4 What is genuinely untested, and what only looks untested

**Genuinely untested.** These have no row, and no row is a disguised version of them:

1. **Cross-market transmission.** Conditioning an FX position on a non-FX price: an equity index,
   energy, or a rate. Zero rows. The nearest rows are T548 (momentum inside one index), T722
   (cross-section inside FX), T713 (correlation measurement), and T526 (an FX-internal regime filter).
2. **Scheduled-event windows.** Zero rows. T137 was blocked for want of an FOMC calendar and nothing
   was ever run. No row uses a release timestamp.
3. **Retail-positioning crowding.** The CFTC series in T081-T098 is institutional (asset managers,
   dealers, leveraged funds). Retail account positioning has never been in the record.
4. **Options-implied state.** No options data exists in the bundle, so variance risk, skew and the
   implied-versus-realised spread are all untested and untestable with what is on disk.
5. **Signed order flow.** The M1 panels carry no volume or bid-ask direction, so any flow-imbalance
   mechanism is untested and blocked. Sub-hourly horizons are also dead on cost independently.

**Three re-tests, which are not new mechanisms but are not nothing:** the cable `prior_R` gate on a
valid series (1.3 item 1), the ORB V1 exit through a corrected engine (1.3 item 2), and the VWAP
deviation family built properly (1.3 item 3).

**Apparent gaps that are only variations.** None of these is untested, and naming them as gaps would
be wrong:

- Any opening-range width, exit hour, session or instrument. 126 cells then 333 cells then the mirror
  on 21 crosses.
- Any lookback, stop multiple or exit on the daily fade. 24 cells, three exits, six pairs.
- Any gate cut. 0.9074 against 1.0 was run as its own pre-registered test (T530, before withdrawal).
- Any RSI(2) parameter. The rule was carried unchanged back to 1971 (T539).
- Any risk level between 0.50 and 1.75 percent. The 0.05 steps are inside their own intervals and not
  monotone (T618).
- Any weight between the three arms. T627 tested delivered, yen-heavy and equal weight.
- Any exit on the same entry. T409-T418 and T490 tested partial, trail and time exit.
- Any index, gold or oil version of the opening range. T503-T519.
- A second instrument on the same signal. T526, T647, T649, T712, T726.

## 1.5 Record gaps

Thirty-one preregistered rows carry no recorded outcome, on the row or elsewhere in the ledger:
T001-T016 (Turtle 20/10 and 55/20), T050-T052 (four-hour session blocks), T061-T066 (month-end hedge
flow, volatility scaling), T068, T073, T075-T078 (carry and cross-sectional sub-panels). For the carry
and cross-sectional families the verdict is on a later row (T079, T080, T128-T133). For the Turtle,
session-block and volatility-scaling families there is no outcome anywhere. The sweep's conclusion in
METHOD_NOTES implies they died, but an implication is not a row. Three families are effectively
unclosed, and that should be fixed before the ledger is archived, because a future reader cannot tell
"died" from "never ran".

Two smaller gaps: T701's note is empty and the cost table it describes is not in the row; and T728
records that a continuation mirror of the displacement trigger was never tested and needs its own
pre-registration.

---

# Part 2. Three candidate mechanisms

Each is stated with the mechanism, why it should exist, why it might survive cost, the instruments and
timeframes, the ledger evidence for and against, how it differs from everything tested, and what would
make an apparent edge an artifact. All three are [hypothesis].

## 2.1 A. Cross-market transmission: index and energy moves into spot FX, one session later

**The mechanism.** Index and energy futures trade nearly continuously and absorb macro news into price
faster than spot FX does. Spot FX is fragmented across venues, and the marginal price-setter at any
moment is a dealer managing inventory rather than an information trader. A large index or oil move on
day t therefore contains information about the dollar and risk state that is only partly in the day-t
FX close, and the residual transmits into the FX price on day t+1.

**Why it should exist.** Two frictions, both structural. Segmentation: the desk that arbitrages it needs
cross-asset infrastructure and pays two spreads, and the FX-only participant never sees the index
signal. Inventory: the dealer who absorbs the flow at the London fix is being paid to carry overnight
risk in the direction of the cross-asset news, and that compensation is the edge.

**Why it might survive cost.** It is a daily-horizon trade. The round turn is 0.38 to 0.83bp on the
index side and 0.52 to 0.72bp on FX, against session moves of 30 to 80bp, so cost is 1 to 4 percent of
the move. This is the decisive difference from every intraday family in the record, where cost ate the
whole edge: at one hour the EURUSD fade shows gross +0.0146R against 0.0518R of cost, at daily gross
+0.0456R against 0.0083R (T724). The same effect is worth nothing at one bar size and a lot at another.

**Instruments and timeframes.** Signal: SPX500 and NDX100, from the local M1 store beginning 2010-11-14
(the panel already used in T503-T505), with WTIUSD as a secondary signal for the commodity currencies
on its shorter 14-year window. Expression: EURUSD, USDJPY, AUDUSD, USDCHF. Daily bars, one fixed entry
hour, one-session hold.

**Evidence in the ledger for it.** Nothing tests it directly. Three things support it as a candidate.
First, FX pairs are nearly independent of each other (mean pairwise correlation 0.05, T713), so a
cross-asset leg would be close to independent of the banked book, which is the property the record says
a new leg must have: T419 puts the requirement at a daily Sharpe near 3.0 at correlation below 0.3 to
move an 11.6 percent pass rate into the high teens. Second, the only cells in the whole audit with a
positive median are daily-horizon cells (T646), which is where this mechanism lives. Third, T646 also
shows the banked book's return sits on 41 days out of 2,508, so anything that fires on a different kind
of day is worth more than its own edge suggests.

**Evidence against it.** T542: the index overnight effect is real and is a subset of the equity risk
premium; the market-neutral version nets +2.25bp before two round turns of 2.3bp, which is negative.
That is the shape a false positive takes here. T548: intraday momentum inside six indices is dead, 0 of
108 cells. T722: cross-sectional FX signals that are positive held out and negative in training, which
is the record's dominant failure mode and the one this design is most exposed to.

**How it differs from everything tested.** No row computes a signal from a market other than the one
being traded. T548 is within-index. T722 is within-FX. T713 measures correlation and stops. T526
conditions on an FX-internal volatility state. This is the first mechanism in the record whose
information source is external to the traded instrument.

**What would make it an artifact.** Five things, all of which this record has already been bitten by:
a clock defect (six separate ones: T606, T609, T639, T691, T730, and the DST rebuild in T483-T486 that
moved a cell from +0.0222R to +0.1110R); a lag that is really a liquidity premium for trading in a thin
hour, which would show up as an effect that only works at one specific entry hour; an overlap between
the index session and the FX window that makes the lag zero; the FX pair's own drift, which has to be
benchmarked on the same days (METHOD_NOTES 9); and a "frozen" sign that was actually fitted on a
five-year training window.

## 2.2 B. Retail crowding: fading clustered retail positions into their stops

**The mechanism.** Retail FX flow is trend-following, leverage-constrained and stop-clustered. When a
large majority of retail accounts sit one side with stops at an obvious level, the marginal liquidity
provider holds the other side and is paid for it, and the path of least resistance runs through the
stops.

**Why it should exist.** The retail population is price-insensitive and slow to update. The broker's
book is the natural counterparty, and the compensation for standing in front of a one-sided crowd is
the reason the crowd gets filled at all.

**Why it might survive cost.** Daily to multi-day horizon, so the same cost argument as A applies.

**Instruments and timeframes.** The six cheapest pairs, daily.

**Evidence in the ledger for it.** None directly. The nearest rows are the institutional positioning
tests, which are dead in both directions across three populations and three lags (T081-T098).

**Evidence against it, and it is serious.** T613 tested the mechanical core of this mechanism, a poke
through a round level that closes back inside, and 0 of 6 cells were positive at the 5-pip band. The one
cell positive in both halves, GBPUSD at the 10-pip band, trades 1.2 times per 60 days. If stop clusters
were exploitable at retail cost, that is where it should have shown.

**How it differs from everything tested.** Different population from CFTC. The mechanism is crowd
positioning rather than price pattern.

**The blocker, and it is decisive for this cycle.** There is no archivable, point-in-time history of
retail positioning available to this project. A broker's public sentiment page is a self-selected
sample, it is not distributed as a historical series, and accounts that blow up leave the sample. The
only honest routes are to buy a series or to record one forward for twelve months. Neither fits a
research cycle that has to produce an answer before the account deadline.

## 2.3 C. Scheduled-event windows on a full high-impact calendar

**The mechanism.** Scheduled releases concentrate information and inventory risk into a known minute.
Dealers cut size and skew quotes into the print, and the post-print repricing is incomplete because the
marginal liquidity provider is absorbing rather than pricing.

**Why it should exist.** Nobody can hedge event risk without paying for it. The compensation for holding
inventory through the print is a predictable drift into and out of the window.

**Why it might survive cost.** One or two trades per event at a known time, in a liquid instrument, with
the move measured in tens of basis points.

**Instruments and timeframes.** EURUSD, USDJPY and GBPUSD around FOMC, CPI, NFP, ECB and BoE. Hourly
bars.

**Evidence in the ledger.** Untested, for a data reason: T137 was blocked because no FOMC calendar
existed in the bundle. That is a gap, not a result.

**Evidence against it.** Two calendar families in this record have already died: turn of month (T524)
and weekday (T520), the second with every weekday inside 1bp of zero gross. Calendar effects in this
record have a habit of being either absent or a proxy for something else.

**How it differs from everything tested.** No row uses a release timestamp as a conditioning variable.

**Two problems that put it third.** Frequency: roughly 45 US, euro-area and UK high-impact events a
year is 7 to 8 per 60 days, half the 15 gate, so it needs a wide multi-currency calendar to be even
admissible. Data: the surprise needs a consensus forecast series, which is not in the bundle and is not
free. Without consensus you can only test the unconditional window, which is mostly a volatility effect
and not a directional edge, and a volatility effect does not pay a directional trade.

## 2.4 What is not on the list, and why

Options-implied state and signed order flow are excluded because the data does not exist on disk and
cannot be obtained inside this cycle. Sub-hourly anything is excluded because cost already killed it in
nine separate families. Any new parameter set on an existing family is excluded because Part 1.4 shows
those are variations. A fourth leg built from the existing families is excluded because T713 and T726
show the extra instruments add variance and almost no mean.

---

# Part 3. Ranking

Scored 1 to 5 on the five criteria. Higher is better. Not scored on backtest returns, because no
candidate has one.

| Criterion | A. Cross-market transmission | B. Retail crowding | C. Event windows |
| --- | --- | --- | --- |
| 1. Plausibility of a persistent inefficiency | 3 | 4 | 2 |
| 2. Net expectancy after realistic cost | 3 | 3 | 2 |
| 3. Frequency sufficient for a 60-day challenge | 4 | 4 | 2 |
| 4. Drawdown compatibility with the firm's rules | 3 | 2 | 3 |
| 5. Validatable without extensive parameter searching | 4 | 2 | 2 |
| **Total** | **17** | **15** | **11** |

**Why A leads on 1 and 2.** The inefficiency is structural rather than behavioural: it exists because
of segmentation and inventory cost, which do not decay when a paper is published, and because the
arbitrage requires two markets and two spreads. On cost, the daily horizon is the only place in this
record where a gross edge has ever exceeded its round turn by a wide margin (T724: 0.0456R gross against
0.0083R cost at daily, inverted at one hour).

**Why B scores higher on 1 but lower on 5.** The behavioural story is stronger and older than the
segmentation story, but the validation is blocked on data, and the nearest mechanical proxy in the
record (T613) failed. A mechanism that cannot be tested this cycle cannot be ranked first.

**Why C is last.** It fails the frequency gate on the majors by a factor of two, needs a consensus
series that does not exist in the bundle, and two calendar families have already died in this record.

**Why A does not score higher on 1.** Because of T542. The index-linked overnight effect is real and is
a subset of the equity premium. The prior for "index information transmits to FX" must be tempered by
the fact that the last index-linked effect this project tested was beta in disguise.

**On criterion 4, A and C are marked 3 and B 2.** A daily-horizon book with a 2 ATR stop has a
drawdown per trade comparable to the banked fade leg, whose own maximum was -15.1R against the
three-arm book's -30.5R (T643). B fades a trend, so its left tail is the one shape the record shows is
fatal: the three-arm book's tail is already 184 percent of its return (T699), and adding a second
left-tail book does not diversify it.

---

# Part 4. Recommendation

**One research cycle on cross-market transmission, specified as follows, with nothing run until the
direction is approved.**

## 4.1 The hypothesis, stated so it can fail

**H1.** A move in a deep, fast market on day t predicts the sign of a defined FX pair's return on day
t+1, in the direction given by a risk-transmission map declared before the run, and the prediction is
not explained by the pair's own recent return, by the pair's drift over the same days, or by the
volatility state.

**H0.** The day-t+1 mean return in that declared direction is zero or negative, or is positive but not
distinguishable from zero at the programme's bar.

**The sign map, declared in advance, with no fitting.** Risk-on means the index rose by at least 1.5
of its own trailing 20-day standard deviations. The declared response is long AUDUSD, long EURUSD,
long USDJPY, short USDCHF. Risk-off is the mirror. Those four signs come from the standard
risk-on/risk-off taxonomy and are fixed before the data is touched. If the effect exists only under a
sign map fitted on training, H1 fails. That is deliberate: a fitted sign is the first step back into
parameter search.

**One cell per pair-signal combination, eight cells in total.** Two signals (SPX500, NDX100), four
pairs, one threshold, one entry hour, one hold. No grid.

## 4.2 Dataset, named

- **Signals:** `m1_NSXUSD_utc.npz` and the SPX500 M1 panel in the local store, 2010-11-14 to
  2025-12-31. These are the panels T503-T505 already used, so their clock handling is known.
- **Expression:** EURUSD, USDJPY, AUDUSD, USDCHF M1, 2005-2025, with 2023 patched from the FXCM pull
  described in T648. The patch is required: the unpatched 2023 archive leaves 142 sessions against 258
  in every other year (METHOD_NOTES 17).
- **Split:** the index signals begin in 2010-11, so training is 2010-11 to 2015-12 and the untouched
  holdout is 2016-01 to 2025-12. Five years of training is too little to select anything, and that is
  a feature of this design rather than a defect: it forces the no-fitting version. The cost of the
  shorter panel must be stated on every row.
- **Cost:** the measured spread at the actual fill hour on both legs, plus $5 a lot round turn
  commission. The hourly table exists (T638, T682). No proxy, no flat cost.

## 4.3 Method

1. **Pre-registration first**, in a file written before any cell runs: the eight cells, the 1.5
   threshold, the entry hour, the one-session hold, the 2 ATR20 stop, the cost basis, the split, the
   bar, and the rejection criteria in 4.5 verbatim.
2. **One pass over eight cells**, no re-parameterisation. A second threshold or a second entry hour is
   a second test with its own count, not a ladder.
3. **Primary statistic: the pooled panel mean with clustered standard errors** by pair-month, which is
   the machinery already built for T731 and T733. One-sided t at or above 4.3 in the predicted
   direction. The eight cells are not eight independent pieces of evidence and are not counted as such:
   they share the signal day and the dollar leg, so the pooled clustered test is the only honest one.
4. **Reported whether or not they pass:** per-pair sign, both halves of the holdout, the median net R,
   the mean with the best 1 percent of trades removed, the same-session buy-and-hold benchmark in R
   units, the shuffled-signal control (relabel the signal dates, rescan the identical eight cells, and
   place the real result against the distribution), and the daily correlation of the new series with
   each banked leg.
5. **Cost per R printed per cell before any edge is read.** The screen is cost divided by median risk
   at or below 0.10R.

## 4.4 Sample size, stated in advance

The bar and the frequency are in tension, and this is the arithmetic that governs the design. A
one-sided t of 4.3 needs n = (4.3 / (mean per trade / standard deviation per trade)) squared. At the
edge ratio this programme actually measures, the count required is large:

| Per-trade edge ratio (mean / sd) | Observations needed for t 4.3 | Years at 13 trades per 60 days |
| --- | --- | --- |
| 0.08 | 2,889 | 52 |
| 0.10 | 1,849 | 33 |
| 0.136 (the EURUSD fade leg, T726) | 1,000 | 18 |
| 0.15 | 822 | 15 |
| 0.20 | 462 | 8 |
| 0.25 | 296 | 5 |

**The requirement for this cycle, fixed now:** at least 2,000 pooled trade observations on the holdout.
At that count the test clears 4.3 at a per-trade edge ratio of 0.096. The design is expected to produce
about 2,700 over the ten-year holdout at roughly one signal a day across eight cells. **If the
pre-registered cells produce fewer than 1,500 observations, the test is not run and the hypothesis is
reported as untestable on the available data.** It is not rescued by loosening the threshold, which
would be a parameter search wearing a data problem as a coat.

The reason this matters more than it looks: at the fade's own edge ratio, clearing 4.3 on a single
instrument needs 1,000 trades, which is 18 years of that instrument at 13 per 60 days. That is why
every single-instrument family in this record has either failed the bar or failed the held-out window.
A panel is not a convenience here. It is the only shape in which the programme's own bar is reachable
inside a decade.

## 4.5 Rejection criteria, all fixed before the run

Reject on any one of these. Promotion requires all six.

- **R1.** Pooled one-sided t below 4.3 in the predicted direction.
- **R2.** The wrong sign in either half of the holdout, or a training sign that reverses out of sample.
- **R3.** Gross edge per trade below twice the round turn. This is the absolute test from T728: if the
  gross edge in pips is not larger than the cost in pips, no definition of R rescues the row.
- **R4.** Median net R not positive, or the mean with the best 1 percent of trades removed not positive.
- **R5.** The real result below the 95th percentile of the shuffled-signal distribution.
- **R6.** Daily correlation with the banked legs at or above 0.3, which rejects it as an addition
  whatever its edge, because the record already knows what a correlated second leg is worth: 4.9
  percent of the theoretical diversification benefit (T625).

## 4.6 Why it could fail

Five ways, in the order I expect them.

1. **The transmission is arbitraged inside the hour.** Then a daily lag sees nothing, and the measured
   gross edge is a fraction of the round turn. This is the most likely outcome and it would be a clean,
   publishable negative.
2. **It is beta in disguise.** The FX pair's response to the index is its unconditional response to the
   dollar, which is exactly the T542 failure. The buy-and-hold benchmark in R units on the same days is
   the test that catches it, and it has to be in the same row rather than in a footnote.
3. **The lag is zero.** The index cash close and the FX fill hour overlap, so the "next session" is
   contemporaneous and the result is a same-bar correlation dressed as prediction. Fixed by declaring
   the entry hour in advance and testing the effect at that hour minus two and plus two, with the
   effect required to survive the shift.
4. **It is a 2010-2015 phenomenon.** The record's dominant failure mode. R2 catches it.
5. **It is a volatility signal.** The z-score threshold fires more often in high-volatility states, so
   the result could be a volatility filter that works for reasons unrelated to transmission. The
   control is a matched-volatility random-entry benchmark: same days, same vol bucket, random sign.

## 4.7 What would make a positive result an artifact

The clock. This record has produced six separate clock defects and one of them moved a cell from
+0.0222R to +0.1110R (T484). The second is the training window: five years is short enough that any
"frozen" parameter is a fitted one, so the design must have no parameters to fit. The third is
survivorship in the pair set: the four pairs are the liquid ones, chosen for cost reasons, and that
choice has to be declared as a cost decision rather than an edge decision.

---

# Part 5. The $5,000 account

## 5.1 The terms, from the firm's own pages

[external] Read today at help.fundingpips.com, 2 Step Standard: Phase 1 target 8 percent, Phase 2
target 5 percent, both off the phase's own starting balance; maximum loss 10 percent of the starting
account size, static, including floating losses from open trades; daily loss limit 3 or 5 percent of
the higher of the day's opening balance or equity, reset at 00:00 platform time; minimum 3 trading
days per phase, waived when the 3 percent daily option is selected; no time limit; account breached
after 30 days without a completed trade; FX leverage 1:100; commission $5 a lot on forex and metals;
20-lot cap per trade. A 10 percent Phase 1 target was withdrawn on 24 July 2026, so 8 percent is
current.

At $5,000 that is $400 then $250, against a static floor at $4,500. The fee is $39 on the 5 percent
daily variant and $32 on the 3 percent variant (PropRules, checked 30 November 2026), and $32 is the
figure the record already uses (T573).

One item to confirm before sizing above 1 percent: the firm's trading-objectives page carries a
responsible-trading guideline of 1 percent per trade idea. It did not appear on the 2 Step Standard page
I read, so I cannot say it attaches to this model. The record's high-risk cells at 1.25 and 1.50 percent
sit above it either way, and the operating point in Part 5.3 is below it, so this does not change the
recommendation. It does need confirming before anyone trades 1.25 percent on a funded account.

## 5.2 Minimum lot granularity, and whether the R unit still works

The step is 0.01 lots, one micro lot, which on EURUSD is 1,000 units and $0.10 a pip. Risk per trade is
the account times the risk fraction, so at $5,000 the R unit is $10 at 0.20 percent, $20 at 0.40 percent
and $50 at 1.00 percent. The position that delivers it is quantised:

| Risk | Dollars | Stop | Ideal lots | Tradeable lots | Actual risk | Error |
| --- | --- | --- | --- | --- | --- | --- |
| 0.20% | $10 | 20bp | 0.050 | 0.05 | $10.00 | 0% |
| 0.20% | $10 | 30bp | 0.033 | 0.03 | $9.00 | -10% |
| 0.20% | $10 | 60bp | 0.017 | 0.02 | $12.00 | +20% |
| 0.40% | $20 | 20bp | 0.100 | 0.10 | $20.00 | 0% |
| 0.40% | $20 | 30bp | 0.067 | 0.07 | $21.00 | +5% |
| 0.40% | $20 | 45bp | 0.044 | 0.04 | $18.00 | -10% |
| 0.40% | $20 | 60bp | 0.033 | 0.03 | $18.00 | -10% |
| 1.00% | $50 | 20bp | 0.250 | 0.25 | $50.00 | 0% |
| 1.00% | $50 | 30bp | 0.167 | 0.17 | $51.00 | +2% |
| 1.00% | $50 | 60bp | 0.083 | 0.08 | $48.00 | -4% |

**The R unit works at 0.40 percent and above, with a quantisation of 5 to 10 percent on wide stops. It
breaks down below 0.20 percent**, where a 60-pip stop rounds to a position 20 percent larger than
intended. The uncomfortable part is that the record's survivable operating point, 0.40 to 0.50 percent
(T742: 63.4 percent reach at 0.50 with a 793-day median), sits exactly where the quantisation is worst.
The consequence is not that the edge changes. It is that the realised risk per trade drifts by up to 10
percent from the model, which moves the floor and daily-rule margins by the same amount at the edge.
Any validation run at 5,000 must therefore be repeated in whole micro lots and the sign of the result
shown to survive the rounding.

The rest of the account arithmetic is unchanged by size. Commission of $5 a lot round turn is 1.7
percent of the risk on a 30-pip stop, which is 0.017R, matching the 0.6bp commission charge the record
already applies to a 30 to 36bp stop. A 0.07-lot position is 7,000 units, about $7,600 notional, which
is 1.5 times the account and well inside 1:100. The 20-lot cap is irrelevant at this size. Every rule in
the challenge is expressed as a percentage of the starting balance, so the pass probability is the same
at $5,000 as at $100,000 except through the quantisation above.

## 5.3 Whether a 60-day pass is reachable

The record answers this three ways and all three agree.

**The requirement.** A 60-day pass at a drawdown the account survives needs a return-to-drawdown of
about 0.8, which is a Calmar of 3.36 or a net Sharpe of 2.70 at this book's realised tail profile
(T720). The best the project has measured is 0.074 on the two-leg EURUSD book and 0.078 on the
three-leg, against 0.8. The required product is 6.96 and the combined book delivers 0.14. The best
single cell ever measured reached 0.44 and failed the gate held out.

**The frontier.** Holding the book fixed and moving one axis at a time, a 50 percent pass rate inside 60
days needs +0.40R a trade at 0.80 percent risk, +0.28R at 1.25 percent, or 107 trades per 60 days at the
book's actual edge. The book has +0.0840R held out and 14.3 trades. The gap is 3.3 times on edge or 7
times on count (T624). A risk sweep returns zero passes from 122 attempts at 0.50 to 1.20 percent, and
the passes that appear at 1.80 percent and above are bought with floor failures, not with edge.

**The one route that does reach the number, and why it is not an edge.** The three-arm book does pass
30.6 to 34.3 percent of attempts inside 60 days at 1.00 to 1.25 percent risk (T626). It gets there with
a median trade of -0.187R, a top 1 percent of trades carrying 184 percent of the return, and a 36 to 46
percent daily-rule failure share at 1.25 percent (T699, T626). Lift it to 45 to 50 percent with a 2.5
percent loss cap and the gain is rule arbitrage: of the 23.3 points at 1.25 percent, 20.8 is the
driftless null rising because the cap removes the daily limit from the game (T676, T680). A pass bought
that way is a single draw from a distribution with a negative median.

**The finding.** A 60-day pass is not reachable on an edge that clears this programme's own bar. It is
reachable as a gamble, at roughly a 30 percent hit rate for a negative-median book whose return is one
percent of its trades. At $5,000 that gamble costs $32 an attempt and has the same odds as at $100,000.
Nothing in the account size changes this, and no parameter change inside the families already tested
closes a 3.3-times gap on edge or a 7-times gap on count.

That is a statement about the evidence, not about the target. The bar stays where it is.

## 5.4 What the account size changes for the research

Two things only. The validation must report in R and then again in whole micro lots, to show the
quantisation does not flip the sign. And the operating point for any future candidate is 1.00 percent or
below, because above it the 3 percent daily rule, not the edge, decides the outcome (T696: the rule eats
84 to 86 percent of attempts at 1.50 percent on the uncapped path).

---

# Part 6. Limits of this document

- **The two-leg intraday book has no out-of-sample evidence** (T749). Everything in Part 5 about its
  pass rates is inside 2016-2025, which is the window it was built on. That is the largest single
  weakness in the record and it does not improve with re-reading.
- **Three families are unclosed** (Part 1.5). If the Turtle, session-block or volatility-scaling rows
  were in fact run and died, the record does not say so, and I have not treated them as dead.
- **The `prior_R` gate is unknown, not dead.** If the re-test in 1.3 item 1 comes back positive on a
  valid point-in-time series at a return-to-drawdown above 10, it outranks every candidate in Part 2,
  because it is a filter on a book that already exists rather than a new family. I would put that
  re-test ahead of this research cycle on cost alone: it is one series, one cut, and the four checks
  already exist.
- **No number in this document is a forecast.** The three mechanisms in Part 2 are hypotheses with a
  stated prior and no evidence. Nothing here says any of them is profitable, and none of them has been
  run.
- **The fee and rule figures are dated.** The firm changed its prices in October 2026 and withdrew the
  10 percent Phase 1 target in July 2026. Re-read the pages before buying.
