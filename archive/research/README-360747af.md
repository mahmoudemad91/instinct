# Research harness

One rule in, every instrument we hold out, one row per cell with cost, a random-entry
null and a multiple-testing correction. Every cell tested is appended to a durable log,
so the correction always knows how many tests have already been run.

## Run it

```
cd /downloads/harness

python3 harness.py list                       # rules, instrument sets, current log size
python3 harness.py run --rule supertrend --set fx_m5            # logs by default
python3 harness.py run --rule donchian --set all --null-draws 200 --params prior=20
python3 harness.py run --rule ema_cross --set indices_m1 --no-log   # exploratory, not logged
python3 harness.py log                        # log size, cells per rule/set, last 5 cells
```

`--rule` and `--set` are required for a run. `--targets 1,2` sets the R multiples
(default `1,2`). `--null-draws` sets random-entry draws (default 100). `--params k=v,k=v`
passes rule parameters. `--no-log` skips the durable log; use it only for throwaway checks,
because an unlogged test is a test whose multiple-comparison cost is invisible later.

Output: a table on stdout plus a CSV in `/downloads/harness/out/<rule>_<set>_<stamp>.csv`.

## Per-cell output

| column | meaning |
| --- | --- |
| `instrument`, `target` | the cell. `target` is `rule exit` for trailing/rule exits, or `1R` / `2R` |
| `n` | trades |
| `gross_R` | expectancy in R before cost |
| `cost_R` | round-trip cost expressed in R for that cell's median stop distance |
| `net_R` | expectancy in R after cost. This is the number that matters |
| `win`, `hold_bars` | win rate %, average bars held |
| `t`, `h1`, `h2` | t-stat and net R on each half of the sample |
| `per_year` | trades per year |
| `ann_pct` | annualised return at 1% risk per trade: `net_R x trades/year x 1%`, linear, not compounded |
| `null_R`, `p_raw` | mean net R of the random-entry null and the one-sided p-value against it |
| `p_adj` | `p_raw x M`, M = cells in the log after this run |
| `streak` | longest run of consecutive losses, for drawdown sizing |

The run also prints the |t| a cell must beat to be credible at 5% given M:
`sqrt(2 ln M)`.

A cell only counts as a candidate when `p_adj <= 0.05` **and** `net_R > 0` **and**
`gross_R > 0`. The verdict line applies exactly that test.

## Instrument sets

| set | instruments | bars | cost |
| --- | --- | --- | --- |
| `fx_m5` | EURUSD, GBPUSD, USDJPY, GBPJPY, AUDUSD | M5 bid, 2019-01-01 to 2026-12-06 | median H1 spread + 1bp |
| `indices_m5` | NAS100, US30 | M5 | 2.60bp / 1.94bp of notional |
| `indices_m1` | USTECHCash, US30Cash | M1, RTH 09:30-16:00 ET | per-bar spread x 0.1 |
| `nas_m15` | NAS100 | M15 | as `indices_m5` |
| `all` | all of the above | | |

NAS100 at 2.60bp is 7.02 index points at the last close of 26,998.6.

Costs are round-trip and charged once per trade in `cost_R`, computed against that
cell's median stop distance, so a tighter stop pays more in R. Cost share rises as the
target falls, which is why every 1R cell is worse than its 2R twin.

Bars are cached in `/tmp/hcache`; the first load of a set pays the parse, later runs are
seconds. The whole `all` set is 18 cells in about 9 seconds with 20 null draws.

## The log

`/downloads/harness/rules_log.jsonl`, one JSON object per cell, append-only. Fields:
`ts`, `rule`, `set`, `instrument`, `target`, `params`, `n`, `gross_R`, `cost_R`, `net_R`,
`win`, `t`, `h1`, `h2`, `null_R`, `p_raw`, `M_after`.

Seeded before first use with 402 records covering tests already run by hand:
`s.d.` zone touch 256, stagnation exit 80, quarter levels 20, Ripster 15, triple MACD 12,
Supertrend 12, ICI 6, plus one aggregate record standing for the 300 cells estimated
from rounds 1-11. The aggregate is a deliberate underestimate; the honest M is at least
the count shown and probably higher.

## Adding a rule

Add a function to `rules.py` and register it in `RULES`. It receives `(b, params)` where
`b` is the bar dict (`o h l c v ts spread_px`, plus instrument metadata) and returns a
list of trade dicts:

```python
{'i': entry_bar_index,     # fill happens at o[i]
 'd': +1 or -1,            # direction
 'R': stop_distance,       # price units; used for R and for rule exits
 'stop': stop_price,       # optional, for fixed-target rules
 'exit_i': exit_bar_index} # optional, for rules with their own exit
```

Either `R` (rule exit: trail, indicator flip, stagnation) or `stop` (fixed target at
`target`R) per trade. `i` must be the bar where the signal is actionable; the fill is
that bar's open.

## Validation

Supertrend on M5 FX, 2019-2026, must reproduce the hand-built result from
`/tmp/sd/supertrend.py`. It does:

| pair | n | gross R | net R | t | reference |
| --- | --- | --- | --- | --- | --- |
| EURUSD | 16,618 | -0.074 | -0.249 | -20.3 | -0.074 / -0.249 / -20.3 |
| GBPUSD | 16,548 | -0.080 | -0.269 | -21.6 | -0.080 / -0.269 / -21.6 |
| USDJPY | 16,327 | -0.044 | -0.204 | -14.8 | -0.044 / -0.204 / -14.8 |
| GBPJPY | 15,520 | -0.088 | -0.268 | -22.1 | -0.088 / -0.268 / -22.1 |
| AUDUSD | 16,730 | -0.083 | -0.285 | -24.7 | not in the original run |

The first build reported n around 8,300 per pair. Cause: a `if i <= last: continue`
guard that dropped every trade re-entering on the previous exit bar, so roughly half of
all signals vanished. Changed to `i < last`; trade counts and every statistic then match
the reference exactly.

## Files

- `bars.py` - instrument registry and loaders
- `rules.py` - rule functions and `RULES` registry
- `harness.py` - CLI: `run`, `list`, `log`
- `seed_log.py` - one-off: seeds the log with the round-12 hand tests
- `out/` - per-run CSVs
- `rules_log.jsonl` - the durable log
