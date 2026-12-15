# The EURUSD arm of the three-arm book: frozen specification for an MT5 EA

Written 9 December 2026 for the build. Everything below is read off the two builders that produced the
trade file (`sweep_daily_fade.py`, `sweep_reclaim.py`) and off `eurusd_pool.py`, which combined them.
The upstream handover note `SPEC_eurusd_arm-16407dfc.md` is the source; this sheet fixes the parameters
an EA needs and records the three places where an EA cannot equal the builder.

## What the arm is

Two separate constructions on EURUSD, run independently and added into one daily R series. They are not a
filter on each other. Each takes its own trades at 1R each; the arm's R for a day is the sum.

| leg | name in the pool | trades 2005-2025 |
|---|---|---|
| A | `fadeL10` | 1,145 |
| B | `reclaimK10` | 678 |
| pooled | | 1,823 on 1,727 dates |

The two legs share 96 dates, 14.2 percent of the reclaim leg.

## Leg A, `fadeL10`, every parameter

| parameter | value |
|---|---|
| Bars | daily, built by resampling the one-minute London series to **calendar days 00:00-23:59 Europe/London**; empty days dropped first |
| Lookback | 10 available daily bars, `t-10 .. t-1`, today excluded |
| Level | prior 10-day high = max of those highs; prior 10-day low = min of those lows |
| Trigger | today's daily **close** strictly above the high, or strictly below the low. At the level, no trade |
| Direction | fade: a close above the high is sold, a close below the low is bought |
| Entry | market, at that close. No resting order, no intrabar trigger |
| Risk | **2 x ATR(14)** on the same daily bars, TR = max(H-L, abs(H-prevC), abs(L-prevC)), the 14-bar window **includes the signal bar** |
| Stop | 2 ATR from entry, against the position |
| Target | 1R, that is entry +/- one risk distance |
| Time exit | at most **5 daily bars**; if neither level is touched, exit at the close of the fifth |
| Precedence | stop wins when the stop bar index <= the target bar index, including same bar |
| Not live on entry bar | stop and target are tested from the bar **after** entry, in both legs |
| Skips | non-finite or non-positive ATR; risk under 1 basis point of price |
| Warm-up | the builder starts at daily index 24, so the first 24 daily bars produce no trades |
| Median risk | 134 bp of price |

## Leg B, `reclaimK10`, every parameter

| parameter | value |
|---|---|
| Bars | one-minute, London time |
| Session | 08:00-15:59 Europe/London |
| Session filter | fewer than **400** one-minute bars in the window skips the day **and resets the previous-session reference**, so the next day has nothing to compare against |
| Prior level | H1 = high, L1 = low of the previous qualifying session, measured in the same 08:00-16:00 window |
| Sweep bar | the first bar of today's session with `high > H1` or `low < L1` |
| Side at the sweep bar | `above = (high - H1) >= (L1 - low)` |
| Reclaim | the first bar at or after the sweep bar whose **close** is strictly inside, `L1 < close < H1` |
| Executability | at least one bar must remain after the reclaim bar, else no trade |
| Entry | market at the close of the reclaim bar |
| Risk | distance from entry to the **sweep extreme**: the highest high (upside sweep) or lowest low (downside sweep) from the sweep bar through the reclaim bar |
| Stop | one risk distance from entry, on the sweep side. Variable: median 25.7 bp, p10 13.1, max 174 |
| Target | 1R |
| Exit | close of the last one-minute bar before 16:00 London. Never held overnight |
| Depth filter | `depth_bp = (extreme - H1)/entry * 10000`, keep only **> 10** |
| **Short-only** | that signed filter keeps upside sweeps only. The arm sells a sweep above the prior session high that closes back inside, at least 10 bp deep. The downside sweeps (562 trades, +0.0102R) were never in the pool |

Median accepted depth 22.9 bp, p90 55.8.

## Clock

Both legs are in true Europe/London time. The source is HistData one-minute archives, whose stamps are New
York local; they are localised to America/New_York and converted to Europe/London. No fixed offset is
added anywhere.

On a server that follows the European rule (UTC+2 winter, UTC+3 summer), London is server minus 2 all
year: the session 08:00-16:00 London is 10:00-18:00 server, and Leg A's daily boundary 00:00 London is
02:00 server. The EA must build Leg A's daily bars itself; the broker's own daily bar gives a different
ATR and therefore a different trade set.

## Cost

**0.55 basis points of price per round turn**, charged once per trade as `cost_R = 0.55e-4 * entry / risk`.
Median 0.0041R on Leg A (134 bp stop) and 0.0214R on Leg B (26 bp stop).

The 0.62 bp figure in the project belongs to GBPUSD and 0.60 bp to USDJPY. EURUSD is 0.55.

## Frozen numbers to check against, net of cost, 1R exit

| leg | n | gross | cost (median) | net | win | 2005-2015 | 2016-2025 |
|---|---|---|---|---|---|---|---|
| `fadeL10` | 1,145 | +0.0324R | 0.0043R | **+0.0281R** | 51.6% | n 630, -0.0071R | n 515, +0.0711R |
| `reclaimK10` | 678 | +0.1385R | 0.0243R | **+0.1142R** | 55.3% | n 391, +0.1193R | n 287, +0.1071R |
| pooled | 1,823 | | | **+0.0601R** | | | n 802, +0.0840R |

Pooled total +109.55R. The counts 1,145 / 678 / 1,823 are the acceptance test, before any edge number.

## Data, and what the EA build can and cannot see

The pool was built from HistData EURUSD one-minute archives 2005-2025 with **2023 replaced by the FXCM
weekly export** (`/downloads/data/fxcm2023/EURUSD_*.csv.gz`, 53 files), because the HistData 2023 file is
thin. Both are in the build workspace and the splice is reproduced: HistData rows for 2023 dropped, the
FXCM bid series localised to UTC and converted to Europe/London, duplicate timestamps dropped keeping the
first. With that, all 21 years reproduce the model's trade list, 1,145 fade and 678 reclaim, every date
common.

## Three places the EA cannot equal the builder

1. **Entry timing.** The builder books the signal bar's close with no slippage. The EA acts on the next
   tick: for Leg A at the first tick after London midnight, for Leg B at the open of the bar after the
   reclaim bar. The 0.55 bp is the study's only allowance, so live and tester fills are a little worse,
   most on Leg B where the stop is 26 bp.
2. **Same-bar stop versus target.** On daily bars an EA cannot know the intrabar order. The builder
   resolves stop-first. The EA uses real stop and target orders, so the tester's tick sequence decides,
   which is more accurate than the builder but will disagree with it on the days where one daily bar
   touches both. The count is measured in the verification note rather than assumed.
3. **The sweep bar's both-extremes tie-break.** `(high - H1) >= (L1 - low)` is undecidable at the first
   touch, the same defect class as the yen leg. The EA resolves it the way a resting structure would: it
   takes whichever side the sweep bar actually broke first, and where the bar breaks both the side is
   decided by the excursion measured at that bar's close, which is the only information a tick-driven
   process has at that moment.

## Sizing and what the arm is worth

1R per trade per leg, which is the only sizing the study supports. The arm's weight in the three-arm book
is 1.0, the same as cable; the yen leg is 0.5. There is no forward record: this is a backtest 2005-2025
and nothing has run live.
