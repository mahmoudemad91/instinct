# Pre-registration: three families, 9 Dec 2026 09:15 EET
Written before any of the three is run. Nothing below may change after a result is seen.

## 0. The screen that sets the instrument list (run before any signal)
Cost per unit of range, 2016-2025 daily bars on the server day, cost = FXCM 2023 measured hourly
spread at 07-15 UTC + 0.15 pip/side broker markup + 0.6 pip commission, both sides.

| pair | ATR14 pips | round turn pips | cost/(0.5 ATR) | VR5 | AR1 |
|---|---|---|---|---|---|
| EURUSD | 83.3 | 1.35 | 3.25% | 0.967 | +0.004 |
| GBPUSD | 111.2 | 2.04 | 3.66% | 1.025 | +0.031 |
| USDJPY | 102.6 | 1.96 | 3.83% | 0.964 | -0.012 |
| EURJPY | 114.0 | 2.20 | 3.86% | 0.916 | -0.025 |
| AUDUSD | 70.3 | 1.41 | 4.02% | 0.983 | -0.005 |
| USDCAD | 91.7 | 1.85 | 4.04% | 0.945 | -0.007 |
| GBPJPY | 156.4 | 3.72 | 4.76% | 1.037 | +0.023 |
| NZDUSD | 67.3 | 1.66 | 4.93% | 0.995 | +0.004 |
| AUDJPY | 91.2 | 2.32 | 5.09% | 0.971 | -0.009 |
| EURGBP | 59.4 | 1.61 | 5.42% | 0.992 | +0.014 |
| CADJPY | 90.2 | 2.47 | 5.47% | 0.932 | -0.038 |
| USDCHF | 69.0 | 1.90 | 5.50% | 1.017 | +0.017 |

INSTRUMENT SET, fixed here: EURUSD, GBPUSD, USDJPY, EURJPY, AUDUSD, USDCAD. The six cheapest by
cost per half-ATR. Each instrument is its own cell; nothing is pooled across instruments.
GBPJPY, NZDUSD, AUDJPY, EURGBP, CADJPY, USDCHF are excluded on cost and are not tested.

## 1. Risk unit, common to all three families
R = 0.5 x ATR14 of the server day at entry, fixed at entry. Stop at 1.0R. Because R is defined from
ATR and not from the pattern's own extreme, the round turn is 3.3-4.0% of R on every instrument in
the set by construction. Every family that died before this date defined R from the pattern, which
is how cost reached 0.26R and 0.50R and killed families that had gross edge.

## 2. Family A: displacement reversion, ported to the cost-screened set
MECHANISM, one sentence: a two-session move larger than 2 ATR is an overreaction by finite flow
rather than a repricing, so it partially retraces.
WHY THE MEDIAN AND NOT THE MEAN: the same construction already produces a positive median on
EURUSD (+0.078R, 55.9% win, 515 trades, held out), and a partial retracement is the modal path
after an overextension, not the tail; the tail is the continuation, which is why the median and the
mean are both positive but the median is the larger of the two per unit of win rate.
COST ANSWER: at R = 0.5 ATR the round turn is 3.3-4.0% of R. A retracement of a quarter of the
displacement is +1.0R gross. A positive median needs the modal retracement to beat 0.04R. It can.
CELLS, fixed: displacement k in {2.0, 2.5} ATR over 2 sessions; hold h in {3, 6} sessions. Signal on
the server-day close, entry at the next server-day open, exit at the close of hold-day h or on stop.
4 cells x 6 instruments = 24.

## 3. Family B: two-leg cross-sectional reversion among the majors
MECHANISM, one sentence: when one major has moved furthest against the equal-weighted basket of the
others over the past week, the idiosyncratic part of that move is flow and decays back toward the
basket, so going long the laggard and short the leader collects that decay with the dollar factor
cancelling.
WHY THE MEDIAN AND NOT THE MEAN: the position is dollar-neutral, so the payoff is the spread
between two instruments rather than a directional bet, and a spread of two near-symmetric return
series has no fat right tail for the mean to hide in; the typical outcome is the decay.
COST ANSWER: two legs, so 2 x 3.3-4.0% = 6.6-8.0% of R. Payable. The seven-leg basket version of the
same idea costs 7 x 3.5% = 24.5% of R and is DROPPED, not tested, on that arithmetic alone.
CELLS, fixed: ranking lookback L in {5, 10} sessions; hold h in {5, 10} sessions; trade the single
most extreme pair of the six, long the laggard against the leader, equal R on each leg, R counted on
the combined position. Rebalance every h sessions. 4 cells x 6 instruments = 24.

## 4. Family C: round-number barrier reversion
MECHANISM, one sentence: a poke through a round 100-pip level is defended by option barriers and
stop clusters whose flow is transient, so price returns to the side it came from once the poke fails.
WHY THE MEDIAN AND NOT THE MEAN: the level is a fixed attractor, so the modal path after a failed
poke is a return to the prior side within the session, and the exit is a clock rather than a target,
so the typical trade is the small reversion rather than a tail.
COST ANSWER: R = 0.5 ATR, round turn 3.3-4.0% of R, and the median session excursion after a failed
poke is 0.2-0.4 ATR on these pairs, so the typical win is 0.4-0.8R against 0.04R of cost.
CELLS, fixed: level grid 100 pips for every pair (0.0100 on 4-dp pairs, 1.00 on JPY pairs); overshoot
band b in {5, 10} pips beyond the level; entry at the close of the first minute that trades b beyond
the level and closes back inside; exit at the 21:00 UTC close the same day or on stop. 2 cells x 6
instruments = 12.

## 5. Dropped before testing, with the arithmetic
- Triangular arbitrage (quoted EURGBP against the EURUSD x GBPUSD synthetic): three round turns =
  10% of R, and the median one-minute triangular deviation on these pairs is inside the three-leg
  cost. A family that cannot pay its costs does not need a backtest. DROPPED.
- Seven-leg basket version of Family B: 24.5% of R. DROPPED.
- Any family whose R is defined from the pattern's own extreme rather than from ATR: cost/R above
  0.10 by construction on these pairs. DROPPED as a class.

## 6. The gate, unchanged, applied per instrument cell
1. Median trade positive.
2. Edge survives deleting the best 1% of trades by R.
3. Both fills charged the measured spread at the hour they occur, plus commission. For these twelve
   pairs the spread is now measured, not proxied.
4. Held out 2016-2025 for the verdict; 2005-2015 is construction context only and never decides.
5. Pre-registered here, before running.

PASS BAR, fixed now: a family travels only if at least 4 of its 6 instrument cells clear all five
gates with a positive median, and no cell is allowed to carry the family on its own. Frequency is
counted on the book (the sum of the cells), because a single instrument cannot reach 15 trades per
60 calendar days on these mechanisms and pooling for frequency is not pooling for edge.
A family that clears on fewer than 4 instruments is recorded as an instrument-specific result on
EURUSD and not as a family.
