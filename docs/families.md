# Clean sweep, corrected: every family under its declared rule

Bar 3.748 per cell at 280 cells; 4.899 for a best-in-grid figure over 51,800 configurations. Every row gated two-implementation.

| family | what it is | cells | pooled median-of-cells t | best cell | best cell median t | best config anywhere | cost sensitivity, bp: netR / t | citation |
|---|---|---|---|---|---|---|---|---|
| F1 | candlesticks | 20 | -0.27 | NSXUSD L X1 | +1.59 | +3.49 | 0.53 +0.131/t3.68; 1.06 +0.124/t3.49; 2.12 +0.111/t3.11 | Nison 1991/2001; range-engulf stricter than Nison |
| F2 | levels | 20 | -1.79 | XAUUSD B X1 | +1.31 | +2.93 | 0.53 +0.061/t3.22; 1.06 +0.056/t2.93; 2.12 +0.045/t2.34 | no canonical authority; day/week extremes, pivots, round numbers |
| F3 | structure BOS/CHoCH | 20 | -0.37 | XAUUSD L X1 | +1.24 | +2.90 | 0.53 +0.122/t2.49; 1.06 +0.111/t2.26; 2.12 +0.088/t1.80 | no canonical authority; confirmed pivots |
| F4 | order blocks (ICT) | 20 | -0.07 | XAUUSD S X1 | +0.88 | +2.51 | 0.53 +0.161/t2.31; 1.06 +0.156/t2.23; 2.12 +0.145/t2.08 | no numeric definition exists; narrowed to a displacement rule |
| F5 | geometry | 20 | -0.92 | USDJPY S X1 | +0.01 | +1.47 | 0.53 +0.082/t1.76; 1.06 +0.069/t1.47; 2.12 +0.042/t0.91 | Edwards and Magee; two pivots to draw, third to confirm |
| F6 | opening range, declared rule | 40 | -0.60 | GBPUSD touch X2 k=0.0 | +1.81 | +2.03 | not run for the conformant spec | Crabel 1990; 08:00-09:29 range, 09:30-15:59 window, 16:00 exit |
| F7 | failed breakout | 20 | -0.55 | EURUSD S X1 | +0.66 | +1.71 | 0.53 +0.121/t1.93; 1.06 +0.107/t1.71; 2.12 +0.079/t1.27 | no canonical authority; 20-bar extreme |
| BASELINE | Donchian k=10, long only, no pattern | 12 | - | NSXUSD k10 a1.5 b2.0 | +5.00 | +5.00 | not run | the published rule |

Effective starts: EURUSD, GBPUSD, USDJPY, XAUUSD 2010-01-03; NSXUSD 2010-11-14 (208 H4 bars in 2010).
Long/short: every positive cell in F1, F2 and F3 is carried by its long side; F4 gold is positive both sides; the conformant F6 has no positive cell; the baseline is long-only.
F6 note: the row above is the DECLARED rule. Earlier F6 numbers, including the USDJPY cell at t 3.96, came from an implementation that used the 00:00 London range. Superseded, prereg section 21.
Tokyo question, prereg 23: 30 cells, pooled +0.69, best cell USDJPY X2 k=1.0 at +3.78 against its own bar 3.227, both directions positive, never out of sample.
