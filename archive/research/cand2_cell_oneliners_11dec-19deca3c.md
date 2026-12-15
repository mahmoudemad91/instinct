# Candidate 2: one line per cell, why each died

Validation block 2012-2015, frozen pre-registration sha256 db667f101dac7c85df1bd0ccc76c8fff93565ee2d86a7556e51fa2a8caac2fe7.
Every cell also fails the programme bar of t 4.3; the 2.64 below is the best-of-12 bar for this experiment.

1. EURUSD vwap 2R: validation net +0.0116R, t 0.29, +0.35R per 60 days. Died on negative after the top 1% cut, drawdown -43.4R against the 20R ceiling, t 0.29 against 2.64, 29.8 trades per 60 days against 50.
2. EURUSD vwap 3R: validation net +0.0221R, t 0.50, +0.66R per 60 days. Died on negative after the top 1% cut, drawdown -41.6R against the 20R ceiling, t 0.50 against 2.64, 29.8 trades per 60 days against 50.
3. EURUSD ema20 2R: validation net -0.0166R, t -0.39, -0.40R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -47.5R against the 20R ceiling, t -0.39 against 2.64, 23.9 trades per 60 days against 50.
4. EURUSD ema20 3R: validation net -0.0111R, t -0.24, -0.26R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -42.9R against the 20R ceiling, t -0.24 against 2.64, 23.7 trades per 60 days against 50.
5. GBPUSD vwap 2R: validation net +0.0416R, t 1.07, +1.28R per 60 days. Died on drawdown -24.8R against the 20R ceiling, t 1.07 against 2.64, 30.7 trades per 60 days against 50.
6. GBPUSD vwap 3R: validation net +0.0549R, t 1.27, +1.67R per 60 days. Died on drawdown -28.5R against the 20R ceiling, t 1.27 against 2.64, 30.5 trades per 60 days against 50.
7. GBPUSD ema20 2R: validation net -0.0532R, t -1.31, -1.37R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -50.0R against the 20R ceiling, t -1.31 against 2.64, 25.7 trades per 60 days against 50.
8. GBPUSD ema20 3R: validation net -0.0559R, t -1.28, -1.43R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -55.1R against the 20R ceiling, t -1.28 against 2.64, 25.6 trades per 60 days against 50.
9. XAUUSD vwap 2R: validation net -0.0234R, t -0.57, -0.70R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -50.6R against the 20R ceiling, t -0.57 against 2.64, 30.1 trades per 60 days against 50.
10. XAUUSD vwap 3R: validation net +0.0151R, t 0.32, +0.45R per 60 days. Died on negative after the top 1% cut, drawdown -42.1R against the 20R ceiling, t 0.32 against 2.64, 29.9 trades per 60 days against 50.
11. XAUUSD ema20 2R: validation net -0.0558R, t -1.26, -1.34R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -45.6R against the 20R ceiling, t -1.26 against 2.64, 24.1 trades per 60 days against 50.
12. XAUUSD ema20 3R: validation net -0.0184R, t -0.36, -0.44R per 60 days. Died on expectancy not positive, negative after the top 1% cut, drawdown -40.7R against the 20R ceiling, t -0.36 against 2.64, 24.1 trades per 60 days against 50.

## The T778 correction, plainly

In the first pass, the gold development trade rate was divided by the full 2005-2011 block, 2,556 days, instead of
gold's own coverage from 2009-03-15, which is 1,021 days. The gold development rate was therefore understated by
2.5 times. Corrected, the four gold development cells run at 24.0 to 30.1 trades per 60 days instead of 9.6 to 12.0.
No verdict changes: every gold cell fails on drawdown and on t, and neither figure depends on the rate. The
validation block was never affected because gold covers all of it.
