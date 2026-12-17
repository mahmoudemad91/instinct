# MondayLongEA

An MT5 Expert Advisor that reproduces a long-only EURUSD weekly strategy: one
market buy per week, a 30 pip stop, a 30 pip target, and a time exit if neither
level is hit. One position at a time. No averaging, no grid, no martingale, no
trailing stop, no break-even, no partial close.

Files:

- `MondayLongEA.mq5` - the EA, one file, standard library only (`Trade/Trade.mqh`).
- `README.md` - this file.

## Install

1. In MetaTrader 5: **File > Open Data Folder**.
2. Copy `MondayLongEA.mq5` into `MQL5/Experts/` (a subfolder such as
   `MQL5/Experts/mt5-ea/` is fine).
3. Open MetaEditor (F4), open the file in the Navigator, press **F7** (Compile).
   It should report `0 errors, 0 warnings`.
4. Back in the terminal, right-click the Navigator > Expert Advisors > Refresh.

## Attach

- Open a **EURUSD** chart. Any timeframe works: every decision is made from D1
  bars and live ticks, so the chart period changes nothing. **D1** is the easiest
  to watch.
- Drag the EA on, tick **Allow Algo Trading**, and check the smiley in the
  top-right corner is not greyed out.
- One chart per account. Running two copies with the same magic number on the
  same symbol will make them fight over the same position.

## Inputs

| Input | Default | What it does |
| --- | --- | --- |
| Entry mode | First tick of the week | `First tick of the new trading week` enters on the first tick at or after the week's first D1 bar opens. `Close of the Monday daily bar` enters on the first tick after that bar closes. |
| Exit mode | Friday session end | `Friday session end` closes a trade that hit neither level at the Friday close. `Fixed number of daily bars` closes it after N completed daily bars. |
| Bars to hold | 4 | Used only by the fixed-bars exit. |
| Stop loss in pips | 30 | Distance below entry. A pip is derived from the symbol digits: 0.00010 on a 4- or 5-digit EURUSD feed. |
| Take profit in pips | 30 | Distance above entry. |
| Risk percent of balance | 1.0 | Balance risked per trade. Drives the lot size from the stop distance, tick value and tick size, rounded down to the volume step, clamped to min and max volume. |
| Friday exit hour (server time) | 23 | Used only by the Friday exit. The trade also closes at the broker's own Friday session end if that comes first. |
| Magic number | 20250101 | Written on every order and used to recognise the EA's own positions. |
| Slippage in points | 20 | Maximum deviation on the market order and on the close. |
| Close any position before a new week | true | Safety switch: a position still open from an earlier week is closed at the first tick of the new week. |
| CSV log file name | EA_MondayLong_log.csv | Written under `MQL5/Files`. |
| Print log to Experts tab | true | Mirrors the log lines to the Experts tab. Errors are printed either way. |

## Where the log lands

- Live chart: `<terminal data folder>/MQL5/Files/EA_MondayLong_log.csv`.
- Strategy Tester: `<terminal data folder>/Tester/Agent-<id>/MQL5/Files/EA_MondayLong_log.csv`.
  The tester uses its own sandbox, so the live file is not touched.

The CSV header is written once, when the file is empty, and every row is flushed
to disk as it is written. Columns, in order:

`ticket, entry_time, entry_price, exit_time, exit_price, lots, stop_pips, target_pips, exit_reason, pips_result, profit, balance_after`

Times are server time as `YYYY.MM.DD HH:MM`. `exit_reason` is `SL`, `TP`, `TIME`
(the Friday or fixed-bars exit) or `MANUAL` (the new-week safety switch).
`pips_result` is the signed price difference divided by the derived pip size. It
is **gross**: it contains no commission and no modelled round-trip cost.

## Three things to check before trusting the results

1. **The pip size line.** The first line in the Experts tab is the header:

   `MondayLongEA | symbol=EURUSD digits=5 pip=0.00010 tickValue=... volumeStep=... accountCcy=... stopsLevelPts=...`

   `pip` must be `0.00010` and must match `digits`. A 4-digit feed gives
   `digits=4 pip=0.00010`; a 5-digit feed gives `digits=5 pip=0.00010`. If you
   ever see `pip=0.00001`, the pip derivation is wrong for that feed and every
   stop, target and pips figure in the CSV is wrong by 10x. This is the single
   most common way a comparison goes silently off.

2. **The broker's stop level.** The same startup block prints
   `broker StopsLevel N points, stop distance M points: ok` or an `ERROR:` line.
   If `StopsLevel` is not smaller than 300 points (30 pips), the EA logs the error
   and refuses to trade rather than sending an order whose stop would be
   rejected, which would leave an unprotected position open. If you see that
   error, the comparison cannot be run on that account at all.

3. **Real ticks in the Strategy Tester.** The entry is "first tick of the week",
   so it needs intraday tick data. In the tester choose
   **Every tick based on real ticks**. `Open prices only` will fill the entry at
   the day's open, not at the first tick, and `1 minute OHLC` will fill it at the
   first minute's open; both quietly change the entry price on every trade.

## What our simulation says

1,326 weeks of EURUSD, 2001-2025, with a 1.8 pip round-trip cost:

| Variant | Win rate | Gross pips per trade | Joint two-phase pass rate |
| --- | --- | --- | --- |
| First tick of the week (default) | 50.1% | +0.10 | 37.6% |
| Monday bar close, 4-bar hold | 48.9% | -0.56 | 8.7% |

The joint pass rate is measured against an 8% then 5% target with a 10% static
floor. Time exits fire on under 1.5% of trades, so almost every trade ends on the
stop or the target, and the strategy's result is dominated by the entry price.

The simulation's gross figures already include the 1.8 pip round trip. The EA
reports raw fill-to-fill pips, so expect the CSV average to sit about 1.8 pips
above the simulation's number, less whatever spread and commission your account
actually charges.

## Where this EA cannot match the simulation exactly

- **Entry price.** The simulation used a single price per week. The EA fills at
  the ask of the first tick it sees, plus any slippage up to the slippage input.
  On a real feed those differ, and a 30 pip stop/target pair is sensitive to a
  fraction of a pip.
- **Entry timing window.** The trigger is a moment, not a state: the entry is
  attempted only within 5 minutes of the week's first D1 bar opening (or of the
  Monday bar closing). A terminal started later in the week therefore does not
  enter late, which is what a restart mid-week must not do.
- **The 1.8 pip round trip is a simulation assumption.** The EA does not model a
  cost; it records the prices it actually got. Compare costs, not just pips.
- **Week boundary.** The boundary is the open time of the week's first D1 bar as
  your broker stamps it, not Monday 00:00. A broker that opens Sunday 23:00 will
  produce a week start on Sunday, and a Monday holiday will move it to Tuesday.
  The simulation presumably used a fixed weekly grid.
- **Monday bar close mode on a Monday holiday.** If the week's first daily bar is
  not a Monday, the EA skips that week's entry and says so in the log, rather
  than entering on the Tuesday bar.
- **Friday exit.** The trade closes at the configured server hour or at the
  broker's own Friday session end, whichever is first. If a broker closes before
  the configured hour and the session table is unavailable, the trade is carried
  to the next week's first tick and closed by the safety switch, which is logged
  as `MANUAL`, not `TIME`.
- **Fixed-bars exit.** "Four daily bars after entry" is counted as four
  *completed* D1 bars opened after the entry, so a first-tick entry on Monday
  exits at the first tick after Thursday's bar closes.
- **Restart guard.** The "already entered this week" flag is a terminal global
  variable (`MondayLongEA_<symbol>_<magic>_entered_week`). It survives a terminal
  restart. If you want to force a fresh start, delete that global variable in the
  terminal (Tools > Global Variables), or change the magic number.
