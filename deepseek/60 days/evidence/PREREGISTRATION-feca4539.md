# Pre-registration: gross edge versus round-turn cost as a function of horizon
# EURUSD and GBPUSD, four horizons

registration_id: FX-HORIZON-COST-2026-12-17
status: FROZEN BEFORE ANY STATISTIC OF THE TEST WAS COMPUTED
created_at_utc: (recorded in the hash log at freeze)

Nothing in this file was added, removed or changed after a result was seen. No
horizon, instrument, parameter, filter or variant outside this file was run. If a
cell fails for a mechanical reason it is reported NOT RUN, never replaced.

## 1. The question

Does R-normalised gross expectancy on a price-only entry rise faster than
R-normalised round-turn cost as the holding horizon lengthens, on EURUSD and
GBPUSD? This is a measurement of the ratio of available edge to cost by horizon,
not a search for a strategy.

The entry rule below is a measuring instrument. It is deliberately the simplest
rule that produces a trade in both directions on every bar, it is not a candidate
strategy, and no result here should be read as "this rule works at horizon X".
Its only job is to produce a large, unbiased, cost-comparable sample of
directional bets at each horizon so that gross R and cost R can be measured on
the same footing.

## 2. Cells (fixed, eight of them)

Horizons: M15, H1, H4, D1. Nothing else. No other timeframe, no interpolation.

1. EURUSD M15      5. GBPUSD M15
2. EURUSD H1       6. GBPUSD H1
3. EURUSD H4       7. GBPUSD H4
4. EURUSD D1       8. GBPUSD D1

Each cell is reported for the full sample 2003-2025 and for the hold-out
2017-2025. The in-sample period is 2003-2016 and is reported for context only;
the decision rule uses the full sample and the hold-out.

## 3. Data

Source: HistData.com free M1 ASCII quotes, one file per instrument-year, 46
files (EURUSD and GBPUSD, 2003 through 2025). Vendor row format:
`YYYYMMDD HHMMSS;open;high;low;close;volume`, semicolon separated.

Why 2003: the vendor's 2001 and 2002 EURUSD/GBPUSD files are missing whole
weekdays, which would bias both the bar construction and the cost ratio. This
matches the exclusion used in the earlier H4 work on the same data. 2026 is
excluded because the sample closes at 2025-12-31.

Cleaning: duplicate timestamps dropped (first kept), sorted ascending, rows with
non-positive or non-finite prices dropped, rows with high < low dropped. No other
filtering, no outlier removal, no smoothing, no gap filling.

### 3.1 The clock

The vendor documents a fixed EST stamp. The stamp is in fact New York local time
including daylight saving. Every stamp is therefore interpreted as
America/New_York local time and converted to UTC with the real DST calendar
(zoneinfo, historical US rules). No fixed offset is used anywhere.

This is validated on the data, after the freeze, in two ways reported with the
results: (a) the weekly gap boundaries, which must land on Friday 16:59 and
Sunday 17:00 on the stamped clock in both January and July; (b) the release
minute of the US employment report, which must land at 08:30 on the stamped
clock. No acceptance threshold is set on either check; both are reported as
figures. A prior run of the same check on this vendor's data gave 67.7 percent of
months within 08:29-08:31 on EURUSD and 61.6 on GBPUSD, with the misses
concentrated in sparse files and in months where the 08:30 bar is absent; that is
the expected figure, not a failure.

### 3.2 Bar construction

All bars are built on the FX day grid, anchored at 17:00 New York local time
(the daily rollover), converted to UTC per day through the DST calendar. This
makes M15, H1, H4 and D1 alignments identical in construction and gives a D1 bar
that is a real trading day rather than a UTC calendar day split through the New
York afternoon.

A bar exists only if it contains at least one M1 quote. Bars are not filled,
interpolated or carried forward. Bars whose expected length is incomplete
(holidays, the 23- and 25-hour DST days) are kept as built; the 25-hour day's
extra hour falls into the day's last bar.

## 4. The entry rule (measuring instrument, fixed)

Direction is the sign of the prior bar's return: at the close of bar t,
d = sign(close(t) - close(t-1)). If the return is exactly zero there is no trade.

Entry at the close of bar t. Long if d > 0, short if d < 0.
Stop: 1 x ATR at entry. Target: 2 x ATR at entry (2R). R = the stop distance.
Exit if neither is touched: at the close of bar t+1, i.e. the position is held
for exactly one bar of the entry horizon and then closed at market.

ATR: Wilder's ATR(14) computed on the bars of the entry horizon, true range
including gaps between bars, using closes of the same horizon's bars. A trade
requires a defined ATR, which requires 14 completed bars.

Every bar that satisfies the above produces a trade. Trades may overlap (at M15
a new trade starts every 15 minutes regardless of open positions); each is
counted and measured independently. There is no position limit, no equity curve,
no compounding, no daily loss stop, no risk sizing: those belong to a strategy
test, and this is not one.

If the bar t+1 slot is missing (weekend, holiday, data gap), the trade is not
taken, because there is no defined exit. Trades are counted only where the full
holding window exists in the data.

Exit path resolution uses the M1 quotes inside the holding bar, minute by minute.
The stop is tested before the target inside the same minute (conservative). A bar
that opens beyond a level fills at the open, not at the level.

## 5. Costs (fixed, in price, converted to R by the trade's own ATR)

Spread, charged once round turn: EURUSD 1.0 pip, GBPUSD 1.5 pips.
Slippage: 1.0 pip per side, 2.0 pips round turn.
Commission: USD 5 per standard lot round turn = 0.5 pip at USD 10 per pip per lot.
Transaction cost per round turn: EURUSD 3.5 pips, GBPUSD 4.0 pips.

cost_R(trade) = transaction_cost_price / ATR(trade).

Swap: charged per rollover crossed, at 0.4 pip per night in the adverse direction
for every trade, applied to D1 trades once each (one rollover per holding day) and
to intraday trades only when the holding window strictly contains the 17:00 New
York rollover. This is an upper bound on the swap component in both directions,
because it charges the direction that earns carry as if it paid. No rate series is
used, because none was reachable from the research environment; the swap line is
reported separately and never exceeds 0.01R at any horizon, so it cannot change
the verdict.

net_R = gross_R - cost_R - swap_R.

## 6. What is reported per cell

trade count; win rate (gross_R > 0); mean gross_R; standard deviation of gross_R;
t of mean gross_R against zero; a Newey-West t of the same mean with lag equal to
the horizon length in bars, because overlapping trades are serially dependent;
mean and median cost_R; median ATR in pips; mean net_R and its t; and the same
for the 2017-2025 hold-out.

The plain t is the decision statistic because that is the bar as given. The
Newey-West t is reported next to it so that the reader can see how much of the
significance is overlap.

## 7. The bar (fixed in advance)

A horizon counts as tradeable only if, in the full sample 2003-2025:

  mean gross_R > mean cost_R   on BOTH instruments, and
  t(mean gross_R) >= 2.0       on BOTH instruments,

and in the hold-out 2017-2025:

  mean net_R > 0               on BOTH instruments.

All three conditions on all four counts, or the horizon is not tradeable. No
horizon is exempt. No multiplicity correction is applied across the four
horizons, because the question is whether the ratio improves monotonically with
horizon, not whether any single horizon is a discovery; the per-horizon bar is
therefore stricter than a corrected one in the direction that matters here (it
demands both instruments and both periods agree).

## 8. What this design cannot establish (stated in advance)

1. A single mechanical entry rule measures the cost ratio at each horizon. It
   does not establish that a better entry exists at any horizon, nor that the
   gross edge measured here is the best available at that horizon.
2. Overlapping trades make the plain t optimistic; the Newey-West figure is the
   honest one and is reported alongside.
3. D1 has few trades per year relative to the intraday cells, so its confidence
   intervals are wide. This is reported rather than smoothed.
4. Swap is modelled as a constant adverse charge, not from a rate series.
5. Costs are fixed at one broker-like level for the whole 2003-2025 period. Real
   spreads were wider before 2008 and tighter after 2019; the fixed level is the
   one used by the earlier work on this programme, and is kept for comparability.
