# Pre-registration round 17: post-earnings announcement drift with real earnings dates
Written 2026-12-06 before the test was run. Supersedes the proxy in round 16, which tested
"largest quarterly move continues" and failed; this one uses actual release dates.

Events: SEC EDGAR 8-K filings carrying item 2.02 (Results of Operations and Financial Condition),
fetched from data.sec.gov/submissions for all 38 panel stocks, 1,024 filings. Filings within 10
trading days of an earlier one are dropped as duplicates or amendments.

Surprise measure, fixed: the 3-trading-day return from the close of the trading day before the
filing date to the close of the trading day after it. Three days so that the measure does not
depend on whether the release hit before the open or after the close.
Entry: close of the trading day after the filing date, so the reaction is already in the price.
Direction: long if the 3-day return is positive, short if negative.
Hold: 20, 40 or 60 trading days. Portfolio is the average of active positions across the 38 names.
Variant: quintile long-short, long the top 20% of surprises and short the bottom 20%.
Cost: measured median spread on entry and exit.
Discovery first 60% of the sample, holdout last 40%; max-Sharpe block-bootstrap null over the grid.

Prediction: positive net Sharpe, and the quintile version stronger than the sign version, which is
what the literature reports.
Falsifier: net Sharpe below the null over the grid, or below 0.3 in either half, or the quintile
version not beating the sign version.
