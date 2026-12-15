# The new universe: 13 hypotheses, and why not 150

Prepared 10 December 2026, Cairo. Stage two of the discovery programme.

**Sources.** `trial_ledger.csv` (763 rows plus T764), `METHOD_NOTES.md`, the reconciliation in the
first document, and the data spans recorded at T546, T547 and T727. Nothing was run. No parameter was
tuned, because there is nothing yet to tune.

---

## 1. The count, stated plainly

His Phase 3 asks for a register of at least 150 hypotheses. His Phase 3 also says a parameter
variation is not a new economic hypothesis and that cosmetic changes must not be counted as
independent discoveries. The reconciliation leaves 21 untested items that are new mechanisms rather
than the same mechanism on another instrument, and those 21 collapse into six mechanisms. Specified
without parameter grids, they are **13 testable hypotheses, one data-blocked hypothesis, and three
re-tests**.

I am not going to inflate that to 150. Doing so would mean either listing parameter variations of
families that are already dead, which his rules forbid, or listing instrument transfers that the
record shows do not work (T649, T701, T712, T722). A register of 150 entries built that way would
also destroy the multiplicity count it is meant to fix, because every entry would enter the family
that sets the bar.

What the register can carry to 150 honestly is this: 13 new cells, 3 re-tests, 5 unclosed families
closed out, and 764 historical rows imported with their cell counts. That is 785 rows and about
6,670 cells, and every one of them has a terminal state. That is worth more than 150 hypotheses
nobody will ever finish.

---

## 2. The six mechanisms, and what each has to clear

**N1. Cross-market transmission.** An external market's move on day t informs the traded instrument
on day t+1. Mechanism: index and energy futures absorb macro news faster than fragmented spot FX,
and the dealer absorbing the flow at the fix is paid to carry overnight risk in the direction of that
news. Why it might survive cost: it is the only daily-horizon family left, and the record shows cost
is what decides the horizon (T724: gross 0.0456R against 0.0083R cost at daily, inverted at one hour).
Evidence against: T542, where the last index-linked effect this project tested turned out to be beta
in disguise; T548, intraday momentum inside six indices, 0 of 108 cells.

**N2. Volatility state transitions.** A compression state predicts an expansion, and the expansion
has a direction. Mechanism: volatility is persistent and option writers are paid to supply it, so the
transition is where the premium is realised. Why it might survive cost: a breakout from a compressed
range has a wide stop in R terms, which is the one geometry the record shows keeps cost below 10
percent of R (T517 got the round turn from 0.26R to 0.11R, and then lost the edge, so the mechanism
has to be different from a plain breakout). Evidence against: T517 is exactly that failure.

**N3. Trend exhaustion and path shape.** The rate of change of a trend, not its level, predicts its
end. Mechanism: underreaction then overreaction, with the overreaction concentrated at the end.
Evidence against: T704, where a two-session move above 2 ATR continued over the next three to six
days on all six instruments in both halves. Any exhaustion hypothesis has to be shown to be a
different mechanism from that finding, not a sign flip of it.

**N4. Serial dependence structure.** The pair's own autocorrelation, not its past return, decides
whether to follow or fade. Mechanism: microstructure noise dominates at short horizons and creates
negative first-order dependence that decays; the transition is tradeable. Evidence against: T722 and
T522 are both conditional momentum and both dead, and this family is one step from being a re-test
of them.

**N5. Multi-timeframe direction with entry timing.** The higher timeframe sets direction, the lower
one times entry. T723 states that no row tests this form. Evidence against: T725, the nearest form,
dies as a stop-out machine with a median trade of -1R, and T724 shows the gross edge is flat across
bar sizes.

**N6. Scheduled-event windows.** Information concentrates in a known minute and the repricing is
incomplete. Data-blocked: T137 was blocked for want of a calendar and no consensus forecast series
exists on disk. I am listing it so the register carries the blocker rather than the impression that
it was considered and dropped.

---

## 3. Hypothesis specifications

Field order follows his Phase 3 list exactly. Where a field is provisional I say so.

### Family N1. Cross-market transmission

**N101. Equity differential to EURUSD, uncovered equity parity sign.**
- Family: N1 cross-market transmission. Instrument: EURUSD.
- Rationale: uncovered equity parity. Higher domestic equity returns are associated with domestic
  currency depreciation when FX risk is incompletely hedged (Hau and Rey 2006; Chen and Hsu 2019
  document daily-horizon predictability in this direction).
- Signal: `d_t` = daily log return of SPX500 minus daily log return of GER40, divided by its trailing
  20-day standard deviation, computed on the US cash close. Sign declared before the run: positive
  `d_t` means US equity outperformance, which predicts EURUSD up on day t+1.
- Entry: market at 08:00 London on day t+1. Exit: 08:00 London the following day, one session, no
  target. Stop: 2 x ATR20 daily at entry, checked on the server bar.
- Sizing: fixed 1R, R = 0.5 x ATR20 daily at entry. Position = R in price terms.
- Timeframe and holding: daily signal, one-session hold, about 250 observations a year.
- Data: SPX500 and GER40 daily closes (panel exists, T549 used both), EURUSD M1 from 2005 with the
  2023 patch at T648.
- Cost: measured FXCM spread at the 08:00 London fill plus 0.6 pip commission (T638, T682), and the
  index leg costs nothing because the index is a signal, not a position.
- Training 2005-01-01 to 2012-12-31. Validation 2013-01-01 to 2015-12-31. Final test: reserved,
  unassigned until he rules on the 2016-2025 window.
- Pass: pooled one-sided t at least the bar in force, in the declared direction, plus all six
  rejection criteria in section 5.

**N102. Equity differential to AUDUSD.**
- As N101 with instrument AUDUSD and the same signal. Declared weakness: there is no ASX200 series on
  disk, so the differential is the SPX500 return alone against a zero benchmark. That is a weaker
  construction than N101 and it is recorded as such rather than presented as equivalent.
- Data, cost, windows and pass criteria as N101.

**N103. Risk-appetite sign to USDJPY, declared as a competing hypothesis.**
- Same signal as N101, opposite sign for the funding currency: US equity outperformance predicts
  USDJPY up, because it is a risk-on signal and the yen is the funding leg. This is not a fitted
  sign. It is the second of two published sign predictions, and the literature does not settle which
  applies to the yen, so both are pre-registered as separate cells with the count incremented for
  each.
- Everything else as N101.

**N104. Oil to USDCAD.**
- Rationale: Canada's terms of trade. WTI daily return, z-scored over 20 days; positive predicts
  USDCAD down (CAD strength) on day t+1.
- Instrument USDCAD. WTIUSD panel exists (T549 used it, 14-year span). Everything else as N101, with
  the WTI span as the binding constraint on the training window: training 2012-01-01 to 2015-12-31,
  which is short, and the short panel is recorded on the row rather than hidden.

**N105. Gold to AUDUSD.**
- Rationale: Australia is a gold exporter and AUD is the classic commodity-currency expression.
  XAUUSD daily return z-scored over 20 days; positive predicts AUDUSD up.
- As N101 on windows and costs. Gold's own row history is dead as a traded instrument (T150, T511),
  which is not evidence about it as a signal, and the distinction matters.

### Family N2. Volatility state transitions

**N201. Compression then expansion, FX.**
- Instrument: EURUSD, GBPUSD, USDJPY, one cell each, no pooling.
- Signal: the 20-day high-low range percentile, computed on the prior 20 sessions, in the bottom
  quintile for at least five consecutive sessions. Entry: first 60-minute close beyond the 5-day
  range in either direction. Exit: 5 sessions or 2R, whichever first. Stop: 2 x ATR20 daily.
- Rationale: volatility clustering, and the option premium paid to those who supply it.
- Data and cost as N101, on M1 bars.
- Windows as N101. Pass criteria as section 5, with the additional requirement that the cell must
  beat a matched-volatility random-entry benchmark: same compressed days, random direction.

**N202. Compression then expansion, NAS100.**
- Same rule on a 60-minute range with a 5-day compression window, entry on the first 60-minute close
  beyond the range, stop 2 x ATR20 on the 60-minute bar.
- Data: NSXUSD M1 from 2010-11-14 (T503 used it). Cost: 1 index point modelled, and T545's warning
  applies: the modelled cost is an upper bound on index rows, so a failure here is a failure by more
  than the printed number.

**N203. Compression then expansion, gold.**
- Same rule on XAUUSD, 2009-03-15 onward (the gold panel's own start, T511). Cost 0.2883 per oz
  modelled, which T545 also flags as an upper bound.

### Family N3. Trend exhaustion and path shape

**N301. Deceleration fade.**
- Instrument: EURUSD, USDJPY. Signal: five consecutive higher closes where the last two daily ranges
  are each less than 60 percent of the first, fade at the next open, exit after 5 sessions, stop 2
  ATR20. Rationale: overreaction concentrated at the end of a move.
- Required distinctness check: the cell must be shown to be a different mechanism from T704's
  continuation finding, by running T704's own trigger on the same window and reporting both.

**N302. Acceleration continuation.**
- Instrument: NDX100. Signal: second difference of the daily close positive and above its own 90th
  percentile over 250 days, enter next open in the direction of the move, exit after 3 sessions,
  stop 2 ATR20. Same distinctness check against T704.

### Family N4. Serial dependence structure

**N401. Variance ratio deviation.**
- Instrument: the twelve costed pairs, pooled, one cell.
- Signal: monthly estimate of VR(5) = Var(5-day return) / (5 x Var(1-day return)). Trade in the
  direction of mean reversion when VR is below 1 by more than its own sampling band, in the direction
  of continuation when above. Rebalance monthly.
- Rationale: microstructure noise at short horizons, and the decay of that noise.
- Declared risk: this is one step from T522 and T722, both dead. It is included because the
  conditioning variable is the pair's own dependence structure rather than its past return, and it is
  ranked last.

**N402. First-order autocorrelation regime.**
- Instrument: the six majors, pooled.
- Signal: 60-day rolling first-order autocorrelation of daily returns; long when it turns positive,
  short when it turns negative, rebalance weekly, stop 2 ATR20, exit on the sign change.

### Family N5. Multi-timeframe direction with entry timing

**N501. Daily direction, hourly entry.**
- Instrument: EURUSD, GBPUSD, USDJPY, AUDUSD.
- Signal: daily close above the 50-day mean sets long, below sets short. Entry: first 60-minute close
  back to the 20-period 60-minute mean after the direction is set. Exit: daily close on the day the
  daily direction flips, or stop at 1.5 ATR60. No target.
- Rationale: the form T723 records as untested.
- Data and cost as N101. Declared risk: T725's failure was a chase into a stop, and this design is
  specifically a pullback entry rather than a chase, which is the whole point of testing it.

### Family N6. Scheduled-event windows (data-blocked)

**N601. FOMC, CPI and NFP windows, unconditional and surprise-conditioned.**
- Blocked, not dropped. Blocking reason: no event calendar and no consensus forecast series on disk
  (T137). What would unblock it: a dated high-impact calendar with consensus and actual, for the
  window under test, from a source that can be cited. The unconditional version is testable with a
  calendar alone, and the literature says the unconditional version is where the effect is not
  (post-FOMC returns reverse; see the literature document). I would not spend the calendar on the
  unconditional version alone.

---

## 4. Re-tests, which are not new hypotheses and must not be counted as such

| ID | What | Rows | Why |
|---|---|---|---|
| R901 | Opening-range V1 partial exit, corrected engine | T489, T506 | The engine credited targets after the stop was hit, on 4.0 percent of rows |
| R902 | VWAP deviation, built to its own specification | T614, T615 | Hard-coded threshold meant all four k cells selected identical trades |
| R903 | The five unclosed families closed out | T001-T016, T041-T052, T061-T064, T065-T066, T067-T070 | No outcome recorded anywhere, so the record cannot tell died from never ran |

R901 and R902 are re-tests of existing verdicts, so they belong to the same multiplicity family as
the original tests and do not add new hypotheses. R903 adds no new cells, only terminal states.

---

## 5. Pass and fail, fixed before anything runs

Promotion requires all six. Rejection on any one.

1. **R1.** Pooled one-sided t at or above the bar in force, in the direction declared before the run.
2. **R2.** The declared sign holds in both halves of the validation window, and the training sign does
   not reverse out of sample. T722 is the reason this is separate from R1.
3. **R3.** Gross edge in pips is larger than the round turn in pips. This is the absolute test from
   T728: below it, no definition of R rescues the cell.
4. **R4.** Median net R positive, and the mean with the best 1 percent of trades removed still
   positive. The median is only valid for time exits (T708, T711), so any target-exit cell is judged
   on the mean against zero and the win rate against target over target plus stop.
5. **R5.** The real result above the 95th percentile of its own shuffled-signal distribution, and
   above the zero-mean null. A date permutation is not an edge test (T655).
6. **R6.** Daily correlation with the banked legs below 0.3. Above that it is not an addition, because
   the record already knows what a correlated second leg is worth: 4.9 percent of the theoretical
   diversification benefit at 0.3 (T625).

Cost per R is printed per cell before any edge is read, and a cell above 0.10R cost per R is rejected
without being read. That gate has already done real work in this record (T614 failed it before any
edge was looked at).

---

## 6. Power, stated before the run

The bar is one-sided and it is set by the count. At 4.3, a cell needs n = (4.3 / (mean per trade /
standard deviation per trade)) squared observations:

| Edge ratio | Observations needed | Years at 13 trades per 60 days |
|---|---|---|
| 0.08 | 2,889 | 52 |
| 0.10 | 1,849 | 33 |
| 0.15 | 822 | 15 |
| 0.20 | 462 | 8 |

N101 to N105 produce about 250 observations a year each, so a ten-year window gives about 2,500, which
clears 4.3 at an edge ratio of 0.086. N201 to N203 produce far fewer: a compressed state occurs in
roughly a fifth of sessions, so about 500 observations over ten years, which needs an edge ratio of
0.19 to clear the bar. That is a high bar for a breakout, and the honest consequence is that N2 is
likely to end as "not enough evidence" rather than as a rejection. The register must record which of
the two it is, and "untestable on the available data" is a permitted verdict, not a failure.

N4's monthly rebalancing gives about 120 observations a decade on the pooled panel. It cannot clear
4.3 at any plausible edge ratio. It should be dropped from this cycle rather than run to produce a
null that says nothing, and I have kept it in the list only so the register shows it was considered.

---

## 7. The windows, and the decision he has not made

Every specification above uses training 2005-2012 and validation 2013-2015, because that leaves
2016-2025 untouched. That is the design that preserves the cross-market holdout.

The cost of that choice is power, and it is severe. Validation on three years gives about 750
observations for N1, which needs an edge ratio of 0.157 to clear 4.3. At the edge ratios this project
actually measures, 0.08 to 0.14, the test cannot pass on three years whatever the truth is. So the
choice is:

- **Keep 2016-2025 untouched.** The holdout survives for a future question, and this cycle can only
  produce "not enough evidence" on N1. That is the honest but unsatisfying outcome.
- **Spend 2016-2025 on this cycle.** Validation becomes ten years, the power is real, and the
  cross-market holdout is gone permanently, because it will have been used to select.

I have specified the first and left the final-test field unassigned. The register cannot be frozen
until he rules, and I am not going to make that call for him by filling in a date.

---

## 8. What is deliberately excluded

| Excluded | Why |
|---|---|
| Any parameter variation of a dead family | His Phase 3 rule, and the reconciliation shows 32 families already dead |
| Any mechanism transferred to another instrument | T649, T701, T712 and T722 all show the transfer fails |
| Options-implied state, variance risk premia | No options data, and no way to get it inside this cycle |
| Signed order flow, microstructure | No tick data, no volume, no bid-ask direction (T546) |
| Retail positioning | No archivable point-in-time series, and a forward record takes twelve months |
| Sub-hourly anything | Cost killed it in nine separate families (T724 is the cleanest) |
| A fourth leg built from existing families | T713 and T726 show the extra instruments add variance and no mean |
