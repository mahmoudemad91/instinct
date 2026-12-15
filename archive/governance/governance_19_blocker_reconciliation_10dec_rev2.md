# Consolidated documentary reconciliation: nineteen governance blockers

**Revision 2, 10 December 2026.** Incorporates Governance Revision 3.6, which corrects rung 3 of the eligibility ladder. The changed sections are listed in the accompanying change log. No other finding, status or verdict is altered.

**Prepared:** 10 December 2026. **Basis:** documentary review only.
**Scope of work performed:** reading ten supplied documents and reconciling them. No backtest was run, no research cell was created, no parameter was optimised, no price data were accessed or computed on, the 2016-2025 evaluation window was not inspected, no statistical calculation was performed on market data, no hypothesis was registered, allocated or preregistered, no blocker was closed, and no historical verdict was changed. Every figure below is quoted from a supplied document or is arithmetic on figures quoted from them, with the arithmetic shown.

**Documents held (ten).** Cited by short name throughout:

| Short name | Title as held | Date |
|---|---|---|
| `08_corrected_audit` | Corrected and completed audit | 10 December 2026 |
| `09_governance_audit` | Governance audit: the M = 122 verdict, the 116-read reconciliation, and one exact future procedure | 10 December 2026 |
| `11_alpha_spending_spec` | Alpha-Spending specification: consolidated revision | 10 December 2026 |
| `12_alpha_spending_audit` | Alpha-Spending: independent audit and consolidated specification | 10 December 2026 |
| `adoption_record_rev3` | Adoption record and allocation-cap analysis, Revision 3 | 10 December 2026 |
| `rev3.1` | Amendment to Governance Revision 3 | 10 December 2026 |
| `rev3.2` | Revision 3.2. Selection validity and the union bound | 10 December 2026 |
| `rev3.3` | Revision 3.3. Slot-level FWER under reuse, and the scope of selection-aware inference | 10 December 2026 |
| `rev3.4` | Revision 3.4. The slot-level proof and B6, corrected | 10 December 2026 |
| `rev3.5` | Revision 3.5. The justification of A3 | 10 December 2026 |

**Documents referred to but NOT held (reported as missing, not reconstructed).**

- The document carrying the **full original wording of inherited blockers 1 to 14**. Only the compressed table in `09_governance_audit` §7 and a second, differently worded table in `08_corrected_audit` §8 are held.
- `05_adaptive_multiplicity_audit`, `06_cell_register_schema` (revised), `07_hypothesis_audit`, `10_mathematical_audit_10dec`, cited as sources by `08`, `09` and `11`; none supplied.
- `systems/backlog_prereg.md` (source of the promotion-gate quotation), `prereg_vwap.md`.
- The trial ledger `trial_ledger-3111c0ea.csv` (763 or 764 rows depending on the read; `09` §2.2 records the discrepancy), the ledger index, the cell inventory, the holdout-sweep raw output and its script.
- The base governance record "Revision 3" as a standalone instrument. `rev3.1` §1 states it "replaces rung 6 of Revision 3 in its entirety"; `adoption_record_rev3` is itself headed "Revision 3" and contains Parts 1 to 5 including a rung-6 list. **Inference, flagged as an inference:** `adoption_record_rev3` is Revision 3, or the same text. The reconciliation below does not depend on that inference, because `rev3.1` to `rev3.5` govern the corrected wording in either case.
- Revisions 1 and 2 of the adoption record (superseded).
- The Telegram messages cited as the source of instructions and approvals: 88018254, 88018258, 88033815, 88033817, 89075692, 89075696, 89735384. Owner approval of the governing settings is recorded at `adoption_record_rev3` as "given in writing at Telegram 89735384"; the message itself is not held, so the approval is recorded here as a documentary statement and not as a verified owner instruction.
- Any register, access log, or run log. None exists in the record: `adoption_record_rev3` Part 3 states "There is no access log in this programme", and `11_alpha_spending_spec` §13 item 9 states "The schema is a specification, not an implementation."

---

## Reading conventions

**Status vocabulary used in section B.** These three values are defined here so the table cannot be read as claiming more than it shows.

- **OPEN**: neither the owner decision nor the documentary evidence named as the clearing item exists in the documents held.
- **PARTIALLY EVIDENCED**: part of the record exists (for example the defect is documented, or one of several required items is present), but the specific item the clearing column names does not exist.
- **DOCUMENTARILY RESOLVED**: the exact item named in the clearing column exists in a held document, is dated, and is verifiable against its source.

**No row is DOCUMENTARILY RESOLVED.** A document proposing a solution does not close a blocker (`09` §7 preamble: "nothing in this audit resolves any of them"). An agent's assertion does not close one. An unsigned item does not close one. Two items are expressly *not* among the nineteen and are tracked separately: the N101 specification freeze and the access log (`adoption_record_rev3` Part 3: "This is a new implementation requirement. It is not claimed to be one of the nineteen open blockers, whose list I have not re-read here"; Part 5 lists the freeze and the access log as "Remaining specification and implementation requirements").

**Evidence classes.** Every statement in this report is marked as one of: **[F] verified fact** (quoted or directly read in a held document, with citation); **[M] mathematical conclusion** (a derivation, stated with its assumptions, or arithmetic on quoted numbers shown); **[G] documentary gap** (something required that no held document contains); **[A] assumption** (stated as an assumption, not evidence); **[R] recommendation** (a proposed action, authorising nothing).

---

## A. Executive status

### A.1 What is genuinely completed (documentary work that exists and holds)

**[F]** The governing settings are adopted and stated once, prospectively from 10 December 2026: alpha 0.05; uniform allocation over a declared maximum, level 0.05 divided by the maximum; release permitted only before data access with the reason, the decision and the authoriser recorded; single look by default; group-sequential only where the joint null law is established before testing and documented with the code hash and the seed; anytime-valid only where a valid anytime-valid method has been established for the design (`adoption_record_rev3` Part 1).

**[F]** The governance record has been corrected five times on one day, each correction naming its own error, and the corrections run in the direction of *tightening* the gate, not loosening it:

- `rev3.1` separated provenance (Gate A) from statistical validity (Gate B) and stated that the original rung 6 had conflated them: "That conflation was mine."
- `rev3.2` corrected the claim that unconditional validity covers selection: "The error corrected here was mine, and it ran in the direction of permissiveness."
- `rev3.3` proved the slot-level FWER bound under reuse and added a condition the release rules did not previously secure (S1′), and added B6.
- `rev3.4` corrected the proof's mixing of two conditional statements, and corrected B6 to require a demonstrated argument rather than treating disjoint samples as independent.
- `rev3.5` removed the procedural safeguards as a stand-in for the statistical argument at slot level: "Revision 3.4 had the procedural safeguards standing in for the statistical argument at the slot level, which is the same category error Revision 3 made at the gate level."

**[F]** The alpha-spending specification is complete as a specification and has been audited by an auditor that did not write it; its verdict is "SPECIFICATION INTERNALLY CONSISTENT — AWAITING USER APPROVAL" (`11_alpha_spending_spec` §14.2; `adoption_record_rev3` preamble records the same verdict from `12_alpha_spending_audit`).

**[F]** The historical count is reconciled into four disjoint parts that sum to the documented total: 1,047 file-backed with no stated count, 1,080 file and stated count, 646 stated count with no file, 3,881 neither; total 6,654; recoverable evidence union 2,773 (`09_governance_audit` §5). Arithmetic checked: 1,047 + 1,080 + 646 + 3,881 = 6,654; 2,127 + 1,726 − 1,080 = 2,773; 6,654 − 2,773 = 3,881. **[M]**

**[F]** The 116 reads are classified row by row: 39 confirmed distinct tests, 13 specification or parameter variations, 11 repeated looks, 4 generative reads, 17 duplicates, 32 descriptive records (`09_governance_audit` §2.4 and §3).

**[F]** The mechanism mapping is derived and stable: six cells, five mechanisms (M1 to M5), two economically distinct blocks (`08_corrected_audit` §4.1 to §4.2).

**[F]** The nineteen blockers are enumerated with a type and a clearing item (`09_governance_audit` §7), and every later document confirms the count: "The nineteen governance blockers remain open" (`rev3.1` to `rev3.5`, closing blocks); "Nineteen blockers, all open, and seventeen of them would survive adoption of the procedure unchanged" (`11_alpha_spending_spec` §13 item 7).

### A.2 What remains unresolved

**[F]** All nineteen blockers remain open. No held document closes any of them.

**[G]** No evaluation window has both gates documented. `rev3.1` §4: "Neither gate is satisfied for any hypothesis in the programme." `rev3.5` §3: "No window passes Gate A. No hypothesis has a Gate B argument. A3 is unjustified for every possible occupant of every slot."

**[G]** The declared maximum M is not set. `adoption_record_rev3` Part 4: "Do not silently declare a cap of six"; Part 5: "Allocation cap: pending."

**[G]** No access log exists, so release cannot be audited and, on the record's own recommendation, should not be used (`adoption_record_rev3` Part 3; `rev3.3` §1.4).

**[G]** Two specification items are outstanding: N101 is not frozen; N102's restatement awaits owner approval (`adoption_record_rev3` Part 2).

**[G]** N501's exit carries an unfixed look-ahead that "needs an exit-timestamp fix before registration" (`08_corrected_audit` §4.3), which sits in tension with the same record counting N501 among the four hypotheses "in final specification form" (`adoption_record_rev3` Part 2). The tension is reported in section E, not resolved.

### A.3 What prevents progression

Three independent obstacles, each sufficient on its own:

1. **[G] The family count cannot be established.** Four defensible rules over one file give 84, 101, 116 and 299; two of them share only 85 rows; 451 rows state no window (`09_governance_audit` §2.3). No bar in this cycle can be defended as a guarantee, only as a stated convention (blocker 15).
2. **[G] No window has clean provenance and no hypothesis has a validity argument.** These are two failures with two remedies, and neither substitutes for the other (`rev3.1` §2 and §4). Gate A fails on the documented record because the promotion gate itself is defined on the 2016-2025 window. Gate B fails for want of a stated null law, an enumerated filtration, and a derived null distribution.
3. **[G] No data exist on which an out-of-sample test could run.** "No window on disk is unread" (`09_governance_audit` §8); 2005-2012 was training, 2013-2015 was training for the later families and contains the fitted 0.9074 cut and the gate, 2016-2025 was the validation set (`08_corrected_audit` §7.4; `09_governance_audit` §6.2).

### A.4 Does any evaluation window qualify?

**[F] No.** The 2016-2025 window is **RESERVED** and remains reserved in every held document, including the closing block of `rev3.5`. The 2013-2015 window is not reserved but is a third spent window: `09_governance_audit` §6.2 withdraws the phrase in `08` §7.4 that "leaves 2013-2015" and states "nothing is left". Section C assesses both against Gate A and Gate B and finds each fails both gates.

### A.5 Is any hypothesis ready for registration?

**[F] Three hypotheses are eligible for registration in principle. None is registered.**

Registration is rung 3 as corrected by Revision 3.6, and it requires a frozen specification, an author and a date. It does not require a slot: "No slot is required at this rung and none is recorded here. Registration is a record, not a permission." The pending declared maximum M (blocker 11) is therefore **not** a prerequisite for registration.

On that basis **N103, N104 and N105** are eligible for registration in principle. N104 carries its WTI limitation, which must be recorded on the row; N105 carries its reading-order condition, likewise. N101 is not frozen. N102's restatement awaits owner approval. N501 is not ready: its exit-timestamp defect must be resolved and its mechanism and family decision documented before it can be registered.

**Eligibility in principle is not registration.** Actual registration also requires an available register implementation and the required registration record, and neither exists: the schema is "a specification, not an implementation" (`11_alpha_spending_spec` §13 item 9). The registered count is zero, as are the allocated, preregistered and testable counts.

### A.6 Is any hypothesis testable today?

**[F] No.** `adoption_record_rev3` Part 2: "**None is testable.** No evaluation window on disk has a conditional validity that can be established, so rung 6 condition (b) cannot be satisfied for any of them, regardless of governance." The condition (b) referred to is the pre-`rev3.1` wording; under the corrected rung 6 the same conclusion holds through Gate A and Gate B separately, which is a stronger statement (`rev3.1` §1 and §4).

### A.7 The one-line position

**[F]** The programme has a coherent, internally consistent governance specification and no evidence that satisfies it. The blocker list is not a list of loose ends; it is the exact set of items that stand between the specification and any test.

---

## B. The complete 19-blocker reconciliation

**Authority and provenance of the wording.** The authoritative record is `09_governance_audit` §7. It has two parts: a table of the fourteen inherited blockers and a table of the five new ones. The section's own preamble states the status of the first table:

> "His fourteen are unchanged and still open. They are listed first, compressed, because nothing in this audit resolves any of them."

**[F] Therefore, for blockers 1 to 14:** every wording below is quoted **verbatim from a compressed table cell**, not from the original full text. The parenthetical `[compressed]` marks it. The full original wording lives in an earlier document that is **not held** (see the missing-documents list). Nothing below paraphrases a compressed entry and presents it as the original; where a second, fuller tabular restatement exists in `08_corrected_audit` §8, it is quoted separately and labelled as a second compressed restatement, not as the original.

**[F] For blockers 15 to 19:** the entries in `09_governance_audit` §7 are the authoritative record created by that audit, so the quoted cell is the original record as far as this document set goes.

**[F] A documentary discrepancy to note once, affecting blockers 12 and 13.** `09_governance_audit` §7 lists them among the nineteen and types them "Recorded limit" and "Recorded limits"; `08_corrected_audit` §8 types blocker 12 "Recorded limit, **not a blocker**" and its "What it blocks" column reads "Nothing, if the short panel is stated on the row". The authoritative record lists them, so they are reconciled here as blockers in the list, but the substance is that they bind what a pass can mean rather than gating a test. That distinction is carried in the eligibility column of each row.

---

### Blocker 1: What RESERVED means

| Field | Content |
|---|---|
| **ID** | 1 |
| **Exact wording** | "What RESERVED means" **[compressed, `09_governance_audit` §7 row 1]**. Type column: "His decision". Clearing column: "One sentence: closed, or a counted re-read permitted". |
| **Status** | **OPEN**. No owner sentence exists in any held document. Every held document restates the reservation as continuing: "The 2016-2025 window remains RESERVED" (`rev3.1` to `rev3.5` closing blocks; `adoption_record_rev3` Part 5). |
| **What it prevents** | Everything. It decides between three incompatible positions that the record holds open: no run at all; a closed family at M = 6 with threshold 2.394; or a counted re-read at M = 122 with threshold 3.346 (`08_corrected_audit` §7.4 routes A, B and C; §8 row 1: "It decides between M = 6 with threshold 2.394, M = 122 with 3.346, and no run at all"). |
| **Evidence required** | One recorded sentence from the owner stating either that the window is closed or that a counted re-read is permitted, with the count that prices it. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 1; `08_corrected_audit` §7.4 (routes A/B/C) and §8 row 1; `rev3.1` §1 (Gate A ordering), §4; `adoption_record_rev3` Part 5. |
| **Independent verification** | Not required for the decision itself. Independent verification is required of anything built on it: the count that a re-read would be priced by (Gate A A1 requires a named verifier who did not author the hypothesis, `rev3.1` §1). |
| **Who authorises closure** | The owner, and only the owner. `09_governance_audit` §7 is headed "Blockers and decisions requiring authorization"; this row is typed "His decision". |
| **Effect of closure** | **Changes testing eligibility decisively.** It is the only row whose closure changes which window is even a candidate. |
| **Dependencies** | Gates blockers 11, 15, 17, 18 and 19. Depends on none. |

### Blocker 2: The 4,540 block cannot be a subset of 3,881

| Field | Content |
|---|---|
| **ID** | 2 |
| **Exact wording** | "The 4,540 block cannot be a subset of 3,881" **[compressed, `09_governance_audit` §7 row 2]**. Type: "Documentary evidence". Clearing: "The four running totals re-read against their rows". Second compressed restatement, fuller: "The inherited block: 4,540 cannot be a subset of 3,881, and 4,540 also exceeds 4,527" (`08_corrected_audit` §8 row 2, "What it blocks": "The register's residual record and any claim about what the block contains"). |
| **Status** | **PARTIALLY EVIDENCED.** The contradiction is demonstrated arithmetically; the re-read does not exist. `09_governance_audit` §5: "4,540 cannot be a subset of 3,881, and it also exceeds 4,527, so at least 659 of it must have a file or a stated count, or the two running totals are not on the same basis." Arithmetic: 4,540 − 3,881 = 659; 4,540 − 4,527 = 13. **[M]** |
| **What it prevents** | Any claim about what the inherited 4,540-cell block contains, and therefore the residual record in the register. It does not block a test directly. |
| **Evidence required** | The four running totals (1,231; 5,771; 6,214; 6,654) re-read against the rows that produced them, or the block restated as unquantified (`08_corrected_audit` §8 row 2). |
| **Does it exist** | **No.** `09_governance_audit` §8 lists the question as "Uncertain: Whether the 4,540 inherited block is a subset of the documented total or an artefact of two different bases." |
| **References** | `09_governance_audit` §5 (last paragraph), §8; `08_corrected_audit` §0 correction 2, §2.4, §8 row 2. |
| **Independent verification** | Yes in substance: the re-read must be checkable against the ledger rows by someone other than the party that produced the totals. `rev3.1` §1 requires a named verifier for provenance findings generally. |
| **Who authorises closure** | The owner, on a documentary finding presented to him (§7 heading). |
| **Effect of closure** | **Documentation only.** It fixes the register's residual record; no threshold and no eligibility change. |
| **Dependencies** | Blocks blocker 3 (the exception cannot be accepted on a contradiction). Depends on the ledger, which is not held. |

### Blocker 3: Whether the historical block may be an exception

| Field | Content |
|---|---|
| **ID** | 3 |
| **Exact wording** | "Whether the historical block may be an exception" **[compressed, `09_governance_audit` §7 row 3]**. Type: "His decision". Clearing: "Acceptance of the exception, or an instruction to attempt reconstruction". Second restatement: "Whether the historical block may be an exception to the cell-level schema" (`08_corrected_audit` §8 row 3, "What it blocks": "Freezing the register"). |
| **Status** | **OPEN.** The exception is described and defended as a documentary exception (`09_governance_audit` §5: "The register remains an explicit documentation exception: it is three record classes and a printed total, not a 6,654-row cell-level census"), but no owner acceptance is recorded. |
| **What it prevents** | Freezing the register. Step 1 of the execution order is "Freeze the register schema, including the historical exception", prerequisite "Blockers 2 and 3" (`08_corrected_audit` §7.5). |
| **Evidence required** | The owner's acceptance of the exception as stated in `08_corrected_audit` §3, or an instruction to attempt item-by-item reconstruction, which the record says will fail (`08` §8 row 3). |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §5, §7 row 3; `08_corrected_audit` §0 correction 3, §3, §7.5 step 1, §8 row 3. |
| **Independent verification** | Not for the decision. Yes for any reconstruction attempt. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Documentation only**, in the sense that it permits the register to freeze. It does not by itself make anything testable. |
| **Dependencies** | Depends on blocker 2. Blocks the register freeze, and therefore blocks the record-keeping that registration depends on. |

### Blocker 4: T409's V1 number has no specification

| Field | Content |
|---|---|
| **ID** | 4 |
| **Exact wording** | "T409's V1 number has no specification" **[compressed, `09_governance_audit` §7 row 4]**. Type: "Documentary evidence". Clearing: "T409's run file and inputs, or withdrawal". Second restatement: "T409's V1 number has no reproducible specification" (`08_corrected_audit` §8 row 4, "What it blocks": "The ORB V1 engine, and any compression cell that uses the ORB edge ratio as its benchmark"). |
| **Status** | **PARTIALLY EVIDENCED.** The unreproducibility is demonstrated on both stated readings: "T409 reports +0.117R paired, t 5.37, on 1,866 development trades. Neither stated reading reproduces it: -0.0063R at t -0.88 with the stop unchanged, and -0.0092R at t -1.09 with the stop moved to breakeven (T489)" (`08_corrected_audit` §6.1). The run file does not exist in the record. |
| **What it prevents** | The ORB V1 execution engine, and any cell that uses the ORB edge ratio as its benchmark. `09_governance_audit` §2.7 records it as an A4 failure: "T409's V1 number has no reproducible specification". |
| **Evidence required** | T409's run file, instrument set, trade count, code as it stood, and the row's note; then either a reading that reproduces +0.117R at t 5.37 on 1,866 trades, or a declaration that the number is unreproducible and its withdrawal in the register (`08_corrected_audit` §6.1 repair steps 1 to 4). |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §2.7 (A4 row), §7 row 4; `08_corrected_audit` §6.1 (full repair plan), §8 row 4; `11_alpha_spending_spec` §2.4 (assumption 4: "A correct test statistic"). |
| **Independent verification** | Yes. The reproduction must be checkable by someone other than the author, because the number's provenance is exactly what is in doubt. |
| **Who authorises closure** | The owner, on the documentary finding or on a withdrawal he authorises. |
| **Effect of closure** | **Changes testing eligibility** for the ORB engine and for the compression cells judged against it. It does not change any other cell's eligibility. |
| **Dependencies** | Independent. Feeds the benchmark used by the session-block and volatility-scaling comparisons in `08_corrected_audit` §7.2. |

### Blocker 5: DEM in the session-block pair set

| Field | Content |
|---|---|
| **ID** | 5 |
| **Exact wording** | "DEM in the session-block pair set" **[compressed, `09_governance_audit` §7 row 5]**. Type: "His decision". Clearing: "Substitute, drop the leg, or drop the family". Second restatement: "DEM in the session-block pair set" (`08_corrected_audit` §8 row 5, "What it blocks": "The only unclosed family that can clear the bar"). |
| **Status** | **OPEN.** The defect is documented: "DEM has not traded since 2002 and is in the published pair set. Substituting EUR is a specification change to document and count, not a silent fix" (`08_corrected_audit` §5.1). No decision is recorded. |
| **What it prevents** | The session-block family (T041 to T052, 12 rows, `preregistered`, never run), the only unclosed family that can clear the bar at 0.062 needed on an estimated 4,852 observations a cell (`08` §5.1, §7.2). |
| **Evidence required** | A recorded owner decision on one of three courses, followed by a pre-registration of the amended specification and a run if authorised. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 5; `08_corrected_audit` §5.1 (session blocks row), §5.2, §7.2, §7.5 step 5, §8 row 5. |
| **Independent verification** | Not for the decision. Yes for the amended pre-registration, which is a specification change that must be counted as such. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility** for a 12-cell family. Does not affect the six retained cells. |
| **Dependencies** | Independent of the window blockers for the *decision*, but a run would need blockers 1, 11, 15, 17 and the two gates. |

### Blocker 6: Carry is off mission

| Field | Content |
|---|---|
| **ID** | 6 |
| **Exact wording** | "Carry is off mission" **[compressed, `09_governance_audit` §7 row 6]**. Type: "His decision". Clearing: "Close by record, or lift the instruction". Second restatement: "Carry is off mission by his standing instruction" (`08_corrected_audit` §8 row 6, "What it blocks": "Carry's closure or its run"). |
| **Status** | **OPEN.** `08_corrected_audit` §5.1: "Conflicts with his standing instruction that carry is off mission and is not to be built." |
| **What it prevents** | Carry's closure row, or its run (T067 to T070, 4 rows, `preregistered`, never run; 327 months, July 1999 to October 2026). |
| **Evidence required** | A recorded owner instruction either closing the family by record or lifting the standing instruction; a closure row must cite the instruction and the predecessor finding (`08` §5.1). |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 6; `08_corrected_audit` §5.1 (carry row), §5.2, §8 row 6. |
| **Independent verification** | No. This is a mission decision, not a factual finding. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Documentation only** if closed by record; **changes eligibility** for 4 cells if the instruction is lifted. Power already rules out a run either way: 0.239 needed on 252 observations a cell against a measured 0.08 to 0.14 (`08` §5.1, §7.2). |
| **Dependencies** | Independent. |

### Blocker 7: Turtle registered 8 instruments, ran 5

| Field | Content |
|---|---|
| **ID** | 7 |
| **Exact wording** | "Turtle registered 8 instruments, ran 5" **[compressed, `09_governance_audit` §7 row 7]**. Type: "His decision". Clearing: "Close on the five". Second restatement: "Turtle's registration is 8 instruments a family and the tranche ran 5" (`08_corrected_audit` §8 row 7, "What it blocks": "Turtle's closure row"). |
| **Status** | **OPEN.** `08_corrected_audit` §5.1: "The registration is 8 instruments a family and the tranche ran 5, so 10 of the 16 registered cells were run and 6 were not." |
| **What it prevents** | Turtle's closure row (T001 to T016, 16 rows `preregistered`, never closed). |
| **Evidence required** | A closure row citing the tranche result and the predecessor result, plus a decision on the 5 against 8 gap (`08` §5.1). |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 7; `08_corrected_audit` §5.1 (Turtle row), §5.2, §7.2, §7.5 step 3, §8 row 7. |
| **Independent verification** | No for the decision. The tranche figures themselves (−0.228R, t −3.88; +0.032R, t 0.29) are quoted from the record and are not independently verified here. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Documentation only.** Power rules out a run: S1 needs 0.456 and S2 needs 0.668 on 90 and 42 observations a cell (`08` §7.2). |
| **Dependencies** | Independent. |

### Blocker 8: N102's restatement, and the ASX 200 option

| Field | Content |
|---|---|
| **ID** | 8 |
| **Exact wording** | "N102's restatement, and the ASX 200 option" **[compressed, `09_governance_audit` §7 row 8]**. Type: "His decision". Clearing: "Ratify, or authorise the data dependency". Second restatement: "N102's restatement as a risk-appetite cell on AUDUSD, and the ASX 200 option that would restore the UEP differential" (`08_corrected_audit` §8 row 8, "What it blocks": "M1's cell count and M2's instrument count"). |
| **Status** | **OPEN.** `adoption_record_rev3` Part 2: "**N102 is not frozen.** It was restated into a risk-appetite cell on AUDUSD and that restatement awaits owner approval." Part 5 lists "N102 restatement approval" among remaining requirements. |
| **What it prevents** | N102's specification freeze and therefore its registration; M1's cell count: N101 is "the only UEP cell after N102 moved out" (`08` §4.1), so the restatement decides whether M1 has one cell or none; and M2's instrument count. |
| **Evidence required** | A recorded owner ratification of the restatement, or authorisation of the ASX 200 series as a new data dependency. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 8; `08_corrected_audit` §4.1 (N102 row), §8 row 8; `adoption_record_rev3` Part 2, Part 4 ("Unresolved dependencies"), Part 5. |
| **Independent verification** | Not for the decision. Any ASX 200 data would need its own provenance record before use. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility** for N102 and changes the declared cell set, which feeds the declared maximum M. |
| **Dependencies** | Feeds blocker 11 (bar and family). Feeds the M declaration in `adoption_record_rev3` Part 4 ("A decision on which of the six retained hypotheses survive the N102 restatement and the N101 freeze"). |

### Blocker 9: N501's mechanism and whether it enters M_max

| Field | Content |
|---|---|
| **ID** | 9 |
| **Exact wording** | "N501's mechanism and whether it enters M_max" **[compressed, `09_governance_audit` §7 row 9]**. Type: "His decision". Clearing: "Confirm M5, include or exclude N501". Second restatement: "N501's mechanism assignment (M5) and whether it enters M_max", typed "His decision, **with a stated default**", "What it blocks": "The family size: 5 or 6" (`08_corrected_audit` §8 row 9). |
| **Status** | **OPEN.** `08_corrected_audit` §4.3 assigns M5 and derives the case for it, and §4.5 states the consequence: "If the cycle closes at six cells, M_max is 6 and the threshold is 2.394. If N501 is dropped because Design B is unavailable, M_max is 5 and the threshold is 2.576." The assignment is the audit's, not the owner's. |
| **What it prevents** | The family size and therefore the declared maximum, the per-slot level, and every threshold in the cycle. |
| **Evidence required** | A recorded owner confirmation of M5 and a recorded inclusion or exclusion of N501 from the declared family. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 9; `08_corrected_audit` §4.3, §4.5, §8 row 9; `adoption_record_rev3` Part 4. |
| **Independent verification** | Not for the decision. Yes for the exit-timestamp fix that N501 needs before registration (`08` §4.3), which is a specification change requiring its own record. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility and every threshold.** M of 5 gives 2.576; M of 6 gives 2.394 (`08` §7.1). |
| **Dependencies** | Feeds blocker 11. Coupled to blocker 1: the record states N501 "is runnable only under Design B, which the current reservation removes" (`08` §4.3). |

### Blocker 10: N601 has no event calendar

| Field | Content |
|---|---|
| **ID** | 10 |
| **Exact wording** | "N601 has no event calendar" **[compressed, `09_governance_audit` §7 row 10]**. Type: "Data dependency". Clearing: "A dated calendar with consensus and actual". Second restatement: "N601 is blocked: no event calendar and no consensus forecast series on disk", "What it blocks": "Family N6 entirely", clearing: "A dated high-impact calendar with consensus and actual, from a citable source, for the window under test" (`08_corrected_audit` §8 row 10). |
| **Status** | **OPEN.** Nothing in the held documents contains such a calendar or names a citable source for one. |
| **What it prevents** | Family N6 entirely. |
| **Evidence required** | A dated high-impact event calendar with consensus and actual values, from a citable source, covering the window under test. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 10; `08_corrected_audit` §8 row 10. |
| **Independent verification** | Yes. The source must be citable and the series checkable, because the blocker is precisely the absence of an evidenced series. |
| **Who authorises closure** | The owner, on the documentary and data finding. |
| **Effect of closure** | **Changes testing eligibility** for N6 only. No effect on the six retained cells. |
| **Dependencies** | Independent of the others, except that any test would still need blockers 1, 11, 15, 17 and both gates. |

### Blocker 11: The bar to declare for the next cycle

| Field | Content |
|---|---|
| **ID** | 11 |
| **Exact wording** | "The bar to declare for the next cycle" **[compressed, `09_governance_audit` §7 row 11]**. Type: "His decision". Clearing: "Recorded choice with its basis". Second restatement: "The bar to declare for the next cycle: closed family 2.394 at M_max 6, counted re-read 3.346 at M = 122, or the historical 4.3283", "What it blocks": "The declared family and every threshold in it" (`08_corrected_audit` §8 row 11). |
| **Status** | **OPEN.** `adoption_record_rev3` Part 4: "**Allocation cap: pending.** Not six by default, and not declared until the testing family is known." No bar is recorded as declared. |
| **What it prevents** | The declared family, the per-slot level and every threshold. |
| **Evidence required** | A recorded choice of bar with its basis, entered in the register (`08` §8 row 11). |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 11; `08_corrected_audit` §7.1 (threshold table), §7.4 (three routes), §8 row 11; `adoption_record_rev3` Part 4 in full. |
| **Independent verification** | Yes for the count the bar rests on (blocker 15); the choice itself is the owner's. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility.** No test can be run at an undeclared bar. |
| **Dependencies** | Depends on blockers 1, 8, 9, 15, 18. Feeds blockers 16 (gamma sequence and alpha_i), 17 (whether a bar is even reachable) and 19. |

### Blocker 12: N104's WTI panel starts 2012

| Field | Content |
|---|---|
| **ID** | 12 |
| **Exact wording** | "N104's WTI panel starts 2012" **[compressed, `09_governance_audit` §7 row 12]**. Type: "Recorded limit". Clearing: "A longer history, or acceptance". Second restatement: "N104's WTI panel starts in 2012, so its training window is 2012 to 2015", typed "Recorded limit, not a blocker", "What it blocks": "Nothing, if the short panel is stated on the row" (`08_corrected_audit` §8 row 12). |
| **Status** | **PARTIALLY EVIDENCED.** The limit is documented and is stated as a row-level record: N104 "Independently establishes a finding? **Yes**, for M3, with the short WTI panel (training 2012 to 2015) recorded on the row" (`08` §4.1). The owner's acceptance is not recorded, and no longer history is held. |
| **What it prevents** | Nothing procedurally, if the limit is stated on the row. It caps what a pass on M3 can be said to mean. |
| **Evidence required** | A longer WTI history (a data dependency), or the owner's recorded acceptance of the short training window. |
| **Does it exist** | **No** for the longer history. The row-level statement exists; the acceptance does not. |
| **References** | `09_governance_audit` §7 row 12; `08_corrected_audit` §4.1 (N104 row), §8 row 12. |
| **Independent verification** | No. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Documentation only.** |
| **Dependencies** | None. |

### Blocker 13: N101's four surviving limits

| Field | Content |
|---|---|
| **ID** | 13 |
| **Exact wording** | "N101's four surviving limits" **[compressed, `09_governance_audit` §7 row 13]**. Type: "Recorded limits". Clearing: "A euro-area total-return index on a synchronised close". Second restatement: "N101's four surviving limits (German rather than euro-area coverage, constituent bias, price against total return, local-currency numeraire)", "What it blocks": "What a pass on M1 can be said to mean" (`08_corrected_audit` §8 row 13). |
| **Status** | **PARTIALLY EVIDENCED.** The four limits are enumerated in full at `08_corrected_audit` §4.4 and stated to belong "on the cell rather than in a caveat". The replacement index does not exist in the record and no acceptance is recorded. |
| **What it prevents** | What a pass on M1 can be said to mean. It does not block the test; it caps the claim. |
| **Evidence required** | A euro-area total-return index on a synchronised close (a data dependency), or the owner's recorded acceptance of the four limits as stated. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 13; `08_corrected_audit` §4.4, §8 row 13. |
| **Independent verification** | No. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Documentation only.** |
| **Dependencies** | Coupled to the N101 freeze, which is not itself one of the nineteen (`adoption_record_rev3` Part 5). |

### Blocker 14: Whether R901 to R903 are authorised as corrections

| Field | Content |
|---|---|
| **ID** | 14 |
| **Exact wording** | "Whether R901 to R903 are authorised as corrections" **[compressed, `09_governance_audit` §7 row 14]**. Type: "His decision". Clearing: "Authorisation, labelled corrections". Second restatement: "Whether the three re-tests R901 to R903 are authorised as corrections", "What it blocks": "Step 8 of the execution order" (`08_corrected_audit` §8 row 14). |
| **Status** | **OPEN.** No authorisation is recorded. `11_alpha_spending_spec` restrictions block implementation: "No implementation of R901 to R903"; §13 item 9: "No code was written, R901 to R903 were not implemented, and nothing in this document authorises them." |
| **What it prevents** | Step 8 of the execution order: "Run the three re-tests R901 to R903 as corrections before any new cell", prerequisite "Authorisation; they are corrections, not confirmations" (`08` §7.5). It also matters because a corrected ORB engine changes the benchmark the compression cells would be judged against. |
| **Evidence required** | A recorded authorisation, with the record stating that they are corrections and not out-of-sample confirmations. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §7 row 14; `08_corrected_audit` §7.5 step 8, §8 row 14; `11_alpha_spending_spec` header restrictions and §13 item 9. |
| **Independent verification** | Yes for the correction's correctness, since a correction that is mislabelled as a confirmation is the exact defect the record is trying to prevent. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility** for the three re-tests, and changes the benchmark for the compression cells. |
| **Dependencies** | Depends on blocker 4 (the ORB engine's specification) and on blocker 1 (whether any run on 2016-2025 is permitted at all). |

### Blocker 15: No defensible count of the 2016-2025 testing family

| Field | Content |
|---|---|
| **ID** | 15 |
| **Exact wording** | "No defensible count of the 2016-2025 testing family exists: 84, 101, 116 and 299 are all defensible readings, and 451 rows state no window" **[authoritative entry, `09_governance_audit` §7 new-blocker row 15]**. Type: "Documentary and his decision". Clearing: "Either the row-to-cell mapping the record cannot supply, or his acceptance that any bar in this cycle is a stated convention and not a guarantee". |
| **Status** | **PARTIALLY EVIDENCED.** The failure is documented in detail and is reproducible from the ledger by the stated rules: 84 (the sweep's first phrase), 81 (bare `2016` in `note` and `family`), 101 (`2016` anywhere in five fields), 116 (the sweep's three-phrase union), 299 (stated span overlapping), 451 (no stated range) (`09` §2.3). The 116 and the 101 "share **85 rows**: 31 rows are in the sweep's set and not mine, 16 are in mine and not the sweep's, and their union is **132 rows**" (`09` §2.3). Neither the row-to-cell mapping nor the owner's acceptance exists. |
| **What it prevents** | Any claim that a bar in this cycle is a familywise guarantee. It does not by itself prevent a test at a *stated convention*; it prevents the word "guarantee". |
| **Evidence required** | The row-to-cell mapping, which `09` §2.4 states "does not exist in the record: no cell-level file carries a trial id, which is what the register audit established at `06` section 5.2"; or the owner's recorded acceptance that any bar this cycle is a convention. |
| **Does it exist** | **No.** `09` §8: "Not claimable: That a keyword count bounds the exposure from above, or that an unread source proves an undocumented read did not happen." |
| **References** | `09_governance_audit` §2.2 to §2.5, §6.1, §7 row 15, §8; `08_corrected_audit` §1.2, §1.7; `rev3.1` §4 ("the count of the testing family is not established", as quoted in `09` §Conclusion). |
| **Independent verification** | Yes, unavoidably: the whole point is that the count must be reproducible by a rule fixed independently of the results (`09` §1, claim 2 requirements: "Every member identified; one consistent unit; a rule fixed independently of the results; no member missing and none counted twice"). |
| **Who authorises closure** | The owner, on either the mapping or the convention. |
| **Effect of closure** | **Changes what may be claimed, and therefore what a test could establish.** A convention makes a test possible and its result unquotable as a guarantee. |
| **Dependencies** | Depends on blocker 1 (a closed window needs no count). Feeds blockers 11, 16, 18, 19. |

### Blocker 16: Adoption of Alpha-Spending with a declared gamma sequence

| Field | Content |
|---|---|
| **ID** | 16 |
| **Exact wording** | "Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure" **[authoritative entry, `09_governance_audit` §7 new-blocker row 16]**. Type: "His decision". Clearing: "Approval of section 4, with the wealth ledger and the per-cell fields". |
| **Status** | **OPEN.** The specification is complete and audited but not adopted: `11_alpha_spending_spec` §14.2 "**SPECIFICATION INTERNALLY CONSISTENT — AWAITING USER APPROVAL**". `11` §13 item 4: "The choice of γ is not made here ... this document does not make it." |
| **What it prevents** | The register's procedure, the wealth ledger, the per-cell fields (`gamma_i`, `alpha_i`, `wealth_ledger`, `looks_declared`, `prereg_hash`, `09` §4.9), and therefore allocation and preregistration. |
| **Evidence required** | A recorded owner approval of `09` §4 (or of `11` §2 to §9, which supersede it on specification points), together with the declared gamma sequence, the wealth ledger and the per-cell fields. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §4.1 to §4.12, §7 row 16; `11_alpha_spending_spec` §2, §14.2; `12_alpha_spending_audit`; `adoption_record_rev3` preamble and Part 1. |
| **Independent verification** | The specification has had one independent audit (`12`, by an auditor that did not write it). The composition theorem has not been checked by a statistician: `11` §13 item 1: "It should be checked by him or by a statistician rather than accepted because it appears in a document." |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes testing eligibility.** No allocation, no preregistration and no test can occur under an unadopted procedure. |
| **Dependencies** | Depends on blocker 11 (a gamma sequence needs a declared maximum). `11` §13 item 7: "seventeen of them would survive adoption of the procedure unchanged. Adopting it clears the adoption question and nothing else." |

### Blocker 17: No unread window exists on disk

| Field | Content |
|---|---|
| **ID** | 17 |
| **Exact wording** | "No unread window exists on disk, so no cell is testable out of sample" **[authoritative entry, `09_governance_audit` §7 new-blocker row 17]**. Type: "His decision and a data dependency". Clearing: "New data: a new instrument, a longer history, or a window neither programme has computed on". |
| **Status** | **PARTIALLY EVIDENCED.** The absence is established on the record: "No window on disk is unread" (`09` §8, established facts). The remedy is data that do not exist. |
| **What it prevents** | Any out-of-sample test, and therefore any result that could be called a confirmation rather than a re-read. |
| **Evidence required** | New data of one of the three kinds named, with its own provenance record predating its examination. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §4.12, §6.2, §7 row 17, §8; `08_corrected_audit` §7.4 route C; `rev3.1` §4; `adoption_record_rev3` Part 5 ("Evaluation window: unavailable"). |
| **Independent verification** | Yes for any new window: Gate A requires "a named verifier who did not author the hypothesis and did not perform the original research" (`rev3.1` §1). |
| **Who authorises closure** | The owner, who must authorise the data acquisition, and whose decision it is whether a re-read is acceptable in the meantime (blocker 1). |
| **Effect of closure** | **Changes testing eligibility decisively**: it is the only route to an out-of-sample claim (`08` §7.4: "Route C is the only one that produces a confirmation"). |
| **Dependencies** | Depends on blocker 1. Independent of the count. Feeds the Gate A and Gate B assessments in section C. |

### Blocker 18: The Design A bar is understated

| Field | Content |
|---|---|
| **ID** | 18 |
| **Exact wording** | "The Design A bar is understated and must be restated if Design A is used at all" **[authoritative entry, `09_governance_audit` §7 new-blocker row 18]**. Type: "Documentary". Clearing: "A decision on which prior-look count is authoritative, or dropping Design A". |
| **Status** | **PARTIALLY EVIDENCED.** The understatement is computed: the audit used the 61 rows stating their own fit window, M = 67, threshold 3.176; on the 85 rows naming any such window, M = 91 and 3.2639; on the 245 rows whose stated span contains 2013-2015, M = 251 and 3.5411 (`09` §6.2). On 750 observations the required edge ratio moves "from 0.116 to 0.119 and then to 0.129, against a plausible 0.09 to 0.14" (`09` §6.2). The decision on which count is authoritative does not exist. |
| **What it prevents** | Any use of Design A (2013-2015) at a defensible threshold. `09` §6.2: "a design whose bar moves by 11 percent depending on the enumeration cannot settle a verdict". |
| **Evidence required** | A recorded decision on which prior-look count is authoritative for Design A, with its basis; or a recorded decision to drop Design A. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §6.2, §7 row 18; `08_corrected_audit` §7.3 (Design A column, 3.176), §7.4. |
| **Independent verification** | Yes: the count is the item in dispute, and it must be reproducible by a rule fixed independently of the result. |
| **Who authorises closure** | The owner, on the documentary finding. |
| **Effect of closure** | **Changes testing eligibility** for Design A only. Design B is unaffected by this row (it is blocked by blockers 1, 15 and 17 instead). |
| **Dependencies** | Depends on blockers 1 and 15. Feeds blocker 11 if Design A is the route. |

### Blocker 19: The promotion gate is defined on the window itself

| Field | Content |
|---|---|
| **ID** | 19 |
| **Exact wording** | "The promotion gate is defined on the window in `systems/backlog_prereg.md`, so the gate itself must be redefined before any future promotion" **[authoritative entry, `09_governance_audit` §7 new-blocker row 19]**. Type: "His decision". Clearing: "A gate defined on data not yet read". |
| **Status** | **PARTIALLY EVIDENCED.** The dependence is documented twice. `09` §2.8 quotes the gate: "held-out mean above +0.0678R after cost on 2016-2025. That is a quoted document, and it stands on its own". And `rev3.1` §3 records it as a Gate A failure: "A record showing no specification, parameter or design decision in this programme depended on the window. Fails: the promotion gate in `systems/backlog_prereg.md` is defined on the 2016-2025 window, so the dependence is documented." No redefined gate exists. |
| **What it prevents** | Any future promotion decision. It is also, independently, one of the two documented reasons Gate A fails. |
| **Evidence required** | A promotion gate defined on data not yet read, recorded with its basis. |
| **Does it exist** | **No.** |
| **References** | `09_governance_audit` §2.8, §7 row 19; `rev3.1` §3 (Gate A checklist, third item). |
| **Independent verification** | Yes for the new gate's definition, because a gate defined after a result is exactly what this blocker exists to prevent. |
| **Who authorises closure** | The owner. |
| **Effect of closure** | **Changes eligibility of a future promotion decision**, not of any test in this cycle. In the current cycle its effect is documentary: it is one of the two reasons Gate A cannot pass for 2016-2025. |
| **Dependencies** | Depends on blockers 1 and 17. Blocks nothing in this cycle's testing except through Gate A. |

### B.20 Roll-up of the nineteen

| Status | Blockers | Count |
|---|---|---|
| **OPEN** | 1, 3, 5, 6, 7, 8, 9, 10, 11, 14, 16 | 11 |
| **PARTIALLY EVIDENCED** | 2, 4, 12, 13, 15, 17, 18, 19 | 8 |
| **DOCUMENTARILY RESOLVED** | none | 0 |

| Type as recorded in `09` §7 | Blockers |
|---|---|
| "His decision" (owner decision alone) | 1, 3, 5, 6, 7, 8, 9, 11, 14, 16, 19 |
| Documentary evidence or documentary | 2, 4, 18 |
| Data dependency | 10 |
| Recorded limit or limits | 12, 13 |
| Documentary **and** owner decision | 15 |
| Owner decision **and** data dependency | 17 |

**[M] Observation on the structure.** Eleven of the nineteen are decisions the owner can take without new research; three need a document that already exists somewhere and has not been produced (2, 4, 18); three need data that do not exist (10, 12, 13, with 12 and 13 closable by acceptance instead); and two are mixtures (15, 17). None of the nineteen is waiting on analysis that this programme could perform without new data or new decisions.

**[F] Two requirements sit outside the nineteen and gate the same outcomes.** The N101 specification freeze and the access log (`adoption_record_rev3` Parts 3 and 5). A reconciliation that closed all nineteen would still not permit release, registration of N101, or an audited slot history.

---

## C. Evaluation-window assessment: Gate A and Gate B

### C.1 The two gates as the governance record defines them

**[F]** Gate A (provenance and independence) and Gate B (statistical validity) are stated in `rev3.1` §1, which replaces rung 6 of Revision 3 in its entirety. Gate A requires three findings: A1 the window was fixed by a rule or date range before its data were examined, with a dated record preceding the data; A2 the window was not previously accessed, inspected, selected, or used to influence hypothesis generation, specification, parameter choices or any other research decision; A3 the provenance record is complete enough to establish the absence of prior programme contamination, with no unexplained gaps in the instrument, date and file history. Gate B requires `P_{H_i}(P_i <= u | F_{i-1}) <= u` for every u in [0,1], with five documented elements B1 to B5, and `rev3.3` §3.5 adds B6 for selection that is not disjoint.

**[F] The gates are independent and neither may be inferred from the other.** `rev3.1` §1: "Gate A answers a historical question: was this window used before? It does not answer a statistical one. Passing Gate A says nothing about whether any p-value computed on that window is valid." And §2: "The two come apart in both directions." `rev3.1` §4: "Both failures are independent, so closing one would not make the window eligible."

**[F] The disqualifying rule for Gate B.** `rev3.1` §1, "Ordering": "Neither may be established by inspecting the evaluation data. If either gate cannot be established without inspecting that data, the window is not currently eligible, and no amount of subsequent inspection makes it eligible." The same rule is stated as the circularity guard in `adoption_record_rev3` Part 2: "A window whose validity can only be established by inspecting it is not valid for this purpose, and no amount of inspection converts it."

### C.2 Candidate window 1: 2016-2025 (Design B)

| Question | Finding |
|---|---|
| **When defined, and what evidence establishes that date** | **[G]** No dated record of the fixing exists in the documents held. The nearest documentary anchor is the promotion-gate quotation: "held-out mean above +0.0678R after cost on 2016-2025", quoted from `systems/backlog_prereg.md` (`09` §2.8). The source file is not held, and neither `09` nor `08` dates the fixing. **A1 therefore cannot be evidenced, which is a documentary failure independent of anything statistical.** |
| **Accessed, inspected, selected or used previously** | **[F] Yes, extensively.** Read at T483 onward for the book, at T528 for a 12-combination parameter screen, at T557 for the cut comparison, at T646 for the ordinary-day audit, at T722 for the rank form, at T733, T746 and T749 for the three-window verdicts, and at T754 to T759 for RSI(2) (`08` §1.2, §1.5). 116 ledger rows report a statistic on it under the sweep's rule, at least 84 name the window in the five sweep fields, and 299 rows state a span that overlaps it (`09` §2.3). **A2 fails.** |
| **Influenced hypothesis generation, specification, parameter choice or research decisions** | **[F] Yes, in three documented ways.** (i) The promotion gate is defined on the window (`09` §2.8; `rev3.1` §3). (ii) T528 is a parameter screen on the window and T537 pre-screened three candidate mechanisms on the same data, so "a screen that reads the evaluation window turns the later verdict on that window into a selection from a larger set" (`08` §1.2). (iii) The six current hypotheses were written after reading the 764-row ledger, and "the hypotheses were selected using the window that tests them" (`09` §2.6, §2.7 row A1). **A2 fails on the generation channel as well as the inspection channel.** |
| **Provenance chain complete** | **[G] No.** `rev3.1` §3 Gate A checklist: an append-only access log "Does not exist"; complete file and instrument lineage "Partially available; 245 rows contain 2013-2015, and the file inventory is not reconciled". `09` §2.2: the ledger "parses to 763 data rows in my read of the attached file against the 764 in the brief and in the sweep." **A3 fails.** |
| **Mathematical null-validity argument exists** | **[G] No.** `rev3.1` §3 Gate B checklist: "A joint null law stated per hypothesis, before testing. None stated." "The filtration F_{i-1} enumerated, including the selection event. None enumerated." "A test statistic whose null distribution is derived or bounded conditional on F_{i-1}. None derived." "A pre-specified treatment of serial and cross-sectional dependence. None." "A pre-specified treatment of non-stationarity ... None." "A named independent verifier's sign-off on B1 to B5. None." `rev3.1` §4: "Gate B fails for want of any stated null law, filtration or derived null distribution." |
| **Declared testing method** | **[F] None is declared for this window.** The adopted settings allow a single look by default; group-sequential only where the joint null law is established before testing and documented with the code hash and the seed; anytime-valid only where a valid anytime-valid method has been established for the design (`adoption_record_rev3` Part 1). The Alpha-Spending procedure is specified but not adopted (blocker 16). The only bar in force for this window is the historical 4.3283, which `09` §2.8 records as "a per-verdict threshold, not a programme guarantee". |
| **Required assumptions** | **[F]** For a single look under Alpha-Spending: validity conditional on the past; predictable levels; predictable hypotheses; a correct test statistic (`09` §4.4, items 1 to 4). For a slot that may be reused: A3, validity conditional on the assignment (`rev3.4` §1.1). For Bonferroni at any M to give a familywise guarantee: A1 to A5 of `09` §2.7, of which the record states "Bonferroni at M = 122 needs all five. It has none of them." |
| **Marginal super-uniformity, joint null law, or sequential validity** | **[M]** Marginal super-uniformity would suffice **only** for a hypothesis fixed before the data, tested once, in a slot never reused (`rev3.2` §1.1; `rev3.3` §3.3 first case; `rev3.4` §1.4). It is unavailable here because the hypotheses were selected on the window that would test them, so "neither the marginal form nor the F-conditional form is available" (`rev3.2` §1.3). A joint null law is required for any group-sequential boundary (`rev3.2` §1.5; `11_alpha_spending_spec` §8.2), and sequential validity is required for any anytime-valid design (`adoption_record_rev3` Part 1). |
| **Argument conditional on the relevant pre-test information and selection** | **[G] No argument of any kind exists.** There is nothing to be conditional on because the filtration has never been enumerated (B2). `09` §2.7 row A1: "**Fails.** The hypotheses were selected using the window that tests them." |
| **Verdict** | **NOT QUALIFIED.** Gate A fails on A1, A2 and A3; Gate B fails on every element. The window remains **RESERVED**. |

### C.3 Candidate window 2: 2013-2015 (Design A)

| Question | Finding |
|---|---|
| **When defined, and what evidence establishes that date** | **[G]** No dated record. Design A appears as a power column in `08_corrected_audit` §7.3 with n = 750 and threshold 3.176; the window's fixing is not dated anywhere in the held documents. **A1 cannot be evidenced.** |
| **Accessed, inspected, selected or used previously** | **[F] Yes.** `08` §7.4: "2013 to 2015 was training for the later ones and contains the fitted 0.9074 cut and the gate". `09` §6.2: 85 rows state a fit or selection window running to 2013 or later, of which 61 state their own fit window; my span check finds 245 rows whose stated range contains 2013-2015 and 207 rows whose spans contain all three of 2005-2012, 2013-2015 and 2016-2025. `09` §6.2 concludes: "2013-2015 is not a fallback. It is a third spent window." **A2 fails.** |
| **Influenced hypothesis generation, specification, parameter choice or research decisions** | **[F] Yes.** The fitted 0.9074 cut and the gate are parameters derived on it (`08` §7.4), and 61 ledger rows used a training window that contains it (`09` §6.2). |
| **Provenance chain complete** | **[G] No.** Same failure as C.2 A3, with the added problem that the file inventory is not reconciled and the count of rows whose spans include the window is itself enumeration-dependent (61, 85, 245). |
| **Mathematical null-validity argument exists** | **[G] No.** Identical absence to C.2; nothing in the record states a null law, filtration, derived distribution, dependence or non-stationarity treatment for any hypothesis on any window. |
| **Declared testing method** | **[F] None.** The Design A bar is itself unsettled: 3.176 at M = 67, 3.2639 at M = 91, 3.5411 at M = 251 (`09` §6.2), which is blocker 18. |
| **Required assumptions** | **[F]** As C.2, plus the enumeration on which the bar depends. |
| **Marginal super-uniformity, joint null law, or sequential validity** | **[M]** As C.2. Marginal validity would be insufficient even in principle for these hypotheses, because they were generated from a record that includes this window's use as training data. |
| **Argument conditional on the relevant pre-test information and selection** | **[G] None exists.** |
| **Verdict** | **NOT QUALIFIED.** Gate A fails on A1, A2 and A3; Gate B fails on every element. The record's own conclusion: "Under the reservation as it stands: no retained cell is runnable to a decisive verdict" (`08` §7.4). |

### C.4 The remaining history: 2005-2012, and a hypothetical new window

**[F]** 2005-2012 was training throughout (`08` §7.4) and is not proposed as an evaluation window in any held document. It is recorded here only so the assessment of "every window on disk" is complete: **[F]** "No window on disk is unread" (`09` §8).

**[F]** A new window would be the only window capable of passing Gate A, and it does not exist (blocker 17). Even for a genuinely new window, Gate B would still require a stated null law, an enumerated filtration, a derived or bounded null distribution, a dependence treatment, a non-stationarity treatment, and an independent verifier's sign-off (`rev3.1` §3). `rev3.1` §2 states the standing obstacle without softening it: "The obstacle in this domain is that the null law for financial returns is not known. A zero-mean martingale difference is the weakest defensible null, and it is not enough on its own: it does not fix the conditional variance path, and it does not imply that the sign of a return is symmetric, so even a sign test needs an assumption beyond it. That is a real obstacle and not a drafting problem."

### C.5 The explicit answers section C exists to give

1. **[F] Does any evaluation window qualify?** No window qualifies on either gate, and no window qualifies on both.
2. **[F] Is 2016-2025 reserved?** Yes. It remains RESERVED in every held document, and nothing in this report changes that.
3. **[M] Is Gate B inferable from Gate A?** No, and it is not inferred here. A window can be untouched and still yield an invalid p-value, and a contaminated window can still admit a valid test (`rev3.1` §2). The two failures above are recorded separately and each is sufficient.
4. **[G] Could inspection settle either gate?** No. `rev3.1` §1 and `adoption_record_rev3` Part 2 both forbid it, and the record's own statement is that "no amount of subsequent inspection makes it eligible".

---

## D. A3 and B6: conditional validity at the slot level

### D.1 The requirement, as the governance record states it

**[F]** The slot-level guarantee rests on one substantive assumption. `rev3.4` §1.1 states it:

> "**(A3) S2 holds for every possible occupant.** For every h and every slot i in which h could land, and for all u in [0,1]: P( P_h <= u | O_i = h, H_h ) <= u."

**[F]** `rev3.4` §1.2 states what A3 is and is not: "(A3) is the substantive assumption and it is the only one that could fail. It is not implied by marginal validity: a hypothesis considered alone can have a valid p-value and still have an inflated one conditional on being the hypothesis that landed in the slot. That is the exact gap identified in the previous round, and it is closed by assumption here rather than by proof, because it cannot be proved from the allocation rules alone."

**[F]** `rev3.5` §1 states that A3 "must be established separately for every possible occupant and every slot", and that it "may do so through independence under a justified sampling model, through a valid conditional null distribution, or through another defensible selection-aware construction."

**[F]** `rev3.5` §1 also states the negative case that matters most here: "Showing that the assignment preceded access, and that it did not directly inspect the evaluation data, is insufficient on its own." And `rev3.5` §2: "Proximity in a file system is not distance in a probability space."

### D.2 A3 assessed

| Element required | What the record contains | Established? |
|---|---|---|
| **The assignment mechanism** | **[F]** Uniform allocation over a declared maximum; per-slot level 0.05 divided by the declared maximum; no weighting, no unequal spending, no adaptive reallocation (`adoption_record_rev3` Part 1). The slot keeps its index, a released slot may be reassigned, lineage is recorded as a chain, and a released hypothesis is permanently dead (`adoption_record_rev3` Part 3). Operationally the record recommends "a hard limit of **two releases per slot index**" (`adoption_record_rev3` Part 3). **The mechanism is specified.** But the declared maximum M is pending ("Allocation cap: pending. Not six by default", Part 5), so the mechanism has no parameter. **No allocation has ever occurred**: "None is registered, allocated, preregistered or verified" (`adoption_record_rev3` Part 2). | Mechanism specified; **parameter absent; no instance exists** |
| **The information used to select each occupant** | **[F]** `11_alpha_spending_spec` §7.5 proof (ii): "Whether hypothesis i is allocated at all, and which slot it receives, is a function of the ledger state at the moment of allocation: the free pool, the registered hypotheses and their stages." Plus the release record: "Every release records the reason, the decision and the person who authorised it" (`adoption_record_rev3` Part 1). | **Partially.** The ledger-state information is named. See the next row for what is missing. |
| **Whether the release decision is restricted against data inside the incoming hypothesis's window (S1′)** | **[F] No.** `rev3.3` §1.2 identifies S1′ and §1.4 states: "The programme has no access log, so (S1) cannot be demonstrated and (S1′) is not written into any procedure." `rev3.3` §4: "That condition is missing from the release procedure and should be written into it." The adopted release rule in `adoption_record_rev3` Part 1 records reason, decision and authoriser; **it does not contain S1′**. `rev3.4` §3: "there is nothing in the record to show it does not fail, because there is no access log." | **Not established** |
| **Whether candidate selection (layer one) is selection-aware** | **[F] No.** No hypothesis in the programme has a B6 layer-one argument. The six cells were written after reading the 764-row ledger (`08` §1.2; `09` §2.6). N501's stated basis is that it is "the form T723 records as untested", its nearest tested form is T725, and T724 and T704 are also in the record with T704 named in `09` §2.5 as "its other nearest tested form" (`08` §4.3; `09` §2.5). No route (a) to (d) of `rev3.4` §2.2 is supplied for any cell. | **Not established** |
| **Whether slot assignment preserves conditional validity** | **[F]** `rev3.5` §3: "A3 is unjustified for every possible occupant of every slot." `rev3.4` §1.2: A3 "is closed by assumption here rather than by proof". | **Not established** |
| **Any justified independence assumption, with its evidence** | **[G] None.** `rev3.4` §2.1 on the nearest thing to an independence claim in the record: "Two samples can be disjoint in time and remain dependent through serial correlation across the boundary, through common factors, and through volatility regimes that span both. Two different instruments are not independent merely for being different. Disjointness is a necessary housekeeping condition, not a validity argument." `rev3.4` §2.2(b) requires independence to be "claimed only under a stated model that makes it true, with the mixing or separation assumption named". No such model is named anywhere in the record. | **Absent** |
| **Any justified conditional-null assumption, with its evidence** | **[G] None.** `rev3.1` §3: "A joint null law stated per hypothesis, before testing. None stated." `11_alpha_spending_spec` §5.4 lists the constructions that could deliver the conditional bound (model-based conditional null, HAC or bootstrap null from the past, randomization or permutation, test martingale) and marks each with the condition it needs. None has been built or stated for any cell. | **Absent** |

**What the record's own grounds for believing A3 amount to.** `rev3.4` §1.2 names two grounds "for believing it rather than premises of the bound": occupancy determined before access, and release not informed by overlapping data. The first is a rule with no log behind it; the second is a condition that "is not written into any procedure" (`rev3.3` §1.4). So the two grounds for credibility are, respectively, unevidenced and absent. That is why `rev3.5` replaces the procedural defence with a demand for a statistical one.

**Explicit statement required by the brief: A3 is NOT established.** Not for any hypothesis, not for any slot, and not for any window. The record says so in terms (`rev3.5` §3), and no held document supplies an argument that would change it.

### D.3 B6 assessed, on its two layers

`rev3.4` §2.2 states B6 with two layers that "must be addressed separately": layer one is the search that produced the hypothesis; layer two is the slot assignment that placed it in an allocated slot. The record adds: "Correcting the search does not correct the assignment" (`rev3.4` §2.1).

| Layer | Requirement | What the record contains | Established? |
|---|---|---|---|
| **Layer one: the search that produced the hypothesis** | One of (a) conditional validity given the selection sample with the dependence structure addressed; (b) independence under a justified sampling model with the mixing or separation assumption named; (c) a conditional or selective-inference construction with the conditional null derived or bounded; (d) multiplicity adjustment covering the full selection rule. Failing all four, the selection and evaluation samples must both be disjoint and a sampling assumption named under which disjointness implies the needed independence. | **[G] Nothing.** No cell has any of (a) to (d). The selection sample for the six cells is the programme's own record on the same instruments and, for 2016-2025, the same window (`09` §2.5: "GBPUSD 43 rows, EURUSD 39, USDJPY 35, USDCAD 11, AUDUSD 6. Every instrument the six cells trade is represented in the count"). For N501 the nearest tested forms are in the record (T723, T724, T725, T704). | **Not satisfied** |
| **Layer two: the slot assignment** | The resulting p-value "must satisfy (A3) with respect to the slot-assignment process ... Where a slot is reused, this is a separate requirement from layer one and is not implied by it" (`rev3.4` §2.2). | **[G] Nothing**, and the two preconditions are unevidenced or absent (D.2). | **Not satisfied** |
| **The fallback route: both layers disjoint** | `rev3.4` §2.2: satisfied "by stating that fact, identifying both disjoint samples, and naming the sampling assumption under which disjointness implies the needed independence. If no such assumption can be named, B6 is not satisfied." | **[G]** No cell states two disjoint samples, and no sampling assumption is named anywhere in the record. | **Not satisfied** |

### D.4 Why the intuitive defences do not work, stated from the record

The brief asks specifically whether chronological ordering, separate files, separate datasets, and the absence of direct inspection are proof of independence. **[F] The record says each is not:**

- **Chronological ordering.** `rev3.5` §1: "Information outside the evaluation window may remain statistically dependent on the evaluation statistic through serial dependence, common factors, persistent volatility, regime dependence, or other mechanisms." An earlier date does not break any of those.
- **Separate files.** `rev3.5` §2: "Proximity in a file system is not distance in a probability space."
- **Separate datasets.** `rev3.4` §2.1: "Two samples can be disjoint in time and remain dependent through serial correlation across the boundary ... Two different instruments are not independent merely for being different."
- **Absence of direct inspection.** `rev3.5` §1: "Showing that the assignment preceded access, and that it did not directly inspect the evaluation data, is insufficient on its own." And `rev3.5` §2, on the recurrence: "Revision 3.4 had the procedural safeguards standing in for the statistical argument at the slot level, which is the same category error Revision 3 made at the gate level."

**[F]** The record also identifies the structural reason this error keeps recurring: "it will recur again in any place where a procedural control is asked to do statistical work" (`rev3.5` §2).

### D.5 What would actually establish A3 and B6

**[F]** Per `rev3.5` §1, three admissible routes, each requiring a written justification for **every possible occupant and every slot**: independence under a justified sampling model; a valid conditional null distribution; or another defensible selection-aware construction.

**[F]** Per `rev3.4` §2.2, layer one needs one of (a) to (d) with the derivation shown; layer two needs A3 with respect to the assignment process.

**[F]** Per `rev3.4` §3, the four things the guarantee needs in plain terms: one occupant per slot (structural), at most M slots (definitional), conditional validity given the assignment (the load-bearing assumption), and credible grounds for it (assignment settled before the evaluation data is touched, and no release informed by data inside the incoming hypothesis's window).

**[R]** Documentary work that would move this from "not established" to "assessable", without touching any evaluation data: write S1′ into the release procedure; create the access log; declare M; and require, per hypothesis, a one-page B6 layer-one statement and an A3 statement naming the route relied on. None of that establishes A3. It only makes the question answerable, which is a different and smaller thing.

### D.6 Explicit answers for section D

1. **[G] Is A3 established?** No.
2. **[G] Is B6 established at layer one?** No, for any of the six.
3. **[G] Is B6 established at layer two?** No, for any hypothesis or slot.
4. **[F] Is the assignment mechanism documented?** Yes, in outline: uniform allocation over a declared maximum, slot index preserved, release before access only, two releases recommended per slot index. Its parameter M is pending, S1′ is absent, and no allocation has occurred.
5. **[F] Is any independence or conditional-null assumption justified in the record?** No. None is stated, and the record pre-empts the four intuitive substitutes.

---

## E. Six-hypothesis readiness

### E.1 The table

Reading notes. "Specification finalised" means frozen in writing at rung 2 (`adoption_record_rev3` Part 2). "Eligible for registration in principle" means the specification condition for rung 3 is met and nothing about the hypothesis itself prevents a register entry; it does **not** mean a register exists to enter it in, or that registration is permitted today. "Eligible for testing today" means rung 6 and rung 7 could be completed now. No row can be, because no window passes either gate.

| Cell | Mechanism | Specification finalised | N101 frozen | N102 restatement approved by owner | Unresolved assumptions and defects | Eligible for registration in principle | Eligible for testing today |
|---|---|---|---|---|---|---|---|
| **N101** EURUSD: US-minus-German equity return differential predicts EURUSD up the next session | M1 uncovered equity parity | **No.** `adoption_record_rev3` Part 2: "**N101 is not frozen.** Its specification was rewritten and needs freezing before it moves past rung 2." | **No** | n/a | Four surviving limits that cap what a pass can mean: German rather than euro-area coverage; constituent bias running against the test; price index against total return; local-currency numeraire (`08` §4.4). Two severe defects (4.5-hour close mismatch, 11-hour signal-to-entry gap) were fixed before registration and are not limits (`08` §4.4). Blocker 13. | **No**, until frozen | **No** |
| **N102** AUDUSD: US equity strength predicts a high-beta currency up | M2 risk appetite | **No.** "**N102 is not frozen.** It was restated into a risk-appetite cell on AUDUSD and that restatement awaits owner approval." | n/a | **No** | The restatement itself is unapproved; the ASX 200 option that would restore the UEP differential is unauthorised; shares its instrument with N105, so a pass cannot be separated from commodity transmission (`08` §4.1); it is one of two instruments of M2, so a pass alone cannot establish M2. Blocker 8. | **No**, until ratified | **No** |
| **N103** USDJPY: US equity strength predicts the funding currency down, so USDJPY up | M2 risk appetite | **Yes**, one of the four "in final specification form" (`adoption_record_rev3` Part 2) | n/a | n/a | Second instrument of M2, and "the two legs are positively correlated because both are risk-on expressions" (`08` §4.1), so a pass alone cannot establish M2. No cell-specific blocker. | **Yes in principle**, subject to the register and slot questions in E.3 | **No** |
| **N104** USDCAD: oil price predicts the Canadian dollar up | M3 terms of trade | **Yes**, one of the four | n/a | n/a | WTI panel starts 2012, so its training window is 2012 to 2015; the limit must be stated on the row, and acceptance or a longer history is outstanding (`08` §4.1, §8 row 12). Blocker 12. | **Yes in principle**, with the limit recorded | **No** |
| **N105** AUDUSD: gold price predicts the Australian dollar up | M4 commodity currency | **Yes**, one of the four | n/a | n/a | Shares AUDUSD with N102; "provided N102's result is read first, because on a shared instrument the two signals cannot be separated otherwise" (`08` §4.1). No cell-specific blocker. | **Yes in principle**, with the reading-order condition recorded | **No** |
| **N501** EURUSD, GBPUSD, USDJPY, AUDUSD: daily direction sets the side, a pullback to the 60-minute mean times the entry | M5 multi-timeframe direction with entry timing | **Contested, see E.2.** Counted among the four in final specification form, but `08` §4.3 states the exit carries an unfixed look-ahead and "needs an exit-timestamp fix before registration" | n/a | n/a | Mechanism assignment M5 unconfirmed and M_max membership undecided (blocker 9); exit look-ahead unfixed (contemporaneous timestamp defect, `08` §4.3); nearest tested forms T723, T724, T725 and T704 are in the record; four instruments overlap four of the other five cells, so its errors are correlated with theirs; fails on Design A and is marginal on Design B (`08` §4.3, §7.3). | **No**, on the record's own words, until the exit fix and the mechanism decision | **No** |

### E.2 The N501 conflict, stated rather than smoothed

**[F]** Two statements in the held documents do not sit together:

- `adoption_record_rev3` Part 2: "Four of them are in final specification form", having already excluded N101 and N102, which leaves N103, N104, N105 and N501.
- `08_corrected_audit` §4.3: "It needs an exit-timestamp fix before registration: the exit at the daily close on the day the direction flips is the same close that produced the flip, which is the contemporaneous-timestamp defect, and the fix is to exit at the first 1-minute bar of the next London session, matching the entry rule."

**[F]** A specification with an unfixed defect that must be fixed before registration is not final in the rung-2 sense, which requires the entry and exit rules to be "frozen in writing" (`adoption_record_rev3` Part 2). The two documents were both written on 10 December 2026 and neither reconciles the other on this point.

**[A]** The most economical reading, offered as an inference and not as a finding: the adoption record counts N501 as final because its *parameters* are settled, while `08` records a defect in the exit *timestamp rule* that is a specification change and therefore a new row under `11_alpha_spending_spec` §7.6 ("A modified hypothesis is a new row with a new index"). Under that reading, N501 is not registrable until the fix is made and recorded, and the fix may itself be a new row.

**[R]** Ask the owner to settle which reading governs, because it changes whether N501 can be registered at all in its current form, and because a fix applied after registration would be the exact defect `11` §7.6 forbids.

### E.3 The one remaining documentary tension bearing on registration

**[F] Settled by Revision 3.6.** Whether registration requires a declared slot is no longer a tension. Rung 3 now reads: "Entered in the register with its frozen specification, its author and its date. No slot is required at this rung and none is recorded here. Registration is a record, not a permission." The question raised in the first issue of this report, and the owner decision it generated, are withdrawn rather than left standing.

1. **[F] There is no register to register into.** `11_alpha_spending_spec` §13 item 9: "The schema is a specification, not an implementation. No code was written." `adoption_record_rev3` Part 5 lists the register work as a remaining requirement.

### E.4 The seven abandoned candidates

**[F]** The seven removed cells are N201, N202, N203, N301, N302, N401 and N402 (`08_corrected_audit` §7.3, which names them as "the seven removed cells"; §4.1 counts six retained from thirteen proposed).

**[F]** Their status on the record: "Seven were abandoned unrun and are registered as such; they are not eligible and consume no slot" (`adoption_record_rev3` Part 4). `08_corrected_audit` §7.3: "They fail on both designs by a factor of four to seven, so their removal does not depend on the window decision, and that is the part of the audit that needs no authorisation."

**[F]** No held document records any of the seven being run, tested, registered, allocated or reopened. The verdicts for each of the seven are given in `08` §7.3 as edge ratios needed against the best measured breakout edge ratio of about 0.05 (N201 to N203 need 0.276 at the closed-family bar on 75 observations; N301 and N302 need 0.309 on 60; N401 needs 0.258 on 86; N402 needs 0.192 on 156).

**[G] Caveat on the strength of that confirmation.** "Abandoned and unrun" is confirmed here from the documents' own statements. It is not confirmed from an execution log or a register, because neither exists in the record. A register export or a run log would be needed to confirm it evidentially rather than documentarily.

### E.5 Explicit answers for section E

1. **[F] Specifications finalised:** three unambiguously (N103, N104, N105), plus N501 on the adoption record's count and not on `08`'s, plus none for N101 and N102.
2. **[F] N101 frozen:** no.
3. **[F] N102 restatement approved:** no.
4. **[F] Eligible for registration in principle:** three, definitively (N103, N104, N105). Revision 3.6 settles that registration requires no declared slot, so the pending maximum does not affect this count. None of the three is registered.
5. **[F] Eligible for testing today:** none of the six, on any reading.
6. **[F] The seven abandoned remain abandoned and unrun:** yes, on the record's statements, with the evidential caveat in E.4.

---

## F. Dependency map

### F.1 Stage by stage

Each row lists the blockers that must clear before that stage can complete, the requirements that sit outside the nineteen, and the binding constraint that will actually be felt first.

| Stage | Blockers that must clear | Requirements outside the nineteen | Binding constraint, in order |
|---|---|---|---|
| **1. Governance clearance** | **All nineteen.** Three subsets are each independently sufficient to refuse clearance: (i) the count and the record: 2, 3, 15; (ii) the window and the validity: 1, 17, 18, 19 plus both gates and A3/B6; (iii) the procedure and the bar: 11, 16. The family decisions 4, 5, 6, 7, 8, 9, 10, 12, 13 and 14 must also be recorded, because `09` §Conclusion requires that "every unresolved decision in section 7 remains his". | Access log; register implementation; N101 freeze; N102 approval. | The window. No amount of documentary work produces a qualifying window, because Gate A A1 needs a dated record that does not exist and Gate B needs a derivation that does not exist. |
| **2. Hypothesis registration** | **8** (N102), **9** (N501 mechanism), **13** (N101 limits recorded), **12** (N104 limit recorded). **1, 11, 15, 17 are not needed for a record entry.** Revision 3.6 settles this: rung 3 requires no slot, so registration is a record and not a permission, and the pending maximum M is not a prerequisite (`adoption_record_rev3` Part 2, rung 3 as amended). | N101 freeze; N102 ratification; N501 exit fix; a register to write into. | The freezes. Three of six hypotheses cannot be registered for want of a frozen specification, independently of any statistical question. |
| **3. Allocation** | **11** (the declared maximum), **16** (the procedure and gamma sequence), **8** and **9** (which cells are in the family). Plus **1**, because the family a bar is declared for depends on the window ruling. | The declared maximum fixed before the first allocation and never increased without a separately justified allocation (`adoption_record_rev3` Part 4). | M. Without a declared maximum there is no per-slot level, so allocation is undefined rather than merely unpermitted. |
| **4. Preregistration** | **16** (the per-cell fields: `gamma_i`, `alpha_i`, `wealth_ledger`, `looks_declared`, `prereg_hash`, `09` §4.9), **11** (the level being deposited), **9** and **8** (the cell set). | A timestamped, non-editable deposit; the frozen analysis plan; the frozen specification. | The fields do not exist in any implemented register, and the level does not exist until M is declared. |
| **5. First data access** | **1** (the reservation ruling), **17** (a qualifying window), **18** and **19** (if Design A or the promotion gate is used), **15** (so that the bar is not misdescribed as a guarantee), **16** (the procedure), **11** (the level). Plus Gate A and Gate B for the specific hypothesis, and A3/B6. | Access log; independent sign-off by a named verifier who did not author the hypothesis; the release procedure amended with S1′. | The window again, and the validity argument. Both must be satisfied, and neither substitutes for the other. |
| **6. Testing** | Everything in stage 5, plus the declared inner design: single look by default; a joint null law with code hash and seed for any group-sequential boundary; a demonstrated anytime-valid method for any anytime-valid design. | An implemented register that records the look, the p-value and the ledger state. | The method. No inner design has been established for any cell, and the record's own hard cases, path-dependent exits and overlapping windows, are exactly the cells in play (`11_alpha_spending_spec` §8.3). |

### F.2 What the map shows

**[M] Reading the map.** Three of the six stages are gated by items that are not statistical at all: registration by the freezes, allocation by M, preregistration by an unimplemented register. Only stages 5 and 6 are gated by the statistical work, and they are gated by all of it at once.

**[F] Two blockers gate more stages than any others.** Blocker 1 (the reservation ruling) reaches stages 1, 3, 4, 5 and 6. Blocker 11 (the bar and the declared maximum) reaches stages 3, 4, 5 and 6. Neither is a research question; both are single recorded decisions.

**[F] Two blockers reach only documentation.** Blocker 2 and blocker 3 change no threshold and no eligibility; they freeze the register's residual record. Closing them is necessary for governance clearance and sufficient for nothing.

**[F] Nothing in the map can be cleared by an agent's assertion.** `09` §7 preamble: "nothing in this audit resolves any of them."

---

## G. Evidence request list

Only the specific missing documents, approvals, logs and mathematical arguments needed next. Each item names what it closes and who can supply it. Nothing here authorises an action; the list is a request.

### G.1 Documents that exist somewhere and have not been produced

| # | Item | Closes or unblocks | Who holds it |
|---|---|---|---|
| 1 | The document containing the **full original wording of inherited blockers 1 to 14** | Verifies that the compressed table in `09` §7 is a faithful compression, and gives the authoritative text an independent reviewer will want to check against | The owner's document set |
| 2 | The four running totals (1,231; 5,771; 6,214; 6,654) **re-read against the rows that produced them**, or a restatement of the inherited block as unquantified | Blocker 2 | The ledger and the party that produced the totals |
| 3 | **T409's run file**, instrument set, trade count, code as it stood, and the row's note | Blocker 4 | The owner's file system |
| 4 | **`systems/backlog_prereg.md`**, to establish the promotion gate's text and, if it carries one, the date the 2016-2025 window was fixed | Blocker 19, and Gate A A1 for 2016-2025 | The owner's file system |
| 5 | **`05_adaptive_multiplicity_audit`, `06_cell_register_schema` (revised), `07_hypothesis_audit`, `10_mathematical_audit_10dec`** | Verifies the citations that `08`, `09` and `11` make to them, including the `06` §5.2 finding that no cell-level file carries a trial id | The owner's document set |
| 6 | **`prereg_vwap.md`**, the registered VWAP specification | Confirms the 72-cell structure and the four threshold cells that T614 collapsed into one (`08` §6.2) | The owner's file system |
| 7 | **The trial ledger** `trial_ledger-3111c0ea.csv` (763 or 764 rows), with the row that fails to parse identified | Makes the four counts and the 85-row overlap checkable by the reviewer | The owner's file system |
| 8 | **A register export or run log** showing the seven abandoned candidates (N201, N202, N203, N301, N302, N401, N402) were never run | Confirms section E.4 evidentially rather than documentarily | The owner |

### G.2 Records that do not exist and must be created

| # | Item | Closes or unblocks |
|---|---|---|
| 9 | **An append-only access log**, one entry per hypothesis, written at the moment of access, with each hypothesis carrying exactly one terminal state: released with no access and an authoriser, or accessed with a timestamp (`adoption_record_rev3` Part 3) | The recommendation of no release until it exists; S1; the credibility ground for A3; the auditability of every slot chain. Not one of the nineteen, and it gates stage 5 |
| 10 | **The S1′ restriction written into the release procedure**: a release decision must not be informed by data inside the evaluation window of the hypothesis taking the slot (`rev3.3` §1.2, §4; `rev3.4` §1.2) | A3's second credibility ground. Currently absent from the adopted release rule |
| 11 | **A dated record fixing each candidate evaluation window**, created before its data were examined | Gate A A1, which fails today for both windows |
| 12 | **Complete file and instrument lineage** for any candidate window, with no unexplained gaps, and the file inventory reconciled | Gate A A3 |
| 13 | **The N101 specification freeze**, recorded with its limits stated on the row | Rung 2 for N101; the N101 freeze requirement, outside the nineteen |
| 14 | **The N501 exit-timestamp fix**, recorded as a specification change and, if it changes the row, as a new row with a new index (`11_alpha_spending_spec` §7.6) | Whether N501 is registrable at all (section E.2) |
| 15 | **A register implementation** meeting the schema in `11_alpha_spending_spec` §9, with the per-cell budget fields of `09` §4.9 | Stages 2, 3 and 4 |

### G.3 Owner decisions, one line each

| # | Decision | Blocker |
|---|---|---|
| 16 | What RESERVED means: closed, or a counted re-read permitted, and at what count | 1 |
| 17 | Acceptance of the historical block as an exception, or an instruction to attempt reconstruction | 3 |
| 18 | DEM: substitute EUR, drop the leg, or drop the session-block family | 5 |
| 19 | Carry: close by record, or lift the standing off-mission instruction | 6 |
| 20 | Turtle: close on the five instruments, or run the remaining three | 7 |
| 21 | N102: ratify the risk-appetite restatement, or authorise the ASX 200 data dependency | 8 |
| 22 | N501: confirm M5 and include or exclude it from the declared family | 9 |
| 23 | The bar to declare, with its basis, recorded in the register | 11 |
| 24 | Whether R901 to R903 are authorised, labelled as corrections and not confirmations | 14 |
| 25 | Adoption of Alpha-Spending with a declared gamma sequence, the wealth ledger and the per-cell fields | 16 |
| 26 | Acceptance that any bar this cycle is a stated convention and not a guarantee, or production of the row-to-cell mapping | 15 |
| 27 | Which prior-look count is authoritative for Design A, or a decision to drop Design A | 18 |

### G.4 Data and mathematical arguments

| # | Item | Closes or unblocks |
|---|---|---|
| 29 | A dated high-impact **event calendar with consensus and actual**, from a citable source, for N601's window | Blocker 10 |
| 30 | A **longer WTI history**, or the owner's acceptance of the 2012-2015 training window | Blocker 12 |
| 31 | A **euro-area total-return index on a synchronised close**, or the owner's acceptance of N101's four limits | Blocker 13 |
| 32 | New data of one of the three kinds in blocker 17, with provenance predating its examination | The only route to an out-of-sample claim |
| 33 | **Per hypothesis, the five Gate B elements**: B1 the null law the declared method requires (as corrected in `rev3.2` §2.2); B2 the filtration enumerated including the selection event; B3 the test statistic and its null distribution conditional on the filtration, derived or bounded; B4 the pre-specified treatment of dependence and non-stationarity; B5 the testing method and its hypothesis-level validity | Gate B for that hypothesis. None exists for any of the six |
| 34 | **Per hypothesis, the B6 layer-one argument** naming one of routes (a) to (d) with the derivation, or two genuinely disjoint samples plus a named sampling assumption under which disjointness implies the needed independence | B6 layer one |
| 35 | **A written A3 statement per hypothesis and slot**, naming the route relied on: independence under a justified sampling model, a valid conditional null distribution, or another defensible selection-aware construction | A3, and B6 layer two |
| 36 | **A named independent verifier's sign-off** on B1 to B5 for each hypothesis, from someone who did not author it | The Gate B evidence requirement in `rev3.1` §1 |
| 37 | **A written argument that the realised data plausibly satisfy the assumptions**, made without inspecting the evaluation data | The last Gate B checklist item in `rev3.1` §3, which reads "None" |
| 38 | A **statistician's check of the composition theorem** in `11_alpha_spending_spec` §4.2 | `11` §13 item 1: "It should be checked by him or by a statistician rather than accepted because it appears in a document" |
| 39 | **The code hash and seed** for any group-sequential calibration, if a multi-look design is ever declared | The adopted condition on group-sequential use |
| 40 | **A promotion gate defined on data not yet read** | Blocker 19 |

---

## H. Final verdict

### H.1 The verdict

**GOVERNANCE CLEARANCE BLOCKED BY BOTH.**

Both failure classes are present, each is independently sufficient, and neither can be repaired by the other. The record says so itself: "Governance clearance would require all three to close: a defensible enumeration, valid p-values from data not used to generate the hypotheses, and a resolved historical count. None of the three is a matter of effort. The first needs a mapping the record does not contain, the second needs data that has not been read, and the third needs rows that were never written" (`09_governance_audit` Conclusion). The three map onto the two classes: the first and third are missing evidence; the second is unresolved mathematical validity compounded by missing data.

### H.2 Why not "blocked by missing evidence" alone

**[F]** Because the mathematical gap would survive the production of every missing document. `rev3.5` §1 states it in the exact terms this verdict needs:

> "The absence of an access log means the programme cannot currently demonstrate compliance with the procedural safeguards. **Even if those safeguards were fully documented, A3 would still require its own statistical justification, and that justification does not exist for any hypothesis.**"

**[F]** `rev3.1` §3 lists eight Gate B items, every one of which reads "None": no joint null law, no enumerated filtration, no derived or bounded null distribution, no dependence treatment, no non-stationarity treatment, no sequential method with hypothesis-level validity, no verifier's sign-off, and no written argument that the realised data plausibly satisfy the assumptions.

**[F]** No held document contains a derivation for any hypothesis. `09` §4.4 states the four assumptions the adopted procedure needs, and `09` §4.12 states the result: "one exact procedure is established for future work, and no valid procedure is established for any test the programme could run today."

**[M]** A derivation is not a document that can be found; it is an argument that must be constructed. Producing the T409 run file, the access log, the four running totals and the event calendar would leave A3 exactly as unjustified as it is now.

### H.3 Why not "blocked by unresolved mathematical validity" alone

**[F]** Because two of the gates fail for want of records that no derivation supplies.

- **Gate A A1** needs "a dated record fixing the evaluation window by rule or date range, created before its data were examined" (`rev3.1` §3). No such record exists in the documents held for either window, and no argument can create one after the fact.
- **Gate A A3** needs "complete file and instrument lineage for the window with no unexplained gaps" (`rev3.1` §3), which the record describes as only partially available, with the file inventory unreconciled.
- **Blocker 15** needs the row-to-cell mapping, which `09` §2.4 states "does not exist in the record".
- **Blocker 2** needs four running totals re-read against rows that were never written.
- **Blocker 10** needs a calendar and a consensus series that are not on disk.

**[M]** None of these is a mathematical question. A perfect validity argument for a hypothesis on 2016-2025 would still leave that window failing Gate A on A1 and A2, and still leave the count undefined.

### H.4 The evidence for the verdict, in the record's own words

| Claim | Source |
|---|---|
| "GOVERNANCE NOT CLEARED." | `09_governance_audit` Conclusion |
| "Neither gate is satisfied for any hypothesis in the programme." | `rev3.1` §4 |
| "No current evaluation window satisfies both gates." | `rev3.1` §4 |
| "No window passes Gate A, no hypothesis has a Gate B argument, there is no access log, and the release guarantee cannot be evidenced." | `rev3.4` §4 |
| "A3 is unjustified for every possible occupant of every slot." | `rev3.5` §3 |
| "The nineteen governance blockers remain open." | `rev3.1` to `rev3.5`, closing blocks |
| "Governance settings: adopted ... Allocation cap: pending ... Hypotheses: six proposed, four in final specification form. No allocations, no tests ... Evaluation window: unavailable ... Execution: unauthorised." | `adoption_record_rev3` Part 5 |
| "SPECIFICATION INTERNALLY CONSISTENT — AWAITING USER APPROVAL" | `11_alpha_spending_spec` §14.2 |

### H.5 What would move the verdict, and in what order

**[R]** This is a recommendation and authorises nothing. Ordered by what it unlocks per unit of work, using the record's own execution order where it applies (`08_corrected_audit` §7.5):

1. **Owner decisions that need no research**: blockers 1, 3, 6, 7, 9, 11 (with 5, 8, 14, 16 and the section E.3 clarification). These unlock the bar, the family and the procedure, and they are recorded sentences.
2. **Documentary recovery**: blockers 2, 4, 18, and the full wording of blockers 1 to 14. These unlock the register freeze and remove two record defects.
3. **The access log and S1′ in the release procedure.** Neither is one of the nineteen; both are preconditions for the release guarantee being evidenceable at all.
4. **A qualifying window** (blocker 17 plus Gate A A1 and A3). This is the only item that can make an out-of-sample claim possible, and it requires data the programme does not have.
5. **Per-hypothesis validity arguments** (Gate B B1 to B5, B6 both layers, A3). These can be drafted before a window exists, which is the one piece of the mathematical work that does not depend on data.

**[M]** Items 1 to 3 could be completed without touching a single price series. Even then the verdict would not change to "clearance possible", because item 5 is mathematical and item 4 is a data dependency. That is why the verdict is BOTH rather than either.

### H.6 Limits of this report

**[G]** Blockers 1 to 14 are reconciled from a compressed table. An independent reviewer checking quotations against sources will find that the text quoted here is `09_governance_audit` §7's compression, not the original. The original is not held. This is stated in section B and repeated here so it cannot be missed.

**[G]** Approvals and instructions are recorded as the documents record them. The Telegram messages are not held, so no owner approval cited here has been verified against its source message.

**[F]** No blocker was closed, no verdict changed, no count reduced, no threshold declared, no slot allocated, no M chosen, no hypothesis registered or preregistered, and no evaluation window inspected. The report is a reconciliation of ten documents and nothing more.

**[A]** One inference is used and labelled: that `adoption_record_rev3` is Revision 3 or the same text (reading conventions, above). One reading is offered and labelled: the N501 final-specification tension (section E.2). Both are marked where they appear, and neither carries a conclusion that would fall if the inference or reading were rejected.
