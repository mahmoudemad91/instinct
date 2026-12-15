# Corrected and completed audit

Correction and completion of the audit delivered at 02:42 on 10 December 2026, answering Telegram 88018254 and 88018258. Prepared 10 December 2026, Cairo.

**This document is documentary work only.** No backtest was run, no parameter was optimised, no new statistic was computed on the 2016-2025 window, no holdout data was inspected, no trade was placed, no new cell or experiment was registered, and no historical verdict was changed. Nothing below is authorisation to run anything.

**Restrictions carried into the document, and stated where they bind:**

- No backtests.
- No parameter optimisation.
- No new statistical calculation using the reserved window.
- No holdout inspection.
- No trading.
- No new cells or experiments.
- No changes to historical verdicts.
- No completion claim without documentary evidence.
- The 2016-2025 window stays RESERVED. The earlier provenance sweep is not authorisation to inspect it. It establishes only what has already been read.

**Sources.** The ledger of 764 rows (T001 to T764), `systems/backlog_prereg.md`, `prereg_vwap.md`, the housekeeping report delivered 10 Dec 02:41, and the two companion audits delivered 10 Dec 02:42 (`05_adaptive_multiplicity_audit`, `06_cell_register_schema` in its revised form, `07_hypothesis_audit`). Every figure below is either quoted from those sources or is arithmetic on figures quoted from them, and the arithmetic is shown.

---

## 0. What this revision corrects

Eight corrections. The first is the one he caught.

| # | What the earlier version said | What is correct | Where |
|---|---|---|---|
| 1 | The distance from the union of evidence to the documented count is 4,527. | It is 3,881. 4,527 is 6,654 less the file-only basis of 2,127. Both numbers are stated with their own basis from here on. | Section 2 |
| 2 | The ~4,540 inherited block from 7 to 8 December is the largest component of both distances. | It cannot be a component of both. At most 3,881 cells have neither a file nor a stated count, so at least 659 of the inherited block must have one or the other. The line is withdrawn and the arithmetic is shown. | Section 2.4 |
| 3 | The historical cells are entered as one imported block of 6,654 cells under family F0000. | The historical block is an explicit exception to the cell-level schema, held in three aggregate record types, and the register contains at most 2,127 individually identified historical rows. | Section 3 |
| 4 | Six retained cells, four mechanisms, at most two findings. | Six cells, five mechanisms, two economically distinct blocks. The "four mechanisms" count left N501 unassigned, and the "two findings" figure was not derived from the mapping. Both are replaced by the derivation. | Section 4 |
| 5 | The optional-stopping comparison. | The comparison was complete in the document; the Telegram message carrying it was truncated. It is now stated in full, in one table, with the three distinct practices separated. | Section 1.5 |
| 6 | The housekeeping was a recommendation with a power table. | Rebuilt as per-family status: what remains unresolved, the evidence needed for closure, and whether closure needs a new test or only documentary work. | Section 5 |
| 7 | For N201, "at closed-family threshold 2.394 an edge ratio of 0.37 would be needed". | 2.394 on 75 observations needs 0.276. 0.37 is the Design A bar, 3.176 on 75. The removed verdict is unaffected because the gap is a factor of five to seven on every bar; the label was wrong. | Section 7.3 |
| 8 | The provenance figures were carried as a single set. | Two counts with different bases: 116 rows report a 2016-2025 statistic in the sweep, and an independent grep of the note, family and decision fields finds 81 rows naming 2016, of which 25 say "validation 2016". Neither is used as the other, and the family correction uses 116. | Section 1.2 |

One further correction is not mine to make and is stated as an open item: whether the historical block exception in section 3 is acceptable is his decision, not the audit's. Section 8 carries it as blocker 3.

---

## 1. Corrected multiplicity and adaptive-testing audit

### 1.1 The answer in six lines

1. Dynamic Bonferroni is not a valid familywise procedure when the family size is a function of the results. The arithmetic is fine; the randomness of the count is what breaks it.
2. The family size in this programme was a function of the results, and the record shows it directly rather than by inference.
3. Optional stopping is not the defect. Under a fixed family with a fixed threshold, stopping early costs nothing in familywise error. It is fatal only in combination with a running threshold, which is the case here.
4. None of the four procedures can be applied backwards. Three of them need a commitment made before the results were seen, and the commitment was not made.
5. The honest statement is that the historical verdicts are selection-biased, that the 4.3283 bar is a per-verdict threshold and not a 5 percent programme guarantee, and that the documented count of at least 6,654 is a floor on a correction that cannot now be completed.
6. One procedure can govern the next cycle, and only if the family is closed at registration and never extended.

### 1.2 The record shows the family was not fixed

| Practice | Where it appears | Why it breaks a fixed-family correction |
|---|---|---|
| Hypothesis generation from results already seen | The 13 cells were written after reading all 764 rows. T704 to T713 were written after the direction document was read. T566 was a proxy instrument chosen because the named one was unavailable. | The hypotheses that exist are the ones the record suggested. The count is a dependent variable. |
| Adaptive expansion mid-run | T543 stated 126 cells across 14 instruments. T549 then ran 333 cells across 37 instruments because a lead had appeared. T550 then ran a 189-cell mirror arm to test that lead. T525's nine yen cells were found inside the grid and restated later at T758. | The number of tests grew because of what earlier tests showed. |
| Screening on the evaluation window | T528 is a parameter screen on the live book run on validation 2016-2025 across 12 width and exit combinations. T537 pre-screened three candidate mechanisms on the same data. | A screen that reads the evaluation window turns the later verdict on that window into a selection from a larger set. |
| Criterion changed after a result | T645 replaced the promotion bar. T666 states in its own first line that the pass bar was amended after seeing a result. T708 and T711 found the median gate defective in both directions and replaced it. T728 added a geometry test after T726. | Changing the statistic after seeing the number is the clearest form of adaptive testing. Verdicts on either side of the change are not one family. |
| Data-dependent continuation and closure | Families closed the night they were run (T515, T574, T575 to T599); extended when a lead appeared (T549); abandoned when it did not. | Continuing or stopping on the result is what a sequential or online procedure exists to price. Here it was unpriced. |
| Withdrawal of examined results | T575 withdrew 24 rows after a look-ahead defect in the stored gate series. | A withdrawn test was still run and read. Removing it shrinks the family by finding defects in it. |
| Repeated inspection of one window | 2016-2025 was read at T483 onward for the book, at T528 for the screen, at T557 for the cut comparison, at T646 for the ordinary-day audit, at T722 for the rank form, at T733, T746 and T749 for the three-window verdicts, and at T754 to T759 for RSI(2). | Each read is an opportunity to learn from that window. It is not a holdout for any family tested on it. |

The 764-row ledger is itself 764 opportunities to notice a pattern. A hypothesis written after reading it is a hypothesis generated from the data. That does not make it wrong. It makes its p-value wrong, and it makes the number of tests larger than the number of cells that will be run.

### 1.3 Dynamic Bonferroni: the arithmetic

Recompute the threshold from the current count and reject test t if its p-value is at most alpha divided by M_t.

If M is fixed before the first test, the union bound gives total error at most alpha whatever the dependence between tests. If M_t grows, the permitted error is the sum of the running thresholds, alpha times the harmonic number:

| Tests run | Total permitted false-positive probability |
|---|---|
| 5 | 0.114 |
| 13 | 0.159 |
| 14 | 0.163 |
| 26 | 0.193 |
| 50 | 0.225 |
| 100 | 0.259 |

The nominal 5 percent becomes 15.9 percent over 13 tests and 25.9 percent over 100. The first test under this rule has M = 1 and therefore a threshold of alpha itself, so the earliest tests get the laxest levels, and those are the tests that decide what is tested next.

The failure condition is precise: **a threshold recomputed from a count that the results can change.** Two neighbouring cases are fine and are often confused with it. If you commit to 13 cells before the first test and set 0.05/13 from the start, that is fixed Bonferroni and it is valid. If you commit to 13, run them at 0.05/13, and add a 14th at 0.05/14, the 14th is not covered and the family guarantee covers the 13 and only the 13.

### 1.4 The four procedures against the conditions that actually hold

The conditions a valid procedure needs:

- **C1.** The set of hypotheses is fixed before any of their data is examined, or the procedure prices the cost of adding hypotheses.
- **C2.** Each hypothesis's error budget is committed before its result is known.
- **C3.** The number and timing of looks at each hypothesis is fixed in advance, or the procedure prices additional looks.
- **C4.** The dependence between tests is arbitrary, with a procedure valid under arbitrary dependence, or known.

| Procedure | What it controls | Needs | Valid under an adaptively growing family? | Available for this history? |
|---|---|---|---|---|
| Fixed maximum family size (Bonferroni at a declared M_max) | Familywise error at alpha for a closed family of at most M_max tests, under any dependence | C1, C2. M_max declared before the first test. | No. A test added beyond M_max voids the guarantee for the family. | No. The final size is unknown and is at least 6,654. A cap cannot be declared retrospectively. |
| Alpha spending, group sequential | Type I error for **one** hypothesis across a fixed set of looks, via a pre-specified spending function | C2, C3. Spending function and look schedule fixed in advance. It is not a multiplicity procedure on its own and must be combined with a family correction. | The question does not apply cleanly: it handles looks, not tests. | No. Looks were nightly and data-dependent, and no spending function exists to recover. |
| Online familywise control (alpha-investing and generalisations) | Error over an arbitrary, possibly infinite, adaptively ordered sequence of hypotheses. Alpha-investing controls the expected proportion of false discoveries; the generalised family gives familywise-type control. | C2 only. Each level is set and its wealth spent before its p-value is seen. Wealth is finite. | **Yes. This is the only class built for it.** | No for the past: levels were never committed. **Yes for the future**, which is the only place it can be used. |
| Dynamic Bonferroni | Nothing when the count is a function of the results; equal to fixed Bonferroni when the count is fixed in advance | C1 with a count that cannot move | No. Section 1.3 gives the arithmetic. | No. |

Two consequences follow. The class that matches the problem, online control, is also the class that cannot be applied backwards, because its validity comes from spending a budget before seeing each result, and no budget was ever recorded. The class that is easy to apply backwards, fixed Bonferroni at a large M, needs an M that was never declared and cannot now be recovered; section 2 shows the count is known only as a floor.

### 1.5 Optional stopping, adaptive generation and repeated inspection are three different things

The comparison he asked to have completed, with the three practices separated, because they carry different consequences and only one of them is fatal here.

| Practice | Definition | Effect on familywise error under a **fixed** threshold | Effect under a **running** threshold | What the record shows | Consequence for the repair |
|---|---|---|---|---|---|
| Optional stopping | Stopping the family when a result appears, rather than running a pre-set number of tests | None on familywise error. Each test is conducted at alpha/M and the union bound holds whatever the stopping rule. It does bias the **reported effect size** upward for the test stopped on. | Fatal. The stopping rule selects the tests run while M was small, which carry the laxest thresholds, so the harmonic sum becomes an achievable error rather than a bound. | Families closed the night they were run (T515, T574, T575 to T599) and extended when a lead appeared (T549). | A closed family may stop early. No spending function is needed. A running count cannot be saved by any stopping rule. |
| Adaptive hypothesis generation | The next hypothesis is written after reading earlier results, so the set of hypotheses depends on the data | Not controlled by any of the four procedures. The count is random, and the hypotheses are drawn from the same data that will test them. | Same, and worse: the laxest-threshold tests are also the ones that steer generation. | All 13 cells were written after reading the 764 rows. T704 to T713 after the direction document. T566 after the named instrument was found unavailable. | Cannot be corrected away. It is priced by a correction that counts the prior reads (section 7.4), and it must be stated as a property of the set. |
| Repeated inspection of the same data | Looking at the same window again, for a different family or a different question | Not controlled by Bonferroni at all, which prices tests, not looks at a common sample. | Same. | 2016-2025 read at T483 onward, T528, T557, T646, T722, T733, T746, T749, T754 to T759; 116 rows report a statistic on it. | A result on a repeatedly read window is a re-read. It is not a confirmation, whatever threshold it clears. |

The single sentence that follows: the defect is not that the programme stopped when it had an answer. It is that the threshold moved while it was stopping, and that the hypotheses were drawn from the window that would judge them.

### 1.6 The six historical events, one line each

| Event | What happened | Which defect it is |
|---|---|---|
| T549 | Extended T543's 126-cell, 14-instrument grid to 333 cells across 37 instruments because a lead had appeared | Adaptive expansion. The count changed because of a result. |
| T550 | Ran a 189-cell mirror arm to test the lead T549 produced | Adaptive expansion, second stage. Both sets of cells are real tests and both stay in the count. |
| T645 | Replaced the promotion bar | Criterion change after a result. Verdicts before and after are not one family. |
| T666 | Amended the pass bar, stated in its own first line | Criterion change after a result, disclosed in the row. |
| T708 | Found the median gate defective in one direction and replaced it | Procedure change after a result. |
| T711 | Found the same gate defective in the other direction and replaced it | Procedure change after a result. |

### 1.7 Which historical results can and cannot retain a 5 percent interpretation

| Class of result | Can it retain a 5 percent familywise interpretation? | Why |
|---|---|---|
| Any programme-level claim covering all 6,654 or more trials | No | The count moved with the results in five documented places, so no Bonferroni-style threshold computed from it is a valid familywise procedure. |
| A verdict inside a family whose count was fixed at registration and never extended, where the verdict was read once at that threshold | **Yes, for that family only**, as a Bonferroni test of that family at that threshold | This is the 78 preregistered rows, provided the family they belong to was not later extended and the row was not re-read at a different bar. It is a per-family statement and cannot be pooled with anything else. |
| A verdict in a family later extended or re-barred (T543 to T549, T550; anything before and after T645, T666, T708, T711) | No | The threshold under which it was read is not the threshold of the family it ended up in. |
| A verdict on 2016-2025 in any family | No, as a confirmation | 116 rows report a statistic on that window. Even a valid correction would make it a re-read with a price, not an out-of-sample result. |
| A withdrawn result (T575's 24 rows) | No as a finding; **yes as a test in the count** | It was run and read. It belongs in M, which makes the bar stricter, not laxer. |
| A result whose specification was found defective (T489's V1 reading, T614's hard-coded threshold, T615's degenerate stop) | No | The statistic does not correspond to the stated hypothesis. |

What the programme may say: it examined at least 6,654 distinct trials under a 4.3283 bar derived from that count; the count is a floor; the correction was not a valid familywise procedure for the programme as a whole, so the bar is a per-verdict threshold and not a guarantee; verdicts on either side of a criterion change are not one family; and any verdict on an already-read window is a selection.

What it may not say: that the programme is significant at 5 percent after correcting for 6,654 trials; that the family is familywise controlled; that the 13 new cells inherit a programme-level guarantee from the 4.3 bar.

### 1.8 The limit of any correction, stated plainly

A correction prices the search, not the generation. Counting 6,654 cells, or 122 cells and 116 window reads, prices how many times a statistic was computed. It does not price the fact that the hypotheses were written by someone who had read the answers on the same instruments. That is why the honest ceiling on any result from this programme is "survives a correction for having been looked for", not "confirmed".

### 1.9 What a real guarantee would cost the next cycle

Five commitments, all made before the first cell runs:

1. Declare the family by cell ID before any of them is run. M_max is that number, and it is small: 5 or 6 on the current mapping.
2. Set the threshold once at alpha divided by M_max and hold it. No recomputation.
3. One look per cell. Any interim look is an alpha-spending design declared with its spending function before the first look.
4. Any hypothesis generated after the declaration is not in this family. It goes into an online procedure with its recorded wealth spend and is never pooled with the closed family.
5. A withdrawn cell stays in the count. A replacement is a new cell, which grows the family and voids the guarantee, and that must be recorded as such.

Cost: M_max of 6 gives a bar of 2.394 in edge-ratio terms (2.35 standard errors), laxer than the historical 4.3283 because the family is smaller. M_max of 5 gives 2.576. That is the whole benefit of closing the family, and it is a claim the programme can defend in front of anyone, which the 6,654 is not.

---

## 2. Corrected historical count reconciliation

### 2.1 The five quantities, each with its basis

| Quantity | Value | Basis, and how it was produced |
|---|---|---|
| Documented running total | **6,654** | The record's own last count on 9 December evening. This is the number the programme used to set its bar. |
| File-only evidence, deduplicated | **2,127** | Distinct parameterisations across 44 families, counted from the cell-level result files on disk, with the same cell appearing in a train file and a validation file counted once. |
| Prose evidence | **1,726** | Cells stated as counts in ledger prose: 28 rows state a usable count. Restatements and false positives removed. Of these, 1,080 also appear in the files. |
| Overlapping evidence | **1,080** | Cells evidenced both by a file and by a stated count in the ledger prose. |
| Combined recoverable evidence | **2,773** | 2,127 + 1,726 - 1,080. |

Two distances follow, and they are different questions:

| Quantity | Value | Basis |
|---|---|---|
| Documented cells with no file behind them | **4,527** | 6,654 - 2,127 |
| Documented cells with neither a file nor a stated count behind them | **3,881** | 6,654 - 2,773 |

Neither number is "the gap". 4,527 is how much of the record has no file behind it, which is what matters for audit, because a cell with no file cannot be re-run. 3,881 is how much has neither a file nor a stated count, which is what matters for reconstruction, because a cell with a stated count is at least identifiable.

### 2.2 The correction, and the identity check that shows it holds

The error was this: 4,527 was presented as the distance from the union to the documented total. It is not. It is 6,654 less the file-only basis. The union is 2,773, so the distance from the union is 3,881.

The two distances are not independent of each other, and the identity is the check:

- Prose-only cells: 1,726 - 1,080 = **646**.
- File-only cells: 2,127 - 1,080 = **1,047**.
- Union: 1,047 + 1,080 + 646 = **2,773**. Holds.
- No-file cells: 646 prose-only + 3,881 with neither = **4,527**. Holds.
- No-prose cells: 1,047 file-only + 3,881 with neither = **4,928** = 6,654 - 1,726. Holds.

So the record partitions into four disjoint parts, and every one of the five named quantities is a sum of them:

| Part | Cells | File? | Stated count? |
|---|---|---|---|
| A | 1,047 | yes | no |
| B | 1,080 | yes | yes |
| C | 646 | no | yes |
| D | 3,881 | no | no |
| Total | 6,654 | | |

The width of the evidence interval, 2,127 to 2,773, is itself a finding: it is the part of the record that cannot be checked even against itself. The recoverable subset must never be used as the count, because a smaller M produces a laxer bar (4.0700 at 2,127 against 4.3283 at 6,654), and it would be laxer because the evidence was lost. A correction must never move in that direction.

**6,654 is preserved as the documented historical lower bound.** Nothing in this reconciliation changes it, and nothing found so far justifies changing it.

### 2.3 Why the count cannot be closed

Four structural facts, each independent, each sufficient:

1. **No cell-level file carries a trial id.** Every match between a file and a ledger row was made by arithmetic on the parameter shape: this file has 126 rows, that row states 126 cells, and the widths and exits agree. That is inference, not attribution. A cell therefore cannot be tied to the row that authorised it, nor to its run date, its pre-registration or its family.
2. **No file carries a usable run date.** 2,125 of the 2,127 cells sit in files last written on 9 December, two in a file from 7 December. The timestamps record when a directory was rebuilt, not when a test ran.
3. **The largest component has no files at all.** Between the last count on 7 December (~1,231) and the first on 8 December (5,771), about 4,540 cells appear. The only explanation in the record is inheritance from a predecessor register. No document itemises them and for most of them no family name survives.
4. **Most rows never stated a count.** 764 rows, 28 with a usable stated count. A row that says "run, dead" with no count cannot be expanded into cells.

### 2.4 The inherited block: the arithmetic does not hold as stated, and here is why

The revised schema says the ~4,540 inherited block is "the largest component of both" distances, meaning the no-file set and the no-count set. It cannot be. The block is 5,771 - 1,231 = 4,540 cells. The no-count set is 3,881 cells. A set of 4,540 cannot be a subset of a set of 3,881.

Two readings are possible and they have different consequences.

- **Reading one, the block is a subset of the documented total.** Then at least 4,540 - 3,881 = **659** of its cells must have a file or a stated count behind them, because only 3,881 cells in the whole record lack both. The block is then still the largest single component of the documented total, but it is not a component of the no-count set, and the register must not label it as one.
- **Reading two, the two running totals are not on the same basis.** If the 5,771 figure counted restatements, or if the 1,231 was a partial count, then the increment is not a count of new cells and the 4,540 is an artefact of subtracting two numbers that measure different things. On that reading the block has no defensible size at all and must be carried as "unquantified" rather than as a number.

The document does not have the evidence to choose between them. What it can say is that the "largest component of both" line is wrong under either reading, that 4,540 also exceeds the no-file figure of 4,527, and that resolving it needs the four running totals (1,231 on 7 December, 5,771 on 8 December 04:32, 6,214 on 9 December 00:05, 6,654 on 9 December evening) re-read against the rows that produced them. That is blocker 2 in section 8. Until it is resolved the register carries the block with a stated basis and no claim about which distance it belongs to.

---

## 3. Honest cell-register design, including the unrecoverable historical records

### 3.1 What the schema does, and the one place it overreached

The revised schema does what was asked: one immutable row per cell, with parent family and experiment, the hash and timestamp of the specification frozen before the run, the full structured specification, the data window, the status, the count and threshold in force, the result, and an append-only correction history. The total becomes a query rather than a memory, and the counting rule is executable.

The overreach was section 6: a single imported block, family F0000, status `withdrawn`, `cells 6654`. A block that asserts 6,654 cells while containing none of them is a count with a record's clothing. It does not satisfy one immutable record per cell and it must not pretend to.

### 3.2 Three classes of historical record, held separately

| Class | What it is | How many | How the register holds it |
|---|---|---|---|
| **Individually identified** | A cell whose parameterisation is in a file on disk: instrument, signal parameters, entry, exit and cost are all readable. Identity is the parameterisation. Attribution to a ledger row, a run date and a pre-registration is **inferred or absent**, and the row says so. | 2,127 deduplicated | One row each, `provenance = reconstructed_file`, with `attribution = arithmetic_match`, `run_at = null`, `prereg_sha256 = null`, and a `confidence` field recording that the family link is inferred from a parameter-shape match. The cell_id is assigned now, in the C-series, and is explicitly not a historical identifier. |
| **Family-level stated count** | A number stated in ledger prose for a family: "126 cells", "333 cells". The count is evidence that cells existed. The individual cells cannot be recovered, and inventing parameterisations to fill the gap would be fabrication. | 1,726 stated, of which 1,080 overlap class 1, leaving 646 that exist only as prose | One row per statement, `record_type = historical_family_statement`, carrying the ledger row, the family name as written, the stated count, the basis text, and `cells_identified` = how many of that count have been matched to class 1 or later identified. Not expanded into cells. |
| **Documented residual** | Cells counted in a running total with neither a file nor a stated count. The 7 to 8 December block is the largest part of this as the record stands, subject to the arithmetic in section 2.4. | 3,881 in total, including that block | One row per period, `record_type = historical_residual`, carrying the period, the count, the basis (which two running totals it was derived from), and `cells_identified`. Not expanded into cells. |

### 3.3 The exception, stated in the register's own words

The historical block is an explicit exception to the cell-level schema. The register contains at most 2,127 individually identified historical rows and cannot contain 6,654. It records the remaining 4,527 as aggregate statements with their basis attached, and it records 3,881 of those as having neither a file nor a stated count.

The register must say this in the schema document and in the register's own header, in these terms: the historical block is not cell-level, the aggregate records are statements about the record rather than records of tests, and the total M is a floor computed as the sum of identified cells plus the remaining aggregate counts.

No cell ID, specification, timestamp, family assignment or result is invented anywhere in this design. Where a field cannot be filled from evidence it is null and the null is labelled, not defaulted.

### 3.4 How the total is computed with the exception in it

    M = N1 + N2 + sum(statement.remaining) + sum(residual.remaining)

- N1 is the number of prospective cell rows whose status is in the count.
- N2 is the number of identified historical rows whose status is in the count (2,127 at import).
- statement.remaining is the stated count less the cells attributed out of that statement.
- residual.remaining is the residual count less the cells attributed out of that residual.

The script prints M beside its four components and beside the two `remaining` totals, so a floor can never be read as a census. It also prints the documented total of 6,654 as a separate line with the label "documented, floor, not a census", and it refuses to print a bar unless both numbers are shown.

### 3.5 Preventing double counting when an individual historical cell is later identified

Every identified historical cell carries `import_source`, which is exactly one of a class-1 file match, a family statement id, or a residual id, plus `deduction_applied`, a boolean. The script enforces:

1. **One source per cell.** A cell with no `import_source`, or with a source that does not exist, is refused. This stops a cell being added without deducting from the aggregate it came from, which is the double count that would inflate M.
2. **Deduction is automatic and atomic.** Adding a cell with `import_source = S` decrements S.remaining by one in the same transaction. A negative remaining is refused, which is the check that catches attributing more cells to a statement than it ever claimed.
3. **Two identification cases, two different effects on M.**
   - The cell was inside the aggregate: add the row, deduct one from the aggregate, and M does not change. This is the ordinary case, and it is why identification alone never moves the bar.
   - The cell turns out to duplicate a cell already in the register: the row is stored with status `record`, the aggregate is still deducted by one, and M falls by one. This is the only legitimate way M can fall, it is recorded in `result_history` with the duplicate it matched, and the script prints the running total of such deductions.
4. **No cross-class duplicates.** The script refuses a new cell whose (instrument, parameters hash, data window) matches an existing row in any class. This stops the same cell entering once as a reconstruction and once as a new registration.
5. **Monotone invariant, printed at every run.** M after a change must equal M before, plus rows added with a source of "new", minus duplicates found. Any other movement is an error and the script stops.
6. **Withdrawal never returns a cell to an aggregate.** A historical cell that is later withdrawn stays in the count and stays deducted, because a withdrawal is a statement about validity, not about whether a test happened.

### 3.6 What the register cannot do

It does not recover the 4,527 cells with no file, nor the 3,881 with neither a file nor a stated count. It does not make the historical verdicts valid. It does not choose the bar. It does not judge whether a specification is coherent: a coherent hash of an incoherent specification is still incoherent. And it does not prevent a future adaptive test; it makes one visible, through an amendment whose `result_seen_at_the_time` is true, or a family that grows past its declared maximum.

### 3.7 What would close the count

One thing: an external copy of the predecessor register, or the memory of whoever ran it, covering the 7 to 8 December block. If it can be obtained, the import step is to load it and re-derive the total, and nothing else in the schema changes. Without it the shortfall is permanent and the honest entry is the label, not a guess.

---

## 4. Complete mechanism and hypothesis mapping

### 4.1 The six retained cells

"Instrument" is the traded pair. "Independently establishes a finding" means: if this cell alone passed and nothing else did, would the mechanism be established? The mechanism IDs are the register's, assigned here for the first time and stable from now on.

| Cell | Hypothesis in one line | Instrument | Mechanism | Shares its mechanism with | Independently establishes a finding? |
|---|---|---|---|---|---|
| N101 | A US-minus-German equity return differential predicts EURUSD up the next session (uncovered equity parity sign) | EURUSD | **M1** uncovered equity parity | Nothing. It is the only UEP cell after N102 moved out. | **Yes**, for M1, within four stated limits (section 4.4) that cap what a pass can mean |
| N102 | US equity strength predicts a high-beta currency up (risk appetite) | AUDUSD | **M2** risk appetite | N103. Also shares its instrument with N105 | **No.** It is one of two instruments of M2, so a pass on it alone cannot establish M2. And because it shares AUDUSD with N105, a pass cannot be separated from commodity transmission |
| N103 | US equity strength predicts the funding currency down, so USDJPY up (risk appetite, opposite dollar leg) | USDJPY | **M2** risk appetite | N102 | **No.** Second instrument of M2, and the two legs are positively correlated because both are risk-on expressions |
| N104 | The oil price predicts the Canadian dollar up (terms of trade) | USDCAD | **M3** terms of trade | Nothing by mechanism. Shares a short-dollar exposure with M1, M2 and M4 | **Yes**, for M3, with the short WTI panel (training 2012 to 2015) recorded on the row |
| N105 | The gold price predicts the Australian dollar up (commodity currency) | AUDUSD | **M4** commodity currency | Nothing by mechanism. Shares its instrument with N102 | **Yes**, for M4, provided N102's result is read first, because on a shared instrument the two signals cannot be separated otherwise |
| N501 | The daily direction sets the side, a pullback to the 60-minute mean times the entry (multi-timeframe direction with entry timing) | EURUSD, GBPUSD, USDJPY, AUDUSD | **M5** multi-timeframe direction with entry timing | Nothing by mechanism. Shares instruments with N101 (EURUSD), N102 and N105 (AUDUSD), N103 (USDJPY) | **No.** It is a technical mechanism whose nearest tested forms are in the record (T725, T704, T724), its power is marginal at best (section 4.3), and its exit carries an unfixed look-ahead |

### 4.2 Six cells, five mechanisms, two economically distinct blocks

The earlier statement was "six cells, four mechanisms, at most two findings, because five of the six cells are two mechanisms". Two things were wrong with it. The four-mechanism count covered only the N1 family and left N501 with no mechanism, which is why the arithmetic did not close. And "at most two findings" was a number with no derivation attached.

The correct count: **six cells, five mechanisms (M1 to M5), and two economically distinct blocks.**

The reason the block count is lower than the mechanism count is visible in the dollar legs, and it is the most important single fact in this section. Four of the five mechanisms are the same directional bet on a correlated set of signals:

| Cell | Signal | Position in dollar terms |
|---|---|---|
| N101 | US minus German equity return | short USD against EUR |
| N102 | US equity return | short USD against AUD |
| N104 | Oil return | short USD against CAD |
| N105 | Gold return | short USD against AUD |
| N103 | US equity return | long USD against JPY, that is long USDJPY |

So a clean sweep of N101 to N105 is closer to **one finding with four instruments** than to four findings. The signals differ, and that is worth something, but the equity differential, the equity return, oil and gold all load on the same global risk-on factor. Four of the five cells trade against the dollar, and the fifth trades against the yen, which is the same risk-on expression taken from the funding side. If all five pass together the most likely explanation is one factor, not five mechanisms.

N501 is the only retained cell outside that block. It is a technical, two-sided, price-based mechanism on four pairs, and it is the only cell whose pass would say something the risk-on block does not already say.

That is the derivation behind the number two: **at most two economically distinct findings, the risk-on block as one and M5 as the other, from five mechanism-level results across six cells.** The earlier "two" was the right number for the wrong reason, and the difference matters, because the wrong reason would have let a reader think the risk-appetite pair was the only duplication.

One consequence for the pass criteria, which is not a change to any verdict: a result should be reported by mechanism and not by cell. Reporting "five of six cells passed" for the risk-on block would describe one finding five times.

### 4.3 Where N501 belongs, economically and statistically

**Economically** it is family N5, multi-timeframe direction with entry timing: the higher timeframe sets the side, the lower one times the entry. The signal is the daily close against its 50-day mean; the entry is the first 60-minute close back to the 20-period 60-minute mean; the exit is the daily close on the day the direction flips, or a stop at 1.5 ATR60, with no target.

That is trend continuation with an execution rule attached, not cross-market transmission. It has no economic transmission channel in the way M1 to M4 do; its claim is that entering a trend on a pullback rather than on the break improves the price enough to matter. So it is a mechanism of its own, M5, and it is the weakest of the five on prior evidence: the nearest tested form, T725, dies as a stop-out machine with a median trade of -1R, T704 shows a two-session 2 ATR move continuing on all six instruments (so continuation itself has been found, in a different form), and T724 shows the gross edge is flat across bar sizes, which is the finding that makes an entry-timing rule unlikely to carry the difference. Its stated rationale in the universe document is that it is the form T723 records as untested, and that is the whole of its case: it is untested, not unpromising.

**Statistically** it is the marginal cell, and the two window designs split it:

| | Design A, 2013-2015 | Design B, 2016-2025 |
|---|---|---|
| Observations | 360 | 1,200 |
| Edge ratio needed | 0.167 | 0.097 |
| Plausible edge ratio | 0.09 to 0.14 | 0.09 to 0.14 |
| Verdict | **Fails** | **Marginal** |

Three further points on its statistics. Its four instruments overlap four of the other five cells, so its errors are correlated with theirs and it adds less independent information than a sixth cell usually would. It needs an exit-timestamp fix before registration: the exit at the daily close on the day the direction flips is the same close that produced the flip, which is the contemporaneous-timestamp defect, and the fix is to exit at the first 1-minute bar of the next London session, matching the entry rule. And its declared instrument set of four pairs, with about 100 to 120 entries a year pooled, is the only reason it is close to viable at all; on a single pair it would not be.

So N501 is a fifth mechanism, not a sixth independent test. It cannot independently establish a finding under either design, and it is runnable only under Design B, which the current reservation removes.

### 4.4 What caps N101, and therefore M1

Four limits survive the repairs and cannot be fixed with the data on disk, so they belong on the cell rather than in a caveat:

1. **Country coverage.** DAX is a German index, not a euro-area index. The domestic leg excludes France, Italy, Spain and the Netherlands.
2. **Constituent bias, running against the test.** DAX constituents earn most of their revenue outside Germany, so a weak euro raises their reported earnings and the index responds to the variable being predicted. A positive result is consistent with the hedging-flow story and also with a mechanical index-versus-currency relationship, and the cell cannot separate them.
3. **Price index against total return.** The dividend differential is absent, and it is part of the expected-return differential the theory is about.
4. **Numeraire.** Both legs are in local currency, so the test is of the local-currency differential. That is defensible and must be stated.

The two severe defects were fixed before registration and are not limits: the 4.5-hour timing mismatch between the German close and the US close, and the 11-hour gap between signal and entry. Both are corrected by taking both legs at 21:00 London and entering at the signal close.

### 4.5 The family size this implies

If the cycle closes at six cells, M_max is 6 and the threshold is 2.394. If N501 is dropped because Design B is unavailable, M_max is 5 and the threshold is 2.576. Either is a valid declared family and both are small. The family must be declared at registration with the cell IDs listed, and the declaration is what makes the guarantee real. The declaration is blocker 11 in section 8, because it depends on the window ruling.

---

## 5. Status of the five unclosed families

Rebuilt as status, not as a recommendation. The register's `family_id` is assigned at registration and is not invented here, so each family is identified by its ledger rows. Every power figure is the edge ratio a cell must reach to clear the bar in force, 4.3283 divided by the square root of the observations per cell, against the 0.08 to 0.14 this programme has actually measured. Nothing below has been run.

### 5.1 The five, one table

| Family | Ledger rows and spec | Current status | What remains unresolved | Evidence needed for closure | Closure needs |
|---|---|---|---|---|---|
| **Turtle** | T001 to T016, 16 rows. S1: 20-day entry, 10-day exit, 2N stop, skip after a winner, 8 instruments. S2: 55-day entry, 20-day exit, 2N stop, 8 instruments. No free parameters. | 16 rows `preregistered`, never closed. Tranche 1 on 8 Dec ran 5 cells of each spec: S1 -0.228R, t -3.88; S2 +0.032R, t 0.29. Predecessor found System 2 out of sample dead: 1,315 trades, -0.148R, t -5.03. | The registration is 8 instruments a family and the tranche ran 5, so 10 of the 16 registered cells were run and 6 were not. Whether the closure cites the tranche, the predecessor, or both. | A closure row citing the tranche result and the predecessor result, plus a decision on the 5 against 8 gap. | **Documentary only.** Power rules out a run: S1 needs 0.456 and S2 needs 0.668 on 90 and 42 observations a cell. |
| **Session blocks** | T041 to T052, 12 rows. S5: published GMT 4-hour blocks, long USD 08-12 against EUR, CHF and DEM, short USD 12-16 against CHF, DEM and JPY, and 16-20 against EUR, with long-only, short-only and combined legs. S6: the combined leg restricted to Monday and Thursday. | 12 rows `preregistered`, never run. | DEM has not traded since 2002 and is in the published pair set. Substituting EUR is a specification change to document and count, not a silent fix. | His decision on DEM: substitute EUR, drop the leg, or drop the family. Then a pre-registration of the amended specification and the run. | **A new test**, 12 cells. The only unclosed family that can clear the bar: 0.062 needed on an estimated 4,852 observations a cell. |
| **Month-end** | T061 to T064, 4 rows. S9: position into the 16:00 London fix on the last business day, exit after the fix. Equity-direction variant recorded as blocked for want of equity history. | 4 rows `preregistered`, never run. Equity variant `blocked`. Predecessor found month-end dollar flows dead. | Whether the four FX cells are run or the family is closed by record. The equity variant stays blocked either way. | A closure row citing the predecessor finding, and his instruction if he wants the four cells run. | **Documentary**, or a new test of 4 cells if he prefers. Power rules out a run: 0.273 needed on 252 observations a cell. |
| **Volatility scaling** | T065 and T066, 2 rows. S10: scale exposure by c divided by previous-month realised variance, with c set so unconditional volatility matches the unscaled book. | 2 rows `preregistered`, never run. | No pre-registration exists for the paired overlay test: the pairing rule (same trade days as the unscaled book), the R series definition, and the estimator of realised variance are all unstated. | A pre-registration of the paired overlay, then the run. | **A new test**, 2 cells. Cheapest real test in the programme: 0.061 needed on 5,046 trade days. |
| **Carry** | T067 to T070, 4 rows. S14b: rank on the 3-month rate differential, long the top third and short the bottom third, monthly, equal weight within leg, k = n/3, k = 3, k = 1, and a flat-cost sensitivity. 327 months, July 1999 to October 2026. | 4 rows `preregistered`, never run. | Conflicts with his standing instruction that carry is off mission and is not to be built. The predecessor also found cable carry real gross and worthless net. | His decision: close by record, or lift the standing instruction. If closed by record, the closure row cites the instruction and the predecessor finding. | **Documentary**, or a new test of 4 cells if the instruction is lifted. Power rules out a run: 0.239 needed at monthly frequency. |

### 5.2 Two facts that change how the five read

Turtle and month-end were already found dead by the predecessor on overlapping specifications. Closing them is bookkeeping, not research, and their closure rows should say so, so that a later reader does not think a fresh family was killed on one tranche.

Session blocks and volatility scaling are the only two of the five where a test could still change the answer, and both need something before they can run: a DEM decision for one, a pre-registration for the other.

None of the five can be closed today without a decision from him. Three decisions are outstanding: DEM, carry, and the Turtle 5 against 8 instrument gap. Each is a decision and not a piece of research, and all three are blockers 5, 6 and 7 in section 8.

---

## 6. The two defective constructions

The hypotheses are preserved in both. The defects are separated into implementation defects, which are the builder failing to do what the pre-registration said, and specification changes, which are a different experiment and must be counted as such. Neither construction is run here.

### 6.1 Opening-range V1 execution engine

**Hypothesis, preserved:** a 50 percent partial exit at 2R on the frozen opening-range rule, with the corrected clock. That is spec S40 V1, recorded at T489 and T506.

**Two different defects, and they need different work.**

| Defect | Type | Evidence |
|---|---|---|
| The T506 engine was withdrawn for look-ahead and retired, not repaired | Implementation defect | T506 `blocked`: the engine is withdrawn for look-ahead and retired |
| The T409 V1 number cannot be reproduced from the specification that is supposed to have produced it | **Record defect**, not an implementation defect | T409 reports +0.117R paired, t 5.37, on 1,866 development trades. Neither stated reading reproduces it: -0.0063R at t -0.88 with the stop unchanged, and -0.0092R at t -1.09 with the stop moved to breakeven (T489). |

The second one is the sharp blocker, and its consequence is simple: the row carries a detail it does not state, so an engine built now would be fitted to a number whose specification is unknown. That is why no engine is built yet.

**Repair plan, documentary, in this order:**

1. Read T409's own inputs: the run file, the instrument set, the trade count, the code as it stood, and the row's note.
2. Enumerate the candidate missing details, each testable against the arithmetic rather than guessed: how the partial is accounted in R (marked at 2R on the favourable excursion, at the bar close, or at the exit price); whether R is measured from entry or from the initial stop; whether the paired difference is per trade, per day or per cell; whether the 1,866 development trades are the nine USDJPY cells or a different set; the cost treatment; whether the remainder runs to the time exit or trails; and which clock correction was applied.
3. If one reading reproduces +0.117R at t 5.37 on 1,866 trades, restate the specification in the register's structured fields, hash it, and register the engine as a new experiment with its cells.
4. If no reading reproduces it, declare the T409 number unreproducible and withdraw it in the register (status `withdrawn`, which stays in the count), and register the construction as a new experiment with a specification written from scratch and a pass criterion declared before the run.
5. No engine is built before step 3 or step 4 is complete.

**Specification changes required:** none to the hypothesis. The clock correction is already part of V1.

**Cells and power:** 9 cells (the nine USDJPY cells) or 126 (the full grid). 4,000 observations a cell needs an edge ratio of 0.068, so it can clear the bar. It is viable, and it is blocked on record work, not on power.

### 6.2 VWAP deviation at its registered specification

**Hypothesis, preserved:** price deviates from the session's time-weighted average and returns to it. Entry on the first bar closing beyond k z-units, exits at the average, at 1R, or at 16:00.

**Implementation defects, both in T614:**

| Defect | Type | Consequence |
|---|---|---|
| The builder hard-coded k at 3.0 | Implementation defect | The four registered threshold cells (1.5, 2.0, 2.5, 3.0) were one cell. Three of the four registered cells were never run, and T614's result is a result for k = 3.0 only |
| A 1-pip minimum risk floor | Implementation defect | It inflated the R denominator on the tightest trades and broke the R series, so the reported R means are not comparable across trades |

**Specification change, kept separate:** the v2 stop at the session extreme is a change to the hypothesis's exit, not a repair of it. It is also degenerate on its own numbers: T615 reports 13 cells above a 95 percent win rate, which is what a stop placed at the session extreme produces. It stays a separate experiment and must not be merged into the registered specification.

**Repair plan, documentary, in this order:**

1. Implement `prereg_vwap.md` as written: 5-minute bars inside 08:00 to 16:00 London, time-weighted average from 08:00, z on a 12-bar scale, first bar above k for k in 1.5, 2.0, 2.5 and 3.0, stop at the entry bar's extreme on the deviation side, exits at the average, at 1R and at 16:00, three pairs by three exits by four thresholds by two arms, 72 cells.
2. Register the four k values as four cells. This is the whole of defect one.
3. Define the risk unit without a floor: R from the entry-bar extreme distance, with a stated rule for the case where that distance is smaller than the spread (the trade is excluded and recorded as an excluded observation, not silently kept at a one-pip floor).
4. Keep the v2 session-extreme arm out of the registered specification and register it, if at all, as its own experiment with its own cells.

**Cells and power:** 72 cells. 510 observations a cell needs an edge ratio of 0.192 against a measured 0.08 to 0.14, so it cannot clear the bar this cycle, and 72 cells would move the threshold from 4.3283 to 4.3314 for a verdict that is predetermined by power.

**Verdict:** VWAP at its registered specification is the first actual test of the hypothesis, not a rebuild. It should be registered as `registered`, not run, and left until a window with adequate power exists. Spending 72 cells to return "not enough evidence" is a cost with no information attached.

---

## 7. Final power assessment and execution order, without running anything

### 7.1 The rule behind every number below

A cell clears a one-sided 5 percent bar corrected for M tests when its t-statistic reaches t = norm_ppf(1 - 0.05/M), and in edge-ratio terms (mean over standard deviation per observation) when it reaches t divided by the square root of n.

| M | Threshold t |
|---|---|
| 5 | 2.576 |
| 6 | 2.394 |
| 13 | 2.665 |
| 67 | 3.176 |
| 122 | 3.346 |
| 1,726 | 4.021 |
| 2,127 | 4.070 |
| 2,785 | 4.132 |
| 6,654 | 4.3283 |

The last four rows are the count bases: the prose basis, the file-only basis, the undeduplicated file basis, and the documented total. The bar the programme actually applied is the last one.

### 7.2 Power for the five families and the two constructions

Two bar columns, because the bar is an open decision: the historical bar of 4.3283, and the bar a closed family of six would carry, 2.394. Nothing changes a "cannot" into a "can" except session blocks, volatility scaling and the ORB rebuild, and those are "can" on either bar.

| Item | Observations a cell | Source of n | Edge ratio needed at 4.3283 | At 2.394 | Verdict |
|---|---|---|---|---|---|
| Turtle S1 | 90 | measured, tranche 1: 449 trades over 5 cells | 0.456 | 0.252 | Cannot. Would need 1,873 to 2,927 trades a cell |
| Turtle S2 | 42 | measured, tranche 1: 211 over 5 | 0.668 | 0.369 | Cannot |
| Month-end | 252 | estimated from the spec: 12 a year over 21 years | 0.273 | 0.151 | Cannot |
| Carry | 327 | documented in T067: 327 months | 0.239 | 0.132 | Cannot at monthly frequency |
| VWAP | 510 | measured: T614 reports 4,593 trades across 9 pair-exit cells | 0.192 | 0.106 | Cannot |
| Session blocks | ~4,852 | estimated from the spec: one trade per block per day | 0.062 | 0.034 | **Can** |
| Volatility scaling | 5,046 | the book's trade days, paired overlay | 0.061 | 0.034 | **Can** |
| ORB V1 rebuild | 4,000 | measured: 35,994 trades over the nine USDJPY cells | 0.068 | 0.038 | **Can** |

Two caveats stated rather than buried. The session-block figure is an estimate from the specification, not a measurement, because the family has never been run. And "cannot" means cannot clear a 4.33 bar in this cycle at the edge ratios this project has actually produced; it is not a statement that the mechanism is false.

### 7.3 Power for the six retained new cells

Both designs, with the bars each one implies. The closed-family column is what the same cells would need if the window question disappeared and the family were simply declared.

| Cell | n, Design A (2013-2015) | Needed, A (3.176) | n, Design B (2016-2025) | Needed, B (3.346) | Needed at 2.394 on A n / B n | Plausible edge ratio | Verdict |
|---|---|---|---|---|---|---|---|
| N101 EURUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N102 AUDUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N103 USDJPY | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N104 USDCAD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N105 AUDUSD | 750 | 0.116 | 2,500 | 0.067 | 0.087 / 0.048 | 0.09 to 0.14 | Borderline on A, viable on B |
| N501 four pairs | 360 | 0.167 | 1,200 | 0.097 | 0.126 / 0.069 | 0.09 to 0.14 | Fails on A, marginal on B |

The seven removed cells are not in this table. They fail on both designs by a factor of four to seven, so their removal does not depend on the window decision, and that is the part of the audit that needs no authorisation.

For completeness, and because one figure in the earlier audit was mislabelled: N201 to N203 need an edge ratio of 0.276 at the closed-family bar on 75 observations (0.151 on the 250 of Design B), 0.367 at Design A and 0.212 at Design B, against a best measured breakout edge ratio of about 0.05. N301 and N302 need 0.309 at the closed-family bar on 60 (0.169 on 200), 0.410 at Design A and 0.237 at Design B. N401 needs 0.258 on 86 (0.141 on 288), 0.342 at Design A and 0.197 at Design B. N402 needs 0.192 on 156 (0.105 on 520), 0.254 at Design A and 0.147 at Design B. The verdicts stand on every bar.

### 7.4 What the reservation means for whether anything is runnable

This is the consequence he asked to have put in front of him rather than decided for him.

The record shows no unread window on disk. 2005 to 2012 was training for the early families, 2013 to 2015 was training for the later ones and contains the fitted 0.9074 cut and the gate, and 2016 to 2025 was the validation set read at least 116 times. Under the reservation, 2016-2025 is out. That leaves 2013-2015, which is not reserved but is not clean: 61 ledger rows used a training window of 2005-2014 or 2005-2015, which contains it.

So the position is:

- **On 2013-2015 (Design A):** five cells are borderline at 0.116 against a plausible 0.09 to 0.14, and N501 fails. A pass would be a re-read of a window that was training data for the families that came after it.
- **On 2016-2025 (Design B):** five cells are viable at 0.067 and N501 is marginal at 0.097, but the window is reserved and using it needs his permission, and even then a pass is a re-read, not a confirmation.
- **Under the reservation as it stands:** no retained cell is runnable to a decisive verdict. The honest output of this cycle is the register, the closures and the two repair plans, not a finding.

Three routes, and the choice is his:

| Route | What it costs | What it buys | What it cannot be called |
|---|---|---|---|
| A. Permit a counted re-read of 2016-2025 | M = 6 + 116 = 122, threshold 3.346, and the correction carries the 116 prior reads | Five viable cells and one marginal. The only route to a testable claim this cycle | Out of sample. It is a re-read with a price |
| B. Keep the reservation | Nothing runs | A complete, honest record and no finding | A completed programme |
| C. Supply a genuinely unread window: a new instrument, a longer history, or data neither programme has computed on | A data dependency he has not authorised | The only route to an out-of-sample claim | Nothing: this one can be called a test |

Route A is the only one that produces a claim this cycle, and it is defensible provided the correction carries the 116 reads and the result is never described as out of sample. Route C is the only one that produces a confirmation. B is what the current instruction implies. The audit does not choose between them; it records that the instruction, as written, rules out the only design with adequate power for the cells that exist.

### 7.5 Execution order, with nothing run

Documentary work first, and every step listed with its prerequisite. The count and bar columns show what each step would do to the threshold if it were later run.

| Step | Action | Prerequisite | Cells added | Count after | Bar after |
|---|---|---|---|---|---|
| 1 | Freeze the register schema, including the historical exception, and import the historical block in its three classes | Blockers 2 and 3 | 0 | 6,654 | 4.3283 |
| 2 | Resolve T409: reproduce the V1 number from a stated specification, or withdraw it | Blocker 4 | 0 | 6,654 | 4.3283 |
| 3 | Close Turtle, month-end and carry by record, with closure rows citing existing evidence | Blockers 6 and 7 | 0 | 6,654 | 4.3283 |
| 4 | Pre-register the volatility scaling paired overlay, then run it if authorised | A pre-registration, and authorisation | 2 | 6,656 | 4.3283 |
| 5 | Decide DEM, pre-register the amended session-block specification, then run it if authorised | Blocker 5, and authorisation | 12 | 6,668 | 4.3287 |
| 6 | Register VWAP at its registered specification as `registered`, not run | Nothing further | 0 now, 72 if ever run | 6,668 | 4.3287 |
| 7 | Declare the closed family for the new cells, by cell ID | Blocker 1, the window ruling | 0 | 6,668 | 4.3287 |
| 8 | Run the three re-tests R901 to R903 as corrections before any new cell | Authorisation; they are corrections, not confirmations | 3 | 6,671 | 4.3288 |

Order is by information per cell. Steps 1 to 3 cost nothing and settle the record. Step 4 is two cells with the best sample in the programme. Step 5 is the only unclosed family that can clear the bar. Steps 6 and 7 are registration, not spending. Step 8 comes before the new cells because a corrected ORB engine changes the benchmark the compression cells would be judged against.

If he instead means run everything to its registration, the addition is 24 more cells (Turtle 16, month-end 4, carry 4), which takes the count to 6,695 and the bar to 4.3296, and none of those 24 cells can return anything but "not enough evidence".

---

## 8. Every remaining blocker, and what would clear it

| # | Blocker | Type | What it blocks | What clears it |
|---|---|---|---|---|
| 1 | What RESERVED means: no further inspection at all, or no inspection that is not counted | His decision | Every retained cell. It decides between M = 6 with threshold 2.394, M = 122 with 3.346, and no run at all | One sentence from him: the window is closed, or a counted re-read is permitted |
| 2 | The inherited block: 4,540 cannot be a subset of 3,881, and 4,540 also exceeds 4,527 | Documentary evidence | The register's residual record and any claim about what the block contains | The four running totals (1,231; 5,771; 6,214; 6,654) re-read against the rows that produced them, or the block restated as unquantified |
| 3 | Whether the historical block may be an exception to the cell-level schema | His decision | Freezing the register | His acceptance of section 3, or an instruction to attempt item-by-item reconstruction, which the record says will fail |
| 4 | T409's V1 number has no reproducible specification | Documentary evidence | The ORB V1 engine, and any compression cell that uses the ORB edge ratio as its benchmark | T409's run file and inputs, or withdrawal of the number (section 6.1, steps 1 to 4) |
| 5 | DEM in the session-block pair set | His decision | The only unclosed family that can clear the bar | Substitute EUR, drop the leg, or drop the family, and count the change |
| 6 | Carry is off mission by his standing instruction | His decision | Carry's closure or its run | Close by record, or lift the instruction |
| 7 | Turtle's registration is 8 instruments a family and the tranche ran 5 | His decision | Turtle's closure row | Close on the 5, or run the remaining 3 a family, which cannot clear the bar either way |
| 8 | N102's restatement as a risk-appetite cell on AUDUSD, and the ASX 200 option that would restore the UEP differential | His decision | M1's cell count and M2's instrument count | Ratify the restatement, or authorise the ASX 200 series as a new data dependency |
| 9 | N501's mechanism assignment (M5) and whether it enters M_max | His decision, with a stated default | The family size: 5 or 6 | Confirm M5 as a fifth mechanism and include or exclude N501 from the declared family |
| 10 | N601 is blocked: no event calendar and no consensus forecast series on disk | Data dependency | Family N6 entirely | A dated high-impact calendar with consensus and actual, from a citable source, for the window under test |
| 11 | The bar to declare for the next cycle: closed family 2.394 at M_max 6, counted re-read 3.346 at M = 122, or the historical 4.3283 | His decision | The declared family and every threshold in it | His choice, recorded in the register with its basis |
| 12 | N104's WTI panel starts in 2012, so its training window is 2012 to 2015 | Recorded limit, not a blocker | Nothing, if the short panel is stated on the row | A longer WTI history, which is a data dependency, or acceptance of the short training window |
| 13 | N101's four surviving limits (German rather than euro-area coverage, constituent bias, price against total return, local-currency numeraire) | Recorded limits | What a pass on M1 can be said to mean | A euro-area total-return index on a synchronised close, which is a data dependency |
| 14 | Whether the three re-tests R901 to R903 are authorised as corrections | His decision | Step 8 of the execution order | Authorisation, with the record stating they are corrections and not out-of-sample confirmations |

### What this document establishes, and what it does not

It establishes the corrected arithmetic, the corrected mechanism mapping, the register design that does not pretend to hold 6,654 records, a per-family status for the five unclosed families, two repair plans that separate implementation from specification, and a power assessment on both window designs.

It does not establish a single result, because nothing was run. It does not close any family, because three of the five need his decisions. It does not recover the missing cells, and it does not make the historical verdicts valid. It does not choose the window, the bar, or the family size, because those are his.

The one sentence: the programme examined at least 6,654 trials under a bar that was not a valid familywise correction, the count cannot be reconstructed beyond 2,773 cells, and no cell in the retained set is runnable to a decisive verdict under the current reservation.
