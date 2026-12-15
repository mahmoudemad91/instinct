# The cost map: the round turn at which each closed family would pass

Run 12 December 2026. Code `cost_map.py` and `cost_map_bp.py`. **This is a re-evaluation of closed results under
a different cost, not a new search: it adds nothing to the trial count and produced no candidate.**

Everything but the round turn is held fixed. For an R-denominated family `cost_R = rt_bp / stop_bp`, so a
different round turn rescales the per-trade cost exactly by `rt_new / rt_old` and the stop, the entry, the exit
and the outcome are untouched. For a bp-denominated family the net is the gross minus the round turn directly.

Two bars per family: **1.96**, the single-hypothesis bar, and **4.53**, the programme's evidence bar after its own
search count. The column that answers the question is the last one: the highest round turn at which the family
still clears the bar its count has spent.

## The table

| family | n | t at 0.50bp | t at 0.75bp | t at 1.00bp | t at 1.50bp | clears 1.96 up to | clears 4.53 up to |
|---|---|---|---|---|---|---|---|
| **ORB cell USDJPY** | 3,974 | +4.27 | +3.64 | +3.00 | +1.74 | **1.41bp** | **0.40bp** |
| ORB cable GBPUSD | 2,701 | +2.89 | +2.45 | +2.00 | +1.12 | 1.02bp | never |
| fadeL10 EURUSD | 1,145 | +1.47 | +1.37 | +1.27 | +1.07 | never | never |
| fadeL10 GBPUSD | 1,158 | +1.00 | +0.90 | +0.79 | +0.58 | never | never |
| fadeL10 USDJPY | 1,094 | -0.10 | -0.19 | -0.29 | -0.48 | never | never |
| reclaimK10 EURUSD | 678 | +3.58 | +3.23 | +2.88 | +2.18 | 1.66bp | never |
| clock G1 EURUSD | 282 | +3.88 | +3.78 | +3.67 | +3.46 | 3.00bp | never |
| intraday momentum FX, median cell | 198 cells | -2.13 | -3.04 | -3.90 | -5.59 | never | never |
| intraday momentum indices, median cell | 45 cells | -0.07 | -0.81 | -1.29 | -2.37 | never | never |
| multi-day hold H=5, median cell | 23 cells | +0.05 | -0.06 | -0.17 | -0.40 | never | never |

"Never" means it does not clear that bar at any round turn, **including zero**. The three bp families are
reported per cell rather than pooled, because pooling hundreds of overlapping cells into one list treats
correlated trades as independent and inflates t; the median cell is the object those families were judged on,
and the counts of positive cells at each round turn are in `cost_map_bp.py`'s output.

The settled basis runs **1.06 to 2.20bp** across the 30 priced instruments.

## The one number per family: the cheapest round turn at which it passes

- **ORB cell USDJPY: 0.40bp.** That is the price of this family's answer.
- ORB cable GBPUSD: no price. It clears 1.96 at 1.02bp or less but never clears the bar its count spent.
- fadeL10, all three pairs: no price. The EURUSD version does not clear 1.96 even free.
- reclaimK10 EURUSD: no price for 4.53; 1.66bp for 1.96.
- clock G1 EURUSD: no price for 4.53; 3.00bp for 1.96.
- intraday momentum FX and indices, multi-day hold: no price, not even zero.

## The slippage caveat, which is doing work

A venue that quotes half the spread and slips twice as much is not cheaper. The cell's basis charges 0.3 pips of
slippage on stop exits, 41.6% of trades. If slippage scales inversely with the quoted round turn:

| quoted round turn | slippage | mean net R | t |
|---|---|---|---|
| 0.40bp | 0.3 pips fixed | +0.1061 | +4.52 |
| 0.40bp | 0.6 pips doubled | +0.0986 | **+4.18** |
| 1.06bp, today's quote | 0.3 pips fixed | +0.0669 | +2.85 |
| 1.06bp, today's quote | 0.6 pips doubled | +0.0594 | +2.52 |

**With slippage doubled the cell clears 4.53 only at a quoted round turn of 0.26bp or less, and it clears 1.96
only up to 1.28bp.** So the price of the cell's answer is 0.40bp if slippage is unaffected and 0.26bp if it
scales inversely. Either way it is a quarter of what the settled basis charges.

## What this says about the fee, which is the point

The fee is the constraint for exactly one family, and that family is the one that survived. **For the other nine,
no venue price rescues the verdict: they need a round turn below zero, not a cheaper one.** So the sentence "no
edge at this price" would be right about the cell and wrong about everything else. The closed families were not
closed by the fee at the margin; they were closed by not having the gross.

That distinction matters because the opposite claim is the tempting one. A cheaper broker would not reopen the
fade family, the reclaim family, the clock, the momentum families or the multi-day hold. It would move one
number, the cell's t, from 2.85 to something above 4.53, and only if the quote fell to about a third of the
settled basis without the slippage rising.

## Scope

2016-2025 is development data at programme level. The 4.53 bar is the one the programme's own search count
earned; a reader who thinks a single family re-tested deserves 1.96 can read the column beside it, and the
difference between the two columns is the whole argument about what a search is worth.
