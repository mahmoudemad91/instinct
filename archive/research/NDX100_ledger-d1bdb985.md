# NDX100 index search, ledger for grid idx_daily_v1a

Run once, 12 Dec 2026. 40 cells, every one logged. Bar 3.485, the programme Sharpe of 1.43 over the 5.94-year evaluation window; the Bonferroni bar over 40 cells is 3.023, so the programme bar binds.

Cells clearing the bar: **0 of 40**. Best t = 2.40.

## Method, adopted as standard from this run

1. Net R per trade is gross less the round turn, cost being the measured spread at the entry minute plus 2 points of slippage, zero commission.
2. Drift adjustment. Drift R for a trade is the evaluation window's mean daily return (0.0788 percent) times the days held times the entry price, divided by the stop distance in points. It is what a long position in the instrument would have earned over the same holding period with no entry condition. Drift-adjusted net R is net R minus drift R, and it is the number that measures an entry condition rather than a position.
3. Rule-free benchmark. The same stop, exit and costs with the entry day chosen at random. Reported below.
4. Buy and hold. Holding the index over the evaluation window returned 176.4 percent with a maximum drawdown of 35.5 percent on daily closes, 18.7 percent a year. Every cell is compared against it at 1 percent risk per trade, and the comparison states the risk multiple the cell would need to match it.

## Panel and filter

- Delivered panel 2,942 days, 2015-01-02 to 2025-12-31. The pre-registered minimum-bars filter of 200 M1 bars per day dropped 1,199 days: all 1,135 days of 2015-2018, which carry exactly one M1 bar each and are not minute data, and 64 thin days of 2019.
- Usable 1,743 days, 2019-03-28 to 2025-12-31. Warmup 210 daily bars. Evaluation 2020-01-24 to 2025-12-31, 5.94 years, 1,533 trading days.
- Measured spread on 36 percent of usable days. 63 percent of the best cell's trades carry an imputed cost.

## Full ledger, sorted by t

Columns: net R and drift R per trade; drift-adjusted net R and its own t; total return at 1 percent risk per trade; and the risk multiple the cell would need to match holding the index.

| cell | n | gross R | net R | t | drift R | drift-adj net R | t drift-adj | DD R | hit | cost R | imputed | total % at 1% risk | x to match index | exposure | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| donchian_break_20 k3.0 t5 long_only | 81 | +0.1057 | +0.1008 | +2.40 | +0.0780 | +0.0228 | +0.55 | 2.44 | 0.605 | 0.0049 | 63% | +8.2 | 22x | 26% | positive, below bar |
| donchian_break_20 k2.0 t10 long_only | 58 | +0.2529 | +0.2455 | +2.36 | +0.2131 | +0.0324 | +0.32 | 2.32 | 0.621 | 0.0074 | 62% | +14.2 | 12x | 35% | underpowered |
| donchian_break_20 k3.0 t10 long_only | 58 | +0.1658 | +0.1608 | +2.18 | +0.1518 | +0.0090 | +0.12 | 2.01 | 0.638 | 0.0050 | 62% | +9.3 | 19x | 36% | underpowered |
| donchian_break_20 k2.0 t5 long_only | 81 | +0.1419 | +0.1346 | +2.09 | +0.1135 | +0.0211 | +0.33 | 2.69 | 0.605 | 0.0073 | 63% | +10.9 | 16x | 25% | positive, below bar |
| trend_momentum_200_20 k3.0 t5 both | 214 | +0.0755 | +0.0710 | +2.08 | +0.0733 | -0.0023 | -0.07 | 3.96 | 0.617 | 0.0045 | 57% | +15.2 | 12x | 69% | positive, below bar |
| rsi2_reversion k2.0 t10 both | 117 | +0.2242 | +0.2174 | +2.08 | +0.2009 | +0.0165 | +0.16 | 3.80 | 0.496 | 0.0068 | 56% | +25.4 | 7x | 69% | positive, below bar |
| donchian_break_20 k3.0 t5 both | 110 | +0.0853 | +0.0807 | +2.06 | +0.0736 | +0.0071 | +0.18 | 4.10 | 0.582 | 0.0046 | 64% | +8.9 | 20x | 36% | positive, below bar |
| trend_momentum_200_20 k2.0 t10 both | 133 | +0.1795 | +0.1727 | +1.98 | +0.1888 | -0.0161 | -0.19 | 5.61 | 0.556 | 0.0068 | 59% | +23.0 | 8x | 74% | positive, below bar |
| trend_momentum_200_20 k2.0 t10 long_only | 107 | +0.1795 | +0.1722 | +1.83 | +0.2068 | -0.0346 | -0.38 | 5.76 | 0.570 | 0.0073 | 53% | +18.4 | 10x | 60% | positive, below bar |
| donchian_break_20 k2.0 t5 both | 110 | +0.1147 | +0.1077 | +1.82 | +0.1076 | +0.0001 | +0.00 | 4.70 | 0.582 | 0.0070 | 64% | +11.8 | 15x | 35% | positive, below bar |
| trend_momentum_200_20 k3.0 t5 long_only | 173 | +0.0716 | +0.0668 | +1.78 | +0.0803 | -0.0135 | -0.36 | 2.95 | 0.601 | 0.0048 | 51% | +11.6 | 15x | 55% | positive, below bar |
| donchian_break_20 k3.0 t10 both | 82 | +0.1189 | +0.1142 | +1.76 | +0.1416 | -0.0274 | -0.43 | 2.19 | 0.585 | 0.0047 | 63% | +9.4 | 19x | 52% | positive, below bar |
| compression_inside_day k2.0 t10 long_only | 93 | +0.1534 | +0.1468 | +1.67 | +0.1853 | -0.0385 | -0.46 | 6.35 | 0.570 | 0.0066 | 58% | +13.7 | 13x | 52% | positive, below bar |
| rsi2_reversion k2.0 t10 long_only | 63 | +0.2409 | +0.2341 | +1.62 | +0.1798 | +0.0543 | +0.39 | 5.40 | 0.540 | 0.0068 | 60% | +14.7 | 12x | 35% | underpowered |
| trend_momentum_200_20 k3.0 t10 both | 127 | +0.1000 | +0.0956 | +1.52 | +0.1370 | -0.0414 | -0.67 | 4.84 | 0.567 | 0.0045 | 57% | +12.1 | 15x | 78% | positive, below bar |
| compression_inside_day k3.0 t10 long_only | 91 | +0.1031 | +0.0987 | +1.52 | +0.1369 | -0.0382 | -0.60 | 5.28 | 0.615 | 0.0044 | 58% | +9.0 | 20x | 56% | positive, below bar |
| donchian_break_20 k2.0 t10 both | 84 | +0.1484 | +0.1414 | +1.49 | +0.1947 | -0.0533 | -0.58 | 3.75 | 0.560 | 0.0070 | 64% | +11.9 | 15x | 48% | positive, below bar |
| donchian_break_55 k2.0 t10 long_only | 48 | +0.1744 | +0.1665 | +1.46 | +0.2239 | -0.0574 | -0.53 | 2.32 | 0.583 | 0.0079 | 58% | +8.0 | 22x | 28% | underpowered |
| trend_momentum_200_20 k2.0 t5 both | 221 | +0.0790 | +0.0723 | +1.44 | +0.1033 | -0.0311 | -0.63 | 6.05 | 0.602 | 0.0068 | 58% | +16.0 | 11x | 67% | positive, below bar |
| donchian_break_55 k3.0 t5 long_only | 62 | +0.0797 | +0.0745 | +1.36 | +0.0844 | -0.0099 | -0.18 | 2.84 | 0.597 | 0.0052 | 60% | +4.6 | 38x | 20% | underpowered |
| rsi2_reversion k2.0 t5 long_only | 72 | +0.1284 | +0.1217 | +1.33 | +0.0998 | +0.0219 | +0.24 | 3.16 | 0.597 | 0.0067 | 61% | +8.8 | 20x | 22% | underpowered |
| trend_momentum_200_20 k3.0 t10 long_only | 102 | +0.0919 | +0.0872 | +1.26 | +0.1493 | -0.0622 | -0.92 | 4.60 | 0.598 | 0.0048 | 52% | +8.9 | 20x | 62% | positive, below bar |
| trend_momentum_200_20 k2.0 t5 long_only | 178 | +0.0738 | +0.0665 | +1.18 | +0.1132 | -0.0467 | -0.84 | 6.12 | 0.590 | 0.0073 | 52% | +11.8 | 15x | 54% | positive, below bar |
| rsi2_reversion k3.0 t10 long_only | 58 | +0.1342 | +0.1297 | +1.17 | +0.1307 | -0.0010 | -0.01 | 5.40 | 0.569 | 0.0046 | 60% | +7.5 | 23x | 34% | underpowered |
| donchian_break_55 k2.0 t5 long_only | 62 | +0.0998 | +0.0920 | +1.11 | +0.1220 | -0.0301 | -0.37 | 3.58 | 0.597 | 0.0078 | 60% | +5.7 | 31x | 19% | underpowered |
| donchian_break_55 k3.0 t10 long_only | 48 | +0.0977 | +0.0925 | +1.11 | +0.1605 | -0.0680 | -0.83 | 1.43 | 0.583 | 0.0052 | 58% | +4.4 | 40x | 30% | underpowered |
| donchian_break_55 k3.0 t5 both | 75 | +0.0598 | +0.0549 | +1.06 | +0.0785 | -0.0236 | -0.46 | 2.84 | 0.560 | 0.0049 | 60% | +4.1 | 43x | 24% | underpowered |
| donchian_break_55 k2.0 t5 both | 75 | +0.0746 | +0.0673 | +0.86 | +0.1136 | -0.0463 | -0.60 | 3.96 | 0.560 | 0.0073 | 60% | +5.0 | 35x | 23% | underpowered |
| compression_inside_day k3.0 t10 both | 110 | +0.0588 | +0.0544 | +0.86 | +0.1380 | -0.0836 | -1.35 | 3.92 | 0.573 | 0.0044 | 56% | +6.0 | 29x | 68% | positive, below bar |
| rsi2_reversion k3.0 t5 long_only | 69 | +0.0631 | +0.0586 | +0.85 | +0.0691 | -0.0105 | -0.15 | 3.24 | 0.609 | 0.0045 | 61% | +4.0 | 44x | 22% | underpowered |
| donchian_break_55 k2.0 t10 both | 61 | +0.0812 | +0.0740 | +0.70 | +0.2025 | -0.1286 | -1.28 | 3.95 | 0.557 | 0.0073 | 59% | +4.5 | 39x | 35% | underpowered |
| compression_inside_day k2.0 t10 both | 119 | +0.0495 | +0.0428 | +0.51 | +0.1850 | -0.1422 | -1.76 | 4.85 | 0.513 | 0.0067 | 58% | +5.1 | 35x | 66% | positive, below bar |
| rsi2_reversion k3.0 t10 both | 109 | +0.0336 | +0.0292 | +0.40 | +0.1396 | -0.1105 | -1.52 | 7.77 | 0.459 | 0.0044 | 58% | +3.2 | 55x | 68% | positive, below bar |
| donchian_break_55 k3.0 t10 both | 61 | +0.0323 | +0.0275 | +0.36 | +0.1468 | -0.1193 | -1.58 | 3.24 | 0.557 | 0.0048 | 59% | +1.7 | 105x | 38% | underpowered |
| compression_inside_day k3.0 t5 long_only | 137 | +0.0174 | +0.0129 | +0.33 | +0.0730 | -0.0600 | -1.52 | 3.75 | 0.533 | 0.0044 | 57% | +1.8 | 99x | 45% | positive, below bar |
| compression_inside_day k2.0 t5 long_only | 139 | +0.0080 | +0.0014 | +0.02 | +0.1056 | -0.1042 | -1.82 | 9.55 | 0.525 | 0.0067 | 57% | +0.2 | 923x | 44% | positive, below bar |
| rsi2_reversion k2.0 t5 both | 170 | -0.0119 | -0.0187 | -0.36 | +0.1051 | -0.1238 | -2.41 | 8.98 | 0.488 | 0.0068 | 59% | -3.2 | n/a | 53% | dead |
| rsi2_reversion k3.0 t5 both | 164 | -0.0261 | -0.0307 | -0.83 | +0.0722 | -0.1028 | -2.80 | 6.89 | 0.488 | 0.0045 | 60% | -5.0 | n/a | 53% | dead |
| compression_inside_day k3.0 t5 both | 167 | -0.0263 | -0.0307 | -0.85 | +0.0732 | -0.1039 | -2.85 | 7.11 | 0.491 | 0.0044 | 57% | -5.1 | n/a | 54% | dead |
| compression_inside_day k2.0 t5 both | 171 | -0.0597 | -0.0663 | -1.28 | +0.1044 | -0.1708 | -3.30 | 14.04 | 0.480 | 0.0066 | 57% | -11.3 | n/a | 53% | dead |

## The 9 cells that survive the drift adjustment

| cell | n | net R | drift-adj net R | t drift-adj | total % at 1% risk | x to match index |
|---|---|---|---|---|---|
| rsi2_reversion k2.0 t10 long_only | 63 | +0.2341 | +0.0543 | +0.39 | +14.7 | 12x |
| donchian_break_20 k2.0 t10 long_only | 58 | +0.2455 | +0.0324 | +0.32 | +14.2 | 12x |
| donchian_break_20 k3.0 t5 long_only | 81 | +0.1008 | +0.0228 | +0.55 | +8.2 | 22x |
| rsi2_reversion k2.0 t5 long_only | 72 | +0.1217 | +0.0219 | +0.24 | +8.8 | 20x |
| donchian_break_20 k2.0 t5 long_only | 81 | +0.1346 | +0.0211 | +0.33 | +10.9 | 16x |
| rsi2_reversion k2.0 t10 both | 117 | +0.2174 | +0.0165 | +0.16 | +25.4 | 7x |
| donchian_break_20 k3.0 t10 long_only | 58 | +0.1608 | +0.0090 | +0.12 | +9.3 | 19x |
| donchian_break_20 k3.0 t5 both | 110 | +0.0807 | +0.0071 | +0.18 | +8.9 | 20x |
| donchian_break_20 k2.0 t5 both | 110 | +0.1077 | +0.0001 | +0.00 | +11.8 | 15x |

None of them is a candidate on the buy-and-hold comparison either. The best, rsi2_reversion k2.0 t10 long_only, would need about 12 times the risk per trade to match simply owning the index, and at that size its observed 5.4R drawdown would be a 65 percent loss of capital. A rule that is a worse way to own the index is not a candidate however clean its t statistic.

## The number that decides this

Best cell `donchian_break_20|k3.0|t5|long_only`: n=81, net +0.1008R, gross +0.1057R, drift +0.0780R, drift-adjusted +0.0228R at t +0.55, t on net 2.40, drawdown 2.44R, hit rate 0.605, average hold 5.0 days, 26 percent of days in the market.
At its own trade count the bar required +0.1467R and it delivered +0.1008R. At its own edge it needed 171 trades, against 13.6 a year, so 13 years of data.

## The forecast, and what happened, side by side

Written into PREREG_v1.md and sent to main before a single cell was run: required mean net R per trade at the binding bar, assuming 1R trade dispersion, 0.397R at 80 trades, 0.299R at 141, 0.221R at 259, and the sentence "the honest expectation, written down before the run, is that the count arithmetic binds before the market does".
Outcome: it bound. The best cell had 81 trades, needed 0.1467R at its own dispersion and delivered 0.1008R, and at its own edge it needed 171 trades against 13.6 a year.
Where the forecast was wrong, stated plainly: the 1R dispersion was an assumption and the realised dispersion of the best cell was 0.38R, so the bar in R terms came out at 0.147R rather than the 0.397R forecast at that count. The forecast was therefore conservative by a factor of about 2.7 in the one place it was a guess, and the result failed anyway. The direction of the forecast held; the arithmetic was kinder than forecast and still unreachable.

## Rule-free benchmark

Same stop, same exit, same costs, entry day chosen at random rather than by any condition. 3,000 random long entries: mean +0.0486R, t 5.29. 3,000 random short entries: -0.0580R. Entering long on every eligible day, 1,512 trades: +0.0479R.
So being long this index with a 3 ATR stop and a 5-day exit earns about +0.048R a trade with no entry condition at all. The best cell earns +0.1008R, and the excess of about +0.0522R is worth t of about 1.2. It is not distinguishable from the benchmark.

## Cost arithmetic

Commission zero. Median stop 761 index points on a median entry of 14772, so the round turn at the measured spread plus 2 points of slippage is 0.0049R, half a percent of R. Sensitivity on the best cell: measured spread +0.1008R at t 2.40; spread times 3, +0.0911R; spread times 10, +0.0571R at about t 1.9. The index cost regime is real and it is not what kills these cells.

## Split by measured and imputed cost, and by half

- `donchian_break_20|k3.0|t5|long_only`: pooled n=81 net +0.1008 t 2.40; measured n=30 net +0.1111 t +1.55; imputed n=51 net +0.0948 t +1.81; first half n=42 net +0.0673; second half n=39 net +0.1369.
- `donchian_break_20|k2.0|t10|long_only`: pooled n=58 net +0.2455 t 2.36; measured n=22 net +0.1495 t +0.74; imputed n=36 net +0.3042 t +2.63; first half n=30 net +0.2168; second half n=28 net +0.2763.
- `donchian_break_20|k3.0|t10|long_only`: pooled n=58 net +0.1608 t 2.18; measured n=22 net +0.1222 t +0.91; imputed n=36 net +0.1844 t +2.11; first half n=30 net +0.1225; second half n=28 net +0.2019.
- `donchian_break_20|k2.0|t5|long_only`: pooled n=81 net +0.1346 t 2.09; measured n=30 net +0.1341 t +1.16; imputed n=51 net +0.1350 t +1.75; first half n=42 net +0.0922; second half n=39 net +0.1803.

## Second instrument

US30Cash, USTECHCash and WTI carry 262 days each, 2025-11-03 to 2026-11-06, measured spreads throughout. With a 60-bar warmup the evaluation window is 0.77 years and a cell produces 7 to 15 trades. The best NDX cell is net negative on US30 (n=10, -0.168R) and on USTECH (n=10, -0.059R). The trend cells cannot be evaluated on those panels at all. The gate fails on sign, and ten trades could not carry it if the sign were right.

## Point value on the three unconfirmed symbols

See ASSUMPTIONS_point_values.md. In short: NDX100 has a meta json, point 0.01, so the median measured spread is 1.60 index points or 0.88 basis points; US30 and USTECH assumed at 0.1 gives 0.80 and 0.55 basis points, the same order as the sibling symbol on the same broker, where 0.01 would make siblings twenty times tighter than each other. A tenfold error moves the best cell by 0.02R, so the assumption is not load-bearing.

## Not done

No cell nominated, no parameter changed after the run, no cell run twice, v1 never run, nothing here out of sample.
