# Pre-registration round 20: MAX effect and same-month seasonality on the 38-stock panel
Written 2026-12-06 before the test was run.

## X1 MAX effect (Bali, Cakici & Whitelaw 2011, JFE)
Mechanism: investors with lottery preferences overpay for stocks with recent extreme daily returns,
so high-MAX stocks underperform. Monthly rebalance, so turnover is low.
Rule: MAX = the largest daily return over the trailing 21 trading days, shifted one day. Each month
long the 8 lowest-MAX stocks, short the 8 highest, equal weight, hold 21 trading days. Long-only
variant included for completeness.
Prediction: positive net Sharpe, driven by the short leg.
Falsifier: net Sharpe below the max-Sharpe null over the grid, or below 0.3 in either half.

## X2 Same-month seasonality (Heston & Sadka 2008, JFE)
Mechanism: returns in a given calendar month repeat across years because of recurring cash-flow and
reporting cycles.
Rule: at each month-end, score each stock by its mean return in that same calendar month over prior
years, requiring at least three prior observations. Long the 8 highest, short the 8 lowest, hold 21
trading days. Expanding window only, no lookahead.
Prediction: positive net Sharpe.
Falsifier: same as X1.

Both use the measured spread, the same cost convention as every other stock grid here (turnover
times the median spread, which is deliberately twice the true round-trip cost), and a max-Sharpe
block-bootstrap null over the whole four-spec grid. Neither is flat at the 17:00 NY reset.
