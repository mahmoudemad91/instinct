# Stated assumptions: spread point values

Recorded 12 Dec 2026, after the index run, as method.

## What the number is for

The delivered panels carry the spread in the broker's own point units. The cost in R is the round turn in price units divided by the stop distance in price units, so the two must be in the same units. The multiplier from point units to price units is therefore load-bearing for every cost figure, and a wrong multiplier is a silent, uniform scaling error on cost.

## NDX100, documented

The meta json gives point 0.01, digits 2, trade tick size 0.01, contract size 20, spread 100 points at the time of export. The multiplier is 0.01. Median measured spread on the usable panel is 1.60 index points, 0.88 basis points of price. That is consistent with the programme's earlier measured round trip of 0.38 to 1.15 basis points on NAS100.

## US30Cash and USTECHCash, assumed at 0.1

No meta json exists for these. Two candidates: 0.01 and 0.1.

At 0.1 the median measured spread is 4.00 points on US30, which is 0.80 basis points, and 1.60 points on USTECH, which is 0.55 basis points. Both sit in the same band as the NDX100 measurement of 0.88 basis points on the same broker.

At 0.01 they would be 0.08 and 0.06 basis points, twenty times tighter than the sibling symbol and roughly an order of magnitude tighter than any liquid index CFD. That is not credible.

The cross-check that settles the direction of the error: NDX100 and USTECHCash are the same underlying on the same broker. Their measured spreads in basis points on overlapping days are 1.46 and 0.55 at the 0.1 assumption, a ratio of 2.7, which is a wide but ordinary difference between two symbols on one feed. At the 0.01 assumption the ratio would be 27, which no two symbols quoting the same index on the same broker would show.

Assumed: 0.1 for both.

## WTI, assumed at 0.01

0.01 gives 10.2 basis points, which is 8 cents on an 83 dollar barrel, an ordinary crude CFD spread. 0.1 would give 102 basis points, which is 80 cents and not credible. WTI sits outside the index gate in any case.

## Why it is not load-bearing

Cost is 0.0049R per trade on the best index cell, half a percent of R, because the stop is 5.2 percent of price and the spread is a fraction of a basis point. A tenfold error in the multiplier moves that cell's net from +0.1008R to +0.081R and moves no verdict, since the bar is 3.485 and the cell's t is 2.40 either way.

The assumption would become load-bearing if a cell's stop were tight enough for the spread to be a material share of R, which on these instruments means a stop under about half a percent of price. None of the forty cells comes near that, and no cell with such a stop would pass the shape rules anyway.

## Standing rule for new panels

Ask for the meta json with every symbol. Where it is missing, do both of these: state the multiplier, and state the basis points it implies for the median measured spread, so the number can be checked against the same broker's other symbols. If two candidate multipliers are plausible and the cost is not a small share of R, hold the symbol rather than pick one.
