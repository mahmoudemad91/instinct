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
| day_flagged | 1 if the session has any missing one-minute bar inside 08:00-15:59 |
| hole_in_or | 1 if a bar is missing inside the opening range, 08:00-09:29, so the range itself is incomplete |
| hole_in_holding | 1 if a bar is missing between the entry bar and the exit bar, so a stop could have been touched unseen |
| hole_after_exit | 1 if the only missing bars come after this trade closed |
| truncated_exit | 1 if the exit reason is session_close but the exit bar is earlier than 15:59 |
| unres_or, unres_hold, unres_close | the three UNRESOLVED conditions, see below; each is 0 or 1 |
| unresolved | 1 if any of the three holds; these rows are excluded from the primary treatment |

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

## Data holes, and what a trade does when the bars are missing

The M1 archives contain sessions with whole hours of one-minute bars absent, and the defect is in the
source files rather than in the loader. Across the four instruments 7,459 instrument-dates have a hole,
on 3,429 dates, worst in 2005-2011 and again in 2023 where each archive is short by about 50,000 bars.
On 2023-03-15, for example, the raw GBPUSD file jumps from the 09:59 to the 11:00 New York bar, so the
15:00-15:59 London hour does not exist.

A trade is flagged **unresolved** when the bars its outcome depends on are not there: the opening range
is incomplete (`unres_or`), a bar between entry and exit is missing so a stop could have fired unseen
(`unres_hold`), or it is a session-close exit earlier than 15:59 (`unres_close`). The three conditions
are properties of the data, not of the trade's result, so the exclusion cannot select on profit or loss.
4,716 of 20,928 trades are unresolved, 582 of them inside the verdict window.

`treatments.csv` gives the four cells and the pooled figures under the published treatment, the primary
treatment with every unresolved trade excluded, and three sensitivities: truncated exits dropped only,
the 2023-02-21 to 2023-09-18 window dropped only, and opening-range-unresolved dropped only. The rule
was pre-registered in `prereg_data_holes_13dec.md` before any of those numbers were computed.

## What is not in this pack

No account simulation, no position sizing and no portfolio combination. This pack is the trade record and the
cell statistics only, so that a reader can check the raw material before any of the account arithmetic.
