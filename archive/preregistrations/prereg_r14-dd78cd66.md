# Pre-registration round 14: month-end dollar rebalancing, 52-week-high momentum, quarter-end
Written 2026-12-06 before any test in this file was run.

## U1 Month-end dollar rebalancing flow (Melvin & Prins 2015, J. Empirical Finance;
##    popularised and re-tested by Fx2Owl, 17 Nov 2026, https://fx2owl.com/research/month-end-rebalancing)
Mechanism: currency-hedged equity funds must top up their USD hedge at month-end. If US equities
rose over the month they sell dollars into the London 16:00 fix; if they fell they buy dollars.
Signal, fixed: return of the NASDAQ Composite from the close of the last business day of the
previous month to the US close on the business day before the current month's last business day.
Direction: NASDAQ up -> short USD; NASDAQ down -> long USD.
Instrument: equal-weight USD index over 7 majors (eurusd, gbpusd, usdjpy, usdchf, audusd,
usdcad, nzdusd), sign-adjusted so +1 means long USD.
Window A (primary, and the only one flat at the 17:00 NY reset): 07:00 London to the 16:00 London
fix, on the last business day of the month.
Window B (secondary): 21:00 UTC the previous evening to the 16:00 London fix.
Prediction: positive and significant in 2015-2020, near zero from 2021 on.
Falsifier: if 2015-2020 also shows |t| < 1.5 net, the flow was never present in our data and the
claim fails outright. If 2015-2020 works and 2021-2026 does not, the honest report is a decayed
flow, not a tradable edge.

## U2 52-week-high momentum (George & Hwang 2004, Journal of Finance)
Mechanism: anchoring. Traders under-react when price nears its 52-week high.
Rule: PTH = close / rolling 252-day maximum close (shifted one day). Rank the 38 US large-cap
CFDs monthly, long the top 8 equally weighted, hold 21 or 63 days, long-only and long-short.
Prediction: positive gross, better than the 63-day momentum cell already tested (0.234 net Sharpe).
Falsifier: net Sharpe below the max-Sharpe null over this grid, or below 0.3 in either half, or
not better than the 63-day momentum benchmark.
Note: 38 mega caps chosen in 2026, so survivorship-biased.

## U3 Quarter-end index effect (Ben-David, Franzoni, Landier & Moussawi 2013, JF)
Mechanism: window dressing by institutional holders lifts owned stocks on the last day of the
quarter, with a reversal the next day. Needs fund holdings, which we do not have.
Proxy: long the three US indices on the last trading day of each quarter, flat otherwise.
Prediction: near zero at index level.
Falsifier of the control: |t| > 3.
