# Close book: frozen specification

Version 1.0, frozen 2026-12-07 22:20 EET. Nothing in this document changes once forward recording starts. If a later version differs, the difference is a new book and the forward record belongs to version 1.0.

## What it is

A short position in each of four dollar majors, opened two hours before the 17:00 New York roll and closed at the roll. The backtest edge is 0.0087R a trade net of spread across 6,925 trades, 54.6% hit rate, and the edge is roughly a third as strong after 2024 as before it.

## Instruments, exactly four

EURUSD, GBPUSD, USDJPY, AUDUSD. No additions, no substitutions, no dropping one because it underperformed. The book is fixed at these four because they are the four dollar majors in the data panel; adding gold or the crosses turns positive expectancy negative because their spread relative to their range is four to ten times larger.

## The block

15:00:00 to 17:00:00 America/New_York, every trading day. Use the IANA tz database, zone America/New_York, which gives:
- March to October (EDT, UTC-4): 19:00:00 to 21:00:00 UTC
- November to February (EST, UTC-5): 20:00:00 to 22:00:00 UTC
Do not hardcode a UTC window; the window moves with New York daylight saving. Bars are fifteen minutes, timestamped at the bar's open, aligned to :00 :15 :30 :45.

## Entry

Short at the OPEN of the first fifteen-minute bar whose open timestamp is at or after 15:00:00 New York. That is the 15:00 bar. One entry per instrument per day, no exceptions for news, holidays or gap days. If the 15:00 bar does not exist in the feed, the instrument does not trade that day; do not fill forward from the next bar.

## Exit

Buy back at the CLOSE of the last fifteen-minute bar whose open timestamp is before 17:00:00 New York. That is the 16:45 bar, closing at 17:00. Flat at 17:00 by construction; nothing is held overnight, so no swap is charged.

## Stop

Stop is entry price plus 1.0 x ATR20. Checked on every bar from the entry bar onward, worst case first. If a bar's OPEN is already beyond the stop, the fill is that open, not the stop price. If a bar's HIGH reaches the stop, the fill is the stop price. If both the stop and the 17:00 close are reachable in the same bar, the stop is taken, which is the conservative reading of fifteen-minute data. The stop binds on 0.1% of trades.

## ATR20

Daily bars built on the 17:00 New York roll: a trading day runs from 17:00 New York to 17:00 New York. High is the maximum high in the day, low the minimum low, close the last close before the roll. True range = max(high - low, |high - prior close|, |low - prior close|). ATR20 = the arithmetic mean of the last twenty completed true ranges, read at entry and never including the current day. If fewer than twenty days of history exist, no trade.

## Spread charge

Charge half the entry spread plus half the exit spread, in price, divided by ATR20 to express it in R. The spread is the feed's own quoted spread for the entry bar and for the exit bar, not a constant. This matters: the exit spread at the 17:00 roll is on average 1.9 times the entry spread and up to 21 times it, so a constant spread understates the cost of this book by about 45%. If the feed prices are bid-side only rather than mid, the charge becomes the full entry spread plus the full exit spread and the edge falls from 0.0087R to 0.0067R a trade; the conclusion does not change either way.

## Direction and sizing

Short. 1R is one ATR20 distance. Size at 1.0% of account equity per R, which is the largest size at which this book's worst observed day (-1.94R marked at the close, -2.37R marked on the intraday path) stays inside a 3% daily loss limit. The backtest of that sizing: funded on 56% of start dates, no breach at any start date, median 393 days to fund a two-step at 8% then 5%.

## What the forward record must log

One row per instrument per trading day: date, instrument, side, entry time UTC, entry price, exit time UTC, exit price, ATR20, entry spread, exit spread, gross R, spread R, net R, stop hit yes or no, bars held, and the equity change at 1% per R. Nothing else, and no retroactive editing of a row once written.

## The rule for the record

Do not tune, do not add instruments, do not add blocks, do not change the sizing while the record is running. If the live record diverges from the backtest, that divergence is the finding. Report weekly: trades, mean net R, hit rate, cumulative R, worst day, and the running comparison against the backtest's 0.0087R a trade and 54.6% hit rate.
