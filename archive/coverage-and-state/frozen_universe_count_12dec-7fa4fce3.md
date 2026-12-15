# The frozen rule across the universe: the count

Cell unchanged: 90-minute opening range 08:00-09:29 Europe/London, break entry 09:30-15:59, stop at the
opposite side of the range, exit at the 16:00 close. No parameter re-chosen per instrument.

**Design decade 2016-2025, out-of-window decade 2005-2015.** The prereg initially carried these the wrong
way round; the numbers are unaffected, the orientation is corrected here and in the prereg.

## Universe

38 instruments in the store. 35 computed. 3 have no price history in the archives (BCOUSD, WTIUSD,
ETXEUR, all broker CFDs with no HistData file), so they are reported as not run for want of data rather
than dropped.

## Exclusions applied before the count (declared rules, randomised reference only)

- **EURCHF** excluded: baseline mean +0.0587
- **NSXUSD** excluded: baseline se 0.0633, baseline mean -0.0967

33 counted of 35 computed.

## The count

**8 of 33 instruments clear t > 3 with a positive mean out of window.** Gate declared before computing: **2**.

| instrument | out-of-window n | mean R | t | design-decade mean | t | sign agrees |
|---|---|---|---|---|---|---|
| **GBPUSD | 2821 | +0.1319 | +5.39 | +0.0870 | +3.38 | yes |
| **EURJPY | 2791 | +0.1232 | +5.15 | +0.0429 | +1.83 | yes |
| **EURUSD | 2818 | +0.1258 | +4.85 | +0.0363 | +1.43 | yes |
| **EURGBP | 2792 | +0.1017 | +4.46 | +0.0448 | +1.84 | yes |
| **USDCHF | 2810 | +0.1361 | +4.46 | +0.0366 | +1.49 | yes |
| **USDJPY | 2788 | +0.1184 | +4.31 | +0.1419 | +4.91 | yes |
| **GBPJPY | 2804 | +0.0962 | +4.11 | +0.0996 | +4.13 | yes |
| **JPXJPY | 1164 | +0.1040 | +3.69 | +0.0434 | +1.97 | yes |
| XAUUSD | 1742 | +0.1260 | +2.92 | +0.0214 | +0.71 | yes |
| AUDCHF | 1983 | +0.1211 | +2.91 | +0.0135 | +0.61 | yes |
| GBPCHF | 2805 | +0.0923 | +2.86 | +0.0463 | +2.00 | yes |
| EURCAD | 2264 | +0.0810 | +2.42 | -0.0024 | -0.09 | no |
| EURAUD | 2808 | +0.0579 | +2.32 | +0.0393 | +1.72 | yes |
| CADJPY | 2268 | +0.0710 | +2.30 | +0.1054 | +3.78 | yes |
| CADCHF | 2000 | +0.0919 | +2.27 | +0.0165 | +0.61 | yes |
| NZDCHF | 1987 | +0.0851 | +2.09 | -0.0234 | -1.09 | no |
| UKXGBP | 1244 | +0.0561 | +2.07 | +0.0027 | +0.14 | yes |
| EURNZD | 1992 | +0.0518 | +1.83 | -0.0044 | -0.20 | no |
| SGDJPY | 1872 | +0.0537 | +1.79 | +0.0110 | +0.46 | yes |
| CHFJPY | 2800 | +0.0366 | +1.50 | -0.0277 | -1.25 | no |
| GBPNZD | 1992 | +0.0372 | +1.38 | -0.0182 | -0.80 | no |
| GBPAUD | 2108 | +0.0367 | +1.36 | +0.0215 | +0.90 | yes |
| GRXEUR | 1253 | +0.0378 | +1.33 | +0.0391 | +1.97 | yes |
| NZDJPY | 2377 | +0.0298 | +1.24 | +0.0257 | +1.14 | yes |
| NZDUSD | 2643 | +0.0079 | +0.36 | +0.0210 | +0.85 | yes |
| AUDUSD | 2820 | +0.0044 | +0.20 | +0.0306 | +1.23 | yes |
| SPXUSD | 1313 | -0.0043 | -0.12 | +0.0501 | +1.66 | no |
| GBPCAD | 2119 | -0.0040 | -0.14 | +0.0071 | +0.26 | no |
| USDCAD | 2839 | -0.0085 | -0.32 | -0.0439 | -1.55 | yes |
| AUDJPY | 2576 | -0.0237 | -1.04 | +0.0560 | +2.32 | no |
| NZDCAD | 1997 | -0.0414 | -1.52 | -0.0216 | -0.84 | yes |
| AUDCAD | 2116 | -0.0852 | -3.10 | -0.0346 | -1.32 | yes |
| AUDNZD | 2099 | -0.0738 | -3.23 | -0.0746 | -3.58 | yes |

Median out-of-window mean across the counted universe +0.0561R, mean +0.0538R.
Two instruments are significantly **negative** out of window, AUDCAD t -3.10 and AUDNZD t -3.23, which a
rule with no edge would not produce either.

Sign agreement between the two decades on 25 of 33 instruments.

## What is not yet done

The cost gate is not applied in this table. Every figure is gross. Cost_R = round_turn_bp / stop_bp, and
at a typical 30-40bp stop a 0.4bp round turn is about 0.01R against means of 0.05-0.13R, so it is unlikely
to move the count, but it is not declared until it is computed per instrument.

Caveat on the six index CFDs: the London 08:00-16:00 window is the frozen rule applied unchanged, as the
specification requires, but it is not those instruments own session, so their figures describe the rule on
a foreign window rather than a session-native one.
