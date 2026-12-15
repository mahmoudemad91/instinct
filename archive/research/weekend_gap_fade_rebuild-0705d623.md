# The weekend gap fade, rebuilt with executable prices, spread and gap-through modelling

## 1. What was tested and why

The original weekend gap fade could not be rescored: its results had no trade-level record, and it
measured the gap with daily bars, which cannot say whether the gap was ever filled. This is the
rebuild. Entry at the executable price of the weekly open, measured against Friday's close, with the
spread charged at both legs and stops and targets filled at the traded price when a bar opens
through them rather than at the level.

Eight instruments (EURUSD, GBPUSD, USDJPY, AUDUSD, AUDCAD, EURCHF, NZDCAD, XAUUSD), 3,159
instrument-weeks, December 2016 to June 2026. The test panel is fifteen-minute bars because that is
the only long history that exists; one year of one-minute bars was used for a resolution check and
for nothing else. Every configuration below was fixed before the run. Nothing was added afterwards.

The gap is the weekly open minus Friday's close. The signal is the gap measured in units of its own
instrument's trailing 52-week standard deviation, shifted one week so the threshold never uses the
week it trades. The trade fades the gap. The risk unit R is the size of the gap itself. Stop one R
beyond entry, target Friday's close (full), the gap midpoint (half) or nothing (no stop), timeout at
Monday's close, twenty-four hours after the open.

## 2. The effect is real and large before costs

Gross of spread, the fade earns between +0.35 R and +0.69 R per trade across the nine baseline
configurations. Against a control that takes a random side at the same moment with the same exits,
the fade is worth +0.31 R at all three thresholds, and the control is negative at every threshold
(-0.33, -0.21, -0.09 R), so this is not the weekend drift being harvested.

It is also the first effect in this record that has not decayed. At the 2.0-sigma threshold the net
edge is +0.226 R over 2017-2021 and +0.225 R over 2022-2026. Seven of the eight instruments are
positive.

## 3. The entry cost is measured, and it is the whole story

The spread at the weekly open, against the same instrument's midweek median, is not a guess:

  AUDUSD 3.2x, NZDCAD 6.8x, GBPUSD 11.7x, AUDCAD 12.6x, EURCHF 23.8x, EURUSD 26.0x, USDJPY 27.5x,
  XAUUSD 1.08x. Median across the seven foreign-exchange instruments: about 12x.

In R that is 0.19 to 0.36 of a stop paid before the trade earns anything. At the loosest threshold it
consumes the entire gross edge: net -0.022 R. At 1.5 sigma the net survives at +0.123 R, at 2.0 sigma
at +0.225 R. Doubling the measured spread makes every stopped configuration at every threshold
negative. Halving it turns all of them positive. The sign of the net edge is a spread question.

## 4. The edge and the cost live in the same fifteen minutes

This is the finding that matters more than the verdict. Three later entries were pre-registered:
the close of the first fifteen-minute bar (E1), the first bar whose spread falls to three times the
midweek median, searched up to four hours (E2), and the close of the bar sixty minutes after the
open (E3).

Fade minus random-side control, full-stop exit:

  entry       1.0 sigma   1.5 sigma   2.0 sigma
  at the open   +0.308      +0.333      +0.311
  E1            -0.007      +0.008      -0.048
  E2            +0.029      -0.012      +0.016
  E3            +0.011      -0.000      -0.055

At the open the fade beats a coin flip by a third of a stop. Fifteen minutes later it beats it by
nothing at all. The median fraction of the gap already retraced when the trade is entered is 24 per
cent at E1, 38 per cent at E2 and 46 per cent at E3.

So the directional edge is concentrated inside the first fifteen minutes, and the first fifteen
minutes is exactly where the spread is twelve times normal. The edge and the cost cannot be
separated by waiting, because every minute spent waiting for the spread to normalise gives up more
edge than it saves. That is a structural fact about this effect on this data, not a tuning problem.

## 5. The entry grid is a clean negative

Twenty-seven new cells, thirty-six in total, and a Bonferroni bar of |t| 3.20. Nothing in the new
grid clears it. The best new stopped cell is +0.047 R at t 1.13. Entering fifteen minutes late at the
loosest threshold is not merely unprofitable, it is significantly worse than random (-0.265 R,
t -9.05), which is itself evidence that the reversion is inside that first bar.

The later entries also degrade the tail, in a way that does not show in the net R column: the
intraday mark pulls away from the close mark as the entry is delayed (-2.00 R against -3.62 R at
E2, -2.77 R against -3.82 R at E3, against 0.1 R of separation at the open), because the position is
open while the adverse excursion is already happening. Waiting for a quieter quote buys a worse
price and a worse tail.

## 6. The one cell that survives, and how far it is from funding

At 2.0 sigma, full-gap target, one-R stop, entering at the open:

  248 trades, 26 a year, gross +0.462 R, net +0.225 R, t 4.63 against a bar of 3.20.
  Worst day in ten years: -3.94 R at the close mark, -4.09 R on the intraday mark.
  Implied ceiling: 3 per cent divided by the worst day = 0.761 per cent per R (0.734 on the
  intraday reading).
  Seven of eight instruments positive; gold the only negative and on thirteen trades.
  Stable across eras: +0.226 R then +0.225 R.

That is the only stopped cell in the thirty-six that clears the multiple-testing bar, and it was
identified before the entry grid was run, so it is not a product of the selection.

It still does not fund. To compound the two phases (8 per cent then 5 per cent, 13.4 per cent in
total) inside sixty days, the book needs 1.47 per cent a week. At this cell's own mean weekly return
that requires 3.61 per cent per R, which is 4.7 times its own ceiling. At the ceiling the cell earns
about 0.31 per cent a week, which reaches the two targets in roughly forty-one weeks, not nine.
Across the six baseline configurations that have a positive weekly mean, the required size is
4.0 to 14.8 times the ceiling; the other three lose money in an average week and cannot fund at
any size. In the
sixty-day simulation no cell reaches a 1 per cent full-pass rate at half a per cent per R; the best
cell reaches 21.6 per cent at 2 per cent per R, against a 48.5 per cent breach rate.

## 7. The stopless variant, stated plainly

The no-stop configurations show the largest average edge (+0.25 to +0.39 R) and the widest tail: a
worst day of -13 to -16 R, because the fade occasionally meets a gap that never comes back. At half
a per cent per R that is a breach of the daily limit in one week out of five to one in three
(15.4 to 29.3 per cent), against 0 to 3.5 per cent for the stopped cells. The no-stop variant is not
a cheaper exit. It is uninvestable at any legal size, and that is a fact about the exit, not about
the entry.

## 8. Marks, and why they hardly matter here

Every tail figure is reported on both marks. Unlike the multi-week books in this record, the two
readings are almost identical: the worst day moves from -3.94 R to -4.09 R at the surviving cell, and
from -6.02 R to -6.17 R at the loosest threshold. Nothing is held past Monday's close, so no floating
exposure survives to the mark. The marking bracket that moved one book's ceiling by a factor of four
moves this one by two per cent. The bracket is a property of holding positions for weeks, not of
trading.

## 9. Limits

- Resolution. The weekly open is a fifteen-minute bar, not the first print. A check on 819 weekend
  events in the one-minute data shows the median retracement of the gap is 7 per cent by five
  minutes, 16 per cent by fifteen and 72 per cent by the day, so the effect is not primarily a
  sub-fifteen-minute event. But the exact open print is invisible here.
- Intrabar order. When a bar touches both the stop and the target the stop is assumed first. That
  affects 21 of 776 trades at the loosest threshold, 4 of 429 and 1 of 248. It cannot change any
  conclusion.
- Prices are treated as bid with one full spread charged per round trip, taken from the measured
  spread at both legs. The panel's midweek spreads are institutional-tight (EURUSD one tenth of a
  pip); a retail account pays more, so the net edge here is an upper bound.
- One position per instrument per weekend, equal risk, no portfolio cap. A cap on correlated
  exposure would reduce the worst day, so the tail is conservative in that one direction only.
- The sample is uneven across instruments (three crosses from 2017, one from 2018, three majors and
  gold from 2020). The per-year trade counts are book-level.

## 10. The one open question, and what it would cost to settle

Everything above rests on a fifteen-minute bar at the open, and the finding in section 4 says the
edge lives inside that bar. Settling it needs one thing: one-minute or tick bid and ask, with real
quotes, across the same ten years and the same eight instruments, so the fade can be entered on the
first executable print and exited against the same path. Three routes exist. A free tick archive can
be downloaded instrument by instrument, hour file by hour file: roughly two to four thousand files
per instrument for the weekend windows alone, tens of thousands in total, several hours of throttled
downloading, and the spread it records is the archive's, not the broker's. A paid tick vendor sells
the same thing per instrument-year, at prices I have not quoted and would need to check. A demo
account at the broker he would actually trade gives the exact spreads he would pay, free, but only
forward from the day it is switched on, so it answers the question for next year and not for the
last ten.

Until one of those exists, the honest statement is: the effect is real, its size is larger than its
cost, and both sit inside the same fifteen minutes in a way this data cannot resolve. That is an
open question, not a closed one.
