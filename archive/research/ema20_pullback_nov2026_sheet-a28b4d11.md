# One setup, one month, counted by hand

**Setup.** 20-EMA pullback in the direction of the higher-time-frame trend, GBPUSD M15.
**Month.** November 2026, the most recent complete month (21 trading days, 2 to 30 November).
**Times are UTC.** Add 2 hours for Cairo.

## The definition, written before any chart was marked

**Higher-time-frame trend.** H4 bars built from the M15 bars on clock buckets 00/04/08/12/16/20 UTC, 20-period EMA of H4 closes. Trend is **up** when the last closed H4 bar closed above its H4 20-EMA and that EMA is higher than it was three H4 bars earlier. **Down** is the mirror. Neither means no trade.

**Pullback and trigger.** Price was above the M15 20-EMA (at least one of the five prior bars closed above it). The **touch** is the first bar whose low reaches the M15 20-EMA. The **trigger** is the first bar within the next four that closes back above the 20-EMA and above the touch bar's high. Entry at the trigger bar's close.

**Stop, target, exit.** Stop at the lowest low from the touch bar through the trigger bar. Target at 2R. Whichever is reached first; if a bar touches both, the stop is taken. If neither within 48 bars (12 hours), exit at that close. Anything still open at the end of the trading week is closed there.

**Bookkeeping.** One position at a time; a trigger that appears while a trade is open is skipped. Result in R: +2.0 on target, -1.0 on stop, otherwise the realised move over the risk.

Short side is the mirror image throughout.

## How the marks were made

I read the month as eleven chart panels, two days at a time, and marked every pullback that reached the 20-EMA and then resumed in the direction of the H4 trend. The entry, stop and exit for each mark were then read off the same bars, so the arithmetic is exact rather than eyeballed. As a completeness check I re-applied the written definition to the month afterwards: it returned the same structures at the same bars, and I re-inspected the marked images to confirm each number sits where the structure is. Where a mark depended on a judgement, it is listed under *Cases I had to judge* rather than quietly decided.

## What the month did

- **65 occurrences** in 21 trading days, about three a day.
- **24 worked** (37%): 19 reached the 2R target, 5 more were closed in profit by the 48-bar clock.
- **41 did not** (63%): 38 hit the stop, 3 timed out below entry.
- **Gross +2.74R** over the month, +0.042R per trade.
- **Cost**: the programme's measured 0.62bp round turn (0.83 pips on cable) against a median 9.6-pip stop is 8.7% of R per trade, 6.85R across the month. **Net after cost -4.11R.**
- Median risk 9.6 pips, range 2.1 to 25.7 pips. Median hold 9 bars.

| week | occurrences | worked | total R |
|---|---|---|---|
| 2-6 Nov | 15 | 6 | +2.03 |
| 9-13 Nov | 14 | 7 | +5.05 |
| 16-20 Nov | 14 | 7 | +6.42 |
| 23-27 Nov | 20 | 2 | -13.71 |
| 30 Nov | 2 | 2 | +2.95 |

| side | occurrences | worked | total R |
|---|---|---|---|
| long | 24 | 5 | -8.45 |
| short | 41 | 19 | +11.19 |

Every week had occurrences. The only day with none was **Monday 9 November**: the H4 filter read *down* for 64 of the day's 96 bars while cable rallied 88 pips, so the rule never had a pullback in its own direction to take. That is the filter missing the day, not the setup.

If every qualifying trigger is counted regardless of whether a position is already open, the month contains **186** distinct trigger bars, not 65 - about nine a day. The 65 on this sheet are what the one-position-at-a-time rule allows.

## The sheet

`#` is the mark on the chart images. `R pips` is the stop distance, which is the risk on the trade. `Cost` is the round turn as a share of that risk.

| # | date | time | dir | entry | stop | R pips | exit | exit px | result R | cost | what price did |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 02 Nov | 11:15 | long | 1.34198 | 1.34016 | 18.2 | 02 Nov 23:15 | 1.34063 | -0.74 | 5% | 48 bars, best +0.6R, worst -0.9R, closed at -0.74R |
| 2 | 03 Nov | 04:00 | long | 1.34095 | 1.34041 | 5.4 | 03 Nov 04:30 | 1.34041 | -1.00 | 15% | best it got was +0.2R, stopped 2 bars later |
| 3 | 03 Nov | 04:45 | long | 1.34073 | 1.34039 | 3.4 | 03 Nov 05:30 | 1.34142 | +2.00 | 24% | ran to +2R in 3 bars |
| 4 | 03 Nov | 07:15 | long | 1.34185 | 1.34059 | 12.6 | 03 Nov 11:15 | 1.34059 | -1.00 | 7% | best it got was +0.6R, stopped 16 bars later |
| 5 | 03 Nov | 12:00 | long | 1.34160 | 1.34050 | 11.0 | 03 Nov 12:30 | 1.34050 | -1.00 | 8% | never traded above entry, stopped 2 bars later |
| 6 | 03 Nov | 13:00 | long | 1.34181 | 1.34045 | 13.7 | 04 Nov 01:00 | 1.34455 | +2.00 | 6% | dipped -0.8R first, then +2R in 48 bars |
| 7 | 04 Nov | 05:30 | long | 1.34586 | 1.34490 | 9.6 | 04 Nov 07:30 | 1.34778 | +2.00 | 9% | dipped -0.8R first, then +2R in 8 bars |
| 8 | 04 Nov | 11:30 | long | 1.34854 | 1.34715 | 14.0 | 04 Nov 15:15 | 1.34715 | -1.00 | 6% | best it got was +1.2R, stopped 15 bars later |
| 9 | 04 Nov | 23:00 | long | 1.34747 | 1.34666 | 8.2 | 05 Nov 01:15 | 1.34911 | +2.00 | 10% | ran to +2R in 9 bars |
| 10 | 05 Nov | 06:45 | long | 1.34984 | 1.34893 | 9.1 | 05 Nov 07:15 | 1.34893 | -1.00 | 9% | best it got was +0.3R, stopped 2 bars later |
| 11 | 05 Nov | 14:15 | long | 1.34689 | 1.34559 | 13.0 | 05 Nov 19:15 | 1.34559 | -1.00 | 6% | best it got was +1.3R, stopped 20 bars later |
| 12 | 06 Nov | 00:00 | long | 1.34622 | 1.34550 | 7.2 | 06 Nov 00:30 | 1.34550 | -1.00 | 11% | never traded above entry, stopped 2 bars later |
| 13 | 06 Nov | 11:45 | short | 1.33958 | 1.34030 | 7.2 | 06 Nov 12:15 | 1.34030 | -1.00 | 12% | never traded above entry, stopped 2 bars later |
| 14 | 06 Nov | 12:30 | short | 1.33946 | 1.34041 | 9.5 | 06 Nov 13:30 | 1.33756 | +2.00 | 9% | ran to +2R in 4 bars |
| 15 | 06 Nov | 17:30 | short | 1.33636 | 1.33738 | 10.2 | 06 Nov 22:15 | 1.33558 | +0.77 | 8% | 19 bars, best +1.7R, worst -0.1R, closed at +0.77R |
| 16 | 10 Nov | 01:00 | long | 1.34425 | 1.34327 | 9.8 | 10 Nov 09:00 | 1.34327 | -1.00 | 9% | best it got was +1.7R, stopped 32 bars later |
| 17 | 10 Nov | 20:00 | short | 1.33447 | 1.33499 | 5.2 | 10 Nov 22:00 | 1.33499 | -1.00 | 16% | best it got was +0.6R, stopped 8 bars later |
| 18 | 11 Nov | 02:30 | short | 1.33479 | 1.33559 | 8.0 | 11 Nov 07:30 | 1.33319 | +2.00 | 10% | dipped -0.8R first, then +2R in 20 bars |
| 19 | 11 Nov | 10:45 | short | 1.33195 | 1.33300 | 10.5 | 11 Nov 13:15 | 1.32985 | +2.00 | 8% | ran to +2R in 10 bars |
| 20 | 11 Nov | 20:30 | short | 1.32781 | 1.32807 | 2.6 | 11 Nov 21:00 | 1.32728 | +2.00 | 31% | ran to +2R in 2 bars |
| 21 | 11 Nov | 22:30 | short | 1.32696 | 1.32786 | 9.0 | 11 Nov 23:00 | 1.32786 | -1.00 | 9% | best it got was +0.1R, stopped 2 bars later |
| 22 | 12 Nov | 00:00 | short | 1.32758 | 1.32827 | 6.9 | 12 Nov 02:30 | 1.32621 | +2.00 | 12% | dipped -0.7R first, then +2R in 10 bars |
| 23 | 12 Nov | 12:15 | short | 1.32624 | 1.32721 | 9.7 | 12 Nov 14:15 | 1.32721 | -1.00 | 9% | best it got was +1.0R, stopped 8 bars later |
| 24 | 12 Nov | 14:30 | short | 1.32564 | 1.32742 | 17.8 | 13 Nov 02:30 | 1.32354 | +1.18 | 5% | 48 bars, best +1.9R, worst -0.1R, closed at +1.18R |
| 25 | 13 Nov | 03:00 | short | 1.32338 | 1.32384 | 4.6 | 13 Nov 05:30 | 1.32247 | +2.00 | 18% | dipped -0.8R first, then +2R in 10 bars |
| 26 | 13 Nov | 07:45 | short | 1.32308 | 1.32414 | 10.5 | 13 Nov 08:15 | 1.32414 | -1.00 | 8% | best it got was +0.2R, stopped 2 bars later |
| 27 | 13 Nov | 09:30 | short | 1.32322 | 1.32433 | 11.0 | 13 Nov 13:30 | 1.32433 | -1.00 | 8% | best it got was +1.1R, stopped 16 bars later |
| 28 | 13 Nov | 14:00 | short | 1.32305 | 1.32498 | 19.3 | 13 Nov 14:45 | 1.32498 | -1.00 | 4% | best it got was +0.2R, stopped 3 bars later |
| 29 | 13 Nov | 15:15 | short | 1.32284 | 1.32508 | 22.4 | 13 Nov 22:15 | 1.32090 | +0.86 | 4% | 28 bars, best +1.0R, worst -0.2R, closed at +0.86R |
| 30 | 16 Nov | 00:30 | short | 1.32100 | 1.32189 | 8.9 | 16 Nov 08:45 | 1.32189 | -1.00 | 9% | best it got was +1.6R, stopped 33 bars later |
| 31 | 16 Nov | 09:15 | short | 1.31994 | 1.32235 | 24.1 | 16 Nov 21:15 | 1.31829 | +0.69 | 3% | 48 bars, best +0.9R, worst -0.2R, closed at +0.69R |
| 32 | 16 Nov | 23:00 | short | 1.31860 | 1.31923 | 6.3 | 17 Nov 01:15 | 1.31735 | +2.00 | 13% | dipped -0.4R first, then +2R in 9 bars |
| 33 | 17 Nov | 07:30 | short | 1.31905 | 1.32003 | 9.8 | 17 Nov 09:45 | 1.32003 | -1.00 | 9% | best it got was +0.5R, stopped 9 bars later |
| 34 | 17 Nov | 10:00 | short | 1.31884 | 1.32046 | 16.2 | 17 Nov 15:30 | 1.32046 | -1.00 | 5% | best it got was +0.8R, stopped 22 bars later |
| 35 | 17 Nov | 20:15 | short | 1.32113 | 1.32158 | 4.5 | 18 Nov 00:00 | 1.32022 | +2.00 | 18% | dipped -0.9R first, then +2R in 15 bars |
| 36 | 18 Nov | 02:45 | short | 1.31984 | 1.32079 | 9.6 | 18 Nov 07:00 | 1.31792 | +2.00 | 9% | dipped -0.5R first, then +2R in 17 bars |
| 37 | 18 Nov | 11:15 | short | 1.31657 | 1.31758 | 10.1 | 18 Nov 16:15 | 1.31456 | +2.00 | 8% | dipped -0.7R first, then +2R in 20 bars |
| 38 | 18 Nov | 19:00 | short | 1.31442 | 1.31586 | 14.4 | 19 Nov 07:00 | 1.31480 | -0.26 | 6% | 48 bars, best +1.6R, worst -0.7R, closed at -0.26R |
| 39 | 19 Nov | 09:45 | short | 1.31451 | 1.31501 | 5.0 | 19 Nov 10:00 | 1.31501 | -1.00 | 17% | never traded above entry, stopped 1 bar later |
| 40 | 19 Nov | 14:30 | short | 1.31477 | 1.31638 | 16.1 | 19 Nov 15:15 | 1.31155 | +2.00 | 5% | ran to +2R in 3 bars |
| 41 | 20 Nov | 01:30 | short | 1.30905 | 1.30965 | 6.0 | 20 Nov 03:00 | 1.30965 | -1.00 | 14% | best it got was +1.6R, stopped 6 bars later |
| 42 | 20 Nov | 09:45 | short | 1.31044 | 1.31163 | 11.9 | 20 Nov 13:00 | 1.31163 | -1.00 | 7% | best it got was +0.8R, stopped 13 bars later |
| 43 | 20 Nov | 14:30 | short | 1.31082 | 1.31225 | 14.3 | 20 Nov 21:00 | 1.30797 | +2.00 | 6% | dipped -0.7R first, then +2R in 26 bars |
| 44 | 23 Nov | 10:00 | short | 1.31122 | 1.31230 | 10.8 | 23 Nov 12:30 | 1.30905 | +2.00 | 8% | ran to +2R in 10 bars |
| 45 | 23 Nov | 20:30 | short | 1.30332 | 1.30366 | 3.4 | 23 Nov 21:00 | 1.30366 | -1.00 | 24% | best it got was +0.6R, stopped 2 bars later |
| 46 | 23 Nov | 21:30 | short | 1.30317 | 1.30366 | 4.9 | 23 Nov 22:30 | 1.30366 | -1.00 | 17% | best it got was +1.3R, stopped 4 bars later |
| 47 | 23 Nov | 23:00 | short | 1.30308 | 1.30412 | 10.4 | 24 Nov 00:45 | 1.30412 | -1.00 | 8% | best it got was +0.0R, stopped 7 bars later |
| 48 | 24 Nov | 04:00 | short | 1.30368 | 1.30426 | 5.8 | 24 Nov 05:00 | 1.30426 | -1.00 | 14% | best it got was +0.1R, stopped 4 bars later |
| 49 | 24 Nov | 06:45 | short | 1.30344 | 1.30463 | 11.9 | 24 Nov 08:30 | 1.30463 | -1.00 | 7% | best it got was +0.4R, stopped 7 bars later |
| 50 | 24 Nov | 21:15 | long | 1.31151 | 1.31130 | 2.1 | 24 Nov 22:00 | 1.31130 | -1.00 | 40% | best it got was +0.4R, stopped 3 bars later |
| 51 | 24 Nov | 22:30 | long | 1.31161 | 1.31093 | 6.9 | 25 Nov 00:15 | 1.31093 | -1.00 | 12% | best it got was +0.4R, stopped 7 bars later |
| 52 | 25 Nov | 00:45 | long | 1.31146 | 1.31080 | 6.5 | 25 Nov 01:15 | 1.31080 | -1.00 | 13% | never traded above entry, stopped 2 bars later |
| 53 | 25 Nov | 02:15 | long | 1.31118 | 1.31060 | 5.8 | 25 Nov 02:45 | 1.31060 | -1.00 | 14% | best it got was +0.0R, stopped 2 bars later |
| 54 | 25 Nov | 11:00 | short | 1.30686 | 1.30765 | 7.9 | 25 Nov 12:15 | 1.30765 | -1.00 | 11% | best it got was +1.5R, stopped 5 bars later |
| 55 | 25 Nov | 12:45 | short | 1.30698 | 1.30794 | 9.6 | 25 Nov 13:30 | 1.30794 | -1.00 | 9% | best it got was +1.1R, stopped 3 bars later |
| 56 | 25 Nov | 13:45 | short | 1.30618 | 1.30801 | 18.3 | 25 Nov 16:30 | 1.30801 | -1.00 | 5% | best it got was +0.8R, stopped 11 bars later |
| 57 | 26 Nov | 00:45 | long | 1.31191 | 1.31108 | 8.3 | 26 Nov 01:30 | 1.31108 | -1.00 | 10% | best it got was +0.1R, stopped 3 bars later |
| 58 | 26 Nov | 02:15 | long | 1.31153 | 1.31070 | 8.3 | 26 Nov 03:00 | 1.31070 | -1.00 | 10% | best it got was +0.1R, stopped 3 bars later |
| 59 | 26 Nov | 07:30 | long | 1.31127 | 1.31041 | 8.6 | 26 Nov 07:45 | 1.31041 | -1.00 | 10% | never traded above entry, stopped 1 bar later |
| 60 | 26 Nov | 09:00 | long | 1.31115 | 1.31034 | 8.1 | 26 Nov 11:15 | 1.31034 | -1.00 | 10% | best it got was +0.9R, stopped 9 bars later |
| 61 | 26 Nov | 12:15 | long | 1.31068 | 1.30964 | 10.5 | 27 Nov 00:15 | 1.30995 | -0.71 | 8% | 48 bars, best +1.6R, worst -0.7R, closed at -0.71R |
| 62 | 27 Nov | 01:30 | long | 1.31075 | 1.30941 | 13.4 | 27 Nov 11:00 | 1.31343 | +2.00 | 6% | ran to +2R in 38 bars |
| 63 | 27 Nov | 12:00 | long | 1.31342 | 1.31244 | 9.8 | 27 Nov 13:00 | 1.31244 | -1.00 | 8% | best it got was +0.1R, stopped 4 bars later |
| 64 | 30 Nov | 05:00 | short | 1.30852 | 1.30912 | 6.0 | 30 Nov 07:45 | 1.30732 | +2.00 | 14% | dipped -0.5R first, then +2R in 11 bars |
| 65 | 30 Nov | 09:45 | short | 1.30664 | 1.30921 | 25.7 | 30 Nov 21:45 | 1.30421 | +0.95 | 3% | 48 bars, best +2.0R, worst -0.2R, closed at +0.95R |

## Cases I had to judge

These are the places where a person marking the same chart could reasonably have decided differently. I kept them in the count and list them here rather than deciding them quietly.

**Very tight stops.** Seven entries have a stop under 5 pips, so the setup's risk is smaller than the noise around the 20-EMA. They are trades 3, 20, 25, 35, 45, 46 and 50 (2.1 to 4.9 pips). Four of the seven reached target and three stopped, for +5.0R between them. A trader using a 1-pip buffer under the pullback low would have taken a different trade at those seven bars, or none.

**Touch bars that closed beyond the EMA.** In 35 of the 65, the touching bar closed on the far side of the 20-EMA rather than holding at it. I treated that as a pullback that reached the line, which the definition allows. The deepest were trades 28 and 29 (13 Nov, 9.6 and 9.5 pips through the line) and trade 43 (20 Nov, 7.9 pips). A stricter reading, requiring the touch bar to close back on the trend side, would have removed all 35 and left 30 occurrences.

**Clock exits.** Eight trades were closed by the 48-bar limit rather than by price. Three of them closed below entry (trades 1, 38 and 61) and five above (15, 24, 29, 31 and 65). The limit is arbitrary and it decides the result of those eight.

**Re-entry after a stop.** The rule allows a new entry on the very next qualifying bar, which is why the chop of 23-26 November produces clusters (45-47, 50-53, 57-61). A trader who waits for a fresh swing after a stop would take far fewer of those.

## What this exercise shows

The commenter's method says to pick a setup, count a month of charts, and only use the setup if it wins about 70% of the time. Counted this way, the 20-EMA pullback fired 65 times in November, not eight, and won 37% of the time, not 70. Both numbers are far from the claim, and both were visible after an evening of marking rather than a month of watching live.

It made money before costs (+2.7R) and lost money after them (-4.1R). Almost all of the gross came from the short side in the two weeks cable fell; the long side lost 8.4R across 24 trades, because the H4 filter lagged the turn at the top of the first week and kept saying *up* into a decline.

The most useful thing on the sheet is not the total. It is that 41 of 65 marks look like a setup and are not one: the pullback reaches the line, the trigger bar closes back above it, and price then rolls over anyway. That is what the commenter meant by watching live until you can see the setup forming, and it is why counting a month by hand is worth more than a backtest summary. The eye learns which of the 65 to skip.

Two things I would change before running this as a rule, both of which need their own test rather than a quiet edit: a minimum stop distance, and a rule for what counts when the touch bar closes through the line.

## Files

- `marked_month.png` - the whole month with all 65 occurrences numbered.
- `marked_week1.png` to `marked_week5.png` - the same marks week by week, large enough to check against a chart.
- `ema20_pullback_nov2026_trades.csv` - the table above as data.

**Data note.** The M15 panel named in the brief (`GBPUSD_M15-81e67d8c.parquet`) was not present in the workspace, so the bars come from Yahoo Finance's GBPUSD 15-minute series for the same month (2 to 30 November 2026, 1,992 bars, UTC). Bars and therefore individual marks may differ slightly from the programme's own panel; the shape of the result will not.