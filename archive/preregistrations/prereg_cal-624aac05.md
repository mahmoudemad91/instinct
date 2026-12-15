# Pre-registration: published calendar and intraday anomalies, round 13
Written before any of these tests were run. 2026-12-06.

Data: Dukascopy H1 mid, 7 instruments, complete UTC grid, 2015-01-01..2026-12-04.
US session tests use NY local time: first hour = 10:00 NY price / previous 16:00 NY price,
last hour = 16:00 NY / 15:00 NY. Trading days = weekdays with a non-zero session range.
Cost everywhere: median measured spread for the instrument plus 1 bp round-turn commission,
charged once per round trip. Discovery = first 60% of the sample, holdout = last 40%.
Null everywhere: 2000-draw permutation of day selection, weekday-matched (same count of
each weekday as the tested set), on the same return series.

## T1 Intraday momentum (Gao, Han, Li & Zhou 2018, JFE, "Market intraday momentum")
https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301351
Rule: sign of the first-hour return, hold the last hour, same direction. US500, US30, NAS100,
equal weight. Variant: only days where |first hour| exceeds its trailing 20-day median.
Prediction: pooled net > 0, t >= 2.0, stronger on the high-|first hour| subset.
Falsifier: pooled net t < 2.0, or negative in either half, or weekday-matched p > 0.05.
Published result: S&P 500 ETF 1993-2013, timing Sharpe 1.08 pre-cost, 6.67%/yr at 6.19% vol.
Our sample is entirely post-publication, so this is a survival test, not a replication.

## T2 Turn of the month (Ariel 1987; Lakonishok & Smidt 1988)
Rule: long the last trading day of the month plus the first three trading days of the next.
US500, US30, NAS100, equal weight, close to close.
Prediction: net > 0, t >= 2.0. Falsifier: t < 2.0, or either half negative, or p > 0.05.
Post-publication evidence is mixed: a 2006 study finds TOM still present while the weekend,
holiday and January effects disappeared after publication.

## T3 Pre-holiday (Ariel 1990, Journal of Finance)
https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.1990.tb03731.x
Rule: long the trading day before a US market holiday. Holidays derived from the data itself:
weekdays with a zero session range. US500, US30, NAS100.
Prediction: positive excess return. n is about 95 days per instrument, so require t >= 2.5
for any claim. Falsifier: t < 2.5 or either half negative or p > 0.05.

## T4 Week after monthly options expiry (control test)
Rule: short the five trading days starting the Monday after the third Friday.
Prediction: near zero. Published tabulation 1990-2026 finds OPEX week indistinguishable from
an ordinary week and the following week only slightly weaker, decade-dependent.
This is a control: a large result here means a data problem, not a discovery.
Falsifier of the control: |t| > 3.

## What none of these can fix
Every one of T2, T3, T4 holds overnight and therefore crosses the 17:00 NY platform reset.
Only T1 is flat at the reset. Reported as such.
