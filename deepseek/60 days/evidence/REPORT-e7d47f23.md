# Candlestick reversal at key levels — P1 to P12, EURUSD and GBPUSD

Registration `FX-CANDLE-LEVEL-GRID-2026-12-17`, sha256
`d61809e254dece1bc1088e479c017f8dbb8db38bda00c90d9fd1e41d672e150d`, 19,816 bytes,
frozen 2026-12-17T07:50:00Z, before any cell was run on market data.
84 runs: 23 definitions on both pairs, plus the 17:00 New York anchored twin of every
H4 UTC cell. None dropped.

## Verdict

**No cell is a candidate. The family closes.** Not one of the 84 runs satisfies the six
conditions registered in advance: not one has an out-of-sample interval narrower than the
cost it has to clear, and the largest absolute out-of-sample t in the whole grid is 3.24,
below the 3.43 that 84 tests require.

The mechanism is the same one that closed the trend-pullback grid, and it is visible in
three numbers: median gross expectancy across the 84 runs is **+0.029R**, median cost is
**0.085R**, median net is **−0.061R**. The patterns find something. It is worth about
0.03R a trade and the toll is 0.09R.

## The cost screen, read first

| | EURUSD | GBPUSD |
|---|---|---|
| runs | 42 | 42 |
| median stop across runs | 41.3 pips | 47.4 pips |
| runs with median stop < 50 pips (cost-screened-out) | 34 of 42 | 27 of 42 |
| median cost drag | 0.085R | 0.084R |
| median gross R | +0.010 | +0.039 |
| median net R | −0.099 | −0.051 |

61 of 84 runs fail the standing rule before their expectancy is read. The structural-stop
configurations are dead on arrival exactly as the brief predicted: P4 pays 0.109R a trade
on a 32-pip median stop, P7 0.092R on 38 pips, P12 0.128R on 27 pips, P1 0.085R on 41.
Widening the stop lowers the toll — P9 at 3.0 ATR pays 0.031R on 108 pips — and does not
create the edge to pay it.

## What the whole grid did

| | count |
|---|---|
| runs with positive gross expectancy | 54 of 84 |
| runs with positive net expectancy, full sample | 19 of 84 |
| runs with positive net out of sample on 30+ trades | 24 of 84 |
| runs whose out-of-sample interval is narrower than their own cost | **0 of 84** |
| runs halted by the 8 % guard before 2017 | 76 of 84 |
| runs that never halt | 3 (P11 both pairs, N9 EURUSD) |

Seven runs pass the cost screen and have positive full-sample net: P9 on the NY anchor
(EURUSD +0.040), P11 (EURUSD +0.431), N8 (EURUSD +0.161, GBPUSD +0.134), N9 (EURUSD
+0.314, GBPUSD +0.160) and N8 on the NY anchor (GBPUSD +0.066). Every one of them fails
the out-of-sample test: P11 EURUSD has 11 out-of-sample trades and an interval of ±0.894R
against a 0.063R hurdle; N9 EURUSD has 26 out-of-sample trades and ±0.587R against
0.043R; N8 EURUSD is +0.050R out of sample with an interval of ±0.403R against 0.054R;
both GBPUSD cells turn negative out of sample.

The full grid is in `table.md`, EURUSD as Table 1 and GBPUSD as Table 2, with every column
the brief asks for: gross, net, cost drag, t, out-of-sample count and expectancy, interval,
win rate, average winner and loser, trades per day, worst day, losing streak, halt date.

Worst cells: P5 EURUSD −0.263R, P4 on the NY anchor EURUSD −0.239R, P5 on the NY anchor
−0.237R, P4 EURUSD −0.218R — all the wick-inclusive and body-only engulfing variants on
short stops.

## Stability and the anchors

The stability rule kills the survivors before the interval test does. Of the 84 runs,
**15 of the 38 H4 cells change the sign of their full-sample net when the bar anchor moves
from UTC-aligned to 17:00 New York**, and **22 of 38 change sign out of sample**. A cell
that flips when only the bar boundaries move is noise, and most of this grid flips.

The anchor effect is larger than the figure in the brief, and this is our own measurement
rather than a citation. Across the 38 comparable cells, the median absolute change in gross
R from moving the anchor alone is **0.052R**, the mean is 0.090R, the largest is 0.476R
(P5 EURUSD: gross −0.146R on UTC bars, +0.239R on NY bars). P1 EURUSD is the clean example:
gross −0.011R on UTC-aligned bars, +0.103R on NY-anchored bars, a 0.113R swing with the
entry, stop, exit and cost rules held fixed. By the bar the user proposed — material if the
median absolute delta exceeds 0.02R or any cell changes sign — the anchor effect is
material, and it is material by a factor of two and a half.

That cuts both ways for the family. It means the H4 conclusions in the earlier grids are
anchor-dependent to a degree nobody had measured, and it means no H4 cell here can be read
as a property of the pattern rather than a property of where the bar line is drawn.

## P6, the AFM anchor cell

Run exactly as specified: daily, pin bar or engulfing, close on the correct side of the
50-period EMA, entry at the next open, stop 1.5 ATR, target 2R, no location filter, no
session filter, no news filter.

| | EURUSD | GBPUSD |
|---|---|---|
| trades | 312 | 289 |
| median stop | 143.3 pips | 181.9 pips |
| cost drag | 0.055R | 0.045R |
| gross R | +0.024 | +0.004 |
| net R | −0.044 | −0.053 |
| t | −0.55 | −0.64 |
| out of sample | 127 trades, −0.104R | 116 trades, −0.068R |
| win rate | 34.3 % | 33.6 % |
| worst drawdown | 29.8 % | 24.0 % |
| 8 % guard halts | 2004-09-02 | 2005-01-06 |

**We did not reproduce the AFM result and we are not claiming to.** Their cell is reported
as 1,972 trades turning $10,000 into $1,256. Ours produces 601 trades across both pairs in
23 years, loses 0.044R and 0.053R a trade, and would have hit an 8 % drawdown in 2004 and
2005 respectively. Our number and theirs are in the same direction — both lose — but the
trade count differs by a factor of three, so this is not a replication.

What could explain the gap, stated as possibilities and not adjusted for: their sample
period and instrument list are unknown to me and probably wider than two pairs; their entry
may be at the pattern close rather than the next open; their pin and engulfing definitions
may be looser than the ones registered here; and this grid applies a two-trades-a-day cap
and one-position-at-a-time, which their EA may not. I did not tune anything to close the
distance. If the parameters had to move to match, the match would mean nothing.

## Disclosures

**One engine defect, found and fixed before any number was reported.** The first run of the
grid returned zero signals for P2 and P3. The EMA-slope filter was inverted in code: it
tested `previous EMA > current EMA` for a rising EMA. The registered rule is "EMA(50)
rising", so the code was wrong and the registration was right; the two cells that use the
slope were re-generated and the whole grid re-run. Nothing else used the slope. Had it
survived, P2 and P3 would have reported "no trades" and the trend filter would have been
recorded as untestable when in fact it was testable. The fix is in `cells.py`; the
registration was not amended.

**One artifact, reported rather than fixed.** P8 on GBPUSD, UTC-aligned bars, is frozen
from 2016-06-24 by a single trade. A hikkake short was filled at the close of a bar inside
the Brexit move with the false-break high 1,597 pips away; with a 2R target 3,194 pips
below the entry, neither the stop nor the target was ever touched, so under the registered
"no time exit, one position at a time" rules the trade is still open at the end of the data
and blocks every later signal. The cell has zero out-of-sample trades and cannot be a
candidate. The same structural risk exists in every cell in this grid: a single gap or
spike can widen the stop to the point where the trade never resolves. That is a property of
the rule set the brief specifies, not of the data.

**Swap asymmetry, carried over deliberately.** Swap of 0.4 pip a night is charged on the
daily cells only (P6, P11), matching the two preceding grids so the cost model stays
comparable. Intraday cells that hold across the 17:00 New York rollover are not charged
swap, which flatters them slightly.

**What was not tested.** The nested/chained inside bar (P7's "optionally 2-3 deep"), the
20-pip nose buffer, the limit-at-level entry, the confirmation-candle entry for pin bars,
the level-touch-count filter, the ATR-percentile filter and the session filters were all
listed on the axes but not seeded as cells, because the twelve named configurations do not
use them. The family verdict rests on the 23 definitions actually run. If any of those
unseeded variants were the one that works, this grid does not know it — but nothing in the
84 runs suggests a region of the space worth reopening.

## What the record now holds

Two of the largest discretionary price-action families that fit this account are closed
systematically:

- **Trend pullback**, 46 primary cells, 142 runs: no cell passes. Best daily gross 0.054R
  against 0.123R of cost.
- **Candlestick reversal at key levels**, 84 runs on 23 definitions: no cell passes. Median
  gross 0.029R against 0.085R of cost, and no cell's out-of-sample interval is even
  narrower than its own hurdle.

Both were closed the same way: gross expectancy near zero across the whole parameter space,
a cost term two to three times larger than whatever gross the patterns find, and a stability
test that rejects the few positive cells as noise. The two grids also share a second finding
that is worth more than either verdict: the bar anchor moves measured gross expectancy by
about 0.05R, which is larger than any gross edge either family produced.

What remains is what the user's own brief says remains: the intraday seasonality test as the
last directional candidate, and volatility-scaled sizing as a risk-management question that
can produce a usable result without a directional edge.

## Artefacts

- `PREREGISTRATION.md` — the frozen registration, every operational reading, the neighbour
  table, the bar, the cell count and the deflation.
- `PREREG_HASH.txt` — sha256, byte count, freeze time and the state at freeze.
- `table.md` — four tables: EURUSD, GBPUSD, stability and anchor agreement, anchor diagnostic.
- `results.json` — every run, every statistic, and every trade (entry, exit, gross, net, stop).
- `summary.json` — the derived flags: cost screen, stability, anchor agreement, candidate check.
- `code.zip` — `dl.sh`, `build.py`, `fxlib.py`, `cells.py`, `run.py`, `tablegen.py`,
  `test_sim.py`, `test_patterns.py`, `verify.py`.

Verification: 200 randomly chosen bars re-aggregated from raw M1 rows, 0 mismatches; 138
trades re-simulated minute by minute outside the engine's exit resolution, 0 mismatches;
no trade exits before it enters. 55 synthetic unit checks (28 simulator, 27 pattern) were
passing before the registration was hashed. The registration says "26 checks" for each
suite; that was a miscount on my part, the suites and their pass state are as stated here.
