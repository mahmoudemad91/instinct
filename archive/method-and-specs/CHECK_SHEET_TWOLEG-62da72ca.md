# Five dates to hand-check

Open each chart on the date, set the range to the numbers below, and compare
what the tester did. Prices are the model's: bid for the entry and the stop,
and the exit at the 16:00 London bar unless the stop was hit first. Pips are
quoted for the leg (0.0001 on GBPUSD, 0.01 on USDJPY). R is before spread and
commission, so your tester will show a little worse on every line. The prices
are what should match, not the R.

| Date | Leg | Side | Range high | Range low | Range | Entry | Stop | Exit | Exit type | Pips | R | Entry (London) | Exit (London) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016-02-08 | GBPUSD | short | 1.45424 | 1.44844 | 58.0 | 1.44844 | 1.45424 | 1.43682 | clock | +116.2 | +2.003 | 10:20 | 15:59 |
| 2016-02-08 | USDJPY | short | 117.337 | 116.891 | 44.6 | 116.891 | 117.337 | 115.568 | clock | +132.3 | +2.966 | 09:52 | 15:59 |
| 2018-01-12 | GBPUSD | long | 1.35948 | 1.35374 | 57.4 | 1.35948 | 1.35374 | 1.36889 | clock | +94.1 | +1.639 | 09:00 | 15:59 |
| 2018-01-12 | USDJPY | short | 111.435 | 111.069 | 36.6 | 111.069 | 111.435 | 111.435 | stop | -36.6 | -1.000 | 09:31 | 13:30 |
| 2019-06-20 | GBPUSD | long | 1.27260 | 1.26889 | 37.1 | 1.27260 | 1.26889 | 1.26889 | stop | -37.1 | -1.000 | 11:59 | 12:03 |
| 2019-06-20 | USDJPY | long | 107.768 | 107.564 | 20.4 | 107.768 | 107.564 | 107.564 | stop | -20.4 | -1.000 | 09:35 | 13:30 |
| 2022-01-27 | GBPUSD | long | 1.34326 | 1.34050 | 27.6 | 1.34326 | 1.34050 | 1.34050 | stop | -27.6 | -1.000 | 09:01 | 11:03 |
| 2022-01-27 | USDJPY | long | 115.060 | 114.725 | 33.5 | 115.060 | 114.725 | 115.439 | clock | +37.9 | +1.131 | 10:05 | 15:59 |
| 2025-02-03 | GBPUSD | long | 1.23226 | 1.22725 | 50.1 | 1.23226 | 1.22725 | 1.24120 | clock | +89.4 | +1.784 | 12:15 | 15:59 |
| 2025-02-03 | USDJPY | short | 155.713 | 155.195 | 51.8 | 155.195 | 155.713 | 154.723 | clock | +47.2 | +0.911 | 09:33 | 15:59 |

What each row is checking:

- **2016-02-08** both legs win on the clock exit. Checks the range on both, the
  time exit, and that the yen leg's 90-minute range (08:00-09:30) is being
  measured and not 60.
- **2018-01-12** cable wins, yen is stopped at 13:30. Checks that the stop sits
  on the opposite extreme and that the two legs are independent on the same day.
- **2019-06-20** both legs lose. Cable enters at 11:59 and is stopped four
  minutes later at 12:03, so a small error in the entry bar shows up loudly.
- **2022-01-27** the mirror image of 2018-01-12: cable stopped, yen wins on the
  clock. Cable's range is only 27.6 pips, which is a check on the small-range
  days as well as the wide ones.
- **2025-02-03** both legs win, latest date, so a stale history download shows
  up here.

Entry price equals the range extreme on every row above, on purpose: those are
days with no gap through the level, so the fill is the level itself and nothing
has to be argued about. On a day when the bar opens through the extreme the
fill is the bar's open instead, and that is the one place the tester's own tick
data decides the number rather than the range.
