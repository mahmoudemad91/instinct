# Round 10 prespecification - strategies from social media, YouTube, forums, X, TradingView

Written before any backtest result was computed (file created 2026-12-06 ~04:10 EET).
Anchor: Telegram message 66228632 ("Keep digging until you hit the target... Find online sources on social media or forums or reddit or youtube comments").

## Purpose

Round 7 (chart patterns), round 8 (published factors) and round 9 (Reddit/Forex Factory systems) all
failed the bar. Round 10 tests strategies that are posted online by traders with fully stated rules,
from sources not covered before: YouTube (Trading Rush, rules republished on tradingrush.net),
X/Twitter threads, TradingView published strategies, and two further Reddit/Forex Factory posts.

## Bar (unchanged from rounds 7-9)

- Net Sharpe >= 0.77 in the discovery period AND in the holdout period.
- Bonferroni-corrected p < 0.05 across the 8 configs tested (i.e. p < 0.00625 on the full-period t-stat).
- Costs included on every trade.
- Funding Pips $5k pass-rate simulation for anything that clears; report the best ones' pass rates even
  if they do not clear, with the random-direction control from round 9.

## Data

- HistData M1 bid, converted to M5/M30/H1/D1 with UTC timestamps (source timestamps are EST/UTC-5).
  EURUSD and EURGBP 2010-01 to 2025-12; XAUUSD 2013-01 to 2025-12.
- Yahoo daily adjusted-less OHLC: ^GSPC, ^NDX, ^GDAXI, ^N225 (1990-2025), BTC-USD (2014-2025).
- Splits: intraday 2010-2019 discovery / 2020-2025 holdout; XAUUSD 2013-2019 / 2020-2025;
  daily indices 1990-2014 / 2015-2025; BTC 2015-2021 / 2022-2025. All windows are already public.

## Costs (round trip, charged on every entry+exit)

- EURUSD 1.0 pip spread + 0.6 pip slippage = 1.6 pips
- EURGBP 1.2 pips + 0.6 = 1.8 pips
- XAUUSD 25 cents + 5 cents slippage = $0.30/oz
- Daily indices 2 bp of notional; BTC 20 bp.

## The 8 configs (rules as posted; frozen assumptions where the post is silent)

A. TR-RSI-ADX (YouTube: "I Tested RSI + ADX Trading Strategy 100 Times",
   https://tradingrush.net/i-tested-rsi-adx-trading-strategy-100-times-and-you-should/, video
   https://www.youtube.com/watch?v=uSkGE0ujyn4). EURUSD H1, 2010-2025.
   Long: RSI(14) crosses above 70, close above EMA200, ADX(14) > 25. Short mirrored (RSI crosses below 30,
   close below EMA200). Stop: at EMA21 of signal bar. Target: 1.5R. One position at a time, fill next bar open.

B. TR-BB-RSI (YouTube: "Bollinger Bands + RSI", 
   https://tradingrush.net/bollinger-bands-rsi-trading-strategy-tested-100-times-will-this-make-profit-for-you/).
   EURUSD H1. Long: first close above the 20-period middle band (2 sd) within 10 bars after RSI(14) went
   below 30. Short: first close below middle band within 10 bars after RSI > 70. Stop: opposite band
   (lower band for longs). Target 1.5R.

C. TR-BB%B breakout (YouTube: "I TESTED Highest Win Rate Strategy 200 TIMES",
   https://tradingrush.net/i-tested-highest-win-rate-strategy-200-times-unbelievable/). XAUUSD M30, long only.
   Entry: first close above upper Bollinger band (20, 2) while close > MA200. Stop: lowest low of the last
   10 bars; target 1.5R. (Posted on 30m with a 9-period MA on the daily chart for regime; frozen to the
   200-period MA on the same timeframe, stated assumption.)

D. Reddit gold scalp (r/Forexstrategy, u/DivanTrades028, Oct 2024,
   https://www.reddit.com/r/Forexstrategy/comments/1g753n4/gold_5_min_stratagy/). XAUUSD M5, 08:00-18:00 EST only.
   Long: bearish-to-bullish engulfing candle above EMA10 and EMA20 while MACD(21,50) histogram is negative
   and turning up. Short mirrored below both EMAs. Stop: 1 ATR(14) beyond entry; target 1.5R; move to
   break-even when MACD crosses against the position.

E. Reddit Connors pullback (r/algotrading, u/Alternative-Fox6236, Aug 2023,
   https://www.reddit.com/r/algotrading/comments/15qiymg/i_just_did_my_own_backtest_on_a_larry_connors_rsi/).
   Daily ^GSPC, ^NDX, ^GDAXI, ^N225, long only. Entry: close above MA200 and 4-period RSI crosses below 30.
   Exit: 4-period RSI crosses above 55. Equal weight, next-day open fills.

F. Forex Factory "A Simple Mean Reversion Strategy" (thread 1235685, Aug 2023,
   https://www.forexfactory.com/thread/1235685-a-simple-mean-reversion-strategy). EURGBP H1.
   Rule as posted: sell when price is above the 200 MA ("fair value"), buy when below; exit when price
   returns to the 200 MA. Frozen: enter at the first close at least 0.5 ATR(14) from MA200 in the direction
   of the deviation; exit at the first close that crosses MA200; no stop (post states none) - a 3 ATR(14)
   disaster stop is added for the risk model only.

G. X/Twitter Asian-range raid (@TradeZella thread, https://threadreaderapp.com/thread/2070543478665388346).
   EURUSD M15, 2010-2025. Asian range = high/low of 00:00-07:00 London time. During 07:00-12:00 London:
   short when price trades above the Asian high then closes back inside the range, with CHoCH confirmed
   (close below the last swing low of the prior 8 bars); stop just above the sweep wick; target the Asian low.
   Long mirrored. One trade per day per direction.

H. TradingView "Single Swing Strategy" (oluisrel, https://www.tradingview.com/script/f8yepbmV-Single-Swing-Strategy-SSS/).
   BTC-USD daily. Long: EMA20 crosses above EMA50, close breaks the 55-bar high, ADX(14) > 25 and +DI > -DI.
   Stop: 1.5 ATR(14); target 3R (post hardcodes 3:1). Long only as posted.

## Untestable / skipped (listed, not tested)

- @GoshawkTrades HMA + ADX (X): HMA lengths and ADX threshold are only in images, not stated.
- ICT / "silver bullet" / SMC posts generally: entry rules depend on discretionary judgement.
- Telegram signal channels: entries are posted as signals with no reproducible rule set; testing them would
  require copying live signals forward, not a backtest.
- Gold 5-min post's "MACD cross below histogram" wording is internally inconsistent; frozen as stated above.
- TradingView SSS parameters (EMA lengths, lookback) are not in the post; frozen to 20/50, 55 bars, and
  declared as an assumption.

## Multiple testing

8 configs, one test each, no parameter search. Bonferroni threshold 0.05/8 = 0.00625. The full-period
Sharpe t-stat is computed on daily returns with a Newey-West adjustment is not used; plain t-stat with
n = number of days, reported alongside.

## Funding Pips $5k simulation

Two-step challenge, $5,000 account: Phase 1 target +8% ($400), Phase 2 target +5% ($250), max daily loss 5%
($250), max total drawdown 10% ($500), 60 trading days per phase. Bootstrap (5-day blocks) from the
strategy's own daily return series scaled to 10% and 15% annualised vol, 3,000 attempts per setting.
Control: the same trade times with randomised direction.
