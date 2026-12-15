# PRE-REGISTRATION: what changed between the two decades for the fade family

Ordered 12 December 2026. Written and hashed **before any state is tested**, because with five candidate states
the one that best separates two decades will separate them by construction.

## 1. The observation being explained, not assumed

The fade family, specification's Leg A, EURUSD, GBPUSD and USDJPY: design half 2005-2015 means of -0.034,
-0.032 and +0.063 R per month, evaluation half 2016-2025 means of +0.307, +0.226 and -0.091. The family earns
nothing in the first decade and earns in the second on all three pairs. That is the opposite of decay, so the
usual explanation is unavailable and the question is what changed.

## 2. The five candidate states, each defined exactly, each measured from data available before the trade

Every state is computed from the daily panel of the seven majors and from BIS policy rates, and every value used
for a trade on day t is the value as of the close of day t-1. No state may use the trade day's own data.

- **S1 realised volatility.** 20-day standard deviation of EURUSD daily log returns, annualised by sqrt(252).
- **S2 short-rate level.** The equal-weighted mean policy rate of the eight areas, in percent, from the BIS
  daily series, carried forward to the trade date and read as of t-1.
- **S3 trend strength.** The absolute value of the 60-day cumulative log return of EURUSD, in percent.
- **S4 dispersion.** The 20-day mean of the daily cross-sectional standard deviation of the seven majors' log
  returns, in basis points.
- **S5 volatility of volatility.** The 60-day standard deviation of the S1 series, in annualised vol points.

## 3. How each state is turned into a split, and the no-look-ahead rule

A trade is in the **high** state when the state's value at t-1 is above its own trailing median over the
previous 756 trading days, and in the **low** state otherwise. The trailing median is computed from data up to
t-1 only, so the split is available in real time and a state cannot be defined by knowing the future. Trades in
the first 756 days of a state's history are dropped rather than assigned.

## 4. The test, which is not "does this state separate the two decades"

For each state: the difference in net R per trade between the high and the low subset, two-sided, with its t.

Then, in this order:

1. **Choose on the design half.** Rank the five states by the absolute size of that difference over 2005-2015.
   Take the largest.
2. **Evaluate on the other window.** Apply that state's split, unchanged, to 2016-2025. Report the difference and
   its t there.
3. **Reverse it.** Rank on 2016-2025, take the largest, apply to 2005-2015, report the difference and its t.

**The bar.** Five states is five tries, so the bar for a difference measured in a window that was not used to
choose it is the two-sided 5% Bonferroni value for five, **t 2.58**, and the one-sided value **t 2.33**. A state
that clears it in the window it was not chosen on, with the same sign as in the window it was chosen on, is a
finding. Everything else is one line.

**What would make the whole thing fail**, stated before the run: if the two decades' difference is fully
explained by the family's own trade count and no state's split carries the difference into the other window at
t 2.58 or better, then the period effect is an arrangement of noise and the fade family's 2016-2025 result is
one decade of luck. That is the expected outcome and it is a real result rather than a failed test.

## 5. What is not being done

No new fade parameters. No re-selection of the depth or lookback. No search over split points: the split is
each state's own trailing median, fixed by rule, and no other quantile is tried. The three pairs are reported
together and none is dropped.

## 6. Scope

2016-2025 is development data at programme level. Nothing here is out-of-sample, and a state that passes makes a
candidate for a forward record, not a result.
