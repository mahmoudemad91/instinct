# The frozen book's trade list

Two files, one row per pair-day, from the frozen Strategy A construction on GBPUSD and GBPJPY.

- `frozen_book_trades_2015_2024.csv` 5,159 rows, full intraday record.
- `frozen_book_trades_2005_2014.csv` 5,216 rows, daily-bar R only, no intraday record exists.

Together 10,375 pair-days over 2005-2024, of which **3,596 pass the filter** (34.7%), trading on
2,502 distinct days. There are **no 2025 rows**: the trade-level record ends 2024-12-31.

## The filter, exactly as implemented

Per pair, from daily bars 00:00-24:00 UTC:

    TR(t)     = max(H(t)-L(t), |H(t)-C(t-1)|, |L(t)-C(t-1)|)
    ATR20(t)  = simple mean of TR over the 20 bars ending at t   (no Wilder smoothing)
    R(t)      = (H(t)-L(t)) / ATR20(t)

For a trade on day D, `prior_R` is R of the **last bar with date < D**, so it is known at the
close before the trade. Eligibility is `prior_R > 0.9074`, the 60th percentile of the pooled
2005-2014 distribution of R across both pairs (q60 = 0.9075). The threshold was fitted on
2005-2014, so it overlaps the 2005-2014 trades; 2015-2024 is out of sample for the threshold.

## Columns

`date`, `pair`, `direction` (long/short), `entry_time`, `entry_price`, `stop_price`,
`risk_per_unit` (|entry - stop|, so 1R in price terms), `exit_time`, `exit_price`, `reason`
(stop, clock, or gap_end), `cost_bp` (constant per pair: GBPUSD 0.58, GBPJPY 0.89), `gross_R`, `cost_R`,
`net_R`, `prior_R`, `prior_atr`, `bucket`, `filtered` (1 = prior_R > 0.9074).

## Caveats

1. `exit_price` is reconstructed as `entry + sign * gross_R * risk_per_unit`. For 2,739 of the
   2,770 stop exits it equals the stop price exactly. The other 31 are gap fills worse than the
   stop, the worst -3.269R, because gross_R comes from the minute panel.
2. 2005-2014 rows carry no direction, time, price or stop: that half of the book is a daily-bar
   reconstruction (entry at the range extreme, stop at the opposite extreme, exit at 16:00 London),
   not an intraday replay. A row-by-row diff on those years can only compare date, pair and R.
3. Cost is a constant per pair in basis points, not measured spread. GBPUSD 0.58, GBPJPY 0.89.
4. R is normalised by the opening-range width, so 1R differs in price terms trade by trade.
