# The 2025 filter: what `prior_R` is, what I can and cannot reproduce, and what to use instead

Written 8 December 2026, 23:10, in answer to the request for the 144-row 2025 block and the exact
`prior_R` construction.

## Short version

Do not rebuild `prior_R`. Take the 514-key universe in `2025_universe_514_prior_R.csv`, simulate all
514 session-day/pair rows on the corrected clock, and apply `keep == 1`. That reproduces the same 144
trades as the published 2025 line without reconstructing the filter at all.

I cannot hand over a construction that reproduces the stored column exactly, and I am not going to
hand over one that silently changes which trades are selected. Details below.

## What the published 2025 line is

`orb_trades_2025_gapfix.csv` filtered to `prior_R > 0.9074`:

- 144 rows, 70 GBPUSD and 74 GBPJPY, over 259 session days in 2025
- 70 clock exits and 74 stop exits
- gross +46.7196R, cost 6.1914R, **net +40.5282R**, mean 0.2814R
- the unfiltered 514-row block is +10.4385R net, so the filter is worth +30.09R on the year

The filter threshold 0.9074 is the top-40% cut used throughout the book.

## What `prior_R` is

`mk2025.py` is the script that built a 2025 `prior_R` from the raw archives. Its procedure, exactly:

1. Source: `/downloads/data/hist/{PAIR}_{YEAR}.zip`, member `DAT_ASCII_*_M1_*.csv`, `;`-separated,
   columns `ts;o;h;l;c;v`, `ts` parsed as `%Y%m%d %H%M%S`.
2. Stamp handling: a flat `+5h` is added, then the day is the normalised date of the shifted stamp.
   This is the same flat-5h step that produced the London-local panel, and on daily ranges it is
   harmless: it only moves the day boundary.
3. Days with fewer than 1,000 one-minute bars are dropped (this is what removes weekends and
   half-sessions).
4. `rng = high - low` on the surviving days.
5. `atr19` and `atr20` are `rng.rolling(k).mean().shift(1)`, i.e. the mean of the k days before.
6. `R_a = rng.shift(1) / atr20`, `R_b = rng / atr20`.
7. The same construction was validated against the established 2024 `prior_R` from Yahoo daily bars
   before being used.

## What I cannot reproduce, stated plainly

Run against the stored column on the 2025 rows, my rebuild of step 6 and the Yahoo route both miss:

| candidate | correlation with the stored `prior_R` | mean bias |
|---|---|---|
| M1 daily-range rebuild, day boundary = London | 0.474 | not centred |
| M1 daily-range rebuild, day boundary = true UTC | 0.480 | not centred |
| Yahoo daily bars, `rng.shift(1) / atr20` (lag 0) | 0.984 | +0.203 |
| Yahoo daily bars, `rng.shift(1) / atr20` (lag 1) | 0.989 | +0.202 |
| Yahoo range / M1 atr20 | 0.982 | +0.098 |

So the running agent's 57% figure is right, and it is not the running agent's error. Neither the
archive route nor the Yahoo route reproduces the stored column: one decorrelates, the other tracks
the shape at 0.99 but sits about 0.2 high on average, in both pairs, which would move the selection
materially.

**The stored column is not the defective one.** It sits inside the book's own distribution:

| block | n | mean prior_R | sd | share above 0.9074 |
|---|---|---|---|---|
| `hist_pairR` (2005-2014) | 5,216 | 0.8851 | 0.4525 | - |
| `trade_list` (2015-2024) | 5,159 | 0.8014 | 0.3666 | - |
| `m1_2025` | 514 | 0.7765 | 0.3167 | 28.0% |
| 2018 / 2019 / 2020 | 518 / 515 / 516 | 0.807 / 0.811 / 0.826 | - | 29.5 / 32.6 / 33.7% |
| 2021 / 2022 / 2023 / 2024 | 518 / 515 / 513 / 517 | 0.779 / 0.820 / 0.793 / 0.822 | - | 28.6 / 29.1 / 28.3 / 31.3% |

2025 passes at 28.0% against 28-34% for the seven years before it. Whatever quantity the column
holds, 2025 holds the same quantity. What fails to reproduce is my reconstruction, not the book.

## Why this does not block the correction

`prior_R` is built from daily ranges, not from the intraday panel. The clock correction moves the
panel's session boundary by an hour; it does not touch a daily high, a daily low, or a 20-day mean.
The only channel by which it could reach the filter is the day boundary used to group bars, and I
tested that directly:

| pair | days in 2025 | London-day vs UTC-day correlation | days where the two conventions disagree on the filter |
|---|---|---|---|
| GBPUSD | 259 | 0.9938 | 2 |
| GBPJPY | 258 | 0.9944 | 4 |

Two and four days out of about 258, on a boundary convention the published book does not use anyway.
So the 144 trades are the same 144 trades under the corrected clock. What changes is their entry,
their exit and therefore their R.

## The handover

`2025_universe_514_prior_R.csv` - all 514 2025 session-day/pair rows with `prior_R`, `prior_atr`,
the old clock's `entry_t`, `exit_t`, `reason`, `entry`, `stop`, `risk`, `cost_R`, `gross_R`,
`net_R`, and a `keep` column (1 = 144 rows, 0 = 370).

The running agent should simulate the ORB on the corrected clock for all 514 keys and then sum
`net_R` where `keep == 1`. That is the corrected 2025 line, comparable with 40.5282R row for row,
with no filter reconstruction and no risk of selecting a different set of trades.

`2025_filtered_144_for_correction.csv` is the same 144 rows on their own, for a direct row-by-row
comparison of entry, exit and R.

One number to reconcile before the comparison is written: the parent's unfiltered 2025 figure is
+10.95R, and the unfiltered 514-row block here sums to +10.4385R. That is probably a different
definition of "unfiltered" (both pairs versus per-pair, or the pre-gapfix file), but it should be
settled rather than averaged away, because the difference between the two is 0.5R on a year that is
about to be quoted.
