# HANDOFF - research harness state

Written 2026-12-07 02:28 EET. Everything below is on disk and needs no conversation context.

## Run a rule

```
cd /downloads/harness
python3 harness.py list                        # rules, sets, log size
python3 harness.py run --rule supertrend --set fx_m5              # logs by default
python3 harness.py run --rule donchian --set all --params prior=20 --null-draws 200
python3 harness.py log                         # M, cells per rule/set, last 5
python3 session_study.py --group tokyo --draws 100    # clock-window families
```

Sets: `fx_m5` (5 pairs), `jpy_m5` (10 pairs: USDJPY CADJPY CHFJPY NZDJPY AUDUSD AUDCAD
AUDNZD NZDCAD EURUSD GBPUSD), `indices_m5`, `indices_m1`, `nas_m15`, `all`.
`session_study.py` slices `jpy_m5` to 2019-01-01..2024-07-01 (SPAN / SPAN_END at the top).

Output: stdout table + CSV in `out/`. Log: `rules_log.jsonl`, append-only JSONL, one row
per cell. `M_after` on each row is the running cell count at the time of that test.

## Current M

**567 cells** in the log as of 02:27 EET.

Of those, 402 are seeded from the round-12 hand tests (s.d. 256, stagnation 80, quarter
levels 20, Ripster 15, triple MACD 12, Supertrend 12, ICI 6), 5 are the harness validation
cells, and 160 are this session study (Tokyo fix 120, Asian range break 40).

**One seeded record is an estimate, not a count:** `rule='prior_rounds_1_11'`, one row
standing for ~300 cells from rounds 1-11 whose CSVs do not exist. It is a floor. The honest
M is 567 plus the real pre-round-12 count. To change it, edit that single line in
`rules_log.jsonl`; nothing else needs recomputing.

Required |t| at 5% = sqrt(2 ln M) = 3.56 at M=567.

## Rules registered

`supertrend`, `triple_macd`, `donchian`, `ema_cross` (rules.py)
`tokyo_fix`, `asia_range_break`, `asia_range_break_time`, `asia_range_fade` (rules_session.py)

Add one: write `f(B, **params) -> list[dict]` in rules.py, register it in `RULES`.
Each trade dict: `i` (entry bar, filled at `o[i]`), `d` (+1/-1), and either
`R` + `exit_i` (rule exit, filled at `o[exit_i]`) or `stop` (fixed target at 1R/2R).
No look-ahead: everything at bar i uses bars <= i.

## Validation reference numbers

`python3 harness.py run --rule supertrend --set fx_m5 --no-log` must reproduce:

| pair | n | gross R | net R | t |
| --- | --- | --- | --- | --- |
| EURUSD | 16,618 | -0.074 | -0.249 | -20.3 |
| GBPUSD | 16,548 | -0.080 | -0.269 | -21.6 |
| USDJPY | 16,327 | -0.044 | -0.204 | -14.8 |
| GBPJPY | 15,520 | -0.088 | -0.268 | -22.1 |

If it does not match, the build is broken. The first build was wrong by half the trades
because an overlap guard (`if i<=last: continue`) dropped every trade re-entering on the
previous exit bar.

## Known limitation of the significance test

`p_adj = p_raw x M`. With M=567 a cell needs `p_raw < 8.8e-5`, which needs at least
**11,340 null draws** to resolve. At 100 draws the smallest achievable `p_raw` is 0.0099,
so `p_adj` cannot fall below 1.0 and no cell can pass however good it is. Before quoting a
survivor, run that cell with `--null-draws 12000`, or report `p_adj` as "unresolvable at
this M" instead of a pass.

## Ruled out (do not re-test)

- Intraday trend indicators: Supertrend, triple MACD, Ripster EMA cloud, ICI, stagnation
  exit. All at or below their own random-entry null. Net deeply negative.
- Entry-pattern families on M5/M1 breakout: gross -0.10 to +0.12R against 0.15-0.22R cost.
- Tokyo fix windows (30/60/120 min, both sides, both signs, 10 pairs, 2019-2024): best
  gross +0.16R against 0.18-0.34R cost. Net negative in 118 of 120 cells.
- Asian range break (00-07 and 00-06 UTC, London entry, 1R/2R): mean gross +0.026R against
  0.087R cost.
- Scalping at 2.6bp on NAS100: the ORB dies at 2 index points of cost; ours is 7.

## Unfinished

`asia_range_break_time` and `asia_range_fade` (2 range ends each) are implemented and
registered but **not yet run** - both timed out on the first attempt. Run:

```
python3 session_study.py --group range --draws 100    # ~2 min per spec, split it
```

They are rule-exit rules, so they use the fast null path.
