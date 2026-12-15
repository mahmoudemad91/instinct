# Post-entry study: pipeline, provenance, how to re-run

Twelve files, no dependencies beyond Python 3, numpy, pandas, pyarrow and matplotlib.

## Inputs

1. `cell_usdjpy_trades_12dec-93b2c31e.csv`, 5,347 legs, sha256 as printed below. The register's own
   trade list: entry_ts and exit_ts in naive Europe/London wall clock, direction, entry, stop,
   risk, exit price, gross R, exit reason, year.
2. `usdjpy_ticks.parquet`, 8,393,156 one-minute bars, 2000-05-30 to 2025-03-21, columns
   ts/open/high/low/close/volume. HistData USDJPY M1 via the public mirror
   huggingface.co/datasets/elthariel/histdata_fx_1m (file usdjpy/ticks.parquet). Its `ts` column is
   labelled UTC and is NOT UTC: it is naive New York plus five hours.
3. `usdjpy_2025_slice_12dec-3ebba310.csv`, 289,743 bars, 2025-03-24 to 2025-12-31, column
   `timestamp_local_london`, naive Europe/London, 24-hour coverage. From the search loop.

## Hashes of the inputs used for the delivered numbers

    6ca48bbdac1eb938dcb8fe8476a529edd8501988fbf3c670065be650496f493f  cell_usdjpy_trades_12dec-93b2c31e.csv
    fceedb6f68b3825b4a0689d86f7937b63d2a9d85f5e49081688a1537b39b1ae8  usdjpy_ticks.parquet
    b002d370443668c4d5aae8051690301d5412163a76fc51b321386f7b0f4e5852  usdjpy_2025_slice_12dec-3ebba310.csv
    ac9d8c82892895499afb52929af82d51e2fabce26bba814adb9280c3aafc7497  frozen_usdjpy_orb_90_16_12dec-c6032f74.md

The frozen spec hash is the one the register carries, so the specification this study was built against
is the frozen one.

## The one thing to get right

The clock. For the HistData leg, the chain is: naive = stamp minus 5h, localise America/New_York,
convert Europe/London. Equivalently, shift the session window by (NY DST minus London DST) hours.
That is +1 in the March and late-October mismatch windows and -1 in years when London changes before
New York. Getting this wrong by one hour changes every range and every entry and the reconciliation
below will fail immediately, which is how to detect it. The 2025 slice needs no shift: it is already
London wall clock, which is why `panel2.shift_for()` returns 0 for slice days.

## Order of work

    python3 run.py        # builds the panel, walks every leg through both engines, writes per_trade.csv
    python3 analysis.py   # aggregates into stats.json (quantiles, CIs, per decade, per year)
    python3 report.py     # writes post_entry_behaviour_usdjpy_12dec.md from stats.json
    python3 fig.py        # writes post_entry_fig_12dec.png from stats.json and per_trade.csv

`run.py` is the only slow step, about six seconds. It asserts that the two engines agree to 1e-9 on
every field of every leg and prints the count of disagreements, which must be 0.

`cell.py` is a reimplementation of the frozen cell, used once, to prove the panel and the clock
against the register: it recomputes each session's range, entry, stop, exit and gross R. That check is
5,347 of 5,347 stop prices, 5,344 of 5,347 exit reasons, and every clock-exit price within 1e-5. If a
rebuilt panel fails it, the panel or the clock is wrong, not the study.

## Provenance of the numbers in the document

Every figure comes from `per_trade.csv`, which carries one row per leg with the excursions at each
horizon, the peak time and size, the first-passage flags per barrier, the +1R split bucket and the
censor flags. If a number in the document is ever questioned, it can be recomputed from that file
alone without the panel.
