# Pre-registration round 18: quad witching and quarterly index rebalancing at the close
Written 2026-12-06 before the test was run.

Mechanism: on the third Friday of March, June, September and December, index futures and options
expire and the S&P quarterly share rebalancing takes effect at the close. Index funds must trade in
the closing auction, which produces temporary price pressure into the close and a partial reversal
afterwards. The direction of the net pressure is not observable in advance, so the grid tests both
signs and the null is computed over the whole grid, which is the honest way to search a two-sided
effect.

Grid, fixed, six specs on US500, US30 and NAS100 equal weight:
  E1 last hour of the effective day (15:00-16:00 NY), long
  E2 last hour, short
  E3 last three hours (13:00-16:00 NY), long
  E4 last three hours, short
  E5 the next session close to close, long
  E6 the next session close to close, short
Effective day = the third Friday of Mar/Jun/Sep/Dec, or the prior trading day if that Friday is a
market holiday. About 47 events. One round trip per event per instrument, net of measured spread
plus 1 bp commission.

Prediction: if closing-auction pressure is real, one of the six clears the max-Sharpe null over the
six (95th percentile), and E1/E2 show pressure that E5/E6 partly undoes.
Falsifier: nothing clears the null, or no spec reaches |t| > 2. Then there is no exploitable effect
at our resolution, and the honest statement is that the effect may exist in the auction prints but
not in hourly index CFDs.

Note: E5/E6 hold overnight and therefore cross the 17:00 NY reset. E1-E4 do not.
