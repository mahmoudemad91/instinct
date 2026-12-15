# Pre-registration round 15
Written 2026-12-06 before any test in this file was run.

## V1 Intraday reversal of the overnight move (Lou, Polk & Skouras 2019, JFE, "A tug of war")
Mechanism: the overnight return and the following intraday return are negatively related because
overnight and intraday clienteles differ; the intraday session absorbs and partly reverses the
overnight move. It is the one documented reversal that is flat at the 17:00 NY reset.
Rule, fixed: gap = 10:00 NY price / previous 16:00 NY price. Position = -sign(gap), opened 10:00 NY
and closed 16:00 NY, same day. US500, US30, NAS100, equal weight. One round trip per day.
Prediction: positive gross, t >= 2.0.
Falsifier: gross t < 2.0, or negative in either half, or weekday-matched pairing-shuffle p > 0.05.
Note: round 13's T1 tested only the last hour (15:00-16:00) against the first hour and found a flat
zero gross. The full 10:00-16:00 session against the overnight gap is a different, uninspected cell.

## V2 Betting against beta, crude version (Frazzini & Pedersen 2014)
Mechanism: leverage-constrained investors overpay for high-beta assets, so low-beta assets earn
higher risk-adjusted returns.
Rule: beta of each of the 38 stocks to the equal-weight panel over a trailing 252 days, shifted one
day. Monthly rebalance, long the 8 lowest-beta, short the 8 highest-beta, equal weight, hold 21 days.
Prediction: positive gross Sharpe.
Falsifier: net Sharpe below the max-Sharpe null over this grid, or below 0.3 in either half.
Caveat stated up front: the true BAB levers each leg to a beta of one and uses a financing rate; we
have neither a risk-free rate nor short financing, so this tests only the beta-sorted spread.
