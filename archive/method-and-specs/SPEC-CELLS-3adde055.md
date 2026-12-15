# Specification: the four cells, A2, A3, B1 and the Nasdaq A3, with the trailed exit

Written 14 December 2026. This document specifies the rule completely enough that an implementer with the minute bars and nothing else can reproduce the 2026 trade list trade for trade. It is written from the engine that produced the published lists, not from a summary of it. Where the rule cannot be pinned down without ambiguity, section 9 says so rather than choosing silently.

## 0. Pass condition

Reproduce, on 2026 bars, the counts and moments in section 10 for all four cells. Within one trade of the published count per cell is a match. More than that is a different rule, and section 9 lists the four places where a different reading is most likely.

## 1. The bars

Minute bars, one row per minute, with open, high, low and close. Indexed by Europe/London wall clock. The published lists were produced from HistData monthly files whose stamps carry New York local time including daylight saving, converted by localising to America/New_York and converting to Europe/London, with ambiguous and non-existent local times dropped. Any equivalent conversion is acceptable provided the result is London wall clock.

A "day" is a London calendar date. All windows below are minutes of that London day, and the minute index of a bar is 60 times its London hour plus its London minute.

There is no adjustment for clock changes beyond the conversion itself: the windows are fixed London wall-clock times, so they move by an hour in New York terms across the March and October changes. That is intended.

## 2. Sessions, to the minute, inclusive of both ends

| name | start | end |
|---|---|---|
| overnight | 00:00 | 07:59 |
| london morning | 08:00 | 11:59 |
| london day | 08:00 | 15:59 |
| late range | 13:00 | 14:29 |
| late session | 14:30 | 20:59 |
| full entry window for B1 | 08:00 | 20:59 |

Every boundary is inclusive. A bar stamped 07:59 is the last bar of the overnight window and a bar stamped 08:00 is the first bar of the london day window.

Early closes and holidays need no special handling and none is applied: a day simply has fewer bars, and the bar-count guards in section 3 decide what happens. A day whose london day window holds fewer than 300 bars is not tradeable by any of the three rules. That is a data-completeness rule, not a calendar rule, and it is stated here because it silently removes days.

## 3. Per-day quantities, computed once for every London date present in the bars

Let i index the days in ascending order. For day i:

- london_day_high, london_day_low, london_day_open, london_day_close: the highest high, lowest low, first open and last close of the bars in the london day window.
- london_day_range = london_day_high minus london_day_low.
- london_day_bar_count: the number of bars in that window.
- full_day_range: the highest high minus the lowest low of ALL bars of the day, whatever their time. No bar-count guard.
- day_is_valid: true if and only if london_day_bar_count is at least 300.

A day that is not valid is skipped entirely: no rule may open a trade on it, and it contributes nothing. It still occupies its place in the day sequence for the warm-up count in section 4.

## 4. Warm-up

No trade may be opened on any of the first 21 days of the loaded series, counted in the day index including days that are not valid. To reproduce the published 2026 list the series must be loaded from 1 January 2025, so that the whole of 2026 is already warm. A series loaded from 1 January 2026 alone will miss roughly the first month of 2026 and will not match.

## 5. The three rules

Each rule examines one day, and each may open at most one trade on that day. The three rules are independent: on a given day all three, or none, may fire, and each is a separate trade. There is no netting, no one-trade-at-a-time constraint, and no re-entry: if a rule's trade is stopped out it may not re-enter on the same day, and it does not look for a second crossing.

### 5.1 A2, the overnight-range break

- Level window: the overnight window of the same day, 00:00 to 07:59.
- Requires at least 200 bars in the level window and at least 10 bars in the london day window. Otherwise no trade.
- level_high and level_low are the highest high and lowest low of the level window.
- Entry window: the london day window, 08:00 to 15:59, of the same day.
- Crossing: scan the entry window in time order and take the first bar whose high is strictly greater than level_high, or whose low is strictly less than level_low, whichever comes first. If both happen in the same bar, the long is taken.
- Entry price, long: the greater of that bar's open and level_high. Short: the lesser of that bar's open and level_low.
- Initial stop, long: level_low. Short: level_high.

### 5.2 A3, the late-range break

- Level window: the late range window of the same day, 13:00 to 14:29.
- Requires at least 90 bars in the level window and at least 10 bars in the late session window. Otherwise no trade.
- level_high and level_low are the highest high and lowest low of the level window.
- Entry window: the late session window, 14:30 to 20:59, of the same day.
- Crossing, entry price and initial stop: exactly as in 5.1, with level_high and level_low from the late range window.

### 5.3 B1, the prior-day range break with an average-range stop

- Level window: the london day window of the PREVIOUS day, 08:00 to 15:59. Requires the previous day to be valid, that is at least 300 bars in its london day window. Otherwise no trade.
- level_high and level_low are that previous day's london_day_high and london_day_low.
- Entry window: 08:00 to 20:59 of the current day. Requires at least 10 bars. Otherwise no trade.
- Crossing and entry price: exactly as in 5.1, with level_high and level_low from the previous day.
- Stop distance: the mean of full_day_range over the previous 20 days, that is days i-20 to i-1 inclusive, the current day excluded. Days with no full_day_range are ignored and the mean is taken over the rest. If no value is available the trade is not taken.
- Initial stop, long: entry price minus that mean. Short: entry price plus that mean.
- Note that the stop distance is a 20-day mean of the whole day's range, not the london day window's range, and the current day is excluded.

## 6. The exit

One exit routine serves all three rules. It runs from the entry bar to the last bar of the fourth session after the entry session.

- Let s0 be the index of the day on which the trade is opened and b0 the index of the entry bar within that day.
- The trade may exit on any bar from b0 onward, in the session of s0 or in any of the next four sessions. The last bar it may exit on is the final bar of the session of day s0+4. If the data ends earlier, the last bar of the data is the last bar.
- trail_distance = 1.0 times the previous day's london_day_range, that is london_day_high minus london_day_low of day s0-1. If that previous day is not valid or the range is not positive, the trade is not taken at all.

For a long, with entry price E, initial stop S, and risk R = E minus S:

- At the entry bar the level in force is S.
- At any later bar k in the window, the level in force is the maximum of S and (the highest high of the bars from b0 up to and including k-1) minus trail_distance.
- The trade exits at the first bar k whose low is less than or equal to the level in force at k.
- The exit price is the lesser of that level and that bar's open. A bar that opens below the level therefore fills at its open, not at the level.

For a short, with risk R = S minus E:

- At the entry bar the level in force is S.
- At any later bar k, the level in force is the minimum of S and (the lowest low of the bars from b0 up to and including k-1) plus trail_distance.
- The trade exits at the first bar k whose high is greater than or equal to the level in force at k.
- The exit price is the greater of that level and that bar's open.

THE TIE-BREAK, in one sentence: the level in force during a bar is computed only from the highs, or lows, of the bars before it and never from its own high or low, so a bar that makes a new extreme and also trades through the level in force is a stop-out at the older level, and the new extreme raises the level only from the following bar onward.

If no bar in the window satisfies the test, the trade exits at the close of the last bar of the window. That is the time stop: four nights, five sessions counting the session of entry, counted in sessions and not in bars.

- nights: the number of session boundaries between the entry bar's session and the exit bar's session. A trade that exits in the session of entry has zero nights.
- gross_R, long: (exit price minus E) divided by R. Short: (E minus exit price) divided by R.
- risk_bp: R divided by E, times 10,000.

## 7. Cost

For every trade, with the year of the trade date:

- cost_bp = 0.70 times the era multiple for gold, 1.10 times the era multiple for the Nasdaq. The era multiple is 3.0 for 2010 and earlier, 2.0 for 2011 to 2015, 1.4 for 2016 to 2020, and 1.15 from 2021 onward. In 2026 that gives 0.805 bp for gold and 1.265 bp for the Nasdaq.
- swap_bp = 0.1 times nights.
- net_R = gross_R minus (cost_bp plus swap_bp) divided by risk_bp.

## 8. What is not part of the cells

The same engine emits a second exit type for each rule, a plain stop with no trail, held to the end of the entry window. Those rows are labelled differently in the source file and are not part of any cell. The cells are the trailed rows only.

## 9. Ambiguities, stated rather than resolved silently

(a) GAP ENTRIES ARE ALLOWED, AND FOR B1 THEY ARE HALF THE TRADES. When the level was already breached at the open of the first bar of the entry window, the entry price is that bar's open, which is beyond the level. This is not a rare corner: on 2026, of 164 gold A2 trades 1 entered this way, of 170 gold A3 trades 2 did, of 165 Nasdaq A3 trades 9 did, and of 164 gold B1 trades 82 did, with 77 of 172 on the Nasdaq B1. A build that forbids entries when the price is already outside the level at the first bar of the window will reproduce A2 and A3 closely and B1 not at all. If the intent is to forbid them, that is a different rule and it changes B1's trade list completely. I am flagging this rather than choosing, because it is the single largest fork in this document.

(b) THE COST FORMULA SCALES THE COMMISSION BY THE ERA MULTIPLE. The trade lists use the formula in section 7, which multiplies the whole round-turn figure by the era multiple. The programme's documented basis is different: a flat 0.50 bp commission plus the spread component times the era multiple, which in 2026 is 0.73 bp for gold and 1.19 bp for the Nasdaq rather than 0.805 and 1.265. The difference is 0.075 bp a trade, about 0.0016R at a 48 bp risk. It is immaterial to any conclusion but it is not zero, and an implementer who follows the documented basis instead of section 7 will be very slightly off on every net R.

(c) THE 300-BAR GUARD IS A DATA RULE. A day whose london day window holds fewer than 300 bars is not tradeable. On a complete minute feed this removes only holidays and very short sessions. On an incomplete feed it removes days silently. If a build's day set differs from this one's, the guard is the first place to look.

(d) THE WARM-UP IS COUNTED IN DAYS OF THE LOADED SERIES, NOT IN CALENDAR DAYS. See section 4.

(e) THE TRAIL USES THE PREVIOUS DAY'S LONDON DAY RANGE EVEN WHEN THE PREVIOUS DAY IS THE DAY BEFORE A WEEKEND OR A HOLIDAY, in which case the "previous day" is the previous trading day present in the bars. There is no special treatment for Mondays.

## 10. Validation targets, 2026

Bars 1 January 2026 to 13 November 2026, series loaded from 1 January 2025.

| cell | first trade | last trade | n | mean gross R | mean net R | sd net R | share at exactly -1.0 gross | winners |
|---|---|---|---|---|---|---|---|---|
| NSXUSD A3 | 2026-01-06 | 2026-11-13 | 165 | +0.1042 | +0.0700 | 2.5277 | 60.0 pct | 26.7 pct |
| gold A2 | 2026-01-06 | 2026-11-13 | 164 | +0.1147 | +0.1067 | 1.4392 | 15.2 pct | 36.0 pct |
| gold A3 | 2026-01-06 | 2026-11-13 | 170 | +0.1369 | +0.1231 | 2.3349 | 47.1 pct | 27.6 pct |
| gold B1 | 2026-01-06 | 2026-11-12 | 164 | +0.0832 | +0.0789 | 0.6962 | 0.6 pct | 40.2 pct |

Pooled: 663 trades, mean gross R +0.1100, mean net R +0.0949, standard deviation 1.8985, 30.9 percent at exactly -1.0 gross.

Nights distribution, pooled: 0 nights 349 trades, 1 night 174, 2 nights 71, 3 nights 30, 4 nights 39. No trade exceeds 4 nights.

Deciles of pooled net R, worst first, with the share closing at exactly -1.0 gross:

| decile | n | at exactly -1.0 | mean net R | mean gross R |
|---|---|---|---|---|
| 1 | 67 | 91.0 pct | -1.100 | -1.056 |
| 2 | 66 | 98.5 pct | -1.022 | -1.000 |
| 3 | 66 | 100.0 pct | -1.012 | -1.000 |
| 4 | 66 | 19.7 pct | -0.875 | -0.866 |
| 5 | 67 | 0.0 pct | -0.555 | -0.547 |
| 6 | 66 | 0.0 pct | -0.303 | -0.297 |
| 7 | 66 | 0.0 pct | -0.056 | -0.049 |
| 8 | 66 | 0.0 pct | +0.339 | +0.349 |
| 9 | 66 | 0.0 pct | +1.036 | +1.047 |
| 10 | 67 | 0.0 pct | +4.458 | +4.479 |

That table is the fingerprint. The bottom three deciles are almost entirely untouched initial stops printing exactly -1.0; from the fifth decile up not one trade exits at the initial stop, because every one of them has lifted the trail. An implementation that produces a different shape here has a different exit, whatever its trade count.

## 11. Full-sample reference, for a second check

| cell | n | mean net R | share at exactly -1.0 gross | winners | median trail over risk |
|---|---|---|---|---|---|
| NSXUSD A3 | 2374 | +0.2140 | 54.9 pct | 27.0 pct | 2.81 |
| gold A2 | 3153 | +0.0795 | 36.7 pct | 34.1 pct | 1.76 |
| gold A3 | 2951 | +0.0334 | 38.0 pct | 31.8 pct | 1.81 |
| gold B1 | 3012 | +0.0384 | 3.4 pct | 38.7 pct | 0.72 |

"Median trail over risk" is the median of trail_distance divided by the trade's own risk distance. Where it exceeds 1 the stop cannot lift until price has advanced by the difference, which is why A2 and A3 print a third or more of their trades at exactly -1.0 and B1, at 0.72, prints almost none.
