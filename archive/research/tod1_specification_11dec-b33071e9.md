# Specification for review: TOD-1, the London session clock family

11 December 2026. NOT REGISTERED, NOT RUN. Count computed from the specification alone, no P&L.

## Verdict on the filter, stated first

**TOD-1 passes the count filter if the cross-sectional correlation of same-window returns is below about 0.55, and fails it above that.** Nominal count 43,579 entries per 60 days on 36 instruments. Episodes are every trading day, 41 per 60 days, with 36 instruments per episode. Effective count: 185 at rho 0.2, 98 at 0.4, 67 at 0.6. So the family is a genuine candidate on count for the first time tonight, and the specification carries a kill rule for the case where the correlation is high.

## The mechanism

A fixed window, entered and exited by the clock rather than by a signal, on every instrument every day. Its appeal is not cleverness: it is the only shape that produces a bet every day by construction, which is what the arithmetic demands.

**The honest prior is weak, and the record already says so in part.** The overnight-versus-intraday split has been tested before in this programme (S-overnight-split, S-night-close), and the published anomaly in equity indices runs the other way: indices have historically earned their return overnight rather than in the cash session. A family that bets on the session drift is therefore betting against the documented direction in one asset class. That is stated here because it is the strongest argument against the family, and it belongs in the specification rather than in the post-mortem.

What is genuinely untested is the specific combination: a fixed London window, held long-only in the direction of each instrument's own pre-sample drift, across the whole 36-instrument universe at once, with the count and the correlation reported as the primary outputs.

## Frozen specification

- **Window:** enter at the 08:00 UTC close, exit at the 16:00 UTC close, every trading day, every instrument. No signal, no stop, no discretion.
- **Direction:** fixed per instrument and not fitted inside the test window. The sign is the sign of that instrument's mean 08:00-16:00 return over **2005-2009**, which is the pre-sample block. The test window is **2010-2015**. 2016-2025 is reserved and untouched. This is the one place a number is taken from data, it is taken from a block that is not the test block, and it is stated so that a reader can discount the result by however much he thinks that fitting is worth.
- **Risk unit:** R = the instrument's mean absolute 08:00-16:00 return over the same 2005-2009 block, so a bet of one R is a typical session move for that instrument.
- **Cells:** one per instrument, 36 cells, every one logged whether positive or negative.
- **Cost:** measured basis-point round turn per instrument plus the 2x arm. This is the binding constraint for the family and the report must say so explicitly: a session drift of a few basis points against a 0.6 to 1.0 basis point round turn is a family that can be killed by cost alone, and the cost-as-a-fraction-of-R line goes above the table.
- **Bar:** 4.53 family-wide, with 36 cells added to the count.

## The counts, measured

| measure | value |
|---|---|
| instruments | 36, excluding the two quarantined splices |
| instrument-days 2005-2015 | 81,045 |
| entries per year, nominal | 265,288 |
| entries per 60 days, nominal | 43,579 |
| episodes (trading days) per 60 days | 41 |
| mean instruments per episode | 36 |
| effective per 60 days at rho 0.2 / 0.4 / 0.6 | 185 / 98 / 67 |

## The kill rule, stated before the run

The run measures rho, the mean pairwise correlation of the bets' returns within a day. If the effective count is below 80 per 60 days, the family is **closed on the count** and its t is not reported as a result. If it is at or above 80, the t is reported against 4.53 with the usual tests: positive median cell mean, positive top-1 percent cut, positive 2x cost arm.

This is the third case in the filter document, and the kill rule is written here rather than after the fact because that case is where most candidates land.

## What a pass would and would not license

Would license: that a fixed London-window bet, direction-fixed from a pre-sample block, earned a positive expectancy on 36 instruments in 2010-2015 at a cost that did not eat it. Would not license: anything about 2016-2025, anything about a challenge plan until the drawdown and the pass rate are computed, and nothing about why, since a clock family has no mechanism beyond the drift it measures.

## What I would do next if the parent picks this one

Implement twice from this specification, reconcile trade by trade, run 2010-2015 only, and report the count table and the correlation first, before any P&L. If the correlation kills it, the run stops there and the ledger records a family killed on the count rather than on its edge, which is a cheaper and cleaner outcome than the last three.
