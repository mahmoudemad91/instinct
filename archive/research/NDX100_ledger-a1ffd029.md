# NDX100 index search, ledger for grid idx_daily_v1a

Run once, 12 Dec 2026. 40 cells, every one logged. Bar 3.485: the programme Sharpe of 1.43 over the 5.94-year evaluation window. The Bonferroni bar over 40 cells is 3.023, so the programme bar binds.

Cells clearing the bar: **0 of 40**. Best t = 2.40.

## Panel and filter

- Delivered panel 2,942 days, 2015-01-02 to 2025-12-31. The pre-registered minimum-bars filter of 200 M1 bars per day dropped 1,199 days: all 1,135 days of 2015-2018, which carry exactly one M1 bar each and are not minute data, and 64 thin days of 2019.
- Usable: 1,743 days, 2019-03-28 to 2025-12-31. Warmup 210 daily bars. Evaluation window 2020-01-24 to 2025-12-31, 5.94 years.
- Measured spread on 36 percent of usable days. 63 percent of the best cell's trades carry an imputed cost.

## Full ledger, sorted by t

Cell names use spaces where the parameters are separated. k is the ATR multiple, t the time exit in days.

| cell | n | gross R | net R | sd | t | max DD R | hit | cost R | imputed | drift R | beta-free net R | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| donchian_break_20 k3.0 t5 long_only | 81 | +0.1057 | +0.1008 | 0.3788 | +2.40 | 2.44 | 0.605 | 0.0049 | 63% | +0.0780 | +0.0228 | positive, below bar |
| donchian_break_20 k2.0 t10 long_only | 58 | +0.2529 | +0.2455 | 0.7939 | +2.36 | 2.32 | 0.621 | 0.0074 | 62% | +0.2131 | +0.0324 | underpowered |
| donchian_break_20 k3.0 t10 long_only | 58 | +0.1658 | +0.1608 | 0.5628 | +2.18 | 2.01 | 0.638 | 0.0050 | 62% | +0.1518 | +0.0090 | underpowered |
| donchian_break_20 k2.0 t5 long_only | 81 | +0.1419 | +0.1346 | 0.5788 | +2.09 | 2.69 | 0.605 | 0.0073 | 63% | +0.1135 | +0.0211 | positive, below bar |
| trend_momentum_200_20 k3.0 t5 both | 214 | +0.0755 | +0.0710 | 0.4988 | +2.08 | 3.96 | 0.617 | 0.0045 | 57% | +0.0733 | -0.0023 | positive, below bar |
| rsi2_reversion k2.0 t10 both | 117 | +0.2242 | +0.2174 | 1.1320 | +2.08 | 3.80 | 0.496 | 0.0068 | 56% | +0.2009 | +0.0165 | positive, below bar |
| donchian_break_20 k3.0 t5 both | 110 | +0.0853 | +0.0807 | 0.4102 | +2.06 | 4.10 | 0.582 | 0.0046 | 64% | +0.0736 | +0.0071 | positive, below bar |
| trend_momentum_200_20 k2.0 t10 both | 133 | +0.1795 | +0.1727 | 1.0042 | +1.98 | 5.61 | 0.556 | 0.0068 | 59% | +0.1888 | -0.0161 | positive, below bar |
| trend_momentum_200_20 k2.0 t10 long_only | 107 | +0.1795 | +0.1722 | 0.9750 | +1.83 | 5.76 | 0.570 | 0.0073 | 53% | +0.2068 | -0.0346 | positive, below bar |
| donchian_break_20 k2.0 t5 both | 110 | +0.1147 | +0.1077 | 0.6199 | +1.82 | 4.70 | 0.582 | 0.0070 | 64% | +0.1076 | +0.0001 | positive, below bar |
| trend_momentum_200_20 k3.0 t5 long_only | 173 | +0.0716 | +0.0668 | 0.4945 | +1.78 | 2.95 | 0.601 | 0.0048 | 51% | +0.0803 | -0.0135 | positive, below bar |
| donchian_break_20 k3.0 t10 both | 82 | +0.1189 | +0.1142 | 0.5872 | +1.76 | 2.19 | 0.585 | 0.0047 | 63% | +0.1416 | -0.0274 | positive, below bar |
| compression_inside_day k2.0 t10 long_only | 93 | +0.1534 | +0.1468 | 0.8484 | +1.67 | 6.35 | 0.570 | 0.0066 | 58% | +0.1853 | -0.0385 | positive, below bar |
| rsi2_reversion k2.0 t10 long_only | 63 | +0.2409 | +0.2341 | 1.1484 | +1.62 | 5.40 | 0.540 | 0.0068 | 60% | +0.1798 | +0.0543 | underpowered |
| trend_momentum_200_20 k3.0 t10 both | 127 | +0.1000 | +0.0956 | 0.7066 | +1.52 | 4.84 | 0.567 | 0.0045 | 57% | +0.1370 | -0.0414 | positive, below bar |
| compression_inside_day k3.0 t10 long_only | 91 | +0.1031 | +0.0987 | 0.6176 | +1.52 | 5.28 | 0.615 | 0.0044 | 58% | +0.1369 | -0.0382 | positive, below bar |
| donchian_break_20 k2.0 t10 both | 84 | +0.1484 | +0.1414 | 0.8714 | +1.49 | 3.75 | 0.560 | 0.0070 | 64% | +0.1947 | -0.0533 | positive, below bar |
| donchian_break_55 k2.0 t10 long_only | 48 | +0.1744 | +0.1665 | 0.7927 | +1.46 | 2.32 | 0.583 | 0.0079 | 58% | +0.2239 | -0.0574 | underpowered |
| trend_momentum_200_20 k2.0 t5 both | 221 | +0.0790 | +0.0723 | 0.7450 | +1.44 | 6.05 | 0.602 | 0.0068 | 58% | +0.1033 | -0.0311 | positive, below bar |
| donchian_break_55 k3.0 t5 long_only | 62 | +0.0797 | +0.0745 | 0.4309 | +1.36 | 2.84 | 0.597 | 0.0052 | 60% | +0.0844 | -0.0099 | underpowered |
| rsi2_reversion k2.0 t5 long_only | 72 | +0.1284 | +0.1217 | 0.7780 | +1.33 | 3.16 | 0.597 | 0.0067 | 61% | +0.0998 | +0.0219 | underpowered |
| trend_momentum_200_20 k3.0 t10 long_only | 102 | +0.0919 | +0.0872 | 0.6980 | +1.26 | 4.60 | 0.598 | 0.0048 | 52% | +0.1493 | -0.0622 | positive, below bar |
| trend_momentum_200_20 k2.0 t5 long_only | 178 | +0.0738 | +0.0665 | 0.7522 | +1.18 | 6.12 | 0.590 | 0.0073 | 52% | +0.1132 | -0.0467 | positive, below bar |
| rsi2_reversion k3.0 t10 long_only | 58 | +0.1342 | +0.1297 | 0.8462 | +1.17 | 5.40 | 0.569 | 0.0046 | 60% | +0.1307 | -0.0010 | underpowered |
| donchian_break_55 k2.0 t5 long_only | 62 | +0.0998 | +0.0920 | 0.6540 | +1.11 | 3.58 | 0.597 | 0.0078 | 60% | +0.1220 | -0.0301 | underpowered |
| donchian_break_55 k3.0 t10 long_only | 48 | +0.0977 | +0.0925 | 0.5796 | +1.11 | 1.43 | 0.583 | 0.0052 | 58% | +0.1605 | -0.0680 | underpowered |
| donchian_break_55 k3.0 t5 both | 75 | +0.0598 | +0.0549 | 0.4490 | +1.06 | 2.84 | 0.560 | 0.0049 | 60% | +0.0785 | -0.0236 | underpowered |
| donchian_break_55 k2.0 t5 both | 75 | +0.0746 | +0.0673 | 0.6768 | +0.86 | 3.96 | 0.560 | 0.0073 | 60% | +0.1136 | -0.0463 | underpowered |
| compression_inside_day k3.0 t10 both | 110 | +0.0588 | +0.0544 | 0.6664 | +0.86 | 3.92 | 0.573 | 0.0044 | 56% | +0.1380 | -0.0836 | positive, below bar |
| rsi2_reversion k3.0 t5 long_only | 69 | +0.0631 | +0.0586 | 0.5733 | +0.85 | 3.24 | 0.609 | 0.0045 | 61% | +0.0691 | -0.0105 | underpowered |
| donchian_break_55 k2.0 t10 both | 61 | +0.0812 | +0.0740 | 0.8232 | +0.70 | 3.95 | 0.557 | 0.0073 | 59% | +0.2025 | -0.1286 | underpowered |
| compression_inside_day k2.0 t10 both | 119 | +0.0495 | +0.0428 | 0.9167 | +0.51 | 4.85 | 0.513 | 0.0067 | 58% | +0.1850 | -0.1422 | positive, below bar |
| rsi2_reversion k3.0 t10 both | 109 | +0.0336 | +0.0292 | 0.7610 | +0.40 | 7.77 | 0.459 | 0.0044 | 58% | +0.1396 | -0.1105 | positive, below bar |
| donchian_break_55 k3.0 t10 both | 61 | +0.0323 | +0.0275 | 0.6023 | +0.36 | 3.24 | 0.557 | 0.0048 | 59% | +0.1468 | -0.1193 | underpowered |
| compression_inside_day k3.0 t5 long_only | 137 | +0.0174 | +0.0129 | 0.4584 | +0.33 | 3.75 | 0.533 | 0.0044 | 57% | +0.0730 | -0.0600 | positive, below bar |
| compression_inside_day k2.0 t5 long_only | 139 | +0.0080 | +0.0014 | 0.6753 | +0.02 | 9.55 | 0.525 | 0.0067 | 57% | +0.1056 | -0.1042 | positive, below bar |
| rsi2_reversion k2.0 t5 both | 170 | -0.0119 | -0.0187 | 0.6743 | -0.36 | 8.98 | 0.488 | 0.0068 | 59% | +0.1051 | -0.1238 | dead |
| rsi2_reversion k3.0 t5 both | 164 | -0.0261 | -0.0307 | 0.4716 | -0.83 | 6.89 | 0.488 | 0.0045 | 60% | +0.0722 | -0.1028 | dead |
| compression_inside_day k3.0 t5 both | 167 | -0.0263 | -0.0307 | 0.4668 | -0.85 | 7.11 | 0.491 | 0.0044 | 57% | +0.0732 | -0.1039 | dead |
| compression_inside_day k2.0 t5 both | 171 | -0.0597 | -0.0663 | 0.6784 | -1.28 | 14.04 | 0.480 | 0.0066 | 57% | +0.1044 | -0.1708 | dead |

## The number that decides this

Best cell: `donchian_break_20|k3.0|t5|long_only`, n=81, net +0.1008R per trade, gross +0.1057R, t 2.40, drawdown 2.44R, hit rate 0.605, average hold 5.0 days. At its own trade count the bar requires +0.1467R and it delivered +0.1008R. At its own edge it would need 171 trades. The entry fires 13.6 times a year, so that is 13 years of data the panel does not contain.

## Why the positive cells are positive

Mean daily return of NDX100 over the evaluation window is +0.0788 percent. A long trade held five days collects about 0.394 percent of drift, which against a median stop of 761 points on a median entry of 14772 points, 5.2 percent of price, is a large share of R.
Drift contributes +0.1314R on average across the 40 cells. The best cell's gross edge is +0.1057R against +0.0780R of drift, leaving +0.0228R after cost.
All 20 long-only cells are net positive. Only 16 of the 20 two-sided cells are, and the short side of every entry is at or below zero. After removing drift 9 of 40 cells are still positive and the best is +0.0543R. The ledger is what an index that rose 176 percent looks like when you buy it repeatedly, not what an edge looks like.

## Cost arithmetic, the part that worked

Commission zero. Median stop 761 index points on a median entry of 14772, so the round turn at the measured spread plus 2 points of slippage is 0.0049R, half a percent of R. Sensitivity on the best cell: measured spread gives +0.1008R at t 2.40; spread times 3 gives +0.0911R; spread times 10 gives +0.0571R at about t 1.9. The index cost regime is real and it is not what kills these cells.

## Split by measured and imputed cost, and by half

- `donchian_break_20|k3.0|t5|long_only`: pooled n=81 net +0.1008 t 2.40; measured n=30 net +0.1111 t +1.55; imputed n=51 net +0.0948 t +1.81; first half n=42 net +0.0673; second half n=39 net +0.1369.
- `donchian_break_20|k2.0|t10|long_only`: pooled n=58 net +0.2455 t 2.36; measured n=22 net +0.1495 t +0.74; imputed n=36 net +0.3042 t +2.63; first half n=30 net +0.2168; second half n=28 net +0.2763.
- `donchian_break_20|k3.0|t10|long_only`: pooled n=58 net +0.1608 t 2.18; measured n=22 net +0.1222 t +0.91; imputed n=36 net +0.1844 t +2.11; first half n=30 net +0.1225; second half n=28 net +0.2019.
- `donchian_break_20|k2.0|t5|long_only`: pooled n=81 net +0.1346 t 2.09; measured n=30 net +0.1341 t +1.16; imputed n=51 net +0.1350 t +1.75; first half n=42 net +0.0922; second half n=39 net +0.1803.

## Second instrument, the gate that cannot open

US30Cash, USTECHCash and WTI each carry 262 days, 2025-11-03 to 2026-11-06, measured spreads throughout. With a 60-bar warmup the evaluation window is 0.77 years and a cell produces 7 to 15 trades. The best NDX cell is net negative on US30 (n=10, -0.168R) and on USTECH (n=10, -0.059R). The trend cells cannot be evaluated at all on those panels because a 200-day filter cannot warm up in 262 days. The gate fails on sign, and ten trades could not carry it even if the sign were right.

## Point value on the three unconfirmed symbols

NDX100 has a meta json: point 0.01, digits 2. The spread column therefore multiplies by 0.01, and the median measured spread is 1.60 index points, 0.88 basis points. US30 and USTECH have no meta json. I assumed 0.1, which puts them at 0.80 and 0.55 basis points, the same order as the NDX100 measurement on the same broker. The alternative, 0.01, would put them at 0.08 and 0.06 basis points, twenty times tighter than the sibling symbol, which is not credible. Because cost is half a percent of R, a tenfold error in the multiplier moves the best cell by 0.02R and changes no verdict. WTI was assumed 0.01, giving 10.2 basis points, and it sits outside the index gate in any case.

## Not done

No cell was nominated, no parameter changed after the run, no cell run twice. v1 was never run. Nothing here is out of sample.
## Post-hoc benchmark: what a rule-free long earns in this window

Added after the ledger above, as a diagnosis and not as a cell. It selects nothing and changes no verdict.

Same stop, same exit, same costs, but the entry day chosen at random instead of by the rule. 3,000 random long entries: mean +0.0486R, t 5.29. 3,000 random short entries: -0.0580R. Entering long on every single eligible day, 1,512 trades: +0.0479R.

So being long this index with a 3 ATR stop and a 5-day exit earns about +0.048R a trade without any entry condition at all, and the same structure short loses about the same. The best cell in the grid earns +0.1008R, which is roughly twice the rule-free benchmark. The excess is about +0.052R, which against the cell's own dispersion over 81 trades is worth t of about 1.2. It is not distinguishable from the benchmark.

This is the cleanest statement of what the grid found: no entry condition in it beats being long on a random day by more than noise, and the whole positive side of the ledger is the index's rise passing through a structure that holds for five days at a time.
