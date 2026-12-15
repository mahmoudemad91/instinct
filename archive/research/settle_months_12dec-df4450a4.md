# Settling 26.1 against 24.3, and one table with every row dividing

Run 12 December 2026 on the parent's instruction. Code `settle_months.py`.

## 1. The method, named

`months = target% / (mean R per month x risk% per R)`, with `risk% per R = 8 / |drawdown in R|`, the 10%
drawdown rule with a 20% margin inside it. The same arithmetic as `challenge_arithmetic_12dec.md`, and every
row below is recomputed a second way, as `8 / size = R needed` then `R needed / R per month`.

## 2. Which figure was wrong, and why

**26.1 is right and my 24.3 was wrong, and the error was the basis, not the division.**

The cell alone is 26.1 months at a drawdown of -39.6R, a size of 0.202% per R and a mean of **+0.0749R per
trade**, which is 20.3 trades a month and **1.5205R a month**. 8 / 0.202 = 39.6R needed; 39.6 / 1.5205 = 26.1.

My permutation table used the same size and a mean of **+0.0799R per trade**, which is 1.6215R a month, and
1.6215 is what turns 26.1 into 24.3. **+0.0799R is my own reconstruction of the corrected basis, which charges
the settled 1.164-pip spread where the frozen specification charges 0.0106 x P.** The recorded figure, +0.0749R,
is the specification's own per-trade charge and it is the authoritative one, so every row must be on it.

The other two rows in that table did divide, as the parent checked, because they used the joint monthly mean
correctly; only the cell-alone row was on a different mean from the cell it described.

## 3. The one table, on the specification's basis

The cell's series is my reconstruction with the 0.005R basis gap deducted per trade, which reproduces the
recorded +0.0749R exactly. That construction gives the cell's own drawdown as -40.41R rather than the recorded
-39.6R, a 0.8R difference in the path from applying the spread gap as a flat deduction instead of the
specification's per-trade charge; the recorded -39.6R and 26.1 months are the authoritative cell-alone row and
both constructions give about 26 months.

| row | drawdown | size % per R | R per month | to +8% | to +13% |
|---|---|---|---|---|---|
| **cell alone, as recorded** | **-39.60R** | **0.2020** | **+1.5205** | **26.1** | **42.4** |
| cell alone, my reconstruction | -40.41R | 0.1980 | +1.5184 | 26.6 | 43.2 |
| joint, realised arrangement | -35.35R | 0.2263 | +1.6955 | 20.8 | 33.9 |
| **joint, expected (shuffled median)** | **-38.80R** | **0.2062** | **+1.6955** | **22.9** | **37.2** |
| **joint, bad tail (shuffled 5th pct)** | **-45.77R** | **0.1748** | **+1.6955** | **27.0** | **43.9** |

Every row divides: 8 / 0.2020 = 39.60 and 39.60 / 1.5205 = 26.1; 8 / 0.2062 = 38.80 and 38.80 / 1.6955 = 22.9;
8 / 0.1748 = 45.77 and 45.77 / 1.6955 = 27.0.

## 4. What the settled numbers say

**At the expected drawdown the second leg buys about 3 months, not 7.** 26.1 months for the cell alone against
22.9 for the joint. The realised arrangement shows 20.8, and that arrangement is better than 82% of random
placements, so 20.8 is not the number to plan on.

**In the bad tail it buys nothing.** At the fifth percentile the joint drawdown is -45.77R, the size falls to
0.175% per R, and the route is 27.0 months against the cell alone's 26.1. A second leg that is worth three
months at the median and negative three at the fifth percentile is not the diversification the 19-month figure
promised.

## 5. The number to give him, if any

The honest single sentence: the second leg takes about three months off the route at the expected drawdown, and
in the arrangement that hurts it takes none, so the case for it is real but small and it is not a reason to
prefer the portfolio to the single cell on its own evidence.

## 6. Recorded rather than argued

The twenty worst joint days are a tautology and the conditional form, conditioning on the reclaim leg's
stop-outs and asking what the cell did, is the standing replacement: on the 65 days the reclaim leg stops out
the cell averages -0.026R and loses on 35 of 65, against +0.080R and 56.6% unconditionally.

## 7. A process defect worth naming

I gave three figures for the same route inside twenty minutes, 19.2 then 21.0 then 22.9, each defensible in
isolation because each was on a different construction, and the parent had to catch the inconsistency. The fix
is the one applied here: one basis declared at the top, every row recomputed by hand, and no figure reported
until it divides.
