# The frozen rule across the universe: the count, with the cost gate

Cell unchanged: 90-minute opening range 08:00-09:29 Europe/London, break entry 09:30-15:59, stop at the opposite
side of the range, exit at the 16:00 close. No parameter re-chosen per instrument.

**Design decade 2005-2015, out-of-window decade 2016-2025.** Settled from orb_grid.py line 86, the grid that chose
`orb=90, eh=16`: it trains on year<=2015 and validates on year>=2016, so the parameters were chosen on 2005-2015.

## Universe

38 instruments in the store; 35 computed; BCOUSD, WTIUSD and ETXEUR not run for want of archive data.

## Exclusions, applied before the count off the randomised reference only

- **EURCHF**: baseline mean +0.0587
- **NSXUSD**: baseline se 0.0633, baseline mean -0.0967

33 counted of 35 computed.

## The count

Declared criterion: gross t > 3 out of window **and** net positive. Gate declared before computing: 2.

**4 of 33 clear, and none is cost-dominated.** At an effective count of 2.05 the four are two independent confirmations.

| instrument | n 2016-25 | gross R | t gross | stop bp | cost R | net R | t net |
|---|---|---|---|---|---|---|---|
| **USDJPY | 2559 | +0.1419 | +4.91 | 26.3 | 0.0544 | +0.0743 | +2.57 |
| **GBPJPY | 2549 | +0.0996 | +4.13 | 36.7 | 0.0390 | +0.0575 | +2.39 |
| **CADJPY | 2577 | +0.1054 | +3.78 | 37.6 | 0.0393 | +0.0519 | +1.86 |
| **GBPUSD | 2566 | +0.0870 | +3.38 | 28.8 | 0.0481 | +0.0385 | +1.49 |
| AUDJPY | 2543 | +0.0560 | +2.32 | 2377.4 | 0.0361 | +0.0109 | +0.45 |
| GBPCHF | 2565 | +0.0463 | +2.00 | 31.1 | 0.0456 | -0.0003 | -0.01 |
| GRXEUR | 2464 | +0.0391 | +1.97 | 78.2 | 0.0181 | +0.0178 | +0.90 |
| JPXJPY | 2496 | +0.0434 | +1.97 | 56.5 | 0.0228 | +0.0128 | +0.58 |
| EURGBP | 2562 | +0.0448 | +1.84 | 28.0 | 0.0482 | -0.0142 | -0.58 |
| EURJPY | 2541 | +0.0429 | +1.83 | 35.3 | 0.0414 | -0.0085 | -0.36 |
| EURAUD | 2564 | +0.0393 | +1.72 | 29.2 | 0.0461 | -0.0159 | -0.70 |
| SPXUSD | 2562 | +0.0501 | +1.66 | 34.6 | 0.0406 | +0.0002 | +0.01 |
| USDCHF | 2568 | +0.0366 | +1.49 | 31.8 | 0.0431 | -0.0191 | -0.78 |
| EURUSD | 2561 | +0.0363 | +1.43 | 28.7 | 0.0480 | -0.0226 | -0.89 |
| AUDUSD | 2568 | +0.0306 | +1.23 | 33.6 | 0.0417 | -0.0187 | -0.75 |
| NZDJPY | 2558 | +0.0257 | +1.14 | 46.9 | 0.0311 | -0.0196 | -0.87 |
| GBPAUD | 2567 | +0.0215 | +0.90 | 34.8 | 0.0392 | -0.0282 | -1.18 |
| NZDUSD | 2574 | +0.0210 | +0.85 | 39.0 | 0.0351 | -0.0271 | -1.10 |
| XAUUSD | 2563 | +0.0214 | +0.71 | 36.8 | 0.0377 | -0.0196 | -0.66 |
| CADCHF | 2576 | +0.0165 | +0.61 | 34.2 | 0.0407 | -0.0376 | -1.40 |
| AUDCHF | 2561 | +0.0135 | +0.61 | 38.3 | 0.0375 | -0.0330 | -1.50 |
| SGDJPY | 2550 | +0.0110 | +0.46 | 30.5 | 0.0473 | -0.0547 | -2.30 |
| GBPCAD | 2575 | +0.0071 | +0.26 | 30.9 | 0.0442 | -0.0481 | -1.76 |
| UKXGBP | 2460 | +0.0027 | +0.14 | 60.6 | 0.0220 | -0.0220 | -1.20 |
| EURCAD | 2572 | -0.0024 | -0.09 | 28.9 | 0.0458 | -0.0666 | -2.46 |
| EURNZD | 2562 | -0.0044 | -0.20 | 35.2 | 0.0383 | -0.0573 | -2.62 |
| GBPNZD | 2565 | -0.0182 | -0.80 | 37.8 | 0.0356 | -0.0670 | -2.95 |
| NZDCAD | 2584 | -0.0216 | -0.84 | 33.0 | 0.0416 | -0.0830 | -3.23 |
| NZDCHF | 2568 | -0.0234 | -1.09 | 41.4 | 0.0337 | -0.0697 | -3.26 |
| CHFJPY | 2554 | -0.0277 | -1.25 | 36.0 | 0.0392 | -0.0812 | -3.65 |
| AUDCAD | 2580 | -0.0346 | -1.32 | 29.0 | 0.0489 | -0.1026 | -3.93 |
| USDCAD | 2584 | -0.0439 | -1.55 | 25.9 | 0.0542 | -0.1240 | -4.38 |
| AUDNZD | 2567 | -0.0746 | -3.58 | 24.8 | 0.0549 | -0.1599 | -7.67 |

On net R alone at t > 3, **zero of 33** clear. That is a stricter bar than the one declared and it is
reported, not substituted: the declared bar was gross t > 3 with net positive and was not moved after the result.

## The four, each against its own randomised reference, 2016-2025

| instrument | gross R | baseline | excess | t excess |
|---|---|---|---|---|
| GBPUSD | +0.0870 | +0.0032 (se 0.0040) | +0.0839 | +3.26 |
| USDJPY | +0.1419 | -0.0043 (se 0.0059) | +0.1462 | +5.06 |
| GBPJPY | +0.0996 | -0.0019 (se 0.0045) | +0.1015 | +4.21 |
| CADJPY | +0.1054 | +0.0107 (se 0.0054) | +0.0947 | +3.39 |

Effective tests on the four: mean off-diagonal daily-return correlation 0.4197, N_eff 1.77 by the average
formula, 2.05 by the participation ratio, 2 by eigenvalues above one. Largest taken: 2.05.

## Open

- AUDJPY mean stop 2,377bp, a 24 percent risk on some single trade: a bad bar in the panel, to be looked at
  before that instrument is used again. It clears nothing either way.
- The six index CFDs run the frozen London 08:00-16:00 window, which is not their own session.
