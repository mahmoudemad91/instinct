# Pre-registration round 16: post-earnings-drift proxy on the 38-stock panel
Written 2026-12-06 before the test was run.

Mechanism: post-earnings announcement drift (Ball & Brown 1968; Bernard & Thomas 1989). Prices
under-react to a surprise and keep drifting in its direction for weeks. It is the highest-event-count
documented anomaly available to us: roughly four events per stock per year.

We do not have earnings dates, so the event is a fixed proxy: for each stock and each calendar
quarter, the single day with the largest absolute daily return is the surprise day. For a mega cap
that is the earnings reaction day in the large majority of quarters, but the rule is mechanical and
will sometimes pick a non-earnings day, which dilutes the test rather than biasing it.

Rule, fixed: enter at the close of the surprise day in the direction of that day's return, hold
5, 10, 20 or 40 trading days, equal weight per stock, portfolio is the average of active positions
across the 38 names. Net of the measured spread on each entry and exit. Discovery first 60%,
holdout last 40%.
Prediction: positive net Sharpe, in the direction the paper reports.
Falsifier: net Sharpe below the max-Sharpe null over this four-spec grid, or below 0.3 in either
half. Known caveat: the universe is today's large caps, chosen in 2026.
