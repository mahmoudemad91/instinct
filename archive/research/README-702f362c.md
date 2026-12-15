# Reconciliation pack: opening-range breakout, four instruments

Prepared 13 December 2026. Everything here is generated from the price panel and can be checked with a
spreadsheet; no code is needed to audit any figure in `trades.csv` or `cells.csv`.

## The rule, in seven lines

1. Instruments: GBPUSD, USDJPY, GBPJPY, CADJPY, each traded independently by the same rule.
2. Session: London wall clock, 08:00 to 16:00, converted so it follows British Summer Time.
3. Opening range: the highest high and lowest low of the first 90 one-minute bars, 08:00 to 09:29.
4. Entry: the first one-minute bar from 09:30 onwards whose high exceeds the range high, or whose low breaks
   the range low. Entry price is that bar's open if it opened beyond the level, otherwise the level.
5. Stop: the opposite extreme of the opening range. Long stop at the range low, short stop at the range high.
   Set once at entry, never moved.
6. Exit: the stop, or the close of the last bar in the session (the 15:59 bar, i.e. 16:00 London). No target,
   no trailing stop.
7. One trade per instrument per day, the first breakout only, no re-entry after a stop-out. A day with no
   breakout produces no trade.

## trades.csv: one row per trade

| column | meaning |
|---|---|
| instrument | GBPUSD, USDJPY, GBPJPY or CADJPY |
| session_date | London calendar date of the session |
| range_start, range_end | fixed at 08:00 and 09:29, the opening-range window |
| range_high, range_low | the extremes of the one-minute bars in that window |
| breakout_time | London time of the one-minute bar that broke the range |
| ambiguous_break | 1 if that single bar touched both the range high and the range low; the direction was then set by comparing the bar's open with the range midpoint |
| direction | long or short |
| entry_price | as defined in rule 4 above |
| stop_price | as defined in rule 5 above |
| risk_price | entry_price minus stop_price, in price, always positive |
| risk_bp | risk_price as a fraction of the entry price, in basis points |
| exit_time, exit_price | the bar and price the trade closed at |
| exit_reason | stop, or session_close |
| gross_R | profit or loss before costs, divided by risk_price. A stop is exactly -1.000000 |
| cost_bp | round-turn cost in basis points of price, per instrument (see below) |
| cost_R | cost_bp divided by risk_bp, i.e. the cost expressed in R |
| net_R_model_A | gross_R minus cost_R |
| slippage_R | one tick on entry plus three ticks on the exit if it was a stop, divided by risk_price |
| gap_R | adverse only: if the stop bar opened beyond the stop, the extra loss beyond -1R, negative or zero |
| net_R_model_C | net_R_model_A minus slippage_R plus gap_R |
| design_or_verdict | design = 2005-2015, verdict = 2016-2025 |

Every figure in `cells.csv` is a mean of a column in `trades.csv` over the rows where `design_or_verdict` is
`verdict`, and can be reproduced by filtering and averaging.

## cells.csv: one row per instrument, verdict window

n_trades, win_rate_pct (share of trades with net_R_model_A above zero), mean_stop_bp, gross_R (mean),
cost_R (mean), net_R_model_A and its t, net_R_model_C and its t. The t statistics are the mean divided by the
standard error of the per-trade values, so they can be recomputed from `trades.csv` directly.

## Costs

Round-turn cost in basis points of price, per instrument: GBPUSD 1.143, USDJPY 1.060, GBPJPY 1.852,
CADJPY 2.119. These come from a settled cost basis built from a broker's weekly-average spread rows plus a
commission table, converted to basis points at the instrument's own price. Spread and commission are both
inside these numbers; the slippage and gap columns are separate and additional.

## Two conventions a reader should know

A stop is filled at the stop level in model A, so a gap through the stop is not charged there; model C charges
it. The entry is filled at the level or the bar's open with no slippage in model A; model C charges one tick.
Model A is the theoretical benchmark and model C is the realistic one.

## What is not in this pack

No account simulation, no position sizing and no portfolio combination. This pack is the trade record and the
cell statistics only, so that a reader can check the raw material before any of the account arithmetic.
