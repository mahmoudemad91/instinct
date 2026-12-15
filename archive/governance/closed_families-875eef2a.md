# Every family closed in this programme, classified by why it died

Compiled 13 December 2026. Five categories: no edge; edge smaller than cost; edge real but too few trades; edge real but fat-tailed; never actually tested.

| family | scope | category | evidence |
|---|---|---|---|
| FX London opening range (A1) | eight FX pairs | edge real, fat-tailed | net +0.024R, top 1 pct = 251 pct of total, excess kurtosis 47.8, win 42.6 pct |
| FX Asian range (A2) | eight FX pairs | edge real, fat-tailed | net +0.017R, top 1 pct = 270 pct, kurtosis 4.4, win 45.5 pct |
| FX New York range (A3) | eight FX pairs | edge smaller than cost | -0.014 / -0.003 / -0.015 by period |
| FX session continuation (A4) | eight FX pairs | edge smaller than cost | -0.029 / -0.057 / -0.036 |
| FX prior-session breakout (B1) | eight FX pairs | edge smaller than cost | +0.007 / -0.016 / -0.036 |
| FX failed breakout (B2) | eight FX pairs | no edge | negative in all three periods |
| FX range compression (C1, C2) | eight FX pairs | edge smaller than cost | C1 median risk 27bp, net -0.24 to -0.40 |
| FX tight-stop families (D1, D2, D3) | eight FX pairs | edge smaller than cost | D2 median risk 1.7 to 4.1bp, net -2.8 to -4.2R |
| Nasdaq New York range trailed | index CFD | edge real, fat-tailed | +0.214R, top 1 pct 76 pct, win 27 pct, 26 trades per 60 days |
| Gold Asian range trailed | gold | edge real, fat-tailed | +0.080R, top 1 pct 136 pct, win 34 pct |
| Gold New York range trailed | gold | edge real, fat-tailed | +0.033R, top 1 pct 292 pct, win 32 pct |
| Gold prior-session breakout trailed | gold | edge real, fat-tailed | +0.038R, top 1 pct 115 pct, win 39 pct |
| Nikkei Asian range trailed | index CFD | edge real, fat-tailed, removed by user | +0.043R |
| Multi-timeframe alignment (M1) | eight FX pairs | no edge beyond A1 | +0.017R but 0.62 correlation to A1 |
| Intraday mean reversion (M2) | FX and index CFDs | edge smaller than cost | median risk 6 to 7bp, net -0.6 to -1.6R |
| Volatility exhaustion (M3) | eight FX pairs | no edge | gross -0.0158 |
| Liquidity sweep (M4) | eight FX pairs | no edge | gross -0.1058 |
| Three-session reversal (M5) | eight FX pairs | no edge | gross -0.0027 |
| Tokyo opening range (S1) | FX and index CFDs | edge smaller than cost | median risk 9 to 15bp |
| Sydney opening range (S2) | eight FX pairs | edge smaller than cost | median risk 9 to 10bp |
| Asian close momentum (S3) | FX and index CFDs | no edge | -0.03 to +0.003 |
| Overnight hold to Tokyo open (S4) | FX and index CFDs | no edge | -0.003 / -0.011 / -0.008 |
| Crude families | WTI and Brent | edge smaller than cost | measured spread 5.8 to 6.3bp against 75 to 107bp risk |
| Cross-sectional momentum | six index instruments | no edge | ratio -0.115 |
| Overnight gap, unconditional | six index instruments | no edge | ratio +0.015 |
| Fade of every range break | six index instruments | no edge | ratio -1.562 |
| Month-end and quarter-end | fourteen instruments | edge real, too few trades | gross +0.0389, cost 0.0230, net +0.0158R, kurtosis -1.91, 27 trades per 60 days, pass 0.0 pct |
| Daily mean reversion 20 and 60 day | FX and index CFDs | no edge | gross -0.009 to -0.072 |
| Daily mean reversion 200 day | eight FX pairs | no edge | best gross +0.0076 against cost 0.0060, net +0.0016R |
| Daily mean reversion 200 day | six index CFDs | no edge | gross -0.032 in every variant |
| Intraday mean reversion, longer R | FX and gold | edge smaller than cost | gross +0.0188 against cost 0.0509 at 21bp risk |
| Relative value between correlated pairs | FX crosses, gold against silver | never actually tested | no silver archive; FX spread pairs never built |
| Index rebalance and options expiry | index CFDs | never actually tested | only month-end and quarter-end tested |
| Literature sweep | - | nothing surfaced | no candidate implied a 60-day ratio near 2 after costs |

## What the classification says

Thirty-four entries: twenty-three died of no edge or an edge smaller than cost, six had a real edge with a fat tail, two had a real edge with too few trades, two were never tested, one produced nothing.

The most repeated single cause is cost against a risk distance that is too small: eleven of the twenty-three. The most repeated cause among the cells that do have an edge is the shape of that edge, a right tail so heavy that a 60-day result is decided by a handful of trades.
