# Amendment 1 to the flush-magnitude reversal prereg: a minimum risk floor

Written and hashed before either build is re-run. This amends `prereg_flush_reversal_12dec.md` (sha256
207b379a2582b341527f5a59e905d1beb62867a89ca6cb3e600eeb25a31afcce) and does not replace it. Everything in the
original stands except the two changes below.

## Why an amendment rather than a re-run

The two implementations disagreed on XAUUSD, w1 30, k 0.5, T-ATR, arm A: build A n 335 gross -0.0545R, build B
n 264 gross +4.5552R. The cause is the risk denominator. The stop is the flush low, so `risk = entry - flush_low`
can approach zero by construction, and one trade at stop 0.685bp produced R +117.9 and moved a 264-trade cell's
mean by 4.8R. The original prereg declared a **maximum**-risk guard and no minimum, which is a hole in the
specification, not in either build.

## The amendment, declared before any re-run

**Floor 1, the primary.** A trade is excluded when `risk < 5 bp of price` **and** `risk < 0.25 x the prior day's
60-minute ATR`, both counted and reported separately. The two conditions are an AND because a single absolute
floor alone excludes instruments whose natural stops are small and a single relative floor alone lets a quiet
instrument through with a stop of pennies.

**Floor 2, the sensitivity floor, reported beside it.** A trade is excluded when `risk < 2 bp of price`. This is
declared so that the reader can see whether the verdict depends on the floor that was chosen.

**Because Floor 1 was chosen after seeing that it raises the mean, both are reported for every cell and the verdict
is stated against both.** If the verdict differs between them, both verdicts are reported and neither is called
the result.

**Full distribution beside every mean.** Every cell reports n, mean R, t, the median, the 5th, 25th, 75th and 95th
percentiles, the minimum and the maximum, and the share of the total R carried by the largest single trade. A mean
without those beside it is not reportable in this family.

## Unchanged

Same six instruments, same 08:00-15:59 London session, same two threshold definitions, same two arms, same stop and
exit, same split, same bar, same single test under the user's override at Telegram 107984573. **This amendment is
not a further look and does not add a cell: it is the same 144 effective cells measured with a denominator that
cannot vanish.** The override remains spent once the family is closed.

## Reconciliation

Both builds dump their trades for the cell w1 30, k 0.5, T-ATR, arm A, and the two lists are joined on session date.
Every joined trade must agree on entry price, stop, risk and R to 1e-9 before any figure from the full grid is
reported.

## Status

Nothing re-run at the time of this registration.
