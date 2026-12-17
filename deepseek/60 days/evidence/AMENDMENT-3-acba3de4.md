# Amendment 3 to FX-H4-EMAPB-2026-12-17

Written before any reported statistic was computed. Full disclosure of what the
first engine build did and why it was thrown away.

## A3.1 One non-physical print per file, and the cleaning rule

A first run of the engine produced H4 ATR values up to 880 pips on EURUSD, which
is impossible. Cause: the vendor's M1 file carries a single bar on 2001-06-08 at
03:32 with open = high = low = close = 1965.0001 against a local level of 0.8497.
One print like that corrupts the 14-bar Wilder ATR for about two and a half days
and, through the 1.5 x ATR stop, every trade in that window.

Cleaning rule, mechanical and stated before the reported run:
drop any one-minute bar whose close deviates from the centred 721-bar rolling
median by more than 50 percent (|log(close/median)| > log(1.5)). Bars are dropped,
not repaired, and the count dropped is reported per instrument. On EURUSD this
removes exactly one bar. GBPUSD is checked with the same rule and its count is
reported.

Nothing else in the cleaning changes: no outlier winsorising, no gap filling, no
resampling of prices.

## A3.2 The first engine build was wrong in a direction that flattered the result

Disclosure, because it matters for how much the numbers can be trusted: the first
build had a break-even bug. Once the stop had been moved to entry, the loop
re-tested the break-even trigger, which stays true while price is beyond 1R, so the
trade never reached its target check and instead fell through to the data-gap exit
at whatever price the last available bar carried. The tell was that no trade in the
whole run ever exited at its 2R target.

It was caught by unit-testing the exit resolver on synthetic paths (1R then 2R, 1R
then back through entry, 1R then through the original stop), fixed so break-even
arms exactly once and the moved stop applies from the next one-minute bar, and the
resolver re-tested. No reported statistic in the final report comes from the buggy
build. The bug made results better than reality, not worse, so the corrected
numbers are the conservative ones.

## A3.3 Ungated measurement cell (declared before the reported run)

The 8 percent maximum-loss guard halts the strategy permanently. If it triggers,
every later statistic describes only the period before the halt, and the
out-of-sample window can end up with no trades at all. That would answer "does it
survive the account" but not "does the edge exist", and the brief asks for both.

- The verdict is computed from the guarded run, exactly as registered.
- Cell O: identical configuration with the 8 percent halt disabled, every other
  guard unchanged (two trades per day, 2.5 percent daily stop, Friday 20:00 UTC,
  news filter). This is the measurement vehicle for expectancy in R, win rate and
  the long/short split over the full sample, in sample and out of sample.
- If the guarded run halts, the halt date and the equity at the halt are reported
  as a result in their own right, not as a footnote.
