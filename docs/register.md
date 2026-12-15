# Every strategy you sent, and what it did

Every number in the table is pooled meanR per trade on the markets the rules were never built on (SPXUSD, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY; an eighth, GRXEUR, is excluded for a vendor data break), 2015-2025, at each shape's median parameter setting, with costs in. R is the distance from entry to stop, so +0.05R means five hundredths of the risk taken per trade.

Read it this way: anything at or below zero does not work. A figure of plus a thousandth of an R is zero. Nothing in this file is worth trading.

| # | strategy | his definition | family | pooled meanR | t | instr | verdict |
|---|---|---|---|---|---|---|---|
| 33 | Support Bounce | price enters a defined support zone and closes above it | support/resistance | -0.0169 | -2.57 | 7 | fails, negative |
| 34 | Resistance Rejection | price enters a resistance zone and closes below it | support/resistance | -0.0582 | -9.37 | 7 | fails, negative |
| 35 | Support Breakout | candle closes below support | support/resistance | -0.0387 | -5.72 | 7 | fails, negative |
| 36 | Resistance Breakout | candle closes above resistance | support/resistance | -0.0029 | -0.47 | 7 | fails, negative |
| 37 | Break and Retest | breakout followed by a retest within X candles | support/resistance | -0.0253 | -5.42 | 7 | fails, negative |
| 38 | Role Reversal | broken resistance becomes support or the reverse | support/resistance | -0.0248 | -3.22 | 7 | fails, negative |
| 39 | Multiple-Touch Support | at least N touches within a price tolerance | support/resistance | -0.0134 | -1.91 | 7 | fails, negative |
| 40 | Multiple-Touch Resistance | at least N touches within a price tolerance | support/resistance | -0.0540 | -8.22 | 7 | fails, negative |
| 41 | Previous Day High Breakout | candle closes above the previous day's high | support/resistance | +0.0015 | +0.22 | 7 | fails, zero within noise |
| 42 | Previous Day Low Breakdown | candle closes below the previous day's low | support/resistance | -0.0364 | -4.81 | 7 | fails, negative |
| 43 | Previous Week High Breakout | candle closes above the previous week's high | support/resistance | -0.0094 | -1.24 | 7 | fails, negative |
| 44 | Previous Week Low Breakdown | candle closes below the previous week's low | support/resistance | -0.0477 | -5.51 | 7 | fails, negative |
| 45 | Round Number Rejection | price enters a round-number zone and reverses | support/resistance | -0.0466 | -4.91 | 7 | fails, negative |
| 46 | Supply/Demand Retest | return to a defined base zone after departure | support/resistance | no result | - | - | gate failed, no number |
| 47 | N-Bar Range Breakout | close beyond the highest or lowest price of the previous N bars | breakout/consolidation | -0.0252 | -2.58 | 7 | fails, negative |
| 48 | Range Breakout | close beyond established consolidation boundaries | breakout/consolidation | -0.1043 | -3.48 | 3 | fails, negative; partial, 3 of 7 usable instruments |
| 49 | Breakout and Retest | break a level, retest within X bars, then a directional close | breakout/consolidation | -0.0341 | -2.67 | 7 | fails, negative |
| 50 | Failed Breakout | price breaks the boundary but closes back inside | breakout/consolidation | -0.0490 | -4.95 | 7 | fails, negative |
| 51 | Bull Trap | break above resistance then close below resistance | breakout/consolidation | -0.0781 | -5.91 | 7 | fails, negative |
| 52 | Bear Trap | break below support then close above support | breakout/consolidation | -0.0139 | -0.93 | 7 | fails, negative |
| 53 | Compression Breakout | decreasing candle ranges followed by range expansion | breakout/consolidation | -0.0365 | -1.97 | 7 | fails, negative |
| 54 | Inside Bar Cluster | consecutive inside bars followed by a breakout | breakout/consolidation | -0.2135 | -3.15 | 6 | fails, negative; some instruments thin; thin sample |
| 55 | Triangle Breakout | contracting swing highs and lows followed by a boundary break | breakout/consolidation | -0.0196 | -1.91 | 7 | fails, negative |
| 56 | Bull Flag | impulse up, defined pullback channel, upside breakout | breakout/consolidation | -0.0612 | -1.61 | 7 | fails, negative |
| 57 | Bear Flag | impulse down, defined pullback channel, downside breakout | breakout/consolidation | -0.0407 | -1.08 | 7 | fails, negative |
| 58 | Channel Breakout | close beyond regression or channel boundaries | breakout/consolidation | -0.0032 | -0.39 | 7 | fails, negative |
| 59 | Wedge Breakout | converging boundaries followed by a breakout | breakout/consolidation | -0.0196 | -1.91 | 7 | fails, negative |
| 60 | First Pullback After Breakout | entry on the first retracement to the broken boundary | breakout/consolidation | -0.0526 | -4.83 | 7 | fails, negative |
| 61 | Consecutive Range Expansion | N consecutive candles with increasing range | breakout/consolidation | -0.0305 | -2.44 | 7 | fails, negative |
| 62 | Failed Range Breakout | close outside the range then a close back inside | breakout/consolidation | -0.0347 | -4.09 | 7 | fails, negative |
| 63 | Equal High Sweep (PA-04) | break above two swing highs within tolerance, close below | liquidity sweep | no result | - | - | not run, compute limit |
| 64 | Equal Low Sweep (PA-04) | break below two swing lows, close above | liquidity sweep | no result | - | - | not run, compute limit |
| 65 | Previous High Sweep (PA-04) | high exceeds the previous high, close below it | liquidity sweep | -0.0564 | -5.33 | 6 | fails, negative |
| 66 | Previous Low Sweep (PA-04) | low falls below the previous low, close above it | liquidity sweep | +0.0046 | +0.41 | 6 | fails, zero within noise |
| 67 | Swing Failure Pattern (PA-05) | sweep a confirmed swing and reclaim its level | liquidity sweep | -0.0121 | -1.21 | 6 | fails, negative |
| 68 | Double Sweep | sweep both sides of a predefined range | liquidity sweep | -0.0088 | -0.82 | 6 | fails, negative |
| 69 | Sweep + BOS (PA-06) | liquidity sweep followed by an opposing structural break | liquidity sweep | -0.0835 | -2.85 | 6 | fails, negative |
| 70 | Sweep + Engulfing | sweep followed by a directional engulfing candle | liquidity sweep | -0.0165 | -1.06 | 6 | fails, negative |
| 71 | Sweep + Displacement | sweep followed by a candle exceeding a body or range threshold | liquidity sweep | -0.0241 | -1.47 | 6 | fails, negative |
| 72 | Internal Liquidity Sweep | sweep an internal swing inside the larger range | liquidity sweep | -0.0437 | -4.09 | 6 | fails, negative |
| 73 | External Liquidity Sweep | sweep the previous major swing extreme | liquidity sweep | -0.0272 | -2.02 | 6 | fails, negative |
| 74 | Failed Swing Breakout | break a swing high or low then close back across it | liquidity sweep | family F7 | - | - | NO RESULT, covered by F7 |
| 75 | Bullish FVG | candle 3 low above candle 1 high | FVG/SMC | +0.0015 | +0.14 | 6 | fails, zero within noise |
| 76 | Bearish FVG | candle 3 high below candle 1 low | FVG/SMC | -0.0393 | -3.42 | 6 | fails, negative |
| 77 | FVG 50% Retracement (PA-08) | entry at the midpoint of an identified FVG | FVG/SMC | -0.0295 | -3.18 | 6 | fails, negative |
| 78 | FVG Full Fill (PA-08) | entry or reaction after price completely fills the FVG | FVG/SMC | -0.0266 | -3.94 | 6 | fails, negative |
| 79 | Inverse FVG | a prior FVG breached and reclaimed from the opposite side | FVG/SMC | -0.0410 | -4.02 | 6 | fails, negative |
| 80 | FVG + BOS | FVG formed during a confirmed structural break | FVG/SMC | -0.0325 | -4.96 | 6 | fails, negative |
| 81 | Sweep + FVG | sweep followed by an FVG in the reversal direction | FVG/SMC | -0.0127 | -0.78 | 6 | fails, negative |
| 82 | Consequent Encroachment (PA-08) | reaction at 50% of the FVG | FVG/SMC | -0.0295 | -3.18 | 6 | fails, negative |
| 83 | Bullish Order Block | last bearish candle before a qualifying bullish displacement | FVG/SMC | family F4 | - | - | NO RESULT, covered by F4 |
| 84 | Bearish Order Block | last bullish candle before a qualifying bearish displacement | FVG/SMC | family F4 | - | - | NO RESULT, covered by F4 |
| 85 | Order Block Retest | price returns to a predefined candle zone | FVG/SMC | family F4 | - | - | NO RESULT, covered by F4 |
| 86 | Breaker Block | a failed order block reclaimed from the opposite side | FVG/SMC | -0.0368 | -4.83 | 6 | fails, negative |
| 87 | Mitigation Block | a defined failed structural level retested after displacement | FVG/SMC | no result | - | - | gate failed, no number |
| 88 | Displacement Retracement | retracement into a qualifying impulse candle range | FVG/SMC | no result | - | - | gate failed, no number |
| 89 | Balanced Price Range | overlap between opposing FVG zones | FVG/SMC | -0.0771 | -2.01 | 5 | fails, negative; partial, 5 of 7 usable instruments |
| 90 | Asian Range Breakout | break the Asian session high or low | session | family F6 | - | - | NO RESULT, covered by F6 |
| 91 | Asian High Sweep | sweep the Asian high and close below | session | -0.0779 | -7.11 | 5 | fails, negative; partial, 5 of 7 usable instruments |
| 92 | Asian Low Sweep | sweep the Asian low and close above | session | +0.0066 | +0.58 | 5 | fails, zero within noise; partial, 5 of 7 usable instruments |
| 93 | London Range Breakout | break a predefined London opening range | session | family F6 | - | - | NO RESULT, covered by F6 |
| 94 | London False Breakout | break the London range and close back inside | session | -0.0375 | -4.30 | 5 | fails, negative; partial, 5 of 7 usable instruments |
| 95 | New York Opening Range Breakout | break the first X-minute New York range | session | family F6 | - | - | NO RESULT, covered by F6 |
| 96 | Previous Session High Sweep | sweep the previous session high | session | -0.0548 | -3.80 | 4 | fails, negative; partial, 4 of 7 usable instruments |
| 97 | Previous Session Low Sweep | sweep the previous session low | session | -0.0055 | -0.36 | 4 | fails, negative; partial, 4 of 7 usable instruments |
| 98 | Daily Open Reclaim | cross the daily open and close back | session | -0.0377 | -3.06 | 4 | fails, negative; partial, 4 of 7 usable instruments |
| 99 | Opening Range Retest | break the opening range and retest the boundary | session | -0.0432 | -3.97 | 4 | fails, negative; partial, 4 of 7 usable instruments |
| 100 | Session Reversal | sweep the session extreme and reclaim | session | -0.0317 | -3.18 | 4 | fails, negative; partial, 4 of 7 usable instruments |
| 101 | First-Hour Breakout | break the first-hour high or low | session | family F6 | - | - | NO RESULT, covered by F6 |

## The seven families that came before your lists

Same programme, same engine, same two-implementation gate, run on the five original instruments over 2010-2025. Pooled median-of-cells t is the family average; best cell is its strongest single configuration. The bar for a cell was 3.748 and 4.899 for a best-in-grid figure; nothing cleared either.

F1, candlesticks: 20 cells, pooled median t -0.27, best cell NSXUSD L X1 at t +1.59, best configuration anywhere +3.49.
F2, levels: 20 cells, pooled median t -1.79, best cell XAUUSD B X1 at t +1.31, best configuration anywhere +2.93.
F3, structure BOS/CHoCH: 20 cells, pooled median t -0.37, best cell XAUUSD L X1 at t +1.24, best configuration anywhere +2.90.
F4, order blocks (ICT): 20 cells, pooled median t -0.07, best cell XAUUSD S X1 at t +0.88, best configuration anywhere +2.51.
F5, geometry: 20 cells, pooled median t -0.92, best cell USDJPY S X1 at t +0.01, best configuration anywhere +1.47.
F6, opening range, declared rule: 40 cells, pooled median t -0.60, best cell GBPUSD touch X2 k=0.0 at t +1.81, best configuration anywhere +2.03.
F7, failed breakout: 20 cells, pooled median t -0.55, best cell EURUSD S X1 at t +0.66, best configuration anywhere +1.71.

## The baseline, which is not one of his strategies

Baseline, Donchian k=10 with a 1.5 ATR stop and a 2.0 ATR target, nothing tuned: at home, Nasdaq long +0.1883R at t 5.00 on 974 trades and gold long +0.1116R at t 2.95.
The same baseline on the unseen eight, 2015-2025: long -0.0137R at t -0.78, short -0.0250R at t -1.33.

The baseline is the only thing in the whole programme that ever cleared a statistical bar. On eight fresh instruments it went to zero and below, which is why nothing here is a candidate.

## What the whole thing shows

The shape is not the variable. Fifty-six of your definitions ran, plus seven earlier families and a published baseline, and they all land between minus a fifth and plus a hundredth of an R on markets they were never fitted to.

The arithmetic that decides it: at +0.05R and 40 trades per 60 days you make 2R per 60 days. Reaching 13R needs 0.32R per trade, six times the best thing measured.

The risk side is closed by the firm, not by us. FundingPips caps risk at 1 percent per trade, and at 1 percent nothing in the programme finishes inside 60 days.

Where a row says no result, it means no result: covered by an earlier family, gate-failed, or not run. None of them is a quiet pass.
