# Addendum: RB vs RB2, the four questions

## 1. Exact definitions, V0_base

Both cells come from one function, `core.sig_rb`, called twice with identical arguments, so the
entry lists are identical by construction. The stop is the only difference and it lives in `walk`.

**Trading day.** The 24 hours ending 17:00 New York, built with the tz database, so it moves with
US daylight time. Gold's feed has a real one-hour break right after that boundary; the FX majors
have no gap and simply roll.

**Range.** `hi = max(high)`, `lo = min(low)` over the bars whose UTC clock hour is in [0, 7) on that
trading day. The day is skipped if that window holds fewer than 16 bars (four hours).

**Entry.** First bar in the window UTC hour in [7, 8) and London clock before 16:00 whose high
exceeds `hi` (long) or whose low breaks `lo` (short). Fill at the range edge, as a stop order, not
at the bar's close. One trade per trading day per instrument. Skipped if ATR20 at that bar is NaN
or not positive.

**Exit, RB.** Initial stop at `entry - d*2.0*ATR20`. Checked bar by bar from the bar after entry,
gap-aware: if the bar's low is at or below the stop, fill at `min(open, stop)`. Then a chandelier:
`ext = max(high)` since entry, trail at `ext - 3.0*ATR20`, same gap-aware fill. If the London clock
reaches 16:00, exit at that bar's close. Hard cap 500 bars.

**Exit, RB2.** Identical except the stop sits at the far side of the range (`lo` for a long, `hi`
for a short) and there is no chandelier. Flat at 16:00 London.

**Rebalance unit.** There is none. Each trade is independent, one per instrument per trading day,
equal weight. The cell statistic is the plain mean of net R per trade, pooled across the four FX
majors. No compounding, no sizing, no capital.

**R denominator.** `R = ATR20` of M15, the mean true range over the 20 bars ending at the signal
bar. Same for both cells.

## 2. Entry overlap

Identical, and not by coincidence. 6,609 trade rows each, every `(symbol, timestamp)` pair shared,
symmetric difference zero. The two cells are the same trades with different exits. The equal n
therefore does not come from a schedule; it is the same list.

## 3. Trimmed result

Gross R, dropping the five largest gross trades from each cell inside each period separately.

| period | drop | RB gross | RB2 gross | trimmed diff |
|---|---|---|---|---|
| in sample | none | -0.1953R (n=3436) | +0.3316R (n=3436) | +0.5269R |
| in sample | top 5 | -0.2130R (n=3431) | +0.2799R (n=3431) | +0.4929R |
| out of sample | none | -0.3661R (n=3173) | +0.1850R (n=3173) | +0.5511R |
| out of sample | top 5 | -0.3855R (n=3168) | +0.1133R (n=3168) | +0.4987R |

Because the entries are paired, the right test is on the per-trade difference, clustered by date:

| period | paired diff | day-clustered t | days | top 5 dropped | t |
|---|---|---|---|---|---|
| in sample | +0.5269R | +4.54 | 1246 | +0.4762R | +4.33 |
| out of sample | +0.5511R | +4.60 | 861 | +0.4794R | +4.52 |

The difference is real and it is significant in both periods, not only in sample. That is a
stronger statement than the level test, which gives out-of-sample t 1.31 for RB2's own net R,
because pairing removes the market variance the two cells share.

## 4. The R denominator: confirmed from the code

`R = atr[s['t']]`, the ATR20 at the signal bar, and `cost = sp[e]/R`. So R is a per-trade quantity,
not a fixed cell-level constant: across the 6,609 trades the cost term has standard deviation
0.083 and ranges from 0.0013R to 3.86R. A fixed constant would have zero standard deviation.

Cost is nonetheless identical between the two cells to the bit, maximum absolute difference
0.000e+00, because it is the same trade: same entry bar, so the same spread, and the same signal
bar, so the same ATR20. The stop never enters the denominator. That is what produces the identical
cost, not a constant R.

So the premise as stated is wrong and the conclusion drawn from it is right. R is not the stop
distance, and neither cell is a stop-out-at-minus-one-R system. RB's stop sits 2.0R away, so a
stop-out costs 2R. RB2's stop sits a median 5.10R away (p10 3.68, p90 7.49), so a stop-out costs
5.1R. In a real account you size by the stop distance, so:

| construction | risk per trade | in-sample per unit risk | out-of-sample per unit risk |
|---|---|---|---|
| RB: 2.0 ATR stop + chandelier | 2.0R | -0.1235 | -0.2094 |
| RB2: far-side stop, no trail | 5.40R | +0.0555 | +0.0407 |

The +0.53R gap shrinks to +0.18R in sample and +0.25R out once sized. It does not vanish.

## 5. What the gap actually is, and it is not the stop

Exit decomposition, in sample, same entries:

| | stopped out | chandelier | held to 16:00 |
|---|---|---|---|
| RB | 44% at -2.02R | 52% at +0.85R | 4% at +3.4R |
| RB2 | 42% at -4.8R | n/a | 58% at +4.1R |

The chandelier is cutting 52 percent of RB's trades at +0.85R when holding them to 16:00 London is
worth about +4.1R on average. Adding the trail to the far-side stop is just as damaging. Removing
it from either stop fixes the rule:

| construction | in-sample | out-of-sample |
|---|---|---|
| 2.0 ATR stop + chandelier | -0.2471R | -0.4188R |
| 2.0 ATR stop, no trail | +0.2702R | +0.0973R |
| far-side stop + chandelier | -0.3035R | -0.4690R |
| far-side stop, no trail (RB2) | +0.2799R | +0.1323R |

Paired, trail removed minus trail present, at the 2.0 ATR stop: +0.5173R in sample with a
day-clustered t of +7.01, and +0.5161R out of sample with t +7.13. Drop the top five differences
and it is +0.4687R at t +6.74 and +0.4598R at t +6.99.

Two consequences. The chandelier is the damaging element, not the stop. And once the trail is
gone the 2.0 ATR stop is the better system, +0.135 in sample and +0.049 out per unit of risk
against +0.056 and +0.041 for the far-side stop, while risking 2R instead of 5.4R per trade. The
far-side stop only looks better because it is paired with the trail in one cell and not the other.

## 6. The bigger problem: the break direction adds nothing out of sample

Tested properly this time. For each entry I run the trade long and the trade short, same stop, same
16:00 exit. The average of the two is the direction-agnostic payoff: what you get from that entry
with a coin flip. The difference between the real trade and that average is what the break
direction is worth. Both are clustered by date.

| period | real direction | direction-agnostic baseline | break direction's edge |
|---|---|---|---|
| in sample | +0.2702R, t +1.99 | +0.0681R, t +0.43 | **+0.2021R, t +2.35** |
| out of sample | +0.0973R, t +0.67 | +0.0490R, t +0.91 | **+0.0483R, t +0.13** |

Drop the five largest edge observations and it is +0.1751R at t +2.09 in sample and +0.0183R at
t -0.26 out of sample.

An earlier version of this section quoted a permutation p-value instead. That test permutes
directions trade by trade and so ignores the fact that the four instruments trade on the same days.
Clustered, the in-sample edge is weaker (t 2.35, not above all draws) and the out-of-sample edge is
zero.

So the reading is: the break direction is worth about +0.20R in the fit window, marginally, and
nothing at all in the holdout. The direction-agnostic session payoff is +0.05R to +0.07R and is not
significant in either period. Neither component of the no-trail construction survives.

The one result that does survive, and survives hard, is the trail being destructive: paired, trail
removed minus trail present, +0.5173R at day-clustered t +7.01 in sample and +0.5161R at t +7.13
out of sample. That is a statement about a construction choice, not about a tradable edge.
