# Trend-pullback grid: twelve configs, D1 primary, H4 control

Run 2026-12-17. Corrected 2026-12-17 09:31 UTC: the halt and worst-day dates in the first issue of
this report were printed 12,053 days early (a wrong epoch in the date formatter, detail in the
message). No expectancy, count, interval or verdict changes. Registration **FX-PULLBACK-GRID-2026-12-17**, sha256
`8504e994624fb94d10e49d9e17b87f48b6d83e050ec42065b18e522c77479651`, 13,825 bytes, frozen
2026-12-17T07:14:56Z, before any statistic on real data was computed. Engine unit-tested on
synthetic minute paths only at freeze time.

## Verdict

**No cell passes. Not one of the forty-six primary cells reaches the bar, and none comes close.**
Thirty-five of the forty-six have an out-of-sample trade count large enough to test at all. Every
one of those has a 95 percent interval wider than its own hurdle except five, and all five of those
are H4 cells: four negative and one at +0.002R with t 0.04. **No D1 cell has an interval narrower
than its own hurdle**, so no D1 cell can be called either way.

The median full-sample net expectancy across the forty-six cells is **−0.070R a trade**. Median
gross is **+0.006R** (D1) and **+0.009R** (H4); median cost is **0.071R** (D1) and **0.068R** (H4).
Twenty-four cells have positive gross; six of those have positive net. The gap between those two
numbers is the cost term, and it is the whole story of this run.

## What was run

142 engine runs: 46 primary cells (11 configs × 2 instruments on D1, 12 × 2 on H4, C8 being
multi-timeframe and therefore H4-only), 92 pre-registered neighbours for the stability flag, and
4 post-freeze deviation cells described in section 7. Costs, bar construction, risk template,
entry/exit mechanics and the neighbour table are fixed in the registration and were not varied.

## The D1 column, which is the column that could have worked

The best D1 point estimate is **C7 (trendline third touch) on EURUSD, +0.241R full sample and
+0.629R out of sample**. It has 27 trades in 23 years, 12 of them out of sample, and an
out-of-sample interval of ±0.889R. It is noise with a nice sign.

The D1 cells that trade enough to say anything:

| cell | trades | gross R | cost R | net R | OOS n | OOS net | OOS 95% CI | hurdle |
|---|---|---|---|---|---|---|---|---|
| C3 EURUSD | 353 | +0.054 | 0.123 | −0.069 | 154 | −0.091 | 0.388 | 0.0435 |
| C3 GBPUSD | 361 | +0.037 | 0.057 | −0.019 | 146 | +0.036 | 0.209 | 0.0379 |
| C2 EURUSD | 109 | −0.064 | 0.080 | −0.144 | 43 | +0.083 | 0.439 | 0.0435 |
| C11 EURUSD | 116 | +0.035 | 0.088 | −0.053 | 43 | +0.134 | 0.440 | 0.0435 |
| C9 GBPUSD | 73 | −0.014 | 0.059 | −0.072 | 34 | +0.163 | 0.498 | 0.0379 |

The D1 hurdle is 0.044R (EURUSD) and 0.038R (GBPUSD). The out-of-sample interval on any of these
cells is five to twelve times the hurdle. **They cannot be proven or disproven with this rule's
own trade frequency.** That is not a defect of the test, it is the arithmetic consequence of a
pullback entry on daily bars: 5 to 16 trades a year.

C3 is the one D1 cell that trades enough to be worth a second look and it is instructive: gross
+0.054R against a 0.123R cost. It found something and paid more than it found. Its worst day is
−20.5R, which is not a stop-out; C3 as specified has no time exit, so trades that never reach
either the leg low or the leg high stay open for years and are marked at the last price. That is
the configuration as written, not a bug, and it is why C3's distribution has fat tails.

## The H4 control column, which was there to be closed

Twelve configs × two instruments, all negative, and every one halts on the 8 percent guard
between 2003-01-20 and 2013-11-15. The least-bad are C1 and C2 at −0.008R (EURUSD); the worst are C6 at −0.304R and
C5 at −0.313R (EURUSD), both driven by cost drag of 0.23–0.25R a trade.

The H4 hurdle is 0.1055R (EURUSD) and 0.0931R (GBPUSD) and the t required at those trade counts
is 32 and 26. The largest |t| anywhere in the H4 column is 6.95, and it is negative. **The H4
column is closed, and it is closed on arithmetic before it is closed on parameters.**

## Cost drag is the mechanism, and it is not uniform

Cost in R is the round-turn cost in pips divided by the trade's own stop distance. Configs with
wide ATR stops get the cost down:

| config | stop basis | median stop, H4 | median cost R, H4 | median cost R, D1 |
|---|---|---|---|---|
| C11 | 2.5 ATR | 104 pips | 0.039 | 0.081 |
| C1 | 5-bar swing + 0.1 ATR | 92 pips | 0.048 | 0.024 (one trade) |
| C3 | leg low | 52 pips | 0.116 | 0.090 |
| C12 | pin-bar low | 25 pips | 0.197 | 0.101 |
| C6 | level − 0.1 ATR | 27 pips | 0.226 | 0.098 |
| C5 | 10-bar extreme | 30 pips | 0.242 | 0.069 |

Every config whose stop sits close to price — the structural and pin-bar families — pays a fifth
to a quarter of R per trade before it starts. That is the same wall the programme hit with every
price-only entry family, now reproduced config by config. Widening the stop reduces cost in R but
does not create gross edge: C11 (2.5 ATR) has the lowest cost drag in the grid and a gross of
+0.035R on D1, still short of its 0.088R cost.

## The 8 percent guard

41 of 46 cells halt on the 8 percent guard. All 24 H4 cells halt between 2003-01-20 and
2013-11-15, so the entire H4 column is dead before its own out-of-sample period opens. Of the 17
D1 cells that halt, 12 halt before 2017 and 5 halt inside the out-of-sample period, between 2017
and 2021-06-16. Five cells never halt: both C7 cells and GBPUSD C4, plus the two C1 cells that
have no usable trade sample.

At 1 percent risk an 8 percent drawdown is eight net losers; any cell with negative expectancy
reaches that within a few hundred trades. The guard is doing its job. The practical consequence
for this grid is that the out-of-sample columns are the raw trades the rule would have taken, not
an account that survived to take them; for the five cells that halt inside the out-of-sample
window, trades after the halt date are counted in that column and would not have been taken. All
five are negative or unproven either way, so the correction does not move any verdict.

## Stability

The flag fails almost everywhere: 8 of the 46 cells have both neighbours positive on the full
sample. Of those eight, five have a positive base cell and the largest t among them is 0.82. A
stable region of the parameter space that is stable and near zero is still near zero.

## Two specification collisions, reported rather than papered over

**C1 and C10 cannot trade on D1 as written.** Both specify a 07:00–20:00 UTC entry session. A D1
bar on the 17:00 New York grid starts at 21:00 or 22:00 UTC, so a literal application of the
session filter rejects every entry: EURUSD C1 returns zero trades, GBPUSD one. This is the config
as specified meeting the bar grid, not a coding error. As a post-freeze deviation, and counted in
the cell total, I also ran C1 and C10 on D1 with the session filter removed (Table 4). C1 then
trades 237 and 232 times: EURUSD −0.097R net, GBPUSD +0.044R net, both unproven. Neither version
changes the verdict; the deviation is disclosed because it was not in the registration.

**C3 and C6 specify no time exit and no break-even**, so a trade that never touches its stop or
its target stays open indefinitely and blocks every later entry under the one-position rule. This
is why C3's D1 distribution has a −20R day. It is the configuration as written; a time stop would
be a different config and was not pre-registered. Separately, one simulator bug was found and
fixed during the run: the two-stage exit path in C5 recorded the wrong exit index, which held
positions open to the end of the data and blocked later entries. The C5 cells were re-run from
scratch after the fix; every other cell uses single-stage exits and was unaffected. The bug was in
my code, not in the config, and it is disclosed here rather than quietly re-run.

## What would have to be true

For a D1 pullback cell to clear the bar it needs gross ≥ 0.055R at t ≥ 5 out of sample, on both
instruments, with both neighbours positive. The best gross anywhere in the D1 column is +0.054R
(C3 EURUSD) and its t is +0.62. The grid's job was to find a cell ten times better than anything
the programme had measured. It did not find one a tenth as good as that.

The honest reading: the pullback family produces gross expectancy of approximately zero at every
horizon and every parameter setting tested, and the D1 horizon is the only one where the cost of
finding that out is small enough to be affordable. That is a negative result with a measured
price on it, and it is the same result the horizon test reached from the other direction.

## Files

* `PREREGISTRATION.md`, `PREREG_HASH.txt` — frozen registration and its hash.
* `table.md` — the four tables: D1 column, H4 column, neighbours and stability, deviation cells.
* `results.json` — every one of the 142 runs, raw.
* Code: `dl.sh` (data fetch), `build.py` (parse), `fxlib.py` (indicators, bars, costs),
  `indi.py` (per-pair indicator cache), `engine.py` (configs and minute-resolution simulator),
  `run.py` (cell runner), `driver.py` (the 142-run grid), `report.py` (tables), `test_sim.py`
  (eight simulator unit tests).
