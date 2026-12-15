# Run plan: grid idx_daily_v1a on new index panels

Written 12 Dec 2026, before any new panel is in hand. Nothing in this plan is run until the panels land.

## Panels expected

US30, SPX500, GER40 and JP225 daily panels derived from the broker's M1 exports from 2019, in the same form as the NDX100 panel: date, open, high, low, close, first_bar_open, first_bar_time, m1_bars, spread_entry (and spread_first_bar if it exists), spread_label. Plus the meta json for each symbol so the point multiplier is documented rather than assumed, and the source file hashes and row counts.

## Filter, fixed before the run

- Minimum 200 M1 bars per trading day, the same threshold applied to NDX100, applied identically to every instrument. It exists to exclude days that are not minute data, not to select days that performed well, and it is not tuned per instrument.
- Rows below the threshold are dropped, not repaired, and the count dropped is reported per instrument with the dates it removed.
- No other row filter. No gap filling, no weekend exclusion beyond what the source contains, no smoothing.

## Warmup and inclusion

- 210 daily bars of warmup for every cell, the same as NDX100, so the SMA200 entry has history.
- An instrument is included only if it yields at least 250 evaluable days after warmup. An instrument that does not is logged as insufficient and no cell is run on it. The 262-day US30 and USTECH panels already fail this and are used only for the cross-check, not for the gate.

## Bar, recomputed rather than reused

The bar is recomputed from each instrument's own evaluation window, not copied from the NDX100 run:

- Bonferroni over the 40 registered cells at one-sided alpha 0.05, which is t 3.023.
- Programme bar: Sharpe 1.43 times the square root of the evaluation window in years.
- The binding bar is the larger of the two, reported per instrument with the window it came from.

For a 2019 to 2025 panel the window is about 5.9 years and the bar lands near 3.48, but it is computed, not assumed.

## Selection and the count

- NDX100 remains the primary instrument for selecting cells. The other indices are confirmation.
- No cell is nominated on a secondary's own strength, and no instrument is searched for the one where a cell works. If instruments were searched that way the count would rise to 40 times the number of instruments and the bar with it; we are not doing that, and if that changes it is a new grid with a new count.
- Nomination still requires all of: at least 80 trades on the primary, positive net mean R, t above the binding bar, and the identical parameters net positive after costs on at least one other index.

## Every cell also reports, as method

- Drift-adjusted net R and its own t, the drift term computed from the instrument's own mean daily return over its window.
- The rule-free benchmark on the same instrument: same stop construction, same exit, same costs, entry day and direction random, one draw per eligible day, seeds fixed and reported.
- The buy-and-hold comparison at 1 percent risk per trade, with the risk multiple the cell would need to match simply owning the instrument, and the drawdown that multiple implies.
- Pooled, measured-spread and imputed-spread periods separately, with the imputed share of trades.
- First half and second half, the trimmed mean with the best and worst five trades removed, and the share of net R from the single best trade.
- Cost sensitivity at the measured spread, at three times the spread and at ten times the spread.

## Commands

    python3 prep_panel.py --panel <file> --out panel/<SYM>.parquet --point <from meta> --min-bars 200
    python3 engine_v3.py --instrument <SYM> --panel panel/<SYM>.parquet --out results --warmup 210 --bar <computed>
    python3 report.py --dir results --primary NDX100 --bar <computed>

## Not to be done

No cell re-run on NDX100. No parameter changed. No cell added. If a defect is found in this plan after a run, it is recorded as a new grid with its own count and the earlier results stay in the ledger unchanged.
