# Excursion files

Built 13 December 2026. Two cells: the Nasdaq New York range cell (NSXUSD A3, trailed) and the
28-combination FX relative-value cross. Gold and the two FX range cells are not in this build.

## Files

| file | rows | trades | contents |
|---|---|---|---|
| NSXUSD_A3_excursion.csv | 18,992 | 2,374 | eight horizon rows per trade |
| NSXUSD_A3_final.csv | 2,374 | 2,374 | outcome as actually traded, net of cost |
| RV_FX_28_excursion.csv | 43,144 | 5,393 | eight horizon rows per trade |
| RV_FX_28_final.csv | 5,393 | 5,393 | outcome as actually traded, net of cost |

Columns are exactly as specified:

`cell, trade_id, entry_ts_utc, direction, risk_distance_price, horizon, mfe_R_in_bucket, mae_R_in_bucket, close_R_in_bucket, still_open_at_horizon`

and the second file `cell, trade_id, final_R`.

## How each field is made

**Trades.** Each cell's own rule is re-run from the minute archives, not re-derived from the daily
trade files. NSXUSD A3 uses the same code path as engine5 (New York range 13:00-14:29 London, break
in 14:30-20:59, entry at the worse of the breakout level and the bar open, 1.0 trailing stop behind
the running extreme, 5-session cap). The RV cross uses rv4.py's next-open rule verbatim (60-day
rolling beta, entry at the next day's open of the spread, stop 1R, target the fitted mean, 10-day
cap, resolved on daily closes).

Both reproductions were checked against the trade file the pass-rate work used: NSXUSD 2,374 of
2,374 rows matched with a maximum gross_R difference of 3.6e-15, and the RV cross 5,393 of 5,393
with 4.4e-16. So a trade_id here is the same trade as in the book.

**entry_ts_utc.** The first one-minute bar of the entry day, converted to UTC. The NSXUSD file was first issued with this column carrying London wall clock instead of UTC, because the conversion was added to the script after the file had been generated. It was regenerated at 15:20 on 13 December; every other column was unaffected because the excursions are computed from bar positions, not from the timestamps. The panel is keyed in
Europe/London, so the day boundary is London midnight. For NSXUSD the entry bar is the breakout bar,
not the day's first bar.

**direction.** `long` or `short` the traded object. For the RV cell the object is the two-leg spread.

**risk_distance_price.** One R in price units. NSXUSD: index points, median 30.6 (37.1 bp).
RV cross: the traded object has no single price, so this is the leg-A price move that equals one R
with leg B unchanged, i.e. `P_A x R` where R is the residual standard deviation in log units. Median
0.0111 in leg-A price. The R-normalised columns are the ones to use; this column is a scale check.

**horizon.** `15m`, `30m`, `1h`, `2h`, `4h` are the next 15/30/60/120/240 one-minute bars from the
entry bar inclusive. `1 session`, `2 sessions`, `5 sessions` run to the last bar of the k-th trading
day in the panel (k = 0, 1, 4 counting the entry day as 0). Sessions are panel days, so a "session"
for the RV cell is a London calendar day, not a named market session.

**mfe / mae / close in R.** Measured on the path of the traded object from the entry bar to the
bucket end, expressed in R with the sign of the trade, so mfe is positive and mae is negative.

The two cells use a different price path, and the difference is deliberate:

- NSXUSD is a single instrument, so each bar contributes its true high and low. mfe is the best the
  high gave a long, mae the worst the low gave.
- The RV cross is a synthetic two-leg object. Its path is the spread at each one-minute close. A
  two-leg envelope built from one leg's high against the other's low at the same minute is not a
  price anyone could have traded, and it widens with beta, so it is not used. Stops and targets on
  this cell should be evaluated on the close path, which is the same convention the minute-data
  re-measurement of the family used.

**still_open_at_horizon.** 1 if the trade's actual exit index falls after the bucket end, 0 if it
had already closed inside the bucket. With this and the bucket order, the first-touch question
(favourable side or adverse side first) can be settled for any rule that only looks at the path.

**final_R.** The outcome as the book actually traded it, net of commission, spread and swap where
the cell's trade file carries them. For NSXUSD that is the audit pack's net_R. For the RV cross it
is rv_cross.csv's net_R, which resolves stops and targets on **daily closes**; see the warning below.

## What these files cannot tell you

**The RV cross's final_R is the daily-bar number, and that number is the one the family's own
minute check contradicted.** The 28-combination cross has only ever been measured on daily bars,
where it shows +0.1697R over 5,393 trades. The four combinations that were re-measured on minute
data with the fill resolved on one-minute closes came out at -0.0036R over 885 trades. Those four
are a subset of these 28. The excursion file is still the right input for exit work, and its path
is measured at one-minute resolution, but a rule scored against `final_R` here is being scored
against a fill convention that has failed once on a quarter of this cell.

The honest next measurement is to re-run the 28 combinations with stops and targets resolved on the
one-minute path that this file already contains. That has not been done.

**The floating-drawdown rule is still untested.** Nothing here stores the account-level adverse
excursion the verified engine needs.

**A horizon is truncated only at the end of the panel.** The last few trades in each cell have
buckets cut short by the data end, which is why the 5-session `still_open` rate is not zero.
