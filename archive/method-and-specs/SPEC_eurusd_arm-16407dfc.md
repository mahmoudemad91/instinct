# The EURUSD arm of the three-arm book: specification for an MT5 EA

Written 9 December 2026 for handover. Everything below is read off the two builders that produced the
trade file, `sweep_daily_fade.py` and `sweep_reclaim.py`, and off `eurusd_pool.py` which combined them.
All three are attached, and so is `eurusd_pool_trades.csv`, the file the EA is to be checked against.
Nothing here is reconstructed from memory. Where the record does not pin something, section 8 says so
instead of choosing.

## 1. What the pool is

The EURUSD arm is **two separate constructions on one instrument**, run independently and then added into
one daily R series:

- **Leg A, `fadeL10`**: a daily-bar fade of a 10-day extreme. 1,145 trades over 2005-2025.
- **Leg B, `reclaimK10`**: an intraday session sweep and reclaim, **short side only**. 678 trades.

They are not a filter on each other and not a combination rule. Each takes its own trades at 1R each,
and the arm's daily R for a day is the sum of whatever the two legs did that day. The 1,823 trades sit on
1,727 distinct dates and the two legs share 96 dates, 14.2 percent of the reclaim leg.

## 2. Leg A, `fadeL10`, exactly

- **Bars.** Daily bars built by resampling the one-minute London-time series to **calendar days in
  Europe/London, 00:00 to 23:59**. This is not the broker's daily bar. Days with no data are dropped
  before anything else, so the "10-day" lookback counts **available daily bars**, not calendar days.
- **Level.** The prior 10-day high is the maximum of the daily highs of the 10 bars before today
  (indices t-10 to t-1, today excluded). The prior 10-day low is the minimum of those lows.
- **Trigger.** Today's daily **close** above the prior 10-day high, or below the prior 10-day low.
  Strictly above and strictly below; a close exactly at the level takes no trade. One decision per day,
  taken at the London-midnight close of that daily bar.
- **Direction.** Fade. A close above the high is sold; a close below the low is bought. Both sides occur:
  589 long and 556 short of the 1,145.
- **Entry.** At that close, market order. No resting order and no intrabar trigger.
- **Risk and stop.** Risk is **2 times ATR(14) on the same daily bars**, where ATR is the 14-bar mean of
  true range, TR = max(high-low, |high-previous close|, |low-previous close|), and the 14-bar window
  **ends on the signal bar, so today's own true range is included**. The stop sits 2 ATR from the entry
  against the position. The median risk distance is 134 basis points of price.
- **Target.** 1R, that is the entry plus or minus one risk distance. The pool uses the `1R` exit only;
  the builder also produced `2R` and `5D` variants which are **not** in the pool.
- **Time exit.** The position lives at most 5 daily bars. If neither the stop nor the target is touched,
  it exits at the close of the fifth bar.
- **Precedence.** If the stop is touched on bar j and the target on bar wt inside the 5 bars, the stop
  wins whenever j <= wt. When both are touched on the same bar, the stop wins.
- **The stop is not live on the entry bar.** Testing starts on the bar after the entry close, for both
  the stop and the target, in both legs. A trade cannot be stopped out on the bar it was opened on.
- **Skips.** A day with a non-finite or non-positive ATR is skipped, and so is a day whose risk is under
  1 basis point of price. Those are sanity filters, not edge filters.

## 3. Leg B, `reclaimK10`, exactly

- **Bars.** One-minute bars, London time.
- **Session.** 08:00 to 15:59 **Europe/London**, that is the London/New York overlap. A session with
  fewer than **400 one-minute bars** in that window is skipped, and a skipped session also resets the
  "previous session" reference, so the next day has nothing to compare against.
- **Prior level.** The high H1 and the low L1 of the previous qualifying session, measured inside the
  same 08:00-16:00 window.
- **Sweep.** The first bar of today's session whose high is above H1 or whose low is below L1.
- **Side at the sweep bar.** `above` is true when the up-excursion at that bar is at least the
  down-excursion, that is `high - H1 >= L1 - low`.
- **Reclaim.** The first bar at or after the sweep bar whose **close** is strictly inside the prior range,
  `L1 < close < H1`.
- **Executability.** At least one bar must remain in the session after the reclaim bar, otherwise the day
  takes no trade.
- **Entry.** At the close of the reclaim bar, market order.
- **Risk and stop.** Risk is the distance from the entry to the **sweep extreme**, where the extreme is
  the highest high (for an upside sweep) or lowest low from the sweep bar through the reclaim bar. The
  stop sits one risk distance from the entry, on the sweep side. This is a variable stop: median 25.7
  basis points of price, tenth percentile 13.1, maximum 174.
- **Target.** 1R.
- **Exit.** The close of the last one-minute bar before 16:00 London. The position is never held
  overnight. As in Leg A, the stop and the target are tested only from the bar after the entry bar.
- **The depth filter, and the one thing that matters most.** `depth_bp = (extreme - H1) / entry * 10000`
  for an upside sweep, and the pool keeps only rows with `depth_bp > 10`. Because that expression is
  signed against the swept side as coded, the filter keeps **upside sweeps only**. **Leg B is
  short-only**: it sells an upside sweep of the prior session high that closes back inside the range,
  with the sweep at least 10 basis points deep. The median accepted depth is 22.9 bp and the ninetieth
  percentile is 55.8.

## 4. Session and clock, and what the broker sees

Both legs are expressed in true **Europe/London** time. The one-minute source is HistData, whose stamps
are New York local with daylight saving; `m1_lib_fixed.load` localises them to America/New_York and
converts to Europe/London, which is the only chain that reproduces the broker's own entry hours. Do not
add a fixed offset anywhere.

On a FundingPips server that follows the European rule (UTC+2 in winter, UTC+3 in summer), London is
**server minus 2 all year**:

- session 08:00-16:00 London is **10:00-18:00 server**;
- the daily boundary for Leg A is 00:00 London, which is **02:00 server**.

The EA must not use the server's own daily bar for Leg A. If the broker switches DST on the US date
rather than the European date, the offset is +2 or +3 for the weeks in between; the yen leg's
`InpServerDSTRule` input is the same problem and the same fix.

## 5. Cost assumed

**0.55 basis points of price per round turn for EURUSD**, charged once per trade and converted into R:

    cost_R = 0.55e-4 * entry / risk

So it is small where the stop is wide and larger where the stop is tight: a median 0.0041R on Leg A
(134 bp stop) and a median 0.0214R on Leg B (26 bp stop). The figures 0.62 bp and 0.60 bp that appear
elsewhere in the project are GBPUSD and USDJPY; EURUSD is 0.55.

## 6. The data the pool was built from

- **Source.** HistData one-minute archives, `/downloads/data/hist/EURUSD_{year}.zip`, 21 years,
  2005 through 2025, all present.
- **2023 replacement.** The HistData 2023 file is thin, so 2023 is replaced with the FXCM export
  `/downloads/data/fxcm2023/EURUSD_{week}.csv.gz`, 53 weekly files, converted to London time and spliced
  in with duplicate timestamps dropped. Different vendor, same rules.
- **Loader.** `m1_lib_fixed.load('EURUSD', 2005..2025)`, which caches to
  `/downloads/data/m1c_EURUSD_2005_2025.npz`.
- **Reachable.** Yes. Both directories are in the same workspace the EA agent works in, and the loader
  is attached with the builders.
- **Coverage.** Unlike the yen leg there is no pre-2015 hole: Leg A has 630 trades before 2016 and Leg B
  391, and every year 2005-2025 contributes to both.

## 7. Frozen numbers to check the EA against

Per leg, EURUSD only, net of the 0.55 bp cost, 1R exit:

| leg | n | gross | cost (median) | net | win | 2005-2015 | 2016-2025 |
|---|---|---|---|---|---|---|---|
| `fadeL10` | 1,145 | +0.0324R | 0.0043R (0.0041) | **+0.0281R** | 51.6% | n 630, -0.0071R | n 515, +0.0711R |
| `reclaimK10` | 678 | +0.1385R | 0.0243R (0.0214) | **+0.1142R** | 55.3% | n 391, +0.1193R | n 287, +0.1071R |
| **pooled** | **1,823** | | | **+0.0601R** | | | n 802, +0.0840R |

Pooled total +109.6R over 2005-2025. A rebuild should reproduce those counts exactly before any edge
number is believed: 1,145, 678 and 1,823.

## 8. What the record does not pin, stated rather than filled

1. **Leg B is short-only by construction, and that was never a decision.** The depth filter's sign drops
   the downside sweeps. For disclosure only, the downside sweeps at the same 10 bp depth were 562 trades
   at +0.0102R, far weaker, but they were never part of the pool. An EA that implements a symmetric
   sweep-and-reclaim will not reproduce these numbers, and one that does should be labelled as a new
   construction, not this one.
2. **Entry is booked at the signal bar's close with no slippage.** An EA acts on the next tick. The
   0.55 bp is the only allowance in the study, so live fills will be a little worse, most on Leg B where
   the stop distance is 26 bp.
3. **Leg A's same-bar ambiguity is resolved stop-first in the builder.** On daily bars an EA cannot know
   the intrabar order, so the stop-first priority has to be coded deliberately or the trade set will not
   match.
4. **The sweep bar's both-extremes tie-break** (`high - H1 >= L1 - low`) is undecidable at the first
   touch in an EA, the same defect class as the yen leg's.
5. **The 400-bar session minimum and the "one bar must remain" rule** are data-quality and executability
   filters, not edge filters, but they change the trade count, so they must be kept.
6. **The record does not say how the two legs are sized against each other on one account.** The pool is
   an R series with 1R per leg per trade, and that is the only sizing the numbers support. Anything else
   is a new decision.
7. **Leg A's ATR depends on the London-midnight daily bars.** A broker daily bar gives a different ATR
   and therefore a different trade set.
8. **Leg A was not training-selected.** Its 2005-2015 mean is -0.0071R and its whole edge is in
   2016-2025, so the pooled figure mixes one leg chosen on training with one that was not. That is why
   the cleanest single result in the project is `reclaimK10` on its own at +0.1071R held out.
9. **There is no forward record.** This is a backtest on 2005-2025 and nothing has run live.
10. **Whether the arm belongs in the book at all is a separate question.** On its own it trades 14.3
    times per 60 calendar days against a 15 gate, and adding it to the book does not reach the 60-day
    objective. The EA should be built to reproduce a defined rule, not because the rule is promoted.
