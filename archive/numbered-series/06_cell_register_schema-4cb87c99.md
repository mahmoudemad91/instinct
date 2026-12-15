# The cell register: one immutable record per cell, and what it can and cannot recover

Audit of item 2 of the brief received 10 Dec 2026 02:39 (Telegram 87986350). This replaces the design in `04_register_design.md` and its COUNT RULE v1. The earlier version counted at the level of the ledger row, which is the level the historical programme used and the level at which the count became unfalsifiable. This one counts at the level of the cell.

Read-only with respect to the record: no test run, no cell added, no past verdict revisited.

---

## 1. The change in one paragraph

The historical count was a number in a row: a family row said "126 cells" or "333 cells" and the total was the sum of those statements. That works only while one person keeps the running total in their head, and it failed in five distinct ways (section 6). The replacement records every cell as its own row, with the parent family and experiment, the hash and timestamp of the specification that was frozen before the run, the full specification, the data window, the status, the count and the threshold in force at the time, the result, and every later correction. The total is then a query, not a memory. The rule that decides which statuses enter the total is in section 4 and is executable in `register_count.py`.

---

## 2. The unit

**A cell is one distinct parameterisation inside a family that was run: one instrument, one signal configuration, one entry rule, one exit rule, one cost model.** It is not a trade and it is not a family.

The boundary between two cells is the point at which the parameterisation differs in a way that could change the result. The rule the register applies, and the rule the historical record did not apply consistently:

- Different instrument, same rules: **two cells.**
- Same instrument, different parameter value (width, lookback, exit hour, threshold, hold): **two cells.**
- Same cell, different evaluation window (train only, then validation): **one cell**, with the windows recorded in the data fields and both results in the result history.
- Same cell, re-run after a code fix: **one cell**, with the re-run recorded as a correction and the original result retained.
- Same idea, different specification written after seeing the first result: **two cells**, with the second marked as superseding the first, and both in the count.

The last line is the one the historical programme got wrong most often. T549 extended T543's grid from 126 to 333 cells because a lead had appeared, and T550 ran a 189-cell mirror arm to test that lead. All 648 of those cells are real tests and all 648 belong in the count. Nothing about them being generated after a result makes them disappear; it makes them more expensive, which is the point.

---

## 3. Fields

One row per cell. The identifier is assigned at registration and never reused.

### 3.1 Identity and parentage

| Field | Type | Meaning |
|---|---|---|
| `cell_id` | text, immutable | Assigned at registration, format `C0001`. Never reused, never renumbered. |
| `experiment_id` | text | The experiment this cell belongs to. An experiment is one hypothesis being tested; it may contain several cells (instruments, parameter values). Format `X0001`. |
| `family_id` | text | The family whose multiplicity correction this cell sits inside. Format `F0001`. A family has one fixed maximum size, declared at its first registration. |
| `mechanism_id` | text | The economic or statistical mechanism being tested. Cells sharing a mechanism are not independent evidence, whatever their family. Format `M0001`. |
| `supersedes` | text, nullable | The `cell_id` this one replaces. |
| `superseded_by` | text, nullable | Set on the older cell when a replacement is registered. |
| `registered_by` | text | Who registered it. |

### 3.2 Pre-registration

| Field | Type | Meaning |
|---|---|---|
| `prereg_sha256` | char(64) | SHA-256 of the specification document as frozen. |
| `prereg_ts` | timestamptz | When the hash was recorded. This is the timestamp that matters; a document's own date is not evidence. |
| `prereg_path` | text | Where the frozen document lives. |
| `prereg_amendments` | jsonb | Ordered list of `{ts, sha256, reason, result_seen_at_the_time}`. An amendment after a result was seen is recorded as such, and makes the cell a candidate for reclassification as a new cell. |

`result_seen_at_the_time` is the field that makes the difference between a specification fix and an adaptive test. The historical record has four cases where it was true and the change was recorded as an amendment rather than a new cell: T645 (new promotion bar), T666 (amended pass bar, stated in its own first line), T708 and T711 (the median gate found defective in both directions). Under this schema each of those is a new cell.

### 3.3 Specification

Stored as structured fields, not prose, so that two cells can be compared mechanically. Minimum set:

| Group | Fields |
|---|---|
| Instrument | `instrument`, `venue`, `quote_currency`, `contract_type` (spot, CFD, future), `point_value` |
| Signal | `signal_family`, `signal_params` (jsonb), `lookback`, `threshold`, `signal_timestamp` (the exact clock time at which the signal is complete) |
| Entry | `entry_rule`, `entry_timestamp`, `entry_price_basis` (next bar open, close, limit), `max_slippage_bp` |
| Exit | `exit_rule` (time, target, stop, signal flip), `exit_params` (jsonb), `exit_timestamp`, `same_bar_resolution` (which of stop and target wins when both are touched in one bar) |
| Risk | `stop_distance_rule`, `size_rule`, `max_positions`, `reentry_allowed` |
| Cost | `cost_model`, `cost_source`, `spread_bp`, `commission_per_round_turn`, `financing` |
| Sessions | `session_definition` (exchange timezone and hours), `holiday_calendar` |

`signal_timestamp`, `entry_timestamp`, `exit_timestamp` and `same_bar_resolution` are mandatory and not defaulted. Every look-ahead defect found in this programme so far was a defect in one of those four fields: the stored gate series at T575, the daily-versus-intraday resampling at T749, the RSI exit at T754, and the weekly execution question in N402. A schema that makes them explicit makes the defect visible before the run instead of after it.

### 3.4 Data window

| Field | Type | Meaning |
|---|---|---|
| `train_start`, `train_end` | date | The window used to choose anything. |
| `eval_start`, `eval_end` | date | The window the verdict is read on. |
| `holdout_start`, `holdout_end` | date, nullable | Untouched at the time of the run. |
| `data_version` | text | Hash or tag of the price panel used. |
| `eval_window_prior_reads` | integer | How many earlier cells were evaluated on this same window. This is the field that says whether the window is still a holdout. For 2016-2025 it is large, and the appendix to the hypothesis audit gives the count. |

`eval_window_prior_reads` is not decoration. It is the field that would have prevented the 2016-2025 window from being described as held out after the eighth family had been tested on it.

### 3.5 Status, count, threshold

| Field | Type | Meaning |
|---|---|---|
| `status` | enum | Section 4. |
| `count_in_M` | boolean, derived | Section 4's rule, computed from status. Never entered by hand. |
| `m_at_registration` | integer | The family's size at the moment this cell was registered. |
| `m_max_declared` | integer | The family's declared maximum. Fixed at the family's first registration. |
| `threshold_t` | numeric | The t-statistic threshold in force for this cell, computed as `norm_ppf(1 - 0.05 / m_max_declared)` for a closed family. |
| `threshold_basis` | text | Which rule produced the threshold. Never blank. |

### 3.6 Result and correction history

| Field | Type | Meaning |
|---|---|---|
| `run_at` | timestamptz | When the result was computed. |
| `result_file` | text | Path or hash of the output. |
| `n_obs` | integer | Observations the statistic was computed on, plus `n_eff` and the method used to estimate it. |
| `result_stat` | numeric | The statistic the threshold is compared against. |
| `result_verdict` | text | `pass`, `fail`, `inconclusive`, `not_run`. |
| `result_history` | jsonb, append-only | Every later recomputation, correction or re-reading, each with timestamp, reason and whether a result had been seen before the change. |

`result_history` is append-only and is never edited. A correction that changes a verdict adds an entry; it does not overwrite the previous one. This is the field that would have preserved the 24 rows withdrawn at T575 as history rather than removing them from view.

---

## 4. Status taxonomy, and which statuses enter the count

One rule generates the whole table: **a cell is in the count if and only if a statistic was computed and was available to a human decision.** The rule is about what was available to the person deciding the next step, not about what survives on disk. That is why a missing file does not remove a cell and a withdrawal does not remove one either.

| Status | Meaning | In count? | Why |
|---|---|---|---|
| `registered` | Pre-registered, not run. | **No** | No statistic existed. This is the distinction you asked for between registered-never-run and result-examined. |
| `run_unexamined` | Computed, output exists, nobody read it. | **Yes** | The statistic was available. Whether anyone looked is not verifiable and not the standard. |
| `run_examined` | Computed and read. | **Yes** | The ordinary case. |
| `abandoned_unrun` | Registered, then abandoned before running (missing data, blocked instrument). | **No** | No statistic. Recorded with the reason so it is not re-registered by accident. |
| `withdrawn` | Result examined, then withdrawn for a defect. | **Yes** | It was a test. T575's 24 rows are here and stay here. |
| `superseded` | Replaced by a corrected cell. | **Yes** | The original was run. The replacement is a separate cell, also in the count. |
| `record` | Not a test: a correction, a method note, a diagnostic, a restatement of an earlier row. | **No** | Nothing was tested. |
| `blocked` | Registered, cannot run for a stated external reason. | **No** | No statistic. T137 is here (no FOMC calendar). |

Five edge cases the rule settles, each of which came up in this record:

1. **A cell run, then withdrawn for look-ahead.** In the count. Withdrawal is a statement about the result's validity, not about whether a test happened. Counting it out would let a programme shrink its own family by finding defects.
2. **A cell registered, then found to be a duplicate of an earlier cell.** Not in the count as a second test; the earlier cell stays. Recorded as `record` with a pointer to the duplicate.
3. **A cell run twice on the same data after a code fix.** One cell. The re-run is a correction in `result_history`. If the fix changed the specification rather than the implementation, it is two cells.
4. **A simulation grid used to check a method rather than to test a hypothesis.** `record`, not in the count. The inventory identified 92 cells of this kind in five absent families.
5. **A cell whose result was never written down but whose number was quoted in a message.** In the count. The quote is evidence the statistic existed.

The rule has one direction of failure, and it is the safe one: it can only overcount relative to a strict reading, because it counts anything that could have been read. An overcount raises the threshold, which is the conservative direction. A count that can shrink is what produced the problem.

---

## 5. Demonstration: can the historical count be reconstructed?

You asked for this to be shown rather than asserted. It cannot, and here is the attempt and the reason.

### 5.1 Four attempts, four answers

| Basis | Cells | Bar at 5 percent one-sided | What it is |
|---|---|---|---|
| Every cell-level row on disk, no dedupe | 2,785 | 4.1324 | Overcounts: the same cell appears in a train file and a validation file. |
| On-disk cells, deduplicated | 2,127 | 4.0700 | The part rebuildable from files alone, across 44 families. |
| Counts stated in the ledger prose, distinct families | 1,726 | 4.0211 | 28 rows state a count; restatements and false positives removed. |
| Documented running total | 6,654 | 4.3283 | The number the programme actually used. |

The five quantities, each with its own basis, and never combined into one word:

| Quantity | Value | Basis |
|---|---|---|
| Documented running total | 6,654 | the record's own last count, 9 Dec evening |
| File-only basis, deduplicated | 2,127 | distinct parameterisations across 44 families on disk |
| Prose basis, distinct families | 1,726 | 28 ledger rows that state a count |
| Union of file and prose evidence | 2,773 | 1,726 + 2,127 less the 1,080 cells that appear in both |
| Distance from the file-only basis to the documented total | 4,527 | 6,654 less 2,127 |
| Distance from the union to the documented total | 3,881 | 6,654 less 2,773 |

The two distances are different numbers and neither is "the gap" on its own. 4,527 is how much of the record has no file behind it. 3,881 is how much has neither a file nor a stated count behind it. The second is the one that matters for reconstruction, because a cell with a stated count is at least identifiable; the first is the one that matters for auditing, because a cell without a file cannot be re-run.

The width of the evidence interval, from 2,127 to 2,773, is itself the finding: it is the part of the record that cannot be checked even against itself.

### 5.2 Why the gap cannot be closed

Four structural facts, each independent, each sufficient on its own to block an exact reconstruction.

1. **No cell-level file carries a trial id.** Every match between a file and a ledger row was made by arithmetic on the parameter shape: this file has 126 rows, that row says 126 cells, and the widths and exits agree. That is inference, not attribution. With no key, a cell cannot be tied to the row that authorised it, so it cannot be tied to its run date, its pre-registration or its family.
2. **No file carries a usable run date.** 2,125 of the 2,127 cells sit in files last written on 9 December, two in a file from 7 December. The timestamps record when a directory was rebuilt, not when a test ran. So the register cannot place a single cell in time from the files, and time is what separates the pre-8-December family from the post-8-December one.
3. **The largest component has no files at all.** Between the last count on 7 December (~1,231) and the first on 8 December (5,771) about **4,540 cells** appear. The only explanation in the record is that the figure was inherited from a predecessor register. No document itemises them, no file contains them, and for most of them no family name survives. This single block is larger than the entire on-disk evidence base.
4. **Most rows never stated a count.** The ledger has 764 rows and 28 of them state a usable cell count. A row that says "run, dead" with no count cannot be expanded into cells, and the cells it hides are in neither of the two numbers above.

### 5.3 What that means for the count

Three statements, in the order they matter.

1. **The historical count is a lower bound: M is at least 6,654.** The record says 6,654 were run, and a missing file does not un-run a test. Nothing in this demonstration lowers that number.
2. **The recoverable subset is not the count.** 2,127 cells are evidenced. Using them would give a bar of 4.07, which is laxer than the bar the programme actually applied, and it would be laxer *because the evidence was lost*. A correction must never move in that direction.
3. **The register records every basis and labels which is which.** The count field for the historical block carries `6,654 documented, of which 2,127 evidenced by files, 2,773 by file or prose, 3,881 with neither, 4,527 with no file`, with each basis attached to its own number. A future reader can then see that the total is a floor and why, instead of inheriting a bare integer.

### 5.4 What would close it

Only one thing: an external copy of the predecessor register, or the memory of whoever ran it, covering the ~4,540 cells from 7 to 8 December. Without that, the gap is permanent, and the honest register entry is the label rather than a guess. If you can obtain the predecessor's file, the register's import step 1 is to load it and re-derive the total; nothing else in the schema changes.

---

## 6. What the register records about the historical block

The historical cells are entered as a single imported block with a special status, not as invented rows.

```
family_id   F0000
status      withdrawn   (in count)
note        imported from the documented running total; no cell-level record exists
cells       6654
basis       5771 (8 Dec 04:32) -> 6214 (9 Dec 00:05) -> 6654 (9 Dec evening)
evidenced   2127 on disk across 44 families
no_file     4527   (6,654 less the 2,127 evidenced by files)
no_basis    3881   (6,654 less the 2,773 evidenced by file or prose)
inherited   ~4540  the 7-8 December block, the largest component of both
```

The block is in the count because the tests happened. It is labelled because it cannot be itemised. If a cell from that block is later identified, it is registered as its own row and the block's `cells` field is reduced by one with an entry in `result_history`, so the total never moves without a reason attached.

---

## 7. Template and executable rule

Two files accompany this document.

`cell_register_template.csv` is the header plus one fully populated example row (N101 as a cell, with its specification, its data window and its threshold). It is a template, not a record: the numbers in the example row are placeholders where a run would fill them.

`register_count.py` reads a register CSV and prints the count, the per-family counts and the thresholds. The counting rule is implemented as code so that it cannot drift from the prose in section 4:

```
python3 register_count.py cell_register.csv
```

It refuses to run if any row has a blank `status`, a blank `threshold_basis`, a `count_in_M` value that disagrees with the status, or a `m_max_declared` that differs between two rows of the same family. Those four refusals are the four ways the historical count went wrong.

---

## 8. What this does not fix

- **It does not recover the 4,527 cells with no file, nor the 3,881 with neither a file nor a stated count.** Section 5.4.
- **It does not make the historical verdicts valid.** A register records what happened; it does not repair a correction that was never validly applied. That is the adaptive-testing audit.
- **It does not decide the bar.** The threshold column carries whatever rule the family declares; the choice between the closed-family threshold and the historical one is in section 6.4 of the adaptive-testing audit.
- **It does not police the specification.** It records the specification and the timestamp. Whether a specification is coherent is the hypothesis audit's job, and a coherent-looking hash of an incoherent spec is still an incoherent spec.
- **It does not stop a future adaptive test.** It makes one visible: an amendment with `result_seen_at_the_time` set to true, or a family whose size grows past `m_max_declared`, is the signal, and the register raises it rather than preventing it.
