# Pre-registration: clock-free risk sweep on the restated book

Written 9 Dec 2026 08:34 EET, BEFORE the sweep was run. Mandate: main, 9 Dec 2026 08:32.
Book: the three-arm book at measured cost, cable 1.0 + yen 1.0 + EURUSD pooled 1.0, held out
2016-2025, 2,608 business days, +5.4R per 60 calendar days, daily sd 2.09R.

## The frame
The 60-day clock is REMOVED entirely. An attempt runs from its start until one of:
- PASS: equity reaches +8% (phase 1), then +5% off the new equity (phase 2);
- FLOOR: equity falls 10% below the current phase's own starting equity;
- DAILY: any single day loses more than 3% of that day's opening equity;
- OPEN: the data ends with the attempt still running.
No other exit. No time limit.

Two frames are reported and they are not interchangeable:
- SEQUENTIAL, as instructed: one attempt at a time, the next starts the business day after the
  previous one terminates. At low risk this yields very few attempts in ten years, and where it
  yields fewer than ten the pass share is marked not estimable rather than printed as a number.
- ROLLING MONTHLY STARTS, as a second and clearly labelled frame: an attempt begins on the first
  business day of every month, overlapping freely. 120 attempts, no clock. Overlapping attempts are
  not independent and this frame exists only so the low-risk cells can be estimated at all.

## Risk cells, fixed now
0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.50, 0.60, 0.75, 1.00, 1.25, 1.50 percent of equity per 1R.
That is 13 cells, decided before the run, no others.

## What is reported per cell
1. P(pass), with the attempt count.
2. Floor-breach share, daily-rule share and open share SEPARATELY. They are never folded into a
   single fail number.
3. Calendar days from start to pass: median, interquartile range and maximum, because a long median
   with a short tail is a different proposition from a long median with a long tail.
4. The binding constraint, named: whichever of the floor, the daily rule or the unfinished clock
   accounts for the largest share of attempts that do not pass.

## The control
The same sweep on a zero-edge shuffle: each day's R multiplied by a random sign, which keeps the
magnitude distribution and the variance and sets the drift to zero, 200 replicates, the same frame
and the same risk cells. The book's pass share is compared with the shuffle's at every risk. A pass
rate that rises only because there is more time will rise in the shuffle too, and that comparison
is the point of the exercise.

## The reference line
For a driftless walk with no daily rule, the probability of touching +8% before -10% is 10/18, and
then +5% before -10% from the new level is 10/15, so about 37% for the two phases together. Any
result near that line is barrier geometry rather than edge, and will be reported as such.

## What will not be done
No re-fitting the book, no changing the phases, no adding a deadline back to make a cell look
better, and no reporting the best risk as a recommendation. If the book cannot beat its shuffle at
any risk, that is the finding and it is stated plainly.
