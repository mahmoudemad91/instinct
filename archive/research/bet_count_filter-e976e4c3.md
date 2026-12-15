# The bet-count filter: a governing rule, applied before any implementation

11 December 2026. Written on the parent's instruction of 18:52. This filter applies to every family from here. It is a filter, not a preference: a family that fails it is not a candidate however good its number looks, and the number is never computed.

## The arithmetic it encodes

Size is capped at about 0.59 percent of equity per R by the 10 percent floor, and the daily rule caps the day on top of that. To reach the challenge target inside 60 days at 0.1 to 0.2R a bet needs 80 to 160 independent bets in that window. That is 1.3 to 2.7 independent bets a day, every day.

**The word that does the work is independent.** Ten versions of the same trade is one bet. The filter therefore has three numbers, and the third is the one that decides:

1. **Nominal count**: entries per 60 calendar days, summed across instruments.
2. **Episode count**: distinct days on which at least one entry occurs. This is the count if every instrument firing on the same day were the same bet.
3. **Effective count**: `episodes x k / (1 + (k-1) x rho)`, where `k` is the mean number of instruments firing per episode and `rho` is the mean pairwise correlation of the bets' returns within an episode. This is the count the arithmetic in the paragraph above refers to.

A family passes if the effective count is at least 80 per 60 days at the threshold the specification uses. Between 80 and 160 is the acceptable band; above 160 is fine and below 80 is a fail.

## How it is computed before a run

Nominal and episode counts come from the specification and the price panels alone, with no P&L: count the entries the rule would take. `rho` needs the bets' returns, which is a P&L computation, so it is measured in the run rather than before it. That leaves two honest outcomes at the specification stage:

- effective count clearly above 80 even at an unfavourable `rho` (say 0.6): the family proceeds.
- effective count below 80 even at a favourable `rho` (say 0.2): the family stops before implementation.
- anything in between: the family proceeds **only** with a pre-stated kill rule, that if the measured `rho` puts the effective count below 80 the family is closed on the count and its t is not reported as a result.

That third case is the dangerous one and it is where most candidates will land, so the kill rule has to be in the specification before the run, not negotiated after.

## What it does to the two candidates on the table

Measured on 36 instruments with usable panels, excluding the two quarantined splices, over 2005-2015, 80,289 valid instrument-days:

| family | nominal per 60d | episodes per 60d | k | effective at rho 0.2 | at 0.4 | at 0.6 | verdict |
|---|---|---|---|---|---|---|---|
| MR-1 at 0.5 ATR | 258 | 36 | 7.05 | 74 | 55 | 44 | **fails at every plausible rho** |
| MR-1 at 1.0 ATR | 36 | 12 | 6.4 | 24 | 18 | 14 | fails on the nominal count alone |
| TOD-1 | 43,579 | 41 | 36 | 185 | 98 | 67 | borderline: passes only if rho is below about 0.55 |

So the filter does what it was built to do: it kills the mean-reversion family before a line of implementation is written, and it leaves the time-of-day family alive only if the cross-sectional correlation of same-window returns is low. That number is not knowable without computing the returns, and the specification therefore carries the kill rule.

## Why this is the right order

The last three families each cost a day of implementation and reconciliation before dying on the edge. This filter costs an hour, uses no P&L, and is decisive. Applying it first is the cheapest thing the programme does.
