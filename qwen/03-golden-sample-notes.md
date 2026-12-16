# 3. The golden sample trade log: what survives, and what does not

**Question answered:** a small per-trade log with prices, so the reviewer can recompute an R-multiple by hand and check it against the engine's own figure.

**Short answer: most of it survives, and the two fields he needs most do not.** The file `03-golden-sample-trades.csv` is a real per-trade dump from the sweep, unmodified except for a header row and a row number. It carries entry and exit timestamps and prices, the exit reason and the net R. It does not carry the stop price, the target price, the gross R or the side, because the engine never wrote them.

## 3.1 Where these rows come from

Source: `f1a_XAUUSD_1.0_1.5_2.0.csv`, written on 15 December 2010 at 11:39 by `f1_a.py`, sha256 `dcd4021ab2e527ea1c93cf843d483db5eef69f41e4679052171bbfcc65003332`, 857 trades. The first 18 rows are reproduced here.

The strategy is **F1, arm X1, theta 1.0, stop 1.5 ATR, target 2.0 ATR, XAUUSD, H4**, not the Donchian baseline. The Donchian per-trade dump with prices does not exist: the only surviving Donchian record is `results/donch_*.json`, which holds one `[date, net_R]` pair per trade and no prices at all.

The filename carries no arm suffix, which the current `f1_a.py` line 107 would add; the file predates that change in the naming. The nine fields per row match the tuple built at line 95 of the same file, which is the format every row in it follows.

## 3.2 Field by field, against the list he asked for

| field he asked for | present | where it comes from |
|---|---|---|
| entry_datetime | yes | `idx[e]`, `f1_a.py` line 95 |
| entry_price | yes | `entry`, the open of the bar after the signal bar |
| stop_price | **no** | computed at line 76 or 77 into a local named `stop`, never written |
| target_price | **no** | computed at line 76 or 77 into a local named `tgt`, never written |
| exit_datetime | yes | `str(idx[exit_i])` |
| exit_price | yes | `exit_p`, which is the open when the bar gapped through the level and the level itself otherwise |
| exit_reason | yes, as `stop` or `target` | `etype` |
| gross_R | **no** | computed at line 93 as `gross`, then immediately combined with the cost |
| net_R | yes | `gross - cost` |
| side (long or short) | **no** | not in the tuple |

`risk`, the denominator of the R, is also not written. It is `abs(entry - stop)`.

## 3.3 What this means for the check he wants to run

His check is `(exit_price - entry_price) / (entry_price - stop_price)` against the stored gross R. With no `stop_price` column, that check cannot be done directly from this file.

The relation is still recoverable from the fields that are present, and this is offered as a statement about the record rather than as a calculation performed here. With `c = 1.06e-4 * entry` and side `s`, the engine's own identity is `net_R = ((exit - entry) * s - c) / risk`, so `risk = ((exit - entry) * s - c) / net_R`, and the stop price is `entry - risk * s` for a long or `entry + risk * s` for a short. The side is not stored either, but the exit geometry implies it row by row: an exit below entry marked `stop` is a long, an exit above entry marked `stop` is a short. A reviewer can therefore reconstruct the stop price exactly and check it against the ATR rule, but he would be reconstructing it, not reading it, and the record should not be mistaken for one that carries it.

## 3.4 What would produce the log he actually asked for

One of three things:

1. A per-trade dump from an engine that writes the stop and target prices, which is what `book4_rebuilt_full.csv` was for in the earlier programme. That file is not in this environment.
2. A one-line change to `f1_a.py` line 95 to append `stop`, `tgt`, `gross`, `cost` and `risk` to the tuple, followed by a labelled demonstration run of one cell.
3. The same for the Donchian, if the reviewer would rather check that baseline than F1.

All three are a run, not an extraction. Nothing in this folder is a substitute for them, and none of them has been done. Producing them needs the owner's authorisation, because the research freeze is in force and a demonstration run is still a run.

## 3.5 A property of the sample worth checking first

Two of the 18 rows exit on the same bar they entered. Row 2 enters at the open of bar 351 and is stopped inside bar 351. That is the case the reviewer's question 1 is about, and it is visible in the raw H4 file 4: the bar's low is inside the range the stop must have been in. Row 4 is the gap case, with a net R near minus 1.57 rather than minus 1.0, because the bar opened through the stop.

