# PRE-REGISTRATION — FX-CANDLE-LEVEL-GRID-2026-12-17

Registration ID: `FX-CANDLE-LEVEL-GRID-2026-12-17`
Author: task agent (Instinct), on the specification of Mahmoud Emad, Telegram messages
158347170, 158347197, 158347200, 158347202 (17 December 2026).
Frozen: 2026-12-17T07:50:00Z — before any cell was run on real data. No real-data
statistic of any cell existed when this file was written. The engine had passed the
synthetic-path test suites listed in section 20; those use hand-built minute paths and
hand-built pattern bars, not market data.

This document fixes every rule that will be applied. Where the specification used a
shorthand, the operational reading is stated here and is binding. Nothing outside this
document will be run as part of the family.

---

## 1. What is being tested, and the prior carried into it

Family: candlestick reversal patterns at key levels, on EURUSD and GBPUSD.
Question: does any cell of this family produce positive net expectancy out of sample
after retail costs, stable across adjacent pattern definitions and across bar anchors?

The prior is negative and is registered as such. The public backtests cited in the
brief — BacktestingMax pin bar 2007-2025; BacktestingMax bullish engulfing, 16,340
trades at −0.043R; AFM 1,972 trades taking $10,000 to $1,256 — already report this
family losing after costs. The purpose of the grid is to close the family systematically
or to find a cell that survives, not to find a cell that looks good.

Two numbers in the brief that were attributed to earlier work in this programme do not
exist in it: there is no "cell K" and no anchor diagnostic in the trend-pullback grid,
so the 0.042R anchor swing has no source here; and the pullback grid ran no news filter,
so the "3 per cent of signals" figure is not from it. Neither is used as an established
fact. Any anchor measurement in this report is this grid's own measurement.

---

## 2. Data

HistData.com M1 ASCII, EURUSD and GBPUSD, yearly files 2003-2025 (46 files).
2001-2002 excluded: the vendor files are missing whole weekdays, the same exclusion the
two preceding grids in this programme used. 2026 excluded (partial year).

Vendor stamps are New York local time with daylight saving, verified here before the
freeze: the local-minus-UTC offset takes exactly two values in the data, −240 minutes on
5,207,142 EURUSD minutes and −300 on 2,926,505, and the daylight-saving transition falls
on a Sunday, when the market is shut, so no trading minute is duplicated or lost.

Parsed and cleaned: EURUSD 8,133,647 minutes, GBPUSD 8,075,514 minutes, strictly
increasing in UTC, no OHLC violations (high ≥ max(open,close), low ≤ min(open,close)).
360 and 420 duplicate UTC minutes respectively were dropped, keeping the first.

Bar counts (whole sample):

| pair | H1 | H4 UTC-aligned | H4 NY-anchored | D1 |
|---|---|---|---|---|
| EURUSD | 142,196 | 36,959 | 35,879 | 6,044 |
| GBPUSD | 142,199 | 36,964 | 35,878 | 6,036 |

Median ATR(14) on each grid, in pips — this is the denominator of the cost term:

| pair | H1 | H4U | H4N | D1 |
|---|---|---|---|---|
| EURUSD | 16.9 | 34.3 | 35.3 | 94.6 |
| GBPUSD | 21.6 | 44.0 | 44.9 | 120.4 |

## 3. Bar construction

- `H1` — UTC clock hours (00:00-00:59, …).
- `H4U` — UTC-aligned 4-hour bars, boundaries 00/04/08/12/16/20 UTC. Primary column.
- `H4N` — 4-hour bars anchored at 17:00 New York, boundaries 17/21/01/05/09/13 New York
  local time. Mandatory anchor diagnostic.
- `D1` — 17:00 New York anchored day, the FX day.

A bar aggregates every M1 minute whose timestamp falls in its bucket; holiday half-days
produce short bars and are kept. No bar is dropped for being short.

## 4. Indicators

- ATR(14): Wilder. True range = max(high−low, |high−prev close|, |low−prev close|),
  seeded with the mean of the first 14 true ranges.
- EMA(50): standard, seeded with the 50-bar SMA of closes.
- Swing high/low, lookback N = 10: bar j is a swing low if `low[j]` is strictly below the
  10 bars before and the 10 bars after. A swing is *confirmed* only at bar j+10; a pattern
  at bar i may only use swings with j + 10 ≤ i.
- Role-reversal level (for a bullish reversal): the most recent confirmed swing high whose
  price was subsequently closed above and which has not since been closed below by more
  than 1 ATR. For a bearish reversal, the mirror (swing low, closed below, not since
  closed above by more than 1 ATR).

## 5. Pattern definitions (quantified; no discretionary read)

Range `rng = high − low`; body `= |close − open|`; for a bullish reversal the primary wick
is the lower wick `min(open,close) − low` and the nose is the upper wick; for a bearish
reversal they swap.

**Pin bar, P1 definition** — primary wick ≥ 2/3 · rng, body ≤ 0.30 · rng, nose ≤ 0.25 ·
rng, close in the top third of the range for a bullish pin (`close ≥ low + 2/3·rng`) and
in the bottom third for a bearish pin. `rng > 0` required.

**Pin bar variants** (one axis moved at a time, everything else at P1):
- N1: primary wick ≥ 2 × body (body ≤ 30 % rng, nose ≤ 25 % rng, close in third).
- N2: primary wick ≥ 3 × body (same remainder).
- N3: indicator-grade — primary wick ≥ 0.66 · rng, body ≤ 30 % rng, nose ≤ 25 % rng,
  close in third.
- N4: close in the top/bottom quarter instead of third.
- N5: no close-location requirement.
- N6: nose ≤ 10 % rng.
- N7: no nose constraint.

**Engulfing** — two consecutive bars. Bullish body-only: previous bar red, current bar
green, `close ≥ prev open` and `open ≤ prev close`. Bearish: mirror. Wick-inclusive adds
`high ≥ prev high` and `low ≤ prev low` in both directions. Minimum body variants require
`body ≥ k · ATR(14)`, k = 1.0 (N8) or 1.5 (N9).

**Inside bar** — `high < mother high` and `low > mother low`. Mother = the preceding bar.
Single inside bar only; the nested/chained variant is not seeded as a cell and is not
part of the family claim.

**Hikkake** — inside bar at i, mother at i−1. Bullish: within bars i+1…i+3 price trades
below the mother low; then within three bars of that false break a bar closes back above
the mother low. Entry at that close. Bearish: mirror. Stop beyond the false-break extreme.

**Two-candle reversal (F1)** — hammer (lower wick ≥ 2 × body, body ≤ 35 % rng, close in
the top 40 % of the range) followed by a bar closing above the hammer high. Bearish mirror
with a shooting star and a close below its low.

**Three-candle reversal (F2)** — morning star: bar1 red, bar2 body ≤ 35 % of bar1 body and
≤ 0.5 · ATR, bar3 green closing above the midpoint of bar1. Evening star: mirror.

## 6. Location filters

- P1 family (`level`): the pattern must be *at* a level — either within 0.25 · ATR(14) of
  the most recent confirmed swing low (bullish) / swing high (bearish), or within 0.25 ·
  ATR of the active role-reversal level. Either suffices.
- P7/P8 (`level_atr`): within 1.0 · ATR of the same level set, as the brief specifies
  ("within 1 ATR of a key level").
- P6: no location filter. The AFM configuration is a pattern plus an EMA filter, not a
  level filter.
- No cell uses a session filter. No cell uses a news filter. No cell uses an ATR-percentile
  or level-touch-count filter; those sub-axes are not seeded.

## 7. Trend filters

- P2 (`ema='agree'`): EMA(50) rising over the last bar and close above it (bullish), or
  falling and close below it (bearish).
- P3 (`ema='against'`): EMA(50) falling and close below it for a bullish reversal, and the
  mirror for a bearish one.
- P6 (`ema='filter'`): close above EMA(50) for longs, below for shorts. No slope condition
  — this is the AFM filter as described.

## 8. Entry rules

- P1, P2, P3, P9, P10, P11, P12 (pin family): pending stop order at the pattern extreme
  plus a 10-pip buffer in the trade direction (pattern high + 10 pips for a long, pattern
  low − 10 pips for a short), live from the next bar's open for **3 bars**. If the order is
  gapped through, the fill is the bar's open, not the order price.
- P4, P5, N8, N9 (engulfing): market at the next bar's open.
- P6: market at the next bar's open.
- P7 (inside bar): pending stop order at the mother bar's high (long) or low (short), live
  3 bars, no buffer.
- P8 (hikkake), F1, F2: market at the close of the signal bar (the close that completes the
  pattern or the confirmation).

The 3-bar pending-order life is an operational reading: the brief says "at next bar open"
without giving the order a life, and a pending order needs one. Three bars is fixed for
every timeframe and every cell and is not varied.

If one bar generates both a bullish and a bearish signal in the same cell, both are
dropped (ambiguous direction). This occurs only in P6, which admits two pattern types.

## 9. Stop rules

- P1, P2, P3, P4, P5, P10, P11, P12, N1-N9, F1, F2: the pattern extreme plus 0.1 · ATR(14)
  beyond it (below the pattern low for a long, above the pattern high for a short). For F1
  and F2 the extreme is that of the whole pattern (hammer low; lowest low of the three
  bars). For N8/N9 the pattern extreme of the engulfing bar.
- P6: 1.5 · ATR(14) from the entry price, as specified for the AFM cell.
- P9: 3.0 · ATR(14) from the entry price — the wide-stop cost-screen control.
- P7: the mother bar's opposite extreme.
- P8: the false-break extreme plus 0.1 · ATR.

Stop distance `R` is measured in pips from the actual fill price.

## 10. Exit rules

Target at exactly 2.0R for every cell. No break-even, no trailing stop, no partial close,
no time exit, no reversal exit. A trade that touches neither stop nor target stays open
until one is touched or the data ends; at the end of the data it is closed at the last
close. This is deliberate: the brief rules out break-even and two-stage exits, and the
two-stage exit is what produced the exit-index defect in the previous grid.

Intrabar resolution is on M1. Within one M1 minute, if both the stop and the target are
touched, the **stop** is taken. This is the conservative convention and is applied
everywhere.

## 11. Guards and risk template

- One position at a time. A signal whose entry time falls before the previous trade's exit
  is skipped, not queued.
- Maximum 2 trades per FX day (17:00 New York day boundary).
- No new entries on Friday at or after 20:00 UTC.
- Risk 1.0 % of initial equity per trade, fixed size (no compounding).
- Personal daily stop 2.5 % and the 8 % guard are *measured*, not applied: the equity curve
  is computed at 1 % risk on initial equity, and the report states the first date at which
  drawdown from peak reaches 8 %. The out-of-sample column is then labelled as the trades
  the rule would have taken, not an account that survived to take them.

## 12. Costs

Spread 1.0 pip EURUSD / 1.5 pip GBPUSD; slippage 1.0 pip per side; commission $5 per lot
round turn = 0.5 pip. Total round-turn cost 3.5 pips EURUSD, 4.0 pips GBPUSD.

Cost in R = total cost in pips ÷ the trade's own stop distance in pips. Gross R is measured
on mid prices; net R = gross R − cost R. Swap 0.4 pip a night adverse, charged on D1 cells
only (P6, P11), counted as the number of 17:00 New York rollovers crossed. Intraday cells
that happen to hold across a rollover are not charged swap; this flatters them slightly and
is disclosed rather than corrected, so that the cost model stays identical to the two
preceding grids.

## 13. Cells

Twelve primary configurations P1-P12 exactly as specified, nine neighbour variants N1-N9,
two family-completeness cells F1-F2, on both pairs. Every H4U cell is also run on the H4N
anchor grid as its registered twin (19 twins per pair). That is 23 definitions × 2 pairs
plus 19 twins × 2 pairs = **84 runs**, all reported, none dropped.

| id | grid | definition | pair(s) |
|---|---|---|---|
| P1 | H4U (+H4N twin) | textbook pin bar at swing/role level, 10-pip buffer, pattern-extreme stop, 2R | both |
| P2 | H4U (+twin) | P1 + EMA50 slope and side agree with the reversal | both |
| P3 | H4U (+twin) | P1 + EMA50 slope and side against the reversal (counter-trend control) | both |
| P4 | H4U (+twin) | engulfing, body-only, at level, next open, pattern-extreme stop, 2R | both |
| P5 | H4U (+twin) | engulfing, wick-inclusive, otherwise as P4 | both |
| P6 | D1 | AFM anchor: pin bar or engulfing, close vs EMA50 filter, next open, 1.5 ATR stop, 2R | both |
| P7 | H4U (+twin) | inside bar, break of mother extreme, mother-extreme stop, 2R | both |
| P8 | H4U (+twin) | hikkake: false break of the mother, close back inside, 2R | both |
| P9 | H4U (+twin) | P1 entries with a 3.0 ATR stop (cost-screen control) | both |
| P10 | H4N | P1 on the 17:00 New York anchored grid (anchor diagnostic) | both |
| P11 | D1 | P1 on daily bars, no session filter | both |
| P12 | H1 | P1 on hourly bars (timeframe control) | both |
| N1-N7 | H4U (+twin) | the seven pin-definition variants of section 5 | both |
| N8, N9 | H4U (+twin) | engulfing with a 1.0 / 1.5 ATR minimum body | both |
| F1 | H4U (+twin) | hammer + confirmation at level | both |
| F2 | H4U (+twin) | morning/evening star at level | both |

## 14. Neighbour table for the stability check

A cell's stability flag is the sign agreement of its registered neighbours. A cell is
"stable" only if every neighbour listed has the same sign of full-sample net expectancy
and the same sign of out-of-sample net expectancy.

| cell | neighbours |
|---|---|
| P1 | N1, N2, N3, N4, N5, N6, N7, P2, P3, P9, P10 |
| P4 | P5, N8, N9 |
| P7 | P8 |
| F1 | F2 |
| P6 | P11 (the daily column) |
| P12 | P1 |
| N1-N7 | P1 |
| N8/N9 | P4 |
| P2, P3, P9 | P1 |

A sign that flips between adjacent definitions, or between anchors, is noise. A stable
region that is stable near zero is still near zero and will be reported as such.

## 15. What every cell reports

Full sample 2003-2025 and out of sample 2017-01-01 to 2025-12-31 (split on the entry date):
net expectancy in R per trade, gross expectancy, cost drag in R (median and mean), t
statistic on net, 95 % interval on net out of sample, trade count in both windows, trades
per trading day, median stop in pips, win rate, average winner and average loser in R,
median bars held, worst day in %, its date, longest losing streak, whether the 8 % guard
halts the cell and when, and the stability flag.

The cost screen is applied and reported **first**: median stop in pips and cost drag in R
for every cell, before any expectancy is read.

## 16. Cost screen

Any cell whose median stop is below 50 pips is flagged cost-screened-out. Its expectancy is
still recorded and reported, but it is not a candidate. This is the standing rule from the
trend-pullback grid.

## 17. Pass bar — what makes a cell a candidate

All six must hold:
1. median stop ≥ 50 pips (survives the cost screen);
2. net expectancy > 0 in the full sample;
3. net expectancy > 0 out of sample, on at least 30 out-of-sample trades;
4. the stability flag of section 14 is clean, and for an H4U cell its H4N twin has the
   same sign;
5. the 95 % out-of-sample interval is narrower than the cell's own median cost in R — the
   interval must be tighter than the hurdle it has to clear;
6. |t| on out-of-sample net ≥ the deflated threshold of section 18.

## 18. Multiple-testing correction

84 runs are searched. Bonferroni over 84 two-sided tests at α = 0.05 gives a per-test
threshold of z = 3.4338. Every cell's out-of-sample t is compared with that number, and the
equivalent R threshold (3.4338 × the cell's own standard error) is reported beside it.
Bonferroni is conservative; a cell that fails it has not been shown to be anything, and a
cell that passes it is reported with the caveat that 84 configurations were searched.

## 19. Anchor diagnostic

P10 is the H4N twin of P1, so the anchor effect is measured directly on identical entry,
stop, exit and cost rules with only the bar boundaries moved. Reported: gross R, net R,
trade count, median stop and median ATR under both anchors, the delta in gross R, and an
unpaired two-sample t on the per-trade gross R of the two runs. The same twin is run for
every other H4U cell, and the median absolute delta across cells is reported. This is this
grid's own measurement; the 0.042R figure in the brief has no source in the record.

## 20. Engine verification before the freeze

`test_sim.py`, 26 checks on hand-built minute paths: target-before-stop; stop-before-target;
same-minute ambiguity resolved to the stop; pending order never triggered; gap fill at the
open; short mirror; ATR-sized stop; close-of-bar entry; one position at a time; 2 trades per
day cap; Friday 20:00 UTC block; date arithmetic checked against a known calendar date (the
epoch defect class from the previous grid); pending-order life expiry and fill inside life;
hikkake fires only on the false break plus return; 2R target arithmetic; swap charged per
rollover crossed. All pass.

`test_patterns.py`, 26 checks on hand-built bars: pin bar accepted and rejected on each of
its four axes; the three wick-ratio variants distinguished on bars built to separate them;
engulfing body-only versus wick-inclusive; inside bar; swing-low confirmation delay and the
0.25 ATR retest window; hammer; morning star; cell-table integrity (no duplicate ids, P6 is
D1 with a 1.5 ATR stop, P9 is 3.0 ATR, P10 is the H4N twin). All pass.

The engine has no two-stage exit path, so the exit-index defect class of the previous grid
cannot occur here; the only multi-stage logic is the hikkake entry, which is unit-tested.

## 21. Operational readings — complete list

1. "Entry: break of pattern extreme at next bar open, 10-pip buffer" → a pending stop order
   10 pips beyond the pattern extreme, live from the next bar's open for 3 bars.
2. "Break of pattern nose by 10/20 pips" → the 10-pip buffer above. The 20-pip variant is
   not seeded.
3. "Prior swing high/low (N=10)" → the most recent swing confirmed at least 10 bars before
   the pattern, within 0.25 ATR.
4. "Role-reversal level" → as defined in section 4.
5. "Within 1 ATR of a key level" (P7, P8) → 1.0 ATR against the same level set.
6. "Pin bar or engulfing" (P6) → either pattern, single direction per bar, ambiguous bars
   dropped.
7. "50-period EMA filter" (P6) → close above/below EMA(50), no slope condition.
8. "Inside bar, optionally nested 2-3 deep" (P7) → single inside bar; nested not seeded.
9. No time exit, because the brief rules out break-even and gives 2R targets for every
   named configuration; a trade therefore runs until stop or target.
10. D1 cells take no session filter, as the brief states.
11. Trade dates are FX days (17:00 New York) for the 2-per-day cap and calendar days for
    the worst-day statistic, which is stated wherever it is used.
12. "Worst day in %" = the sum of net R of the trades entered that calendar day, at 1 %
    risk per trade, expressed in per cent of initial equity.

## 22. Deviations

Any run outside this document, any parameter changed after the freeze, and any bug found
during the run will be disclosed in the report with what it touched and whether a number
moved. Cells are not re-tuned. If a configuration cannot be expressed on the data — for
example a pattern that never triggers — that is reported as a result, not fixed.

## 23. What the family closes if it fails

If no cell produces positive net expectancy out of sample after costs and through the
stability and deflation checks, the candlestick-reversal-at-level family is closed
systematically, on 84 runs, and the record then holds: trend-pullback closed on 46 cells;
candlestick reversal at levels closed on this grid; the only remaining directional
candidate is the intraday seasonality test; the only remaining risk-management question is
volatility-scaled sizing.
