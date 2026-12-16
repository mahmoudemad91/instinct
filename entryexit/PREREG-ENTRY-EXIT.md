# PREREGISTRATION: conditional entry and trailing exit, frozen 16 Dec 18:37

Frozen from Main's 18:37 message, which carries the two outside readers' converged proposal. Nothing below may be
changed after the first run. If the hypothesis fails, it is reported as failed; 20th to 25th percentile, six bars to
eight, 20-bar to 18-bar are forbidden changes.

## Hypothesis
Information is not in the break event. It is in the market state before the break and the market's behaviour after it.

## Entry specification
1. Compression: the instrument's 20-session realised volatility is below its own 20th historical percentile, computed
   only from information available at the time.
2. Directional alignment: daily close above the 50-day moving average with that average's 20-day slope positive.
   Reverse for shorts.
3. Expansion: a completed 30-minute candle closes above the previous 20-bar high, and its true range exceeds 1.5 times
   the median true range of the preceding 20 bars.
4. Retest: within the next six 30-minute bars, price revisits the breakout level and closes back above it. Enter on the
   bar after the hold, not on the original breakout.
5. Symmetric long and short.

## Exit specification
- The baseline ATR stop stays. The fixed profit target is REMOVED.
- Once the trade reaches +1R, a trailing stop sits 3 ATR from the highest high since entry (lowest low for shorts),
  exiting when a completed 4-hour candle closes below it (above it for shorts).
- A maximum holding period is kept as an operational safeguard only, never as the exit.

## Experiments, run separately before combining
A. New entry, baseline exit. Run first, because the entry is where the information would be.
B. Baseline entry, new exit.
C. Both together, only if A or B is not already a failure.

## Costs, instruments, dates, sizing
Identical to the original experiment: measured spread per instrument where one exists, flat 1.06bp otherwise, entry at
the next bar's open, gross R measured against the stop distance, cost in R as spread times price over risk distance.

## Abandonment criteria, fixed now
The hypothesis dies if ANY fires:
1. Aggregate out-of-sample gross expectancy is not positive after accounting for uncertainty.
2. The block-bootstrap confidence interval for gross expectancy includes zero with no credible improvement over the
   unconditional baseline.
3. The apparent edge is concentrated in one instrument or one historical period.
4. Net expectancy remains negative after realistic costs and slippage.
It must also survive a multiple-testing correction that accounts for everything searched today (3,060 intraday books
plus trend, cross-sectional momentum and their combination), not only this run.

## Implementation decisions that must be fixed BEFORE the first run, not after
These are unresolved in the frozen text and each one changes the result, so each is written down here and chosen once:
1. Session definition for the 20-session realised volatility: which hours constitute a session on a 24-hour FX panel,
   and whether the 20th percentile is computed on an expanding window (point-in-time) or the full sample. Point-in-time
   is the only honest choice; the full sample would be look-ahead.
2. Alignment of the 30-minute entry logic with the 4-hour exit logic: an entry in the middle of a 4-hour candle must
   use only that part of the candle that has closed, and the trailing stop may only act on completed 4-hour candles.
3. Entry price: the open of the bar after the hold, as written, and no slippage beyond the measured spread.
4. Stop distance when the baseline ATR stop is carried over from a 4-hour ATR onto a 30-minute entry.
5. Overlapping positions: whether a second signal in the same instrument is allowed while a trade is open. Default is
   no, one position per instrument, first signal wins.
6. Maximum holding period value, which the frozen text leaves open: fixed at 40 4-hour bars (about one week) and not
   tuned.
7. Whether the compression filter is evaluated on the daily series or the 20-session series, and whether the percentile
   uses at least 250 sessions of history before the first eligible trade.

## Addendum, 16 Dec 18:39, recorded before the run was reported
Main added a fifth criterion after the preregistration was written and before the verdict: fewer than 100 trades across
the sample makes the experiment INCONCLUSIVE rather than passed, and it may not be rescued by loosening a filter.
Trade count per year goes in the verdict line. The multiple-testing correction counts this as the 3,064th search of the
day (3,060 intraday books plus the three premium tests). Two decomposition tests were also required before any credit
was given to the exit experiment: gross expectancy per trade with cost separated out, and a tail test (mean with the top
five per cent removed, the median, and the share of net profit carried by the top one per cent of trades).

## Result, 16 Dec 18:39
FAILED on criteria 1 and 2. A: 2,007 trades, gross +0.0275 R [-0.0082, +0.0617], net +0.0186, net Sharpe 0.27.
B: 1,062 trades, gross +0.1234 R [-0.0040, +0.2483], net +0.1145, net Sharpe 0.49, median -1.0000, top one per cent of
trades carrying 77.3 per cent of net. Corrected p 1.0 for both. Criterion 3 did not fire: the effect is stable across
2011-2017 and 2018-2025 and survives dropping the one negative instrument. C not run.
