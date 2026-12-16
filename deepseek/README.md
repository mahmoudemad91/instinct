# deepseek: files and responses for the external audit

`RESPONSE.md` answers the auditor's nine requests and every finding in their sections 1 to 5. This file says what is in the folder, how to check each claim, and what is not here.

Nothing in this folder was computed, regenerated or reconstructed. Every file is either a copy of an existing source file, an extraction from one, or a hash list over existing files. No engine was run.

## What is here

| path | what it is |
|---|---|
| `RESPONSE.md` | The audit response: the nine items, the five finding sections, the same-bar answer, the 0.19R reconciliation, the 1 percent assumption, and what remains missing. |
| `code/families/` | 19 modules: `f1_a`, `f1_b`, `f2_a`, `f2_b`, `f3_a`, `f3_b`, `f4_a`, `f4_b`, `f5_a`, `f5_b`, `f6_a`, `f6_a2`, `f6_b`, `f6_b2`, `f6_c`, `f6_d`, `f6_sess`, `f7_a`, `f7_b`. The two independent implementations of every family, and the variants behind the f6 cells. |
| `code/shapes/` | 10 modules: `spec.py`, `sr_a`, `sr_a2`, `sr_a3`, `sr_b`, `sr_b2`, `sr_b3`, and the three runners `run_sr`, `run_sr2`, `run_sr3`. The a2/b2/a3/b3 pairs the auditor asked for. |
| `code/engine/` | `lib.py` and `build_bars.py` (the loader and resampler), `fetch_hist.py` (the downloader), `control_plainbreak.py` and `plainbreak_b.py` (the Donchian baseline, both implementations). |
| `code/loader/` | `m1_lib_fixed.py`, the repository's reimplementation, and `loader-diff.txt`, a unified diff against the sweep's own loader. |
| `code/sizing/` | `sim_sizing.py`, `sim_sizing2.py`, `sim_any.py`. This is where the risk fraction is applied and where it is swept over 0.5 to 5 percent. |
| `trades/f1-xauusd-X1-trades.csv` | 857 trades with entry and exit timestamps to the hour, entry and exit prices, exit reason and net R. The answer to "no time of day anywhere", for this book. |
| `data/DATA-MANIFEST.sha256` | sha256 and byte size for all 190 vendor files: 11 one-minute CSVs and 179 yearly zips, 775 MB. |
| `data/raw-m1-sample-XAUUSD-2010-03-15.csv` | 235 one-minute rows taken from `data/hist/XAUUSD_2010.zip`, the file the loader actually reads. Vendor stamp in New York local time, the converted London timestamp beside it, and the five price columns in the vendor's own semicolon format. |
| `data/h4-sample-XAUUSD-2010-03-16.csv` | 100 H4 bars. The first of them, labelled 00:00 London on 16 March, is built from exactly those 240 minutes. |
| `MANIFEST.sha256` | sha256 of every file in this folder. |

## The three checks this folder is built to support

**The conversion and the aggregation, on 235 rows.** Take the minutes in `data/raw-m1-sample-XAUUSD-2010-03-15.csv`. Their vendor stamps run from `20100315 200000` to `20100315 235900`, New York local. New York went onto daylight time on 14 March 2010, four days before London did, so those stamps are UTC-4 and convert to 00:00 through 03:59 London on 16 March. That is exactly the bin of the first H4 bar in `data/h4-sample-XAUUSD-2010-03-16.csv`, labelled 00:00 London. Its open is the first minute's open, its high the highest high of the 235, its low the lowest low, its close the close of the 03:59 minute. This check has been run and it passes: 1108.88, 1110.68, 1108.18, 1110.60 on both sides. That is also the daylight-saving case in miniature, because the offset between the two cities was four hours that week and five the week before.

**The execution logic, on the 857-row export.** Every row carries the entry and exit bar index and both timestamps. Rows where the two indices are equal are the same-bar exits: 86 of 857, 10.0 percent. Compare `entry_price` on such a row with that bar's `open` in the H4 sample where the dates overlap, and the fill is the open, not the close.

**The R arithmetic, on any row.** `net_R = ((exit_price - entry_price) * side - 1.06e-4 * entry_price) / risk`, where `risk` is the distance from entry to the stop. `side` and `risk` are not in the file. They can be recovered from the row, because the exit geometry implies the side and the identity then implies `risk`, but recovering them is not the same as reading them, and the file should not be mistaken for one that records them.

## What is not here

**`engine5.py`.** Not on this disk, but it is in the public repository at `code/engine/engine5.py`, which is the copy the auditor read. The same-bar finding is answered against it in section C.1 of `RESPONSE.md`, with the relevant lines quoted. It is the partly reconstructed copy, and the reconstructed portion is still not distinguishable from the original inside the file.

**`book4_rebuilt_full.csv`.** Not on this disk either, and it carries no prices and no exit time in any case.

**`stop_price`, `target_price`, `gross_R`.** Never written by the sweep engine. `f1_a.py` line 95 appends nine fields and none of them is any of these three.

**The AUDJPY reproduction.** Not on this disk.

**The audit pack.** Not on this disk.

**`MANIFEST.sha256` for the repository.** Not on this disk. The one here is newly generated over this folder, and the data manifest over the vendor files.

## Before this goes public

Checked across every file: no personal name, email address, phone number, postal address, account number, broker identifier, API key, token or password. Two things to know. The quoted code carries absolute paths of the form `/workspace/data/...`, which are the sweep environment's working directory and not any account or machine of the owner's; they are left verbatim because editing quoted code makes it no longer the code that ran. And `code/loader/m1_lib_fixed.py` carries `/downloads/data/hist`, the same class of path from the other environment. Nothing was redacted.
