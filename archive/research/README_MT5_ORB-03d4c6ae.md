# ORB_London_Book.mq5 — how to run it in MT5

An Expert Advisor for the London opening-range book, ungated, for you to run in MT5's own
Strategy Tester on your own broker's data. Two files:

- `ORB_London_Book.mq5` — the EA, self-contained, no includes.
- `README_MT5_ORB.md` — this file.

It writes nothing to disk. No `FileOpen`, no `FileWrite`, no CSV, no per-trade log, nothing in
`MQL5\Files` or `MQL5\Common`. You can confirm that by searching the source for `File`. The only
record of a run is the Strategy Tester's own report and deals list. `Print()` is off unless you
set `InpVerbose = true`, and it stops after 200 lines even then.

## Loading it

1. In MT5: **File → Open Data Folder → MQL5 → Experts**, drop `ORB_London_Book.mq5` in there.
2. Open MetaEditor (F4), find it in the Navigator, press **Compile** (F7). It is written to compile
   clean: no includes, no deprecated calls, nothing that should raise a warning. If MetaEditor does
   report anything, send us the line number and it gets fixed.
3. Back in MT5, refresh the Navigator (right-click → Refresh) and the EA appears under
   Expert Advisors.

## Running the backtest

1. Open a **GBPUSD** chart. Any timeframe works — the EA reads one-minute bars explicitly — but
   **M1** is the honest choice, because the range and the entry are one-minute events.
2. **Ctrl+R** to open the Strategy Tester. Pick `ORB_London_Book`, symbol **GBPUSD**, period
   **M1**.
3. Modelling: **Every tick based on real ticks** if you have the tick history, otherwise
   **1 minute OHLC**. Do not use "Open prices only" — the entry and the 16:00 exit both happen
   inside a bar and that mode would miss them.
4. Dates: 2016.01.01 to 2025.12.31 to line up with the check sheet.
5. Deposit and leverage as your account has them. Sizing is a percentage of balance, so the
   starting deposit changes the lot sizes, not the trades.
6. Inputs: the defaults are the book as it stands. `InpRiskPercent = 1.25`,
   `InpUseRangeFilter = false`, `InpVerbose = false`, `InpAllowLiveTrading = false`.
7. Start. Then **Results → Deals** tab for the trade list, and the **Report** tab for the summary.

`InpAllowLiveTrading` is a deliberate safety catch: with it false the EA refuses to initialise
outside the Strategy Tester. Leave it false.

## The one input that will be wrong if your broker is unusual

MT5 gives the EA **server** time, not London time. Your MT5 clock reads Cairo time, so the default
is the Egyptian rule:

- `InpServerWinterOffset = 2` — the server's UTC offset when it is **not** on summer time.
- `InpServerDSTRule = SERVER_DST_EGYPT` — clocks go forward at 00:00 on the last Friday of April
  and back at 24:00 on the last Thursday of October. Egypt ran no summer time at all from 2015 to
  2022, so those years are plain UTC+2 all year round, and the EA handles that too.

**How to tell which rule your broker follows, in one line:** find the candle stamped 08:00 London
and read the time MT5 prints above it. 10:00 on every single day of the year means the European
dates (`SERVER_DST_EU`). 09:00 on a day in early April, or 11:00 on a day in the last week of
October, means Cairo time (`SERVER_DST_EGYPT`, the default). The same hour all year with no change
at all means `SERVER_DST_NONE`. If the winter offset is not 2, change `InpServerWinterOffset` too.

With a Cairo server the gap to London is two hours for most of the year, but not in two windows,
and both of them fall inside the trading day:

| Window | London | Cairo | Gap | 08:00 London prints as |
| --- | --- | --- | --- | --- |
| 1 Jan to last Sunday in March | GMT, UTC+0 | UTC+2 | +2 | 10:00 |
| last Sunday in March to last Friday in April | BST, UTC+1 | UTC+2 | **+1** | **09:00** |
| last Friday in April to last Sunday in October | BST, UTC+1 | UTC+3 | +2 | 10:00 |
| last Sunday in October to last Thursday in October | GMT, UTC+0 | UTC+3 | **+3** | **11:00** |
| last Thursday in October to 31 Dec | GMT, UTC+0 | UTC+2 | +2 | 10:00 |

That is about six weeks a year, roughly eleven percent of the days in a ten-year run, and in both
windows an EA that assumes a fixed +2/+3 would trade the wrong hour. That is why this input exists
rather than a constant.

The London offset itself is worked out from the date every time (British summer time runs from the
last Sunday in March to the last Sunday in October, both at 01:00 UTC). No fixed offset is used,
and `TimeGMTOffset` is not used at all, because in the tester it reports your PC's offset rather
than the modelled server clock. New York daylight saving is handled too, including the weeks each
year when Europe and the US change on different dates.

One limit worth knowing: before 2015 Egypt did have summer time, on different dates (it ended in
August or September in 2004-2010, and ran as two split periods in 2014). `SERVER_DST_EGYPT` treats
every year before 2023 as no summer time, which is correct for 2015-2022 and for the 2016-2025 run
the check sheet covers, but a run starting before 2015 would be an hour out in those older summers.

## What the deals list should look like

- **About one trade per trading day.** Over 2016-2025 the book takes roughly 240 trades a year on
  cable. If you get a small fraction of that, the session hours or the server offset are wrong,
  not the strategy.
- **Two deals per trade**: one entry, one exit. The entry deal carries the comment `ORB entry`
  when a stop order filled, or `ORB open-through` when the market was already past the level at
  09:00 and the EA had to take it at the open.
- **Entry time between 09:00 and 16:00 London.** On a Cairo server that prints as 10:00-17:00 for
  most of the year, 09:00-16:00 between late March and late April, and 11:00-18:00 in the last days
  of October. The clock table above says why.
- **Every trade has a stop loss** on it, at the opposite extreme of the opening range, and **no
  take profit**. The stop is never moved.
- **Exits are either `sl` or `ORB exit`.** `sl` means the range extreme was hit. `ORB exit` means
  the clock got there first and the position was closed at 16:00 London.
- **Volume varies trade to trade.** It is 1.25% of balance divided by the stop distance, so a
  20-pip range trades several times the size of an 80-pip range. On a 10,000 account that is
  roughly 0.6 lots at a 20-pip stop and 0.15 at an 80-pip stop.
- **One position at a time.** The second stop order is cancelled the moment the first fills, so a
  whipsaw day cannot give you two trades.

## Where this can differ from the check sheet, and why

These are the places the specification cannot be reproduced exactly in an EA. They are listed
rather than fixed, because fixing them would mean changing the rules.

1. **Both extremes inside one minute bar.** The spec says: use the midpoint tie-break, whichever
   side price is on relative to the midpoint at the close of that bar. An EA cannot do that,
   because the close of the bar is not known until after the bar has already traded through both
   levels. What the EA does instead is take whichever level the price reached first and cancel the
   other order. On those rare days it can take the opposite side from the book. The midpoint rule
   exists only because a bar-only model cannot see the sequence inside the bar; a live feed can.
2. **Fills are at your broker's bid and ask, not at a mid price.** A long enters at the ask, so
   its entry sits about one spread above the book's mid-based entry, and a short exits at the ask.
   The book's own numbers charge trading cost separately, so do not expect the two to agree to the
   pip.
3. **Gaps through the level.** The model fills at the bar's open when the bar opens past the level.
   The EA uses a real stop order, so the fill is whatever MT5's tester gives you on that bar, which
   is the order price or the open depending on the modelling mode. On the book's own tape this
   happened on 2.4% of trades at a mean of 0.09bp, so it is small but it is not zero.
4. **The 16:00 exit price.** The book's stored series exits at the close of the 15:59 bar. The EA
   closes at the first tick at or after 16:00 London, which is the open of the 16:00 bar. Same
   minute, a few tenths of a pip apart, and it matches the wording of the forward spec.
5. **A day with missing one-minute bars is skipped.** The book needs at least 55 one-minute bars in
   the 08:00-09:00 window; below that the EA skips the day rather than guess. Note that this is the
   book's own rule, so a morning with a five-minute hole still trades, on the narrower range those
   bars give. If you would rather skip any day with a hole, that is a change to the rule, not a
   bug fix.
6. **Sizing floors, it does not round.** Lots are rounded down to your broker's lot step, so risk
   is at or just under 1.25%, never over. If 1.25% of the balance cannot buy the minimum lot at
   that stop distance, the trade is skipped rather than over-risked. On a small deposit that
   matters: use a realistic starting balance.
7. **Longs or shorts switched off.** If you switch one side off and that side breaks first, the EA
   still places the other stop order and takes at most one trade that day. The book has no
   directional switch, so this only matters if you change the inputs.

## The filter input

`InpUseRangeFilter` is **off** by default and should stay off for the check sheet, because the
sheet is from the ungated book. With it on, the EA keeps a day only when the previous day's range,
divided by the mean range of the 20 days before it, exceeds `InpFilterThreshold` (1.0 by default).
The daily ranges are built from one-minute bars on a 17:00 New York day boundary, the book's own
daily convention.

Be clear about what that is: a re-derivation from your feed, strictly backward-looking, not the
stored series. The stored gate is the thing under suspicion tonight, so do not compare a filtered
run against the stored board and conclude anything from the difference.

## What I did not change

Everything in the specification is implemented as written, including the parts listed above. The
one place I had to depart from it is the midpoint tie-break, and that is because it cannot be
executed, not because I disagreed with it.

One thing worth saying plainly: this EA is a fidelity harness, not a trading system. The tester
only tells you whether the same trades exist on your feed at the same times. It cannot tell you
whether the edge is real, and the ungated book is the version with no filter at all.
