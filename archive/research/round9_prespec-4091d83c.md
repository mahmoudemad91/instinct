# Round 9 prespec (written before any result)
Source: strategies posted on Reddit / Forex Factory with fully stated rules. Rules are coded exactly as posted; where a post is silent I fix one value now, no tuning.
Data: HistData M1 bid, 8 pairs (EURUSD GBPUSD USDJPY AUDUSD USDCAD USDCHF NZDUSD EURJPY), 2010-2025, UTC = file time (EST, no DST) + 5h. Aggregated to M15, then H1/D1 (D1 = 22:00 UTC roll, i.e. 5pm NY).
Costs: per round trip = pair spread + 0.6 pip slippage (spreads 0.8 1.0 0.9 1.0 1.2 1.2 1.3 1.5 pips in the order above).
Configs (7, no others will be run):
 A  MrLem MACD+50EMA M15: EMA50, MACD(12,26,9). Long: close>EMA50, MACD & signal <=0, MACD crosses above signal on bar close -> enter next open. SL = lowest low since the last down-cross of MACD under signal, minus 0.5 pip (min stop 5 pips). TP 2R. Mirror for short.
 B1 Dual Supertrend H1: ST(10,3) and ST(30,9). Long when slow ST is up and fast ST flips to up on bar close, enter next open. SL 2xATR(14). TP 1.5R. Mirror for short. (post leaves TP open; 1.5R from the 28-pair variant post.)
 B2 same with TP 1R.
 C  FF 'Friday candle reversal' D1: if Friday D1 candle red go long at the weekly open, if green go short. SL 1.3 x ATR(14 D1). Exit at end of Monday D1 if in profit, else end of Tuesday (SL checked intrabar). Posted on EURUSD; run on all 8 pairs.
 D  FF '2MA + RSI(2)' D1: long if close>SMA200, close<SMA5, RSI(2)<5; short if close<SMA200, close>SMA5, RSI(2)>95. Exit at close of the bar whose range touches the SMA5. No stop (as posted); a 5% account stop (modelled as MAE) is applied by the challenge sim only.
 F  NY opening range breakout (reddit ORB): range = first M15 bar from 13:30 UTC. After it, first M15 bar closing beyond the range -> enter next open. SL = other side of range, TP 2R, flat at 20:00 UTC. One trade per day. Post gives RR 1:2, SL at the range.
Skipped (rules not stated or subjective): Parallax BB (subjective candle pattern), ZAR/AUDNZD 4H mean reversion (exotics, no rules), 200EMA reversion (vague), engulfing basket (rules not posted), 'I traded FX for a CTA' (discretionary swing reading), 3.5yr algo (hidden), ICT silver bullet (subjective).
Metrics: pooled over pairs, 1% risk of $5000 per trade fixed, daily-return Sharpe annualised sqrt(365) on calendar-day series. Discovery 2010-2019, holdout 2020-2025 (all windows already opened by the world; rules are unfitted).
Bar to call it an edge: net Sharpe >= 0.77 in both periods AND Bonferroni (7 trials) p<0.05 on full-sample t-stat.
Challenge sim: Funding Pips 2-step $5k: +8% then +5%, 10% static max loss, 5% daily loss, 3 trading days min, rolling start each trading day, MAE used for breach, breach wins ties; trades processed sequentially by entry; concurrent-trade floating P&L ignored (caveat). Coin-flip baseline reported.
Sizing note (fixed before metrics): D has no stop, so 1% risk is sized per 5xATR(14) distance; D exits also capped at 30 bars.
