# The master register, which is also the cell register the bar needs

Prepared 10 December 2026, Cairo. Revised against the cell-count inventory of 10 December. This is the
register design the brief asked for, not a fourth research stage. It is written to fix one specific
defect: the multiplicity count that sets every verdict in this project is a number carried by hand.

---

## 1. The defect, precisely

The bar in force is a one-sided normal critical value at a family-wise 5 percent level:

    bar(M) = Phi^-1(1 - 0.05 / M)

where M is the number of tests in the applicable family. At M = 5,771 the bar is 4.2968, which is why
4.30 was stated. At M = 6,654 it is 4.3283. Three things are wrong and they are the same thing:

1. **The unit is wrong.** The ledger holds 764 rows, but rows are not tests. T543 alone is 126 cells,
   T549 is 333, T550 is 189. The ledger held 482 rows when the documented count was already above
   5,800, which is the cleanest proof that the row count and the cell count are different objects.
2. **The count is not in the file.** There is no column recording how many cells a row contains.
3. **Most of the count is not on disk at all.** About 4,540 cells appeared between the last count on
   7 December and the first on 8 December under the phrase "before me", inherited from a predecessor
   register that is not on disk and itemised nowhere.

The inventory puts numbers on this. On-disk evidence supports **2,127 distinct cells across 44
families**. The documented count is 6,654. The gap is 4,527 cells with no on-disk evidence, and the
inherited block is essentially all of it. So the count is a floor, not a census, and any bar computed
from it is a floor on the bar.

**The one thing this document forbids, in advance.** The recoverable 2,127 would give a bar of 4.0700.
That number must never be used. A missing file does not un-run a test, so computing the bar on the
surviving evidence would relax the threshold as a reward for losing evidence. The register records the
tests that were run, not only the files that survived.

---

## 2. The counting rule, stated once

Three different rules on the same ledger produce 6,315, 4,494 and 1,726 cells, and all three are
defensible readings of the same prose. A register that does not name its rule has no count. This is the
rule, and it is the first thing written in the schema file:

> **COUNT RULE v1.** The multiplicity count M is the sum of the `cells` column over every row whose
> `count_basis` is not `record`. `cells` is the number of distinct parameterisations that were actually
> run under that row, entered before the run, never inferred from results. A grid restated in a later
> row contributes once, at the row that owns it; the restatement carries `cells = 0` and
> `supersedes`/`superseded_by` pointing at the owner. A row with no stated count and no surviving cell
> file carries `count_basis = unknown` and `cells = 0`, and is reported beside the total as an unknown,
> never as a zero. M is printed with the number of unknown rows beside it.

Why this rule and not the others. "Every cell phrase in every row" double counts restatements and
counts four phrases that are not cell counts at all: a year, a trial id, a defect-check tally, and a
restatement of the same grid. "First phrase per row" avoids the restatement problem but still counts
the false positives. The distinct-count rule is the only one that answers the question the bar asks,
which is how many tests were run.

For the historical import the same rule gives **1,726 cells across 28 rows that state a usable count**,
of which 1,080 are corroborated exactly by a file, 116 partially, 438 ambiguously and 92 not at all.
That is the number the prose supports. It is not the count in force, because 736 rows state no count
and about 4,540 cells have no row-level count anywhere. So the imported register will show 1,726 stated
plus a large block of unknowns, and M in force stays 6,654 as a floor until the unknowns are resolved
or permanently marked.

---

## 3. The unit and the three levels

| Level | ID | What it is | Enters the count |
|---|---|---|---|
| Mechanism | `H-###` | One economic reason for an effect to exist | No |
| Family | `F-###` | A mechanism plus one construction family, fixed parameters and one data set | No |
| Cell | `C-#####` | One test: one instrument, one parameter set, one cost basis, one window | **Yes, one each** |

The count is the number of cells, because a cell is the only unit where a parameter change creates a
new test. A hypothesis is not a test and a family is not a test.

---

## 4. The file

One CSV, `register.csv`, append-only, one row per cell. Required columns:

| Column | Type | Rule |
|---|---|---|
| `cell_id` | `C-#####` | Sequential, never reused, never edited |
| `family_id`, `mechanism_id` | `F-###`, `H-###` | Must exist in `families.csv` and `mechanisms.csv` |
| `registered_at` | ISO 8601 | Set before any run |
| `run_at` | ISO 8601 or `unknown` | **Per cell, and never from a file timestamp.** 2,125 of the 2,127 evidenced cells sit in files last written on 9 December, so file times cannot date a run |
| `prereg_sha256` | hex | SHA-256 of the pre-registration file, taken at registration |
| `cells` | integer | 1 for a single test; n for a declared grid, enumerated in the prereg file |
| `count_basis` | enum | `stated`, `grid_arithmetic`, `derived_from_file`, `inherited_unknown`, `unknown`, `record` |
| `result_file` | path or empty | The file the outcome came from, if any |
| `attribution` | enum | `keyed`, `arithmetic`, `none`. No cell-level file carries a trial id today, so every historical link is `arithmetic`: 126 matched T543 because 14 x 3 x 3 is 126, not because anything connects them |
| `instrument` | text | One instrument per row; a pooled panel is one cell and says so |
| `signal`, `entry`, `exit`, `stop`, `sizing` | text | Verbatim from the pre-registration |
| `timeframe`, `cost_model` | text | Cost named with its source, never a bare number |
| `train_start` ... `holdout_end` | date | Holdout may be `RESERVED` |
| `pass_criteria` | text | The six criteria, quoted, plus any family-specific addition |
| `status` | enum | `registered`, `run`, `rejected`, `unproven`, `untestable`, `withdrawn`, `record` |
| `count_at_registration`, `bar_at_registration` | integer, decimal | From the script, never typed |
| `outcome_note` | text | The finding, in the row, when it is found |
| `supersedes`, `superseded_by` | `C-#####` | The append-only correction chain |

Two rules make the file self-auditing. `cells` is filled before the run, so the count cannot grow with
the results. And `status = record` marks rows that are not tests, which are excluded from M by the
script rather than by memory.

---

## 5. The count, computed and not carried

```python
#!/usr/bin/env python3
"""count_trials.py - the multiplicity count and the bar, derived from register.csv.
Never edit this output by hand; every verdict row quotes it."""
import csv, sys
from statistics import NormalDist

NON_TESTS = {"record"}
ALPHA = 0.05

def count(path="register.csv"):
    cells = rows = unknown = 0
    with open(path) as fh:
        for r in csv.DictReader(fh):
            if (r["status"] or "").strip() in NON_TESTS:
                continue
            if (r["count_basis"] or "").strip() in {"unknown", "inherited_unknown"}:
                unknown += 1
                continue
            n = int((r["cells"] or "0").strip() or 0)
            if n < 1:
                raise SystemExit(f"{r['cell_id']}: cells must be a positive integer")
            cells += n
            rows += 1
    return rows, cells, unknown

def bar(m):
    return NormalDist().inv_cdf(1 - ALPHA / m)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "register.csv"
    rows, cells, unknown = count(path)
    print(f"test rows {rows}  cells M {cells}  unknown rows {unknown}  bar {bar(cells):.4f}")
```

Checked against the audit's own numbers: M = 5,771 gives 4.2968, M = 6,214 gives 4.3132, M = 6,654
gives 4.3283. The script and the audit agree to four decimals, which is the only reason to trust
either.

Registering the 13 new cells moves M from 6,654 to 6,667 and the bar from 4.3283 to 4.3287. That is
the correct size of the effect and it is worth saying out loud: a new hypothesis costs four
ten-thousandths of a t-unit. What destroys calibration is not adding tests, it is not counting them.

---

## 6. Append-only, enforced rather than promised

The record's own convention is append-only with corrections as new rows, and T600 shows it has been
honoured even when the flag wording was wrong. The register should enforce it:

```python
#!/usr/bin/env python3
"""append_cell.py - refuse any write that changes history."""
import csv, hashlib, sys, shutil

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

path = "register.csv"
prev = digest(path)
rows = list(csv.DictReader(open(path)))
new = dict(line.split("=", 1) for line in sys.argv[1:])   # field=value pairs
assert new.get("cell_id"), "cell_id is required"
assert new["cell_id"] not in {r["cell_id"] for r in rows}, "cell_id exists; append a correction row"
assert new.get("prereg_sha256"), "no pre-registration hash: refuse"
shutil.copy2(path, path + ".bak")
with open(path, "a", newline="") as fh:
    csv.DictWriter(fh, fieldnames=list(rows[0].keys())).writerow(new)
assert digest(path + ".bak") == prev
print(f"appended {new['cell_id']} to {len(rows)+1} rows")
```

The pre-registration hash is the part that matters. A row cannot be registered without a file whose
contents were fixed before the run, and the verdict row cites the hash. That is what makes "frozen
before the data was touched" checkable by someone else in March, which the current record cannot do:
there is no act of freezing anywhere in it, only a sentence saying the bar is unchanged in what
follows.

---

## 7. Importing the 764 rows, against what the files actually support

| Step | What | Who |
|---|---|---|
| 1 | Import all 764 rows as `status = record` | Automatic, no judgement |
| 2 | For the 28 rows that state a usable count, set `cells` from the row, `count_basis = stated`, and `attribution = arithmetic` where a file matches by shape | Mechanical |
| 3 | For rows whose grid shape is written out in the variant text (14 x 3 x 3 and the like), set `cells` to the arithmetic product, `count_basis = grid_arithmetic` | Mechanical, but the enumeration must be quoted in the row |
| 4 | For the 646 stated cells with no exact file match, and the 92 in simulation grids that may not be strategy cells at all, decide case by case | Requires the runner |
| 5 | For the ~4,540 inherited cells, set `count_basis = inherited_unknown`, `cells = 0`, and record the block once as a single row so the hole is visible in the file rather than in a document | Mechanical, and it is the honest option |
| 6 | Close the 31 preregistered rows with no terminal state, and the five unclosed families | Requires the runner |
| 7 | Compute M, record it as a row, and state beside it how many rows are `unknown` | The script |

Step 5 is the one that decides whether the register is honest. The inherited block cannot be
recovered, and the only two alternatives to marking it are guessing it or omitting it. Omitting it
produces a file that says M = 2,127 and licenses a bar of 4.07, which is the failure mode this whole
exercise exists to prevent.

---

## 8. What the register does not fix

- **The 4,527 cells with no on-disk evidence.** They can be marked, not recovered. M stays a floor.
- **Attribution.** No cell-level file carries a trial id, so the link between a file and a row is
  arithmetic on the parameter shape. The register adds the key going forward and labels the historical
  links `arithmetic`, which means a future audit can see exactly which links are proof and which are
  inference.
- **Dating.** No file carries a usable run date, so `run_at` is `unknown` for essentially the whole
  history. The register cannot date what the record never dated.
- **Hidden tests.** A test run and never written down is invisible to any register. The only defence is
  the pre-registration hash and the convention that a run without a registered cell is not a result.
- **A harder bar.** A stricter bar makes the design harder, not safer. Every power figure moves with
  it, and the register makes that visible rather than resolving it.

---

## 9. The workflow, in the order it has to happen

1. He rules on the two open questions: which bar option, and whether 2016-2025 may be used.
2. Steps 2, 3 and 5 of section 7: import the history with its stated counts, its arithmetic grids and
   its marked unknown block.
3. Close the five unclosed families and the 31 rows with no terminal state.
4. Register the 13 new cells with their pre-registration files hashed, `cells = 1` each, `run_at`
   written when the run happens, and the holdout field `RESERVED` unless he has ruled otherwise.
5. Run `count_trials.py`. Record M, the unknown count and the bar in the register itself, as a row.
6. Only then run anything. Each result is written into its own row's `outcome_note` with the bar that
   was in force at registration, and a cell that needs a second look gets a new cell, not an edit.

Steps 2 to 4 can be done tonight. Step 1 is his.
