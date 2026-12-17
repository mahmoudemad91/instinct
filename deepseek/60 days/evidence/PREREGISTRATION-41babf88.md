# PRE-REGISTRATION — FX-PULLBACK-GRID-2026-12-17

Registration ID: FX-PULLBACK-GRID-2026-12-17
Author: task agent for Mahmoud Emad
Status at freeze: engine written and unit-tested on synthetic price paths only. **No statistic
on the real data had been computed when this document was hashed.** The eight simulator unit
tests (target-before-stop ordering, stop-before-target ordering, break-even conversion to a
scratch, time exit, one-position-at-a-time, short-side mirror, cost-in-R, no-target close) were
run on hand-built minute paths and pass.

## 1. What is being tested

The user's twelve named trend-pullback configurations (C1–C12), exactly as he wrote them, each
run on the two horizons he designated: **D1 primary, H4 control**. Every configuration is
reported. Nothing is dropped, nothing is added, no configuration is retried with a different
risk template.

C8 is defined as a multi-timeframe cell (D1 trend filter, H4 signal). A D1 version of C8 would
be the same timeframe twice and is not the configuration he wrote, so C8 exists in the H4 column
only. The grid is therefore 11 D1 cells and 12 H4 cells per instrument, 46 primary cells over
two instruments.

## 2. Data

HistData.com ASCII M1 quotes, one file per instrument-year, 2003–2025 inclusive.
2001–2002 excluded: the vendor files for those years are missing whole weekdays (same exclusion
as the H4 work and the horizon test). 2026 excluded.

EURUSD 8,134,007 quotes, GBPUSD 7,957,971 quotes after parse.
Vendor timestamps are New York local time including daylight saving (verified: only UTC offsets
−240 and −300 minutes occur in the files, and the year files begin and end on the 17:00 New York
grid). Six rows in EURUSD step backwards by 59 minutes at the European DST change; those six rows
are dropped to keep the minute series monotonic. No duplicate timestamps.

## 3. Bar construction

One construction for both horizons, anchored on the FX day grid at 17:00 New York, DST-aware
(the grid is applied in New York wall-clock time, so the UTC instant of the boundary moves with
DST).

* D1 bar labelled *d* spans 17:00 (d−1) to 17:00 (d) New York.
* H4 bars start at 17:00, 21:00, 01:00, 05:00, 09:00, 13:00 New York.
* A bar's open is the first M1 open in its window, close the last M1 close, high/low the
  extremes of the window.
* A bar may be a **signal bar** only if the next bar starts no later than 1.25 bar lengths after
  this bar ends (D1: 30 hours; H4: 5 hours). This is the pre-registered equivalent of the
  horizon test's rule: it drops the last bar of each trading week and bars before a holiday
  close, because there is no usable next bar to enter on.

Consequence, stated in advance: D1 entries therefore fall Monday to Thursday only, and the D1
column is a Mon–Thu measurement, as it was in the horizon test.

## 4. Cost model (identical to the horizon test)

| item | EURUSD | GBPUSD |
|---|---|---|
| spread | 1.0 pip | 1.5 pips |
| slippage | 1.0 pip per side | 1.0 pip per side |
| commission | 5 USD per lot round turn = 0.5 pip | same |
| **round-turn cost** | **3.5 pips** | **4.0 pips** |
| swap | 0.4 pip per night adverse | 0.4 pip per night adverse |

Cost is charged in R: cost_R = 3.5 or 4.0 pips ÷ the trade's own stop distance in pips.
Gross R is computed from raw prices with no cost; net R = gross R − cost_R. This keeps the cost
term visible, as the user asked.

Swap is charged on D1 cells only, one 0.4 pip unit per calendar night held (minimum one), as
instructed. H4 cells carry no swap. Disclosed leniency: an H4 trade held more than one bar can
cross the 17:00 New York rollover in reality; at a median H4 stop of roughly 1.5 ATR (≈65 pips
EURUSD) one night is ≈0.006R, and the median hold is well under two nights, so the omission is
small relative to the 0.093–0.106R H4 hurdle. It is still an omission and is stated in the report.

## 5. Risk template (fixed in every cell, per the user's pruning rule 1)

* Risk 1% of current equity per trade.
* Maximum 2 entries per FX trading day (day = the entry bar's day label).
* One position at a time; no pyramiding; no overlapping trades.
* No entries after 20:00 UTC on Friday.
* 2.5% personal daily stop — implemented, and inert by arithmetic: with a 1% risk unit and a
  2-trade daily cap the day's maximum loss is 2.0%, so the daily stop cannot bind. Stated rather
  than silently ignored.
* 8% drawdown guard: equity marked after every closed trade; if equity falls 8% or more below its
  running peak the cell stops trading from that trade onward. The halt date is reported. A cell
  that halts before 2017 never reaches its own out-of-sample period; its OOS row is reported as
  unreachable, and the raw OOS numbers are still printed for completeness.

## 6. Entry and exit mechanics

* Entry: next bar open after the signal bar (the user's Axis 8 default).
* Stop and target are fixed at the signal bar and do not move except for break-even.
* Exit resolution is by **minute bars**, not by bar OHLC: within every bar of the holding window
  the M1 sequence is scanned in order, so which of stop and target was touched first inside a bar
  is decided by the minute path, not by an assumption. If stop and target are touched in the same
  minute, the stop is taken (conservative).
* Break-even, where specified, moves the stop to the entry price once price has travelled the
  stated R distance; the move takes effect from that minute.
* Time exit, where specified, closes at the last M1 close of the Nth bar after entry.
* Where a configuration specifies no break-even and no time exit, none is applied: the trade ends
  only at stop or target.

## 7. The twelve configurations, operationalised

Shorthand that the user's text left open is fixed here, before any run. Every choice below is a
definition, not a parameter chosen for performance.

**C1 — Classic EMA20 pullback.** EMA(20) and EMA(50) on closes. Long when EMA20 > EMA50 and
EMA50 is higher than 3 bars ago; short mirrored. Pullback: the low of one of the last 5 bars
touched or pierced EMA20 (short: the high touched EMA50... i.e. EMA20 from above). Trigger: close
above the highest high of the previous 3 bars (short: below the lowest low). Stop: lowest low of
the last 5 bars (including the signal bar) minus 0.1 ATR(14). Target 2R. Break-even at +1R. Time
exit after 12 bars. Session: entry bar starts 07:00–20:00 UTC.

**C2 — EMA50 deep pullback.** Long when close > EMA50, EMA50 > EMA200, at least one of the
previous 10 closes was below its EMA50, and this bar closes above EMA50 having closed at or below
it on the previous bar (the reclaim). Short mirrored. Stop 1.5 ATR. Target 2R. No break-even, no
time exit (not specified).

**C3 — Fibonacci 61.8% retracement.** Swing points are 2-bar fractals, confirmed 2 bars after
they form. Leg = last confirmed swing low to last confirmed swing high (long side). Level = high
− 0.618 × leg; zone = level ± 0.2 × leg (the user's ±0.2 tolerance). Pullback: the low of one of
the last 3 bars is inside the zone and the close is still below the leg high. Trigger: bullish
engulfing or a close above the prior bar's high. Stop: the leg low. Target: the leg high (the
user's "leg extreme"; the 127.2% extension is registered as a neighbour variant). Short mirrored.

**C4 — RSI pullback in uptrend.** EMA50 higher than 3 bars ago and close above EMA50. Pullback:
RSI(14) below 40 on one of the last 10 bars. Trigger: RSI(14) crosses up through 50 and close is
above EMA20. Stop 1.5 ATR. Target 2R. Short mirrored (RSI above 60, cross down through 50).

**C5 — Bollinger band pullback.** EMA50 higher than 3 bars ago. Pullback: one of the last 10
closes below the lower Bollinger band (20, 2). Trigger: close back inside the band. Stop: the
lowest low of those 10 bars. Two-stage exit as the user specified: half at the middle band, half
at the opposite band; stop applies to both halves. R = 0.5 × first leg + 0.5 × second leg on the
same initial risk.

**C6 — Structural retest.** Structure is HH/HL on confirmed 2-bar fractals: the last confirmed
swing high is above the one before it and the last confirmed swing low is above the one before it.
Breakout level = that last confirmed swing high, which must have been closed above at some bar
after it formed. Pullback: a low in the last 3 bars comes within 0.2 ATR of the level, and the
close is still above it. Trigger: bullish engulfing or a pin bar (lower wick ≥ 2 × body, close in
the top third of the range). Stop: the level − 0.1 ATR. Target: the highest high made between the
breakout and the retest (the user's "prior swing high"). Short mirrored.

**C7 — Trendline 3rd touch.** The last two confirmed swing lows define an up line (second higher
than the first). Touch 3 is the first bar after the second swing low whose low is within 0.25 ATR
of the projected line. Trigger: close above the line after the previous close was at or below it.
Stop: the line value − 0.5 ATR. Target 2R. Short mirrored on swing highs.

**C8 — D1 filter, H4 trigger.** D1 close above the D1 EMA50 and the D1 EMA50 higher than 3 D1 bars
ago, using the last D1 bar that has closed at the H4 bar's start. Signal on H4: low of the last 5
H4 bars touched EMA20, trigger a close above the prior 3-bar high. Stop 1.5 × ATR(14) on H4.
Target 2R. H4 column only.

**C9 — ADX-filtered pullback.** EMA20 > EMA50 and ADX(14) > 25. Pullback: low of the last 5 bars
touched EMA20. Trigger: close above the prior bar's high. Stop 1.5 ATR. Target 2R. Short mirrored.

**C10 — Volatility-regime pullback.** C1, but only when ATR(14)'s percentile rank within its
trailing 250 bars is between the 20th and 80th percentile.

**C11 — No break-even, wider stop.** C1 with a 2.5 ATR stop, no break-even, target 2R.

**C12 — Pin-bar trigger.** EMA50 higher than 3 bars ago. Pullback: one of the last 5 bars came
within 1 ATR of EMA50. Trigger: pin bar (lower wick ≥ 2 × body, close in the top third). Stop:
the pin bar's low. Target 2R. Short mirrored.

## 8. Neighbours (the user's pruning rule 3)

Each primary cell gets exactly two neighbours, fixed here:

| config | neighbour 1 | neighbour 2 |
|---|---|---|
| C1 | stop offset 0.1 → 0.6 ATR | target 2.0 → 2.5R |
| C2 | stop 1.5 → 2.0 ATR | target 2.0 → 2.5R |
| C3 | zone tolerance 0.2 → 0.1 leg | retracement 0.618 → 0.500 |
| C4 | stop 1.5 → 2.0 ATR | target 2.0 → 2.5R |
| C5 | pullback lookback 10 → 5 bars | EMA50 slope 3 → 1 bar |
| C6 | retest tolerance 0.2 → 0.5 ATR | stop offset 0.1 → 0.6 ATR |
| C7 | touch tolerance 0.25 → 0.50 ATR | stop offset 0.5 → 1.0 ATR |
| C8 | stop 1.5 → 2.0 ATR | target 2.0 → 2.5R |
| C9 | ADX threshold 25 → 30 | stop 1.5 → 2.0 ATR |
| C10 | volatility band 20–80 → 20–60 | stop offset 0.1 → 0.6 ATR |
| C11 | stop 2.5 → 2.0 ATR | target 2.0 → 2.5R |
| C12 | EMA50 proximity 1.0 → 1.5 ATR | target 2.0 → 2.5R |

**Stability flag** = both neighbours' full-sample mean net R are above zero. The flag is computed
on the full sample because a neighbour carries the same small out-of-sample count as its primary;
the OOS number for each neighbour is also reported so the reader can see both.

## 9. Sample split

In-sample 2003-01-01 to 2016-12-31; out-of-sample 2017-01-01 to 2025-12-31, by entry time.
The out-of-sample figure is the headline. Full-sample figures are reported alongside it.

## 10. The bar a cell must clear

From the horizon test, the hurdle is cost in R at each horizon:

| | EURUSD | GBPUSD |
|---|---|---|
| D1 hurdle (median ATR, cost incl. swap) | 0.0435R | 0.0379R |
| H4 hurdle | 0.1055R | 0.0931R |

Working bar for a **D1** cell, as stated to the user: gross ≥ 0.055R with t ≥ 5 out of sample,
net positive out of sample, both instruments. For an **H4** cell the arithmetic bar is a t of 32
(EURUSD) or 26 (GBPUSD) against a 0.09–0.11R hurdle; the H4 column is reported to be closed, not
to be won.

A cell whose 95% interval on out-of-sample mean net R is at least as wide as its own hurdle is
labelled **UNPROVEN**, whatever its point estimate. The count and the interval are printed for
every cell.

## 11. Multiple testing

Cells searched and reported: 46 primary + 92 neighbours = **138 runs**.
Deflation: Šidák over 138 tests, one-sided α = 0.05 → per-test α = 1 − 0.95^(1/138) = 3.71 × 10⁻⁴
→ |t| ≥ 3.37. Bonferroni gives 3.38; the two agree to two decimals. A cell's t is reported
against this threshold as well as against the economic bar in §10. No cell is exempted from the
count, including the ones whose family looks dead.

## 12. What will be reported for every cell

1. Net expectancy in R per trade, out of sample (headline), and full sample.
2. Gross expectancy in R and cost drag in R.
3. Trade count, win rate, trades per trading day and per year, median stop in pips.
4. Worst day in R with its date, longest losing streak, and whether the 8% guard halts the cell,
   with the halt date.
5. Stability flag and the two neighbours' numbers.
6. The multiple-testing threshold and the cell's t against it.
7. Verdict: pass / fail / unproven.

## 13. Known limits, stated before the run

* A pullback entry on D1 trades rarely. At 4–20 trades a year the 95% interval on mean net R will
  often be wider than the 0.04R hurdle, and those cells can only be labelled unproven. This is
  expected and is not evidence for or against the configuration.
* The grid tests twelve configurations, not the millions of cells in the full cross-product. It is
  a seeded grid, as the user specified, and the deflation reflects the 138 runs actually made.
* Bar-level signals with minute-level exit resolution cannot see liquidity, partial fills or
  spread widening at news. The cost model is a constant spread plus slippage, as in the horizon
  test.
