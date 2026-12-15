# Clean sweep, seven families, sparse density

All gated two-implementation. Bar: cell 3.748, ceiling 4.899. Baseline row below.

| family | cells | pooled median t | best cell median t | instrument | entry | exit | pos% of grid | median net R | R/60d | best config anywhere | citation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 20 | -0.27 | +1.59 | NSXUSD | L | X1 | 93% | +0.0610 | +0.49 | +3.49 | Nison 1991/2001, engulfing on real body; spec stricter (range engulf) |
| F2 | 20 | -1.79 | +1.31 | XAUUSD | B | X1 | 93% | +0.0400 | +0.61 | +2.93 | no single authority; prior day/week extremes, pivots, round numbers |
| F3 | 20 | -0.37 | +1.24 | XAUUSD | L | X1 | 100% | +0.0407 | +0.54 | +2.90 | no single authority; BOS/CHoCH from confirmed pivots |
| F4 | 20 | -0.07 | +0.88 | XAUUSD | S | X1 | 85% | +0.0679 | +0.11 | +2.51 | ICT order block, narrowed to a numeric displacement rule; no canonical definition exists |
| F5 | 20 | -0.92 | +0.01 | USDJPY | S | X1 | 56% | +0.0003 | +0.00 | +1.47 | Edwards and Magee; two pivots to draw, third to confirm, judgement removed |
| F6 (cells are arm x stretch multiple, so 10) | 10 | -7.91 | +0.27 | USDJPY | None | X2 | 52% | +0.0033 | +0.14 | +1.56 | Crabel 1990, opening range plus stretch |
| F7 | 20 | -0.55 | +0.66 | EURUSD | S | X1 | 81% | +0.0464 | +0.07 | +1.71 | failed breakout; no single authority, k=20 extreme |

| baseline | Donchian k=10 long, no level, no pattern | NSXUSD +0.1883R t 5.00, 1.88R/60d; XAUUSD +0.1116R t 2.95, 1.10R/60d | clears 4.899 by 0.10 |

Effective sample starts: EURUSD, GBPUSD, USDJPY, XAUUSD 2010-01-03. NSXUSD 2010-11-14 (208 H4 bars in 2010).
Cost model 1.06bp round turn; intraday families (F6) pay 0.043-0.078R per trade at their stop distances against 0.014-0.027R for the H4 families.
