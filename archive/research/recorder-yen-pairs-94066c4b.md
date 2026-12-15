# Recorder specification: the frozen cable book, unfiltered, on USDJPY and GBPJPY

For whoever runs the cable recorder. Written 9 Dec 2026 by the setup-search task. Nothing here is
new logic: it is the cable book with the gate removed and the instrument changed. If the recorder's
cable engine differs from this in any convention, the cable convention wins, because the point is a
record that can be compared row for row with cable's. The conventions that must not drift are listed
at the end.

## Instruments
USDJPY and GBPJPY, separately. One position per pair per day, maximum two positions a day total.

## Session and range
- Range window: 08:00:00 to 08:59:59 Europe/London, built from one-minute bars. High H, low L.
- Entry window: 09:00:00 to 15:59:59 Europe/London.
- Exit: 16:00:00 Europe/London, market.
- Skip the session if the 08:00-16:00 London window has fewer than 470 one-minute bars, or if H = L.

In UTC, which is what the recorder should store:
- London winter (GMT, UTC+0): range 08:00-09:00 UTC, exit 16:00 UTC.
- London summer (BST, UTC+1): range 07:00-08:00 UTC, exit 15:00 UTC.

In FundingPips server time, which myfxbook reports as GMT+2: if the server is fixed at GMT+2 the
entry is 10:00 server in winter and 09:00 server in summer; if the server follows DST it is 10:00
both. Verify against a live clock before the first row rather than assuming, and record which it is.

## Entry
Resting stop orders only, placed at 09:00 London:
- Buy stop at H, sell stop at L. Whichever is touched first fills.
- Fill at the level, or at the bar's open when the open is already beyond the level. Never better.
- If a single one-minute bar touches both sides, the direction is decided by that bar's open against
  the range midpoint (open at or above the midpoint counts as the up break).
- The other order is cancelled on fill. No re-entry that day if the stop is hit.

## Stop and exit
- Stop: the opposite side of the range. Long stop at L, short stop at H. Risk = H - L.
- If the stop is touched, exit at the stop, or at the bar's open when it gaps through.
- Otherwise exit at 16:00 London at the market.
- No target. No trailing. No partials.

## Cost to log
Round turn per lot: commission $5 on Standard, plus the spread actually paid at each fill. Log the
spread you observe in pips for the entry fill and the exit fill separately, because a live record's
real cost is the thing a backtest cannot tell us. Break-even for reference: 3.89 pips USDJPY,
5.35 pips GBPJPY at a $5 round turn.

## Row to log, one per pair per day
date_london, pair, session_bars, range_high, range_low, range_pips, direction, entry_ts_utc,
entry_price, entry_spread_pips, stop_price, risk_pips, exit_ts_utc, exit_price,
exit_spread_pips, exit_reason (stop|clock), gross_R, cost_R, net_R, mfe_R, mae_R, notes.
Also log skipped sessions with the reason (no break, thin session, no data) so the record shows the
denominator, not only the trades.

## Conventions that must match the cable record exactly
1. Fill at the level or worse, never better.
2. Stop tested on the adverse extreme of the bar, exit on the favourable one.
3. No credit for a target reached after the position was already dead.
4. One trade per day per pair, no re-entry, no filter, no gate, no news rule.
5. Unfiltered: the validation number this record is checking was measured with no prior-range gate
   and no other condition. Adding one later makes the record incomparable.

## What the record is checking
Validation 2016-2025, net of cost, R per trade: USDJPY +0.1230 (n 2452, t 3.49), GBPJPY +0.0793
(n 2460, t 2.67), unfiltered. Both distributions are tail driven: the median trade is a loss and the
record rests on a minority of large clock-exit winners. A forward sample of a few weeks will not
settle significance; what it can show is whether the trade frequency, the fill quality and the cost
match, and whether the wins are still arriving in the same shape.
