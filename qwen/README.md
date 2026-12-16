# qwen: the engine, as it exists on disk

Five questions about how this programme's engine actually works, answered from the files that produced the results, with the code quoted verbatim and every file hashed so a reader can check that what is quoted is what ran.

Nothing in this folder was computed, regenerated or reconstructed. Every artefact here was either copied from an existing file or extracted from one. No engine was run to produce any of it.

## The five questions

| file | the question it answers | status |
|---|---|---|
| `01-intrabar-execution.md` | Does the engine test the stop and target inside the bar or only at the close, and where exactly is `cost_bp` applied? | **answered from code.** Intrabar, low and high, with the gap tested first on the open and the stop tested before the target inside a bar. Cost is applied in the R calculation, not to either price. |
| `02-donchian-baseline.md` | How is the ATR computed, does entry happen at the breakout bar's close or the next bar's open, and are stop and target fixed at entry? | **answered from code.** Wilder 14, not a simple average. Entry at the open of the bar after the breakout close. Both distances fixed at entry from the signal bar's ATR, no trailing. |
| `03-golden-sample-trades.csv` and `03-golden-sample-notes.md` | A 10 to 20 row trade log with prices, so an R-multiple can be recomputed by hand. | **partly answered.** 18 real rows with entry and exit timestamps, entry and exit prices, exit reason and net R. `stop_price`, `target_price`, `gross_R` and `side` are **not** in the record and are not in this folder. See 3.2 and 3.4 of the notes. |
| `04-raw-h4-xauusd.csv` | 50 to 100 rows of resampled H4 data for the same instrument and period, to cross-reference against the trade log. | **answered.** 100 consecutive H4 bars of XAUUSD from 2010-03-16 00:00 to 2010-04-07 01:00 Europe/London, which covers golden-sample rows 1 to 4 completely, including the same-bar exit and the gap exit. |
| `05-resampling.md` | The code that turns 1-minute HistData into H4 and M30 bars, and whether the timezone conversion can shift a bar's close into the next day. | **answered from code, with one finding.** Conversion happens before resampling; open is the first minute's open and close the last minute's close; nothing reads forward. The finding: the bins are aligned to UTC, not to London midnight, and the London label shifts by an hour at the daylight-saving change. Section 5.4. |

## What is not here, and why

**`engine5.py`.** The file named in the request is not in this environment. It belongs to the earlier programme audit and lives in a different working set. What is here is the clean-sweep engine, `f1_a.py` and `plainbreak_b.py`, which produced every figure the current package quotes. The two are not claimed to be identical. If `engine5.py` itself is wanted, it has to be fetched from the audit working set.

**`book4_rebuilt_full.csv`.** Also not in this environment. Its ten columns (cell, entry, side, risk_bp, gross_R, net_R, nights, cost_bp, swap_bp, exit_kind) contain no prices and no exit time, so a priced golden sample could never have been extracted from it in any case.

**A Donchian trade log with prices.** The only surviving Donchian per-trade record is `results/donch_XAUUSD_L.json` and its siblings: one `[date, net_R]` pair per trade, no prices. The golden sample in this folder is F1 arm X1 on XAUUSD, which uses the same 1.5 ATR stop and 2.0 ATR target but a different entry rule. That is stated in the notes rather than glossed.

**`stop_price`, `target_price`, `gross_R`, `side`.** Not written by the engine. `f1_a.py` line 95 writes nine fields and none of them is any of these four. The notes give the exact identity from which `risk`, and therefore the stop price, could be reconstructed by a reader, and state that reconstructing it is not the same as reading it from the record.

**A labelled demonstration run.** The only route to the log as requested. It is a run, the research freeze is in force, and the decision to authorise one is the owner's.

## Provenance

Source files quoted or extracted from, with the sha256 of the exact file this folder was built from:

| file | sha256 |
|---|---|
| `f1_a.py` | `b8a65b1a0be582417da3de7363345845d7ffe9d377643780856cc1770651097a` |
| `plainbreak_b.py` | `206d740023238a613700b153b89811c1c8d610879a18ab68347e7131efac1fbc` |
| `control_plainbreak.py` | `8d701946c6b6047da43799fec4bc3cebc7f317847e7bbdcae5a801bb5dc1d19b` |
| `build_bars.py` | `bfac40b972dc7cb34d62fa64ff489483541e6044ac598b9e880e4f9b2da345c8` |
| `lib.py` | `2165f1358d8f236f4925835247f998ac0faf1459b9bfa9acc8a7b75e42a72b06` |
| `fetch_hist.py` | `73829682af263052f707b9b4e5e5b97a42e69b0e154ff9382b7f4fe659b309cb` |
| `f1a_XAUUSD_1.0_1.5_2.0.csv` | `dcd4021ab2e527ea1c93cf843d483db5eef69f41e4679052171bbfcc65003332` |
| `data/bars/XAUUSD_4h.pkl` | `53edb70ff6b7cc67d017244fbefe6b0a4829702fc8446824ab1ad281c5be5fbc` |

`f1a_XAUUSD_1.0_1.5_2.0.csv` and `f1b_XAUUSD_1.0_1.5_2.0.csv` are byte-identical (both md5 `580b4c258309f8e6bcf513e4f19bf2e1`, 857 trades), which is the two-implementation gate agreeing on that cell at trade level rather than at summary level.

## What was not done

No engine was run. No result was regenerated. No price, statistic, R-multiple, ATR or stop was computed. The only operations performed were: copying 18 rows from an existing dump, extracting 100 consecutive bars from an existing panel file, and quoting code.

## Before this goes public

Checked across all files in this folder: no personal name, email address, phone number, postal address, account number, broker identifier, API key, token or password. The one thing to know about is that the quoted code contains absolute paths of the form `/workspace/data/...`. They are this agent's working directory, not the owner's machine and not any account. They are left in place rather than edited, because editing quoted code would defeat the point of quoting it verbatim. Nothing was redacted.
