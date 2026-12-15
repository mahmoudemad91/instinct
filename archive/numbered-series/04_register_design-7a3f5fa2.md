# The master register, which is also the cell register the bar needs

Prepared 10 December 2026, Cairo. This is the register design the brief asked for, not a fourth
research stage. It is written to fix one specific defect: the multiplicity count that sets every
verdict in this project is a number carried by hand.

---

## 1. The defect, precisely

The bar in force is a one-sided normal critical value at a family-wise 5 percent level:

    bar(M) = Phi^-1(1 - 0.05 / M)

where M is the number of tests in the applicable family. At M = 5,771 the bar is 4.2968, which is why
4.30 was stated. At M = 6,654 it is 4.3283. The audit of 10 December found three things wrong and
they are all the same thing:

1. The unit is wrong. The ledger holds 764 rows, but rows are not tests. T543 alone is 126 cells,
   T549 is 333, T550 is 189, T612 and T613 are 72 each. The count in force, about 6,654, is cells.
2. The count is not in the file. No column records how many cells a row contains, so the count cannot
   be recomputed from the ledger. I tested this: only 46 of 763 rows state a cell count in their own
   text, and those 46 sum to 5,544 with at least two obvious contaminations (T497's "2025" is a year,
   T566's "740" is trades). Free text cannot be parsed into the count.
3. About 4,500 of the cells came from a predecessor register that is not on disk and is itemised
   nowhere. Those cells cannot be recovered at all.

So the count is a floor, not a census, and any bar computed from it is a floor on the bar. The
register below cannot recover what was never written down. It can stop the same thing happening
again, and it can make the current count explicit rather than carried.

---

## 2. The unit and the three levels

| Level | ID | What it is | Enters the count |
|---|---|---|---|
| Mechanism | `H-###` | One economic reason for an effect to exist | No |
| Family | `F-###` | A mechanism plus one construction family, fixed parameters and one data set | No |
| Cell | `C-#####` | One test: one instrument, one parameter set, one cost basis, one window | **Yes, one each** |

The count is the number of cells. That is the only unit that can be counted honestly, because it is
the only unit where a parameter change creates a new test. A hypothesis is not a test, and a family is
not a test.

---

## 3. The file

One CSV, `register.csv`, append-only, one row per cell. Required columns:

| Column | Type | Rule |
|---|---|---|
| `cell_id` | `C-#####` | Sequential, never reused, never edited |
| `family_id` | `F-###` | Must exist in `families.csv` |
| `mechanism_id` | `H-###` | Must exist in `mechanisms.csv` |
| `registered_at` | ISO 8601 | Set when the row is written, before any run |
| `prereg_sha256` | hex | SHA-256 of the pre-registration file, taken at registration |
| `cells` | integer | 1 for a single test; n for a declared grid, and the grid must be enumerated in the prereg file |
| `instrument` | text | One instrument per row. A pooled panel is one cell and says so |
| `signal`, `entry`, `exit`, `stop`, `sizing` | text | Verbatim from the pre-registration |
| `timeframe` | text | Bar size and holding period |
| `cost_model` | text | Named source for the cost, not a number without a source |
| `train_start`, `train_end`, `val_start`, `val_end`, `holdout_start`, `holdout_end` | date | Holdout may be `RESERVED` |
| `pass_criteria` | text | The six criteria, quoted, with any family-specific addition |
| `status` | enum | `registered`, `run`, `rejected`, `unproven`, `untestable`, `withdrawn`, `record` |
| `count_at_registration` | integer | M as computed by the script at the moment of registration |
| `bar_at_registration` | decimal | bar(M) to four decimals, from the script, never typed |
| `outcome_note` | text | The finding, in the row, at the time it is found |
| `supersedes`, `superseded_by` | `C-#####` | Append-only correction chain |

Two rules make the file self-auditing. `cells` is filled in before the run, not after, so the count
cannot grow with the results. And `status = record` marks rows that are not tests (corrections,
diagnostics, method notes), which are excluded from M by the script rather than by memory.

---

## 4. The count, computed and not carried

```python
#!/usr/bin/env python3
"""count_trials.py - the multiplicity count and the bar, derived from register.csv.
Never edit this output by hand; every verdict row quotes it."""
import csv, sys
from statistics import NormalDist

NON_TESTS = {"record"}
ALPHA = 0.05

def count(path="register.csv"):
    cells, rows = 0, 0
    with open(path) as fh:
        for r in csv.DictReader(fh):
            if (r["status"] or "").strip() in NON_TESTS:
                continue
            n = int((r["cells"] or "0").strip() or 0)
            if n < 1:
                raise SystemExit(f"{r['cell_id']}: cells must be a positive integer")
            cells += n
            rows += 1
    return rows, cells

def bar(m):
    return NormalDist().inv_cdf(1 - ALPHA / m)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "register.csv"
    rows, cells = count(path)
    print(f"test rows {rows}  cells M {cells}  bar {bar(cells):.4f}")
```

Checked against the audit's own numbers: M = 5,771 gives 4.2968, M = 6,214 gives 4.3132, M = 6,654
gives 4.3283. The script and the audit agree to four decimals, which is the only reason to trust
either.

Registering the 13 new cells moves M from 6,654 to 6,667 and the bar from 4.3283 to 4.3287. That is
the correct size of the effect and it is worth saying out loud: a new hypothesis costs four
ten-thousandths of a t-unit. What destroys calibration is not adding tests, it is not counting them.

---

## 5. Append-only, enforced rather than promised

The record's own convention is append-only with corrections as new rows, and T600 shows it has been
honoured even when the flag wording was wrong. The register should enforce it:

```python
#!/usr/bin/env python3
"""append_cell.py - refuse any write that changes history."""
import csv, hashlib, sys, shutil, datetime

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

## 6. Importing the 764 rows

The register starts with the history, because a count that begins at zero is a fiction.

| Step | What | Who can do it |
|---|---|---|
| 1 | Import all 763 rows plus T764 as `status = record` | Automatic, no judgement |
| 2 | Backfill `cells` for every row that is a test, from the row's own variant text and the run's own files | Requires the runner, row by row. 46 rows state it; the rest need the original scripts |
| 3 | Set `status` to the terminal state already recorded, including the 31 preregistered rows that have none, which become `unproven` until R903 closes them | Requires the runner |
| 4 | Compute M and record the result as a row | The script |
| 5 | Until step 2 is complete, M = 6,654 stays as the floor in force, flagged as a floor | Nobody |

Step 2 is the real work and it is bounded: 764 rows, of which about 500 are tests. It is the only way
the count becomes a number anyone can recompute. Until it is done, the honest statement is the one in
the audit: the bar is 4.30 against a count of 6,654 or more, and the number in force is a floor.

---

## 7. What the register does not fix

- **The 4,500 missing cells.** A predecessor register that is not on disk cannot be reconstructed. The
  count will stay a floor. If a future decision needs the true count, the only route is to treat
  everything before a stated date as one family with an unknown M and to state the bar as a lower
  bound, which is what the audit already does.
- **Hidden tests.** Tests run and never written down are invisible to any register. The only defence
  is the pre-registration hash and the convention that a run without a registered cell is not a
  result.
- **A dead bar.** A stricter bar makes the design harder, not safer. Every power figure moves with it.
  The register makes that visible rather than resolving it.

---

## 8. The workflow, in the order it has to happen

1. He rules on the two open questions: which bar option, and whether 2016-2025 may be used.
2. Backfill `cells` and terminal states for the historical rows, and close the five unclosed families.
3. Register the 13 new cells with their pre-registration files hashed, `cells = 1` each, windows
   fixed, and the holdout field left `RESERVED` unless he has ruled otherwise.
4. Run `count_trials.py`. Record M and the bar in the register itself, as a row.
5. Only then run anything. Each result is written into its own row's `outcome_note` with the bar that
   was in force at registration, and a cell that needs a second look gets a new cell, not an edit.

Steps 2 and 3 are the ones that can be done tonight. Step 1 is his.
