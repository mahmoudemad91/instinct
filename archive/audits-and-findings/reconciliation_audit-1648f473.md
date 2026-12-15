# Reconciliation audit: London opening-range breakout, four instruments

**Audit type:** independent trade-level reconciliation. Not a research trial.
**Auditor:** independent task agent. The generator code was not imported, executed or reused. Every figure below is recomputed from the rows of `trades.csv`.
**Audit date:** 13 December 2026 (Africa/Cairo).
**Pack as delivered:** `README.md`, `trades.csv`, `cells.csv`, `hashes.txt`, received 13 December 2026 08:13 EET.

## Executive verdict

**FAIL.**

The arithmetic reconciles. All 20,928 trade rows and all 36 published cell statistics reproduce from the rows themselves within tolerances that the storage precision justifies, with zero material arithmetic discrepancies. The failure is not arithmetic. It is execution accounting:

**157 session-close exits (150 of them inside the verdict window, 1.46% of verdict rows) close before the 15:59 bar, at 14:59, 13:59, 12:59, 12:49, 15:58, 15:56, 15:55, 15:54 or 14:54 London time.** The frozen specification says the exit is the 15:59 bar close. These 157 rows do not meet it, and the pack does not document the fallback. They are not a random subset: their mean gross R is 0.3655 against 0.1051 for the other 20,771 rows, a difference of 3.9 standard errors. Setting them aside, which is a diagnostic and not a permitted repair, moves the pooled verdict mean net R model A from 0.0333 to 0.0289 (13%), and moves GBPUSD from 0.0347 to 0.0251 (28%). A deviation that can move a headline cell figure by 28% and cannot be corrected without the price panel is material and unresolved.

Two further items stop a PASS on their own: the pack documents no numeric tolerance anywhere, so no reconciliation can be certified against a stated standard, and the gap column, 130 rows including 48 verdict rows carrying up to -2.71 R, cannot be reconstructed from any column in the file because `exit_price` equals `stop_price` on every stop row.

What does reconcile, and reconciles well: risk arithmetic, gross R, both net models, the cost basis per instrument, the win-rate and t-statistic definitions, the design/verdict boundary, and the count of 10,251 verdict trades, which was reproduced independently rather than assumed.

## 1. File integrity and provenance

| file | sha256 as delivered | bytes | rows | columns | matches `hashes.txt` |
|---|---|---|---|---|---|
| `trades.csv` | `9fc92186924f3d8bbecc24fdad204ab5852ffbda9c76d9a6ce60d86f10e64c5b` | 3,882,567 | 20,928 data + 1 header | 24 | yes, as `trades.csv` |
| `cells.csv` | `7b7b01ec95f31abdebfe1f483dbd76b21968a15c7fb68a15fbf3e800b4e1c0cb` | 331 | 4 data + 1 header | 9 | yes, as `cells.csv` |
| `README.md` | `e91288bafcba2abfa83a10260c0dd8816f21ebe01dc24f03b410a4236ac592ea` | 4,277 | n/a | n/a | yes, as `README.md` |
| `hashes.txt` | `ad69fe4afce1ccd68a07b32aefab645cbb5242e3a1fe560cca4be2e36780686f` | 617 | 7 hash lines | n/a | no self-entry, expected |

All three content hashes match the manifest. The delivered filenames carry random suffixes (`trades-a997afbf.csv` and so on) while `hashes.txt` names the bare filenames; the hashes match the content, so this is a packaging rename only.

`hashes.txt` also lists four generation inputs: `tick_table.csv`, `cost_basis_settled.csv`, `m1_lib_fixed.py` and `prereg_tp1r_four_cells_13dec.md`. **None of the four were supplied.** The provenance chain from price panel to trade record therefore cannot be verified at all. Every check in this report is an internal consistency check on the record, not a check that the record is a correct execution of the rule against real prices.

Originals were not modified. All four audit outputs are new files.

Column dictionary in `README.md` was read in full before any computation. It defines 24 columns for `trades.csv` and 9 for `cells.csv`; both match the headers exactly, with no extra, missing or renamed column.

## 2. Structural integrity (Procedure A)

| check | result |
|---|---|
| total data rows | 20,928 |
| GBPUSD | 5,386 |
| USDJPY | 5,346 |
| GBPJPY | 5,352 |
| CADJPY | 4,844 |
| sum of the four | 20,928, consistent |
| design rows (2005-2015) | 10,677 |
| verdict rows (2016-2025) | 10,251 |
| duplicate `(instrument, session_date)` pairs | 0 |
| missing values in the 24 required columns | 0 |
| unparseable `session_date` values | 0 |
| unparseable `breakout_time` / `exit_time` values | 0 |
| rows out of chronological order (date, then instrument) | 0 |
| weekend session dates | 0 |
| sessions on 25 December or 1 January | 0 |
| invalid `instrument` values | 0 |
| invalid `direction` values | 0 (10,837 long, 10,091 short) |
| invalid `exit_reason` values | 0 (8,473 stop, 12,455 session_close) |
| invalid `ambiguous_break` values | 0 (20,907 zero, 21 one) |
| invalid `design_or_verdict` values | 0 |
| `range_start` other than 08:00 | 0 |
| `range_end` other than 09:29 | 0 |
| breakout before 09:30 | 0 (range 09:30 to 15:59) |
| design label applied to a date outside 2005-2015 | 0 |
| verdict label applied to a date outside 2016-2025 | 0 |

**The 10,251 figure was reproduced, not assumed.** Summing the verdict rows across the four instruments gives 10,251 (GBPUSD 2,566, USDJPY 2,559, GBPJPY 2,549, CADJPY 2,577), and those four counts equal the `n_trades` column in `cells.csv` exactly. The number is correct.

Two coverage notes, neither a defect. CADJPY begins on 2007-03-20 while the other three begin on 2005-01-04, which explains its smaller design count (2,267 against 2,787 to 2,820). And the record includes sessions on UK bank holidays such as 26 December and 2 January, 106 rows in total, where FX spot still trades. Both are properties of the panel, not errors in the record.

## 3. Trade-level arithmetic reconciliation (Procedure B)

Every one of the 20,928 rows was reconstructed from its own stored prices and direction:

- `risk_price = |entry_price - stop_price|`
- `risk_bp = risk_price / entry_price * 10000`
- `gross_R = (exit_price - entry_price)/risk_price` for longs, `(entry_price - exit_price)/risk_price` for shorts
- `cost_R = cost_bp / risk_bp`, using the frozen per-instrument cost in basis points
- `net_R_model_A = gross_R - cost_R`
- `net_R_model_C = net_R_model_A - slippage_R + gap_R`

| field | stored precision | max abs discrepancy | mean abs discrepancy | rows above 1e-6 | rows above materiality | materiality threshold adopted |
|---|---|---|---|---|---|---|
| `risk_price` | 6 dp | 1.000e-06 | 1.921e-07 | 1,667 | 0 | 2e-6 (2 units in the last stored place) |
| `risk_bp` | 4 dp | 1.138e-03 | 9.937e-05 | 20,647 | 0 | 1e-2 bp |
| `gross_R` | 6 dp | 8.510e-04 | 4.620e-06 | 8,265 | 0 | 1e-3 R |
| `cost_R` | 6 dp | 3.714e-05 | 4.567e-07 | 1,693 | 0 | 1e-3 R |
| `net_R_model_A` | 6 dp | 8.407e-04 | 4.720e-06 | 9,088 | 0 | 1e-3 R |
| `net_R_model_C` | 6 dp | 8.407e-04 | 4.756e-06 | 9,354 | 0 | 1e-3 R |

**No row exceeds a materiality threshold. `trade_discrepancies.csv` therefore contains its header and zero data rows.** That file is the explicit zero-discrepancy record.

The pattern of the sub-materiality differences is diagnostic. They are not formula errors. The product `|discrepancy| x risk_price` is bounded by the instrument's price magnitude: 9.5e-07 in price units for GBPUSD, whose prices sit near 1.9, against 7.2e-06 to 9.7e-06 for the three yen crosses, whose prices sit near 100 to 210. That is the signature of price quantization, not of a formula error. The price columns themselves carry printed 32-bit float artifacts, for example 196.179993 for 196.18, 155.449997 for 155.45 and 102.470001 for 102.47, so the generator computed from higher-precision prices and wrote six-decimal renderings of them. The correlation between `|gross_R discrepancy|` and `1/risk_price` across the full 20,928 rows is 0.394, consistent with the same effect: a fixed price-level error becomes a larger R error the smaller the risk. The largest single deviation, 8.51e-04 R on GBPUSD 2025-08-22, sits on a trade whose entire risk is 1.12 basis points, so a price rounding of about one unit in the sixth decimal is amplified roughly 900-fold when divided by the risk.

Representative worst cases:

| instrument | session_date | field | recorded | reconstructed | abs diff |
|---|---|---|---|---|---|
| GBPUSD | 2025-08-22 | gross_R | 9.999149 | 10.0000000000 | 8.510e-04 |
| GBPUSD | 2015-10-30 | gross_R | 8.457733 | 8.4583333333 | 6.003e-04 |
| GBPUSD | 2019-04-22 | gross_R | 2.206851 | 2.2063492063 | 5.018e-04 |
| USDJPY | 2005-01-07 | risk_price | 0.450005 | 0.4500039999 | 1.000e-06 |

How many rows reproduce exactly at each field's own published precision, meaning the reconstruction rounded to the stored number of decimals equals the stored string: `risk_price` 17,366 of 20,928; `risk_bp` 12,406; `gross_R` 11,562; `cost_R` 16,861; `net_R_model_A` 9,627; `net_R_model_C` 8,720. The remaining rows differ in the last stored digit only. This matters for one claim in the pack: `README.md` says the record "can be checked with a spreadsheet; no code is needed to audit any figure". At row level that is not quite true, because the stored columns are a rounding of unrounded intermediates rather than a mutually exact chain. At cell level it is true, because the residual noise averages out to below 1e-5 R.

## 4. Entry and stop consistency (Procedure C)

| check | result |
|---|---|
| long trades with `stop_price` different from `range_low` | 0 of 10,837 |
| short trades with `stop_price` different from `range_high` | 0 of 10,091 |
| `risk_price` non-positive, or `entry_price` equal to `stop_price` | 0 |
| `range_high` at or below `range_low` | 0 |
| entries exactly at the breakout boundary | 19,795 |
| entries strictly beyond the boundary, the open-beyond case | 1,133 |
| entries inside the range, which would violate the rule | 0 |
| more than one trade per instrument per session date | 0 |
| stop exits before the breakout time | 0 |
| stop exits on the same bar as the breakout | 0 |
| session-close exits at 15:59 | 12,298 of 12,455 |
| session-close exits at another time | 157 |

Entry-side distribution: GBPUSD 321 beyond, USDJPY 384, GBPJPY 258, CADJPY 170, total 1,133 of 20,928 (5.4%). Every one of these entries sits on the correct side of the boundary for its direction, long above `range_high` and short below `range_low`, which is what the open-beyond rule requires.

**What this check cannot establish.** The file stores no bar open, no bar high or low, and no price panel. So the following are consistent with the columns but unverified against prices:

- that a trade recorded as open-beyond actually opened at the price in `entry_price`, rather than at some other price beyond the level;
- that `range_high` and `range_low` are the true extremes of the 08:00 to 09:29 bars;
- that the recorded breakout bar is the **first** bar from 09:30 that qualified, rather than a later one;
- that the London session was converted daylight-saving correctly;
- that a stop exit was touched at the recorded bar and price, and not at a different point inside the bar;
- that the 15:59 exit price is the 15:59 bar close.

No candle-level execution verification is possible, and none is claimed.

**The 157 early session-close exits.** These are the material finding of this audit. Distribution of exit times: 14:59 (108 rows), 13:59 (33), 15:58 (5), 15:56 (3), 14:54 (2), 12:59 (2), 15:54 (2), 12:49 (1), 15:55 (1). They fall on 98 distinct dates. 148 of the 157 are in 2023, spread over 91 dates between 21 February and 18 September 2023, which is not a calendar explanation: London does not close early on 91 dates in one year. The remaining 9 are scattered across 2005 to 2022.

By instrument, verdict window: GBPUSD 43, USDJPY 33, GBPJPY 45, CADJPY 29, total 150 of 10,251.

Their mean gross R is 0.3655 (sd 0.818, n 157) against 0.1051 (sd 1.362, n 20,771) for the rest, a gap of 3.9 standard errors. Diagnostic effect of setting them aside, which is not a permitted repair and is reported only to size the issue:

| instrument | published net_R_A | mean without the early exits | early-exit rows removed |
|---|---|---|---|
| GBPUSD | 0.0347 | 0.0251 | 43 |
| USDJPY | 0.0743 | 0.0700 | 33 |
| GBPJPY | 0.0260 | 0.0221 | 45 |
| CADJPY | -0.0016 | -0.0014 | 29 |
| pooled | 0.0333 | 0.0289 | 150 |

The pack does not say what to do when the last bars of the session are missing from the panel. `README.md` defines the exit as "the close of the last bar in the session (the 15:59 bar, i.e. 16:00 London)", which is internally ambiguous exactly in this case: if the session's last available bar is 14:59, then 14:59 is both "the last bar in the session" and not the 15:59 bar. The frozen specification says the 15:59 bar close, with no fallback. The record follows a fallback that is nowhere documented, and the affected rows behave differently from the rest, so this cannot be dismissed as noise.

## 5. Ambiguous breakout audit (Procedure D)

`ambiguous_break = 1` on **21 rows** of 20,928 (0.10%). By instrument: GBPJPY 9, GBPUSD 6, USDJPY 3, CADJPY 3. By window: design 11, verdict 10.

| instrument | date | dir | entry | range_low | range_high | midpoint | entry position | exit | gross_R |
|---|---|---|---|---|---|---|---|---|---|
| USDJPY | 2008-04-04 | long | 102.57 | 102.25 | 102.57 | 102.410000 | at boundary | stop 13:30 | -1.0000 |
| GBPJPY | 2009-08-19 | long | 155.449997 | 154.889999 | 155.449997 | 155.169998 | at boundary | stop 09:32 | -1.0000 |
| GBPUSD | 2009-08-19 | long | 1.6478 | 1.6437 | 1.6478 | 1.645750 | at boundary | stop 09:31 | -1.0000 |
| GBPJPY | 2011-07-26 | short | 127.400002 | 127.400002 | 127.639999 | 127.520001 | at boundary | stop 09:31 | -1.0000 |
| GBPUSD | 2011-09-21 | short | 1.5676 | 1.5679 | 1.5704 | 1.569150 | open beyond | session_close 15:59 | 2.5357 |
| GBPUSD | 2013-06-12 | short | 1.56471 | 1.56471 | 1.56724 | 1.565975 | at boundary | stop 09:36 | -1.0000 |
| GBPJPY | 2013-07-18 | short | 151.837997 | 151.837997 | 152.149994 | 151.993995 | at boundary | stop 09:31 | -1.0000 |
| GBPUSD | 2014-04-15 | short | 1.66603 | 1.66612 | 1.67013 | 1.668125 | open beyond | stop 09:31 | -1.0000 |
| GBPJPY | 2014-06-18 | short | 173.261002 | 173.352997 | 173.638 | 173.495498 | open beyond | stop 09:31 | -1.0000 |
| GBPUSD | 2014-06-18 | short | 1.69481 | 1.69562 | 1.69848 | 1.697050 | open beyond | stop 09:31 | -1.0000 |
| GBPJPY | 2014-08-13 | long | 172.570999 | 172.035995 | 172.447006 | 172.241501 | open beyond | stop 10:31 | -1.0000 |
| GBPUSD | 2016-08-17 | long | 1.3035 | 1.30098 | 1.3035 | 1.302240 | at boundary | stop 09:48 | -1.0000 |
| CADJPY | 2016-09-02 | short | 78.970001 | 78.970001 | 79.105003 | 79.037502 | at boundary | stop 13:30 | -1.0000 |
| USDJPY | 2017-07-07 | short | 113.628998 | 113.628998 | 113.842003 | 113.735501 | at boundary | stop 13:40 | -1.0000 |
| GBPJPY | 2020-11-11 | long | 140.186996 | 139.925995 | 140.186996 | 140.056495 | at boundary | stop 09:36 | -1.0000 |
| USDJPY | 2022-10-07 | long | 145.041 | 144.714996 | 145.041 | 144.877998 | at boundary | session_close 15:59 | 0.2883 |
| GBPJPY | 2024-01-05 | short | 183.641998 | 183.641998 | 183.945999 | 183.793998 | at boundary | stop 13:31 | -1.0000 |
| CADJPY | 2024-07-16 | long | 115.872002 | 115.642998 | 115.872002 | 115.757500 | at boundary | session_close 15:59 | -0.4279 |
| CADJPY | 2025-02-12 | short | 107.223999 | 107.223999 | 107.670998 | 107.447498 | at boundary | stop 13:31 | -1.0000 |
| GBPJPY | 2025-03-17 | short | 192.401993 | 192.401993 | 192.783005 | 192.592499 | at boundary | stop 11:33 | -1.0000 |
| GBPJPY | 2025-12-18 | short | 207.968994 | 207.968994 | 208.449997 | 208.209496 | at boundary | stop 12:01 | -1.0000 |

**Direction against the midpoint convention.** The convention compares the bar's open with the range midpoint, and the bar's open is not a column. Where the entry is beyond the boundary the open is recoverable, because rule 4 sets entry to the open in that case. That holds for 5 of the 21 rows (2011-09-21 GBPUSD, 2014-04-15 GBPUSD, 2014-06-18 GBPUSD, 2014-06-18 GBPJPY, 2014-08-13 GBPJPY). All 5 directions agree with the midpoint comparison: shorts where the open is below the midpoint, longs where it is above. For the other 16 rows the open is not recoverable and the direction cannot be verified.

**Entry price treatment.** All 21 enter at the boundary on the side their direction implies, or beyond it, and none enters inside the range. 0 violations. That is consistent, though it does not prove the boundary was hit first inside the bar.

**Stop timing on ambiguous bars.** On 18 of the 21 rows the trade exits at the stop, and in every one of those 18 the exit is on a later bar than the breakout, never the same bar. That is a convention choice: a bar that touched both boundaries necessarily touched the stop level too, so an intrabar reading would stop the trade out on the entry bar at exactly -1R. The record defers the stop. On the 18 rows where the stop was hit later anyway, gross R is -1 either way and nothing changes. On the 3 rows that ran to session close it matters: 2011-09-21 GBPUSD (+2.5357), 2022-10-07 USDJPY (+0.2883), 2024-07-16 CADJPY (-0.4279). Under the intrabar reading those three would be -1.0000 each, a swing of 5.396 R in total, or 0.00053 on the pooled verdict mean and 0.00138 on GBPUSD's. That is small at pooled level but it is larger than the published 4-decimal precision on GBPUSD's cell.

**Open exactly at the midpoint.** No ambiguous row has an entry equal to the midpoint, but since the open is not stored, an open sitting exactly at the midpoint would be invisible in this file. The rule gives no tie-break for that case. Unresolved, and not observable here.

**Effect on the aggregates.** The 21 ambiguous rows are included in every figure in this report, as required. Their mean net R model A is -0.816 against +0.035 for the record as a whole, so they drag the mean down slightly, but 21 rows of 20,928 move the pooled mean by 0.0009 R at most. Ambiguity of this kind does not explain the published results, and it does not threaten the reconciliation.

## 6. Model A and Model C reconciliation (Procedure E)

Reconstructed independently for all 20,928 rows: gross R from prices, cost R from the frozen cost basis and reconstructed risk, net A as gross minus cost, then net C as net A minus slippage plus gap. The identity `net_C = gross - cost - slippage + gap` holds on every row to within 2.8e-08.

**Cost basis.** `cost_bp` equals the frozen instrument assumption on all 20,928 rows, 0 mismatches: GBPUSD 1.143, USDJPY 1.060, GBPJPY 1.852, CADJPY 2.119. `cost_R` then follows from the reconstructed `risk_bp` with the residuals already tabulated in section 3.

**Slippage.** `README.md` defines slippage as one tick on entry plus three ticks on the exit if it was a stop, divided by `risk_price`. With one tick taken as 0.00001 for GBPUSD and 0.001 for the yen pairs, that reproduces all 20,928 rows. 116 rows differ by more than 1e-6 and the maximum deviation is 4.05e-06, all of it traceable to the rounded `risk_price` in the denominator rather than to the tick rule. The one-tick and four-tick counts themselves are correct on every row.

**Gap.** 130 rows carry a non-zero `gap_R`, all of them stop exits, all of them negative, as the adverse-only convention requires. Total -53.60 R, of which 48 rows and -21.09 R fall in the verdict window. The extreme overall is -2.706706 R on USDJPY 2015-10-02, the 2015 flash-crash session, and the extreme inside the verdict window is -2.118540 R on CADJPY 2023-05-11. No positive gap exists, so there is no favourable-gap leakage.

**Double counting.** It does not occur in model A: `gross_R` is exactly -1.000000 on all 8,473 stop rows, so the gap is charged only in model C. That matches the documented convention that a stop fills at the stop level in model A. Whether the 3-tick stop-exit slippage is then applied to the stop level or to the gapped open is not documented, and both the gap and the slippage are charged on the same 130 rows. That is an ambiguity, listed in section 8, not an observed double count, because the file does not carry the open of the stop bar.

**Contribution of each component, verdict window, per trade in R:**

| instrument | n | mean gross R | mean cost R | mean net A | mean slippage R | mean gap R | mean net C |
|---|---|---|---|---|---|---|---|
| GBPUSD | 2566 | 0.087029 | 0.052369 | 0.034660 | 0.008389 | -0.003002 | 0.023268 |
| USDJPY | 2559 | 0.141913 | 0.067583 | 0.074330 | 0.013018 | -0.001822 | 0.059491 |
| GBPJPY | 2549 | 0.099601 | 0.073562 | 0.026039 | 0.005521 | -0.000643 | 0.019876 |
| CADJPY | 2577 | 0.105408 | 0.107041 | -0.001633 | 0.014045 | -0.002750 | -0.018429 |

Costs are the largest single charge for every instrument, between 0.052 and 0.107 R per trade. Slippage adds 0.0055 to 0.0140 R. Gap losses are small on average, between 0.0006 and 0.0030 R, but they are concentrated: 48 verdict rows out of 10,251 carry the whole of it, so any single trade drawn from that tail can lose more than 2 R in model C beyond the stop.

## 7. Published versus reconstructed cell statistics (Procedure F)

Filter strictly to `design_or_verdict = verdict`, 10,251 rows. Reconstructed with the sample standard deviation and `t = mean / (sample_std / sqrt(n))`. No intermediate value was rounded before the final figure. Win rate is the share of trades with `net_R_model_A` strictly above zero.

Tolerances below are the half-unit of the last published digit, since `cells.csv` is a published summary: 0.05 for `win_rate_pct` (1 dp), 0.005 for `mean_stop_bp` and for the two t statistics (2 dp), 5e-05 for the four R means (4 dp), and exact for `n_trades`.

| instrument | metric | published | reconstructed | difference | tolerance | status |
|---|---|---|---|---|---|---|
| GBPUSD | n_trades | 2566.000000 | 2566.0000000000 | +0.000e+00 | 0 | PASS |
| GBPUSD | win_rate_pct | 43.300000 | 43.2969602494 | -3.040e-03 | 0.05 | PASS |
| GBPUSD | mean_stop_bp | 26.810000 | 26.8127233437 | +2.723e-03 | 0.005 | PASS |
| GBPUSD | gross_R | 0.087000 | 0.0870291754 | +2.918e-05 | 5e-05 | PASS |
| GBPUSD | cost_R | 0.052400 | 0.0523694996 | -3.050e-05 | 5e-05 | PASS |
| GBPUSD | net_R_A | 0.034700 | 0.0346596777 | -4.032e-05 | 5e-05 | PASS |
| GBPUSD | t_A | 1.350000 | 1.3457154807 | -4.285e-03 | 0.005 | PASS |
| GBPUSD | net_R_C | 0.023300 | 0.0232684345 | -3.157e-05 | 5e-05 | PASS |
| GBPUSD | t_C | 0.900000 | 0.8980301472 | -1.970e-03 | 0.005 | PASS |
| USDJPY | n_trades | 2559.000000 | 2559.0000000000 | +0.000e+00 | 0 | PASS |
| USDJPY | win_rate_pct | 42.990000 | 42.9855412270 | -4.459e-03 | 0.05 | PASS |
| USDJPY | mean_stop_bp | 21.530000 | 21.5303845643 | +3.846e-04 | 0.005 | PASS |
| USDJPY | gross_R | 0.141900 | 0.1419133103 | +1.331e-05 | 5e-05 | PASS |
| USDJPY | cost_R | 0.067600 | 0.0675829238 | -1.708e-05 | 5e-05 | PASS |
| USDJPY | net_R_A | 0.074300 | 0.0743303806 | +3.038e-05 | 5e-05 | PASS |
| USDJPY | t_A | 2.570000 | 2.5709533704 | +9.534e-04 | 0.005 | PASS |
| USDJPY | net_R_C | 0.059500 | 0.0594906440 | -9.356e-06 | 5e-05 | PASS |
| USDJPY | t_C | 2.050000 | 2.0461644401 | -3.836e-03 | 0.005 | PASS |
| GBPJPY | n_trades | 2549.000000 | 2549.0000000000 | +0.000e+00 | 0 | PASS |
| GBPJPY | win_rate_pct | 44.410000 | 44.4095723813 | -4.276e-04 | 0.05 | PASS |
| GBPJPY | mean_stop_bp | 31.580000 | 31.5834050608 | +3.405e-03 | 0.005 | PASS |
| GBPJPY | gross_R | 0.099600 | 0.0996011977 | +1.198e-06 | 5e-05 | PASS |
| GBPJPY | cost_R | 0.073600 | 0.0735619317 | -3.807e-05 | 5e-05 | PASS |
| GBPJPY | net_R_A | 0.026000 | 0.0260392703 | +3.927e-05 | 5e-05 | PASS |
| GBPJPY | t_A | 1.080000 | 1.0813948209 | +1.395e-03 | 0.005 | PASS |
| GBPJPY | net_R_C | 0.019900 | 0.0198756073 | -2.439e-05 | 5e-05 | PASS |
| GBPJPY | t_C | 0.820000 | 0.8230762253 | +3.076e-03 | 0.005 | PASS |
| CADJPY | n_trades | 2577.000000 | 2577.0000000000 | +0.000e+00 | 0 | PASS |
| CADJPY | win_rate_pct | 42.100000 | 42.1032207994 | +3.221e-03 | 0.05 | PASS |
| CADJPY | mean_stop_bp | 25.790000 | 25.7949082266 | +4.908e-03 | 0.005 | PASS |
| CADJPY | gross_R | 0.105400 | 0.1054075169 | +7.517e-06 | 5e-05 | PASS |
| CADJPY | cost_R | 0.107000 | 0.1070408289 | +4.083e-05 | 5e-05 | PASS |
| CADJPY | net_R_A | -0.001600 | -0.0016333155 | -3.332e-05 | 5e-05 | PASS |
| CADJPY | t_A | -0.060000 | -0.0584304440 | +1.570e-03 | 0.005 | PASS |
| CADJPY | net_R_C | -0.018400 | -0.0184289224 | -2.892e-05 | 5e-05 | PASS |
| CADJPY | t_C | -0.650000 | -0.6545462200 | -4.546e-03 | 0.005 | PASS |

All 36 comparisons pass. The widest relative margin is CADJPY `mean_stop_bp` at 0.004908 against a 0.005 tolerance, which is 98% of the allowance, and GBPUSD `win_rate_pct` at 0.00304 against 0.05. Nothing fails, and nothing sits outside a rounding allowance that the published precision itself explains.

One point of substance behind the numbers: the t statistics are computed from the per-trade values as the pack says, and the difference between using the sample and the population standard deviation is in the fourth decimal, for example GBPUSD `t_A` 1.345715 with the sample sd against 1.345978 with the population sd. The pack uses the sample sd. That is stated and it is what reproduces the published figure.

## 8. Design and verdict separation (Procedure G)

| check | result |
|---|---|
| design rows | 10,677, dated 2005-01-04 to 2015-12-31 |
| verdict rows | 10,251, dated 2016-01-04 to 2025-12-31 |
| instrument and date pairs appearing in both windows | 0 |
| design rows dated 2016 or later | 0 |
| verdict rows dated 2015 or earlier | 0 |
| every cell figure computed from verdict rows only | yes, verified by exact reproduction |

Contamination would be visible, because the two windows behave differently: GBPUSD mean net R model A is 0.0795 in design against 0.0347 in verdict. Had any design row leaked into the verdict means, the published figures would not have reproduced to 4 decimal places from verdict rows alone. They do. The separation is clean.

## 9. Unresolved specification ambiguities

These are recorded as ambiguities. No convention has been invented to resolve them, and no row has been reclassified.

1. **Bar opens beyond the breakout boundary.** The rule sets entry to the bar's open. 1,133 rows are consistent with that, but the bar open is not a column, so the recorded `entry_price` cannot be checked against the price the bar actually opened at. It is also undefined whether a bar that opens beyond the level counts as "the first bar whose high exceeds the range high", or whether the breakout should be timed at the boundary crossing inside that bar. Both readings produce the same entry price here, so nothing turns on it in the record, but the rule does not say.
2. **A bar touches both boundaries and opens exactly at the midpoint.** The tie-break rule compares the open with the midpoint and gives no direction for equality. No row in the file shows an entry equal to the midpoint, but an open at the midpoint would not be visible in these columns, so the case cannot be ruled out. Genuinely undefined.
3. **Which boundary is hit first inside an ambiguous bar.** The direction is set by the open versus the midpoint, and the entry is then taken at that direction's boundary. If the bar reached the other boundary first, the recorded entry is not the first level the price crossed. The rule does not address intra-bar sequence.
4. **Whether the stop can trigger inside the entry bar.** 18 of the 21 ambiguous rows defer the stop to a later bar although the entry bar touched the stop level. The rule says the stop is set at entry and fixed, and says nothing about same-bar triggering. This one has a measurable consequence: 5.396 R across the 3 ambiguous rows that survived to session close.
5. **Exit ticks when a stop gaps through its level.** The 3-tick stop-exit slippage and the gap loss are both charged on the same 130 rows. Whether the 3 ticks are applied to the stop level or to the gapped open is not documented. If they are applied to the stop level while the gap is also measured to the open, the two overlap and the loss is overstated; if they are applied to the open, they do not. The file cannot settle it, because `exit_price` equals `stop_price` on every stop row.
6. **Session close when the final bars are missing.** `README.md` says "the close of the last bar in the session (the 15:59 bar)", the frozen specification says the 15:59 bar close, and 157 rows close earlier. No fallback rule is documented. This is the material item behind the FAIL.
7. **`risk_price` sign in the README.** The dictionary defines `risk_price` as "entry_price minus stop_price, in price, always positive". On the 10,091 short rows `entry_price` is below `stop_price`, so that expression is negative and cannot also be "always positive". The data use the absolute value throughout, which is what the frozen specification says. The README wording is wrong, the data are right.
8. **No documented tolerance.** The pack states no numeric tolerance for reconciliation anywhere. The tolerances used in this report are derived from the storage precision of each column and from the published precision of `cells.csv`, and they are stated in sections 3 and 7 and in the manifest. They are the auditor's, not the pack's.

## 10. Limitations

- **No price panel.** The four generation inputs listed in `hashes.txt` were not supplied. Nothing in this audit verifies that the trades are a correct execution of the rule against real one-minute prices. Every check is an internal consistency check on the record.
- **Gap and slippage cannot be independently recomputed.** `gap_R` is an input with no counterpart column: `exit_price` equals `stop_price` on all 8,473 stop rows, so the gap cannot be derived from the file. It was checked for sign, population, plausibility and consistency with the net C identity, and that is all that is possible here.
- **Rounding chain.** The stored columns are rounded from unrounded intermediates, so a row-by-row spreadsheet check will differ in the last digit on roughly half the rows. This does not affect any cell figure.
- **Small risks amplify noise.** The tightest stop in the record is 1.50 basis points (USDJPY 2017-12-26), where the round-turn cost alone is 0.706 R. Four trades carry a `cost_R` above 0.5. These are correctly computed but they are sensitive to any price error.
- **The record is a trade list, not a strategy.** No account simulation, position sizing, portfolio combination or pass-probability claim was checked or is implied. A PASS would establish nothing about profitability, and this is not a PASS.

## 11. Conclusion

The calculation layer is clean. 20,928 trades reconstructed independently, 0 material arithmetic discrepancies, a maximum absolute discrepancy of 1.138e-03 in `risk_bp` units (0.001138 basis points of price) and 8.510e-04 in R units, all of it explained by six-decimal price storage. All 36 published cell statistics reproduce within the half-unit of their last published digit. Structural integrity, the design/verdict boundary, the cost basis, the tick counts and the sign conventions all hold.

The record nonetheless fails on execution accounting. 157 session-close exits, 150 of them in the verdict window, close before the 15:59 bar in breach of the frozen exit rule, with no documented fallback. Those rows are not a random subset: their mean gross R is 3.9 standard errors away from the rest, and setting them aside would move GBPUSD's published net R model A by 28%. The deviation cannot be corrected or bounded without the price panel, so it remains unresolved.

Two secondary items would independently block a PASS: the pack documents no numeric tolerance at all, and the gap column, worth up to -2.71 R on a single trade and -21.09 R across the verdict window, has no counterpart in the file and cannot be reconstructed.

What would move this to CONDITIONAL PASS: a documented fallback rule for sessions whose final bars are missing, a statement of tolerance, and either the price panel or the generation inputs, so that the 157 exits and the 130 gaps can be checked against prices. What would move it to PASS: those, plus a re-run in which every session-close exit uses the 15:59 bar as the frozen specification requires.

This conclusion applies only to the reconciliation of the supplied records. It establishes nothing about statistical significance, profitability, execution viability or prop-firm suitability, and no such claim is made.

## 12. Verdict

FAIL
