# ledger_find.csv: how to find the row that settles a question

Built 12 December 2026 at ledger length 1,003, on the parent's observation that the first thing to fail at this
length is not the arithmetic but a reader's ability to find the row that settles a question.

`ledger_find.csv` is a **finder, not a classifier.** One row per ledger row, six columns:

| column | what it holds |
|---|---|
| `trial_id` | the ledger id, the thing to look up in `trial_ledger.csv` |
| `family` | the ledger's family field, first 90 characters |
| `instrument` | the ledger's instrument field, first 90 characters |
| `verdict` | a keyword read off the status field, by the rules below |
| `status_head` | the first 100 characters of the status field, verbatim |
| `note_head` | the first 100 characters of the note field, verbatim |

**The verdict column is a keyword, not a judgement.** The status field is a state, not a verdict, and 467 rows
begin with "run", which says the cell was run and says nothing about how it came out. Those are marked
**RUN (verdict in note)** deliberately: the index will not answer "did this work" for them, and a reader who
needs the answer must open the note. Any index that pretended otherwise would be inventing verdicts.

## The keyword rules, so a reader can fail the index

Checked in this order against the first 40 to 60 characters of the status field, then the note:

1. `dead` → **DEAD** (172 rows)
2. `alive` → **ALIVE** (6)
3. `withdrawn` → **WITHDRAWN** (25)
4. `unverified` → **UNVERIFIED** (14)
5. `blocked` → **BLOCKED** (12)
6. `closed` → **CLOSED** (13)
7. `preregistered` / `pre-registered` → **PREREGISTERED** (77)
8. `registered` → **REGISTERED** (12)
9. status begins `run` → **RUN (verdict in note)** (467)
10. otherwise by keyword: CORRECTION (25), METHOD (11), DESCRIPTIVE (8), CONTROL (7), SCREEN (3),
    DIAGNOSTIC (4), AUDIT (5), RECONCILIATION (3), RECORD (26), NULL RESULT (15), NOT REGISTERED (1)
11. anything left → **OTHER** (97)

**OTHER is 97 rows and is not a failure of the index, it is a statement about those rows**: their status does
not begin with any of the keywords above, so no mechanical rule can place them. A future pass could classify
them by hand, and until then a reader should treat OTHER as "open the row".

## The queries this index is for

- *What did we ever conclude about GBPJPY?* — filter `instrument` on GBPJPY, then read `verdict` and open the
  rows marked RUN.
- *Which families are dead?* — filter `verdict = DEAD`, group by `family`.
- *What is still alive?* — filter `verdict = ALIVE` (6 rows) and cross-check against the closure index, which
  is the register's authority.
- *Where was this number decided?* — search the note text in `trial_ledger.csv` for the number itself; the note
  field is not indexed here beyond 100 characters, so the full ledger remains the source.

## What it is not

Not a replacement for the ledger, not a summary of it, and not evidence. Every row points at a `trial_id`, and
the ledger row is the record. If the two ever disagree, the ledger wins and the index is rebuilt.
