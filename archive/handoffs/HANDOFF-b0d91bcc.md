# Harness handoff (rebuilt 2026-12-07)

Original Round 12 code is gone. This is an independent rebuild from the spec in
HANDOFF-272cf280.md, plus the pass-rate sim and the forward recorder.

## Data
`/downloads/data/hist/{PAIR}_{YEAR}.zip` - HistData ASCII M1, 2015-2024, GBPUSD + EURUSD.
Timestamps are EST fixed (UTC-5); prep adds 5h. `/downloads/data/m1_{PAIR}.npz` holds
t (int64 epoch s, UTC), o/h/l/c. Rebuild with `python3 prep_data.py GBPUSD EURUSD`.

## Run the rule
`python3 range_break.py` - asia_range_break_time on 2019-01-01..2024-07-01, both pairs.
Spec: range = high/low of 00:00-07:00 UTC, first break after 07:00 fills at the boundary
(or at the bar open if gapped), stop at the opposite side, exit at 16:00 Europe/London,
one trade per session, skip if risk < 25% of range width.
Rebuild result: GBPUSD gross +0.076R, EURUSD -0.001R on that window. The original reported
+0.211 / +0.179 and could not be reproduced: 8 variants (`variants.py`) and a +-3h clock
shift sweep (`shift_sweep.py`) all land at +0.01 to +0.09R on cable. Do not quote the
original numbers as reproduced.

## Pass rate
`python3 passrate.py` - builds the 2015-2024 net R sequence (`/downloads/data/trades_rebuild_2015_2024.csv`),
then a day-level bootstrap (a day is the unit, both pairs together) through 2 Step Standard:
phase 1 +8%, phase 2 +5%, daily loss 3% of the day-open balance, static max loss 10% of the
phase starting balance. `python3 param_sim.py` does the same on a parametric win/loss shape.
Results in `/downloads/data/passrate_results.csv`. `python3 streaks.py` prints the raw tails.

## Forward recorder
`python3 forward.py range` at 07:05 UTC, `python3 forward.py settle` after 16:00 London.
Yahoo 5m bars, paper only, log at `/downloads/harness/forward_log.csv`. Wakes: 07:05 UTC
one-shot on 7 Dec, cron 18:05 Cairo Mon-Fri, weekly scorecard Fri 18:35 Cairo.

## Ruled out / known
- Cost basis: GBPUSD 1.69bp round trip, EURUSD 1.28bp (original's).
- HistData M1 has holes; gross is capped at -1R so a data hole is not read as a gap loss.
- The 3% daily limit cannot survive two 1R stops on the same day at 1.5% risk (3.15%).
