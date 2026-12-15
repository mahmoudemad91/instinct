# What would have to be true

Written 9 Dec 2026 08:18 EET. This is the summary of where the work stands, stated as the
conditions any answer has to satisfy rather than as a list of what was tried. Every number is held
out 2016-2025 after the measured cost unless it says otherwise. Ledger: T643 to T652.

## The arithmetic the answer has to beat

The challenge needs +8% and then +5%, inside 60 calendar days. At 1R = 1% of equity that is about
13.4R in 60 days, or 0.223R per calendar day.

The best book this project has built makes +327R to +329R over 3,650 calendar days depending on
how the pooled EURUSD leg is assembled, which is 0.090R per calendar day, or +5.4R per 60 days. Its
daily standard deviation is 2.09R.

So the book needs 2.5 times its current edge at the same risk, or the same edge at 2.5 times the
risk. Its drift-to-volatility ratio is 0.062 per day, an annualised Sharpe of 0.99; the clock
requires 0.107 per day, or 1.69. The gap is a factor of 1.7 in Sharpe and 2.5 in return, and it
is not small enough to be a tuning problem.

Raising the risk does not close it. At 1% risk per R the 3% daily loss rule sits 1.43 standard
deviations from zero and the sequential walk fails on it in 26.7% of attempts; raise the risk and
that share rises faster than the return does. Cutting the risk to protect the daily rule pushes the
13.4R target past the clock.

## Condition one: a mechanism whose gross edge per trade exceeds the round turn by a wide margin

The round turn at the hours a London-session strategy actually fills is 1.36 pips (0.37 + 0.37
spread from the owner's own table, plus 0.6 commission). At the rollover hour it is 2.6.

Measured gross edges per trade on the ordinary day, three independent constructions:
- displacement reversion on EURUSD, 16,876 held-out trades: 0.16 pips mean, 0.57 pips median.
- EURUSD reclaim, 287 trades: gross 0.13R at a median risk unit of 28.5 pips (26 bp).
- EURUSD fade, 515 trades: gross 0.075R at a median risk unit of 131 pips (121 bp).

None of them is within a factor of two of the round turn. The displacement curve shows why this is
structural rather than a search failure: the gross edge is 1.5 to 2.8 percent of the size of the
move at every displacement size where it is positive, and it turns negative above 50 pips, where
large moves continue rather than revert. Scaling the mechanism up does not buy a bigger edge in
pips, it buys fewer trades and then a negative edge.

What would have to be true: a mechanism whose gross edge is at least 1.4 pips per trade net of
nothing else, at 15 or more trades per 60 calendar days. Nothing in 652 ledger rows has produced
that on retail FX at this account's cost. Either such a mechanism exists outside the families
tested, or the account's cost has to fall by an order of magnitude, or the answer is that this is
not available at this cost.

## Condition two: a book that does not bleed between the days that pay

This is the condition the current book fails, and it is separate from the edge. The book makes its
entire profit on 41 days out of 2,508. Cable needs 16 days for its whole +89.1R; yen needs 28 for
+190.6R. Between those days the book does not lose money, it simply does not earn: outside the top
1% of days it makes about +1.6R per 60 calendar days, against +5.4R with them.

That shape is incompatible with the rules even when the total is adequate, because the 3% daily
rule and the 10% floor are both about the path, not the destination. At 1% risk per R the book
fails the daily rule in 26.7% of attempts and the floor in 15.1%.

What would have to be true: either the good days are frequent enough that a 60-day window almost
always contains one, or the losing stretches between them are shallow enough that the daily rule is
not tripped. Today 56.9% of 60-day windows contain at least one of the top-1% trades, and in the
windows that contain none the pass rate is 10.8% against 34.7% in the windows that do.

## Condition three: the clock, or the shape

The two mechanisms in this project with a positive median trade are both too slow for the clock:
EURUSD reclaim at 4.7 trades per 60 calendar days and EURUSD fade at 8.5, against a gate of 15.
The reclaim passes 7 of 10 attempts when the deadline is removed, with a median 423 days to pass.

What would have to be true: either the objective changes from 60 days to something a 5-trade-per-60
instrument can reach, or a mean-reversion mechanism is found that trades three times as often
without giving up its median. The one that trades often enough, displacement reversion at 277 per
60 days, has a positive median before cost and a 1.36-pip round turn against a 0.16-pip edge.

## What has actually been established, in one paragraph

The market does have an ordinary-day reversion edge, and it is real: the median gross trade is
positive in both constructions that were built to test it. It is worth about a fifth of a pip to
half a pip per trade on EURUSD. The account charges 1.36 pips to take a trade during the London
session. The edge that pays for a challenge in this project is a different one, the continuation of
large moves, which is what both surviving legs trade, and it arrives on about 41 days in ten years,
which the 60-day rules punish. Those two facts, a cost floor of about 1.4 pips and a tail that
arrives 41 times in a decade, are the whole answer. Every mechanism tried ran into one or the other.

## What would change the answer, concretely

1. A per-trade gross edge of 1.4 pips or more at 15+ trades per 60 days, from a family not yet
   tested. Nothing in the inventory is close.
2. An account whose round turn is under about 0.1 pip. At 0.1 pip the displacement mechanism turns
   from -28.7R per 60 days into roughly +1.4R, still short of the 5.37R the current book makes.
3. A different clock. At 423 median days the reclaim is a real strategy and not a challenge answer.
4. A book whose daily standard deviation is low enough that the 3% rule is not the binding
   constraint while the drift is high enough that 13.4R arrives inside 60 days. Nothing built here
   has both.
