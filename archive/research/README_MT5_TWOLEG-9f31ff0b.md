# Two-leg London opening-range book, for the MT5 Strategy Tester

One expert file, two charts. GBPUSD runs a 60-minute range at 0.80% risk;
USDJPY runs a 90-minute range at 0.40% risk. Same rules on both, same file.

## Files

| File | What it is |
|---|---|
| `ORB_TwoLeg_Book.mq5` | the expert. One file, both legs. |
| `ORB_TwoLeg_GBPUSD.set` | inputs for the cable chart: 60 minutes, 0.80%, magic 20261260 |
| `ORB_TwoLeg_USDJPY.set` | inputs for the yen chart: 90 minutes, 0.40%, magic 20261290 |
| `CHECK_SHEET_TWOLEG.md` | five dates with expected prices, to hand-check a run |

## Which file on which chart

| Chart | Range | Risk | Magic | Inputs file |
|---|---|---|---|---|
| GBPUSD, M1 | 08:00-09:00 London (60 bars) | 0.80% of balance | 20261260 | `ORB_TwoLeg_GBPUSD.set` |
| USDJPY, M1 | 08:00-09:30 London (90 bars) | 0.40% of balance | 20261290 | `ORB_TwoLeg_USDJPY.set` |

The magic numbers have to differ. If they match, the two charts will cancel
each other's orders and the run will look like a strategy that trades every
other day.

## Loading it

1. In the terminal: File > Open Data Folder, then `MQL5\Experts`. Copy
   `ORB_TwoLeg_Book.mq5` there.
2. Open it in MetaEditor and press F7. It should compile with 0 errors and 0
   warnings. **I could not compile it for you**: there is no MetaEditor where I
   built it, so the first compile is yours. If it complains, send me the line.
3. Put the two `.set` files in `MQL5\Presets`, or load them straight from the
   Strategy Tester's Inputs tab with the Load button. After loading one, glance
   at the Inputs tab and check the two values that matter: `InpServerDSTRule`
   should read `Europe` and `InpRiskPercent` should read the leg's figure. A
   `.set` file stores the clock rule as a number, and if the terminal did not
   take it you would see the wrong rule rather than an error.

## Running it

Strategy Tester, Ctrl+R:

- Expert: `ORB_TwoLeg_Book`
- Symbol: `GBPUSD` for the first run, `USDJPY` for the second
- Period: **M1**. Not optional. The range is counted in one-minute bars.
- Model: *Every tick based on real ticks* is the honest one, because the entry
  and the stop are resting orders and the tester fills them from ticks. *1
  minute OHLC* is much faster and gives the same prices on the five check-sheet
  dates, but it decides intrabar order from the OHLC shape, so on a bar that
  touches both the entry and the stop it can pick the wrong one.
- Dates: 2016.01.01 to 2025.12.31.
- Deposit: any figure you like, but use the same one for both runs. The lot
  size follows the deposit; R does not.
- Load the matching `.set` before each run.

Then run the tester's own report. Nothing else is produced.

## What the output should look like

Per chart, per day at most one entry and one exit. Specifically:

- Two entry deals on the same day means the OCO cancel failed. That would be a
  bug, not a strategy result.
- The entry price sits at the range extreme, or beyond it when the bar opened
  through the level. It should never be inside the range.
- The exit is either the opposite extreme (stop, so -1R, or worse than -1R when
  the stop itself was gapped through) or the 16:00 London bar (time exit).
- No trade held past 16:00 London. If the deals list shows one open after that,
  the exit order failed and I want to know.

Ten years of daily trades is roughly 2,430 sessions on the yen leg and 2,570 on
cable. A run showing 500 deals has a session-detection problem; a run showing
20,000 has a duplicate-order problem.

## How to read the result

R is the unit, not money. R = (exit - entry) x direction / (entry - stop), so a
clean stop-out is -1.00R and the time exit is whatever the day gave. The cable
leg risks 0.80% and the yen leg 0.40%, so at the same R the cable leg makes
twice the money: compare the two legs in R, and only add them up in money if
you care about the account curve.

Spread and commission are not in the book's R. Expect every R in the tester to
be a little worse than the check sheet, and expect the difference to matter more
on the yen leg, where the spread is a larger share of a 30-pip range.

## Checking a run against the book

`CHECK_SHEET_TWOLEG.md` has five dates with the range, entry, stop, exit, pips
and R for both legs, chosen so each row tests something specific. Open the two
charts on those dates and compare. The prices are the check; the R will differ
by the costs above.

## Two places an EA cannot copy the book exactly

Both are in the file header as well. Neither is hidden in the numbers.

1. **The both-extremes tie-break.** When one one-minute bar touches both the
   range high and the range low, the book takes the side given by the bar's open
   against the range midpoint. An EA cannot: at the first touch it does not know
   whether the other extreme will also be touched before the bar closes, so it
   takes whichever level price reaches first and cancels the other. On the
   book's own bars this is **two sessions in ten years, both USDJPY**
   (7 July 2017 and 7 October 2022). Cable has none.
2. **The 470-bar session filter.** The book drops a day when the whole
   08:00-16:00 window holds fewer than 470 one-minute bars. At 09:00 the
   afternoon does not exist yet, so the EA applies the same 98% density to the
   part of the session that has elapsed, and the input is `InpMinSessionBars`
   (default 470, set it to 0 to turn it off). Measured on ten years: the
   proportional test admits 116 cable and 113 yen sessions the book drops, and
   **none of them produce a trade** - they are half-days whose range never
   breaks. So it changes no result; it is there so you can see it and raise it
   if a broker's history turns out thin.

## The broker clock

The EA never uses a fixed offset and never uses `TimeGMTOffset`, which in the
tester reports your PC's offset rather than the modelled server clock. It works
the London offset out from the date on every tick, and gets the server's own
clock from two inputs:

- `InpServerWinterOffset` = 2 (server is GMT+2 in winter)
- `InpServerDSTRule` = European (GMT+3 from the last Sunday in March to the last
  Sunday in October)

That is the default in both `.set` files and it is right for a broker on
GMT+2/GMT+3, which is what the model run assumes.

To tell which rule your server follows, find the candle stamped 08:00 London
and read the time MT5 prints above it:

- **10:00 all year** - European. Leave it as it is.
- **09:00 in early April, or 11:00 in the last week of October** - Cairo time.
  Set `InpServerDSTRule` to `SERVER_DST_EGYPT`.
- **the same hour all year** - `SERVER_DST_NONE`, and set the offset to whatever
  that hour implies.

Getting this wrong shifts the whole session by an hour and quietly changes every
number, so it is worth the two minutes.

## What it writes

Nothing. There is no file I/O anywhere in the source: no `FileOpen`, no
`FileWrite`, no `FileFlush`, no CSV, no per-trade log, no terminal global
variables. Nothing appears in `MQL5\Files` or `MQL5\Common`. The Strategy
Tester's report and deals list are the only output. `Print()` runs only when
`InpVerbose` is true and stops for good after 200 lines.

## The inputs

The inputs that change behaviour are: range minutes, exit hour, risk percent,
magic number, session-bars filter, and the two broker-clock values. Nothing
else is exposed. The two that remain are not behaviour switches: `InpVerbose` only
allows a log to print, and `InpAllowLiveTrading` is the lockout described
below.

## Trading outside the tester

`InpAllowLiveTrading` is false. With it false the EA refuses to send any order
unless it is running in the Strategy Tester, so a stray attach to a live chart
does nothing. Turn it on only when you mean to.

## Sizing

Lots come from the risk percentage and the stop distance, using the symbol's
tick value and tick size, then rounded down to the lot step and clamped to the
broker's minimum and maximum. If the result is zero the trade is skipped rather
than rounded up, and if the range is inside the broker's minimum stop distance
the day is skipped, because the stop order could not be placed.

## Not proven yet

I have not run this in MetaTrader. What is checked is the logic: a separate
Python mirror of this EA's rules, run over 2016-2025 against the model book for
both legs, agrees trade for trade on direction, entry and exit. That is a check
of the rules, not of the MQL5. The compile and the first tester run are yours,
and I would like the first discrepancy you see rather than a summary.
