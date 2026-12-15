# Index daily search, pre-registration v1

Frozen 12 Dec 2026, before any cell was run. No cell has been run on real data.

- Grid: `grid_v1_canonical.json`, sha256 `a595cecc9ea0fd1ec5eef34dd90ddfc6c98669998ff5cc62f00cdbfc5086c80e`
- Engine: `engine_v1.py`, sha256 `e0342da72f97fd98871a7f4c923f02e89915161a1e2300b7ec7e2701650d0347`
- Amended candidate (not registered): `grid_v1a_canonical.json`, sha256 `8c966e899bc4eb90f4385447e9bb2045f4e3d2808255bd0541dbc8e91a55bf9d`

## Why this shape

The programme established that a rule refreshing daily across many instruments must decide something new every day, and the only new information each day is a small move, so its natural stop is tight and the spread eats it. A wide stop claims a large move and therefore trades rarely. The admitted shape is the overlap: one decision per instrument per day, one position at a time, a stop of at least 1.5 ATR, a hold of a day to a few days, and the index cost regime where there is no commission and the spread is 0.28 bp on US30 and 0.38 to 1.15 bp on NAS100.

## The grid (40 cells)

5 entries x 2 stop multiples (2.0, 3.0 ATR20) x 2 time exits (10, 20 days) x 2 direction modes (long only, both).

Entries, all read off a completed daily bar, all entered at the next day's first M1 open:

1. `donchian_break_55` close above the prior 55-day high / below the prior 55-day low
2. `donchian_break_20` same at 20 days
3. `rsi2_reversion` RSI2 below 10 long / above 90 short
4. `trend_momentum_200_20` close above SMA200 and above the close 20 days ago / the mirror for short
5. `compression_inside_day` day range under 0.75 ATR20, long if close above the day midpoint, short if below

Exits: fixed stop at entry, or the close of the tenth / twentieth held day, whichever comes first. The stop is checked intrabar on M1 in chronological order. A gap through the stop fills at the open and the loss is taken.

No trailing stop, no target, no re-entry on the day of an exit, no pyramiding, one position at a time per instrument, so every trade is one sequential bet and the trade count is the effective bet count.

Warmup 210 daily bars and one common evaluation window for every cell, so trade counts are comparable across cells.

## Costs

No commission. Round turn in points = measured spread at the entry minute + 2.0 points of slippage. Cost in R = that divided by the stop distance in points.

ASSUMPTION A1: the spread column is zero before 2023-07-17. For those trades the median measured spread of the same hour-of-day bucket over the measured period is imputed, and every such trade is flagged. About four and a half of the seven years carry an imputed spread, so the pre-2023 cost arithmetic is an assumption rather than a measurement and no result may be presented as measured cost.

Stress case: spread + 4.0 points, reported beside the base case. It never selects a cell; it flags one as untestable.

## Bar

Bonferroni over the 40 registered cells at one-sided alpha 0.05 gives t > 3.023.

The programme bar of Sharpe 1.43 over the evaluation window is stricter here: over the 6.17-year evaluation window it is t > 3.551. The binding bar is therefore 3.551, and the multiplicity adjustment adds nothing beyond it at 40 cells.

Nomination requires all four: at least 80 closed trades; net mean R above zero; t above the binding bar; and the identical parameters net positive on at least one second index.

Kill number: the t statistic of net mean R. A cell below the bar is dead and stays in the ledger as dead.

## Power arithmetic, stated before results

Maximum trades a cell can produce at one position at a time over 1554 evaluation days: 259 at a 5-day hold, 141 at 10 days, 74 at 20 days.

So every 20-day cell is capped below the 80-trade count floor by construction, and 20 of the 40 cells cannot nominate whatever they show. That is a defect in v1 as frozen, found before any run.

Required mean net R per trade at the binding bar, assuming a 1R trade dispersion: 0.397R at 80 trades, 0.299R at 141, 0.221R at 259, 0.118R at 900.

A daily index rule that averages 0.10R net per trade would need about 900 trades to clear the bar. Seven years of daily data with multi-day holds cannot supply that. The honest expectation, written down before the run, is that the count arithmetic binds before the market does.

`grid_v1a_canonical.json` keeps everything and moves the time exits to 5 and 10 days so all 40 cells can reach the floor. It is prepared and hashed but not registered. If it is adopted, v1 is not run at all and v1a is the registered grid, with the same 40 cells and the same bar.

## Logging

Every cell is written to one ledger with its parameters, trade count, gross and net mean R, dispersion, t, annualised Sharpe, max drawdown in R, hit rate, share of imputed spreads and stop-exit count. Losing cells are logged the same as winning ones.

## Labelling

Nothing here is out of sample. 2016-2025 is spent at programme level. This is development on seen data, and a nomination goes forward as a candidate, never as a verdict.

Already spent on this panel and excluded from the grid: the opening range cell 90/16 (+0.0214R net), the reclaim at k=10bp (-0.1081R), the transposed close book (-0.0120R), and the session opening range family generally.

## Amendment rule

Any change after the first run is registered as a new grid id with its own count. v1 results stay in the ledger unchanged.

## Engine smoke test

`engine_v1.py` was exercised on 487,500 synthetic M1 bars (not real data, no result). Checks passed: no overlapping trades within a cell (0 of 2,428), stop exits settle at -1.00R less cost, the spread-imputation path runs, and all 40 cells log.
