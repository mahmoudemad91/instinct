# Amendment 1, 12 Dec 2026, before any run

Decision taken by main: register `idx_daily_v1a`, do not run `idx_daily_v1`.

Reason: at one position at a time over 1554 evaluation days, a 20-day time exit caps a cell at 74 trades, below the 80-trade count floor. Those 20 cells could not nominate whatever they showed, yet they would still count toward the multiplicity adjustment. v1a moves the time exits to 5 and 10 days, keeps the same 40 cells and the same bar, and leaves every cell able to reach the floor.

Registered grid: `grid_v1a_canonical.json`
sha256 `8c966e899bc4eb90f4385447e9bb2045f4e3d2808255bd0541dbc8e91a55bf9d`

`idx_daily_v1` (sha256 `a595cecc9ea0fd1ec5eef34dd90ddfc6c98669998ff5cc62f00cdbfc5086c80e`) is withdrawn unrun and stays on record as withdrawn. No cell from v1 is ever run.

The decision was made on trade capacity, before any result existed, which is the only kind of design change allowed at this stage. Nothing in v1a changes the entries, the stop multiples, the direction modes, the execution rules, the cost rules or the bar.

## Data substitution, also before any run

The M1 files are too large to transfer, so the grid runs on a daily panel derived from the M1 source: one row per trading day with the daily OHLC, the first-minute open carried alongside as the entry price, and the measured spread at that first minute.

This changes one thing in the execution rules and it is recorded here rather than quietly absorbed. The stop was to be checked intrabar on M1; on a daily panel it is checked against the day's low and high. With no profit target in any cell the two are equivalent except for intrabar ordering that cannot be observed on daily bars, so the substitution does not change which trades exit at the stop, only the claim of resolution. Every result is therefore a daily-resolution result and no result may be described as tick or minute accurate.

## Reporting additions required by main

Every cell reports the sample split three ways: pooled, the measured-spread period from 2023-07-17, and the imputed period before it, with the share of trades sitting on imputed cost stated next to the pooled number. A cell that only works where the cost was assumed is visible as such and is not a candidate.
