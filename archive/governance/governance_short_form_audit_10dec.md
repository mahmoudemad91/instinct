# Consistency audit of the short form, and change log

10 December 2026. Documentary only. Authorises nothing.

Audit of `governance_clearance_short_10dec.md` revision 2, with the amended text returned as revision 3.

---

# A. Independent audit findings

## A.1 Confirmed errors in the short form

**A1.1 Blocker 2 was carried as a flat contradiction when the record had already resolved part of it.** The short form said "the 4,540 block cannot be a subset of 3,881" without saying that 4,540 and 3,881 are different kinds of number. That is a real error of omission, because it presents a withdrawn claim as a live arithmetic impossibility.

What the record actually says. `06_cell_register_schema` §5 table defines the two distances separately: 4,527 is 6,654 less the file-only basis of 2,127, and 3,881 is 6,654 less the recoverable union of 2,773. `08_corrected_audit` §2.4 then states the provenance of the block: "The block is 5,771 - 1,231 = 4,540 cells." `08` §2 row 1 withdraws the claim that the block is a component of both distances, and `08` §2.4 sets out two readings and says "The document does not have the evidence to choose between them."

So 4,540 is an increment between two running totals and 3,881 is a stock, a class of the documented total. The set relation that failed was a claim in `06`, already withdrawn. On the numbers themselves nothing is contradictory: if the two running totals share a basis, the 4,540 cells lie inside the 6,654, at least 659 of them must carry a file or a stated count, and at least 13 must carry a file, since only 4,527 of the 6,654 have no file. All three figures are internally consistent.

The short form's flat phrasing was the error. The arithmetic was not.

**A1.2 Blocker 16 was described as though the owner had not decided a policy.** The short form listed "adoption of Alpha-Spending with a declared gamma sequence" as unresolved, which reads as an open request for a policy the owner has already approved. He approved uniform allocation over a declared maximum, not a gamma sequence. Those are different procedures, and the short form did not separate them. It therefore risked both asking for a decision already made and implying that the decision made had closed the blocker. Neither is right.

**A1.3 The release safeguard was stated without its limits.** The short form said the release rule does not yet carry the prohibition on being informed by data inside the incoming window. It did not say that adding the prohibition is procedural only and does not establish the slot-level condition. Read alone, it implied that writing the sentence closes the gap.

## A.2 Unresolved evidence gaps, not errors

**A2.1 Whether the two running totals share a basis is not established.** `08` §2.4 names what would settle it: the four running totals, 1,231 on 7 December, 5,771 on 8 December 04:32, 6,214 on 9 December 00:05 and 6,654 on 9 December evening, re-read against the rows that produced them. That re-read has not been done. Blocker 2 stays open and the block may have no defensible size at all.

**A2.2 The block is stated as approximate in one place and exact in another.** `06` §3 and `08` §2.3 say "about 4,540"; `08` §2.4 states it as exactly 5,771 less 1,231. If the underlying counts are approximations the difference is an approximation, and the 659 and 13 figures derived from it are approximations too. This does not change any status but it should not be quoted as exact arithmetic.

**A2.3 Blocker 16's implementation requirement is missing on its own ground.** Whatever is decided about the representation, there is no wealth ledger and no per-cell register implementation. `11_alpha_spending_spec` §13 item 9: "The schema is a specification, not an implementation. No code was written." So the blocker cannot close today even if the representation question were settled.

**A2.4 No ledger rows were retrieved.** The brief asked for the original four running totals and their underlying ledger rows. The four totals are stated in `08` §2.4 and `09` §5. The rows that produced them are not in any held document. The ledger extracts held are `trial_ledger`, `ledger_index` and `audit_9dec_ledger_T497_T720`, and none of them carries a running total by date. So the reconciliation cannot be done from what is held, and this report does not attempt it.

---

# B. Narrowly amended short form

Returned as `governance_clearance_short_10dec_rev3.md`. Structure, terminology, date and all unrelated findings are preserved. Four amendments, listed below.

---

# C. Change log

## C.1 Header

- **Original:** "Revision 2, incorporating Governance Revision 3.6. Documentary only."
- **Replacement:** "Revision 3. Incorporates Governance Revision 3.6 and the owner's approved statistical-governance settings", plus one sentence naming what revision 3 changes.
- **Reason:** the revision number must reflect that the document has been amended, and the settings must be named because amendment C3 depends on them.
- **Evidence:** none needed; bibliographic.
- **Blocker status effect:** none.

## C.2 Blocker 2, table row and new note

- **Original row:** "The 4,540 block cannot be a subset of 3,881" with "The four running totals re-read against their rows".
- **Replacement row:** "The 4,540 block and its relation to 3,881", with "The four running totals re-read against their rows, or the block restated as unquantified". Followed by a new note under the table.
- **Reason:** the original row asserted a contradiction the record had already narrowed, and omitted the second available remedy that `08` §8 row 2 itself names.
- **Evidence:** `06_cell_register_schema` §5 table for the two distances; `08_corrected_audit` §2.4 for the provenance "The block is 5,771 - 1,231 = 4,540 cells" and for the two readings; `08` §2 row 1 for the withdrawal of the "component of both" claim; `08` §8 row 2 for "or the block restated as unquantified".
- **Blocker status effect:** none. Blocker 2 remains PARTIALLY EVIDENCED and open. The note says explicitly that it is not closed by the arithmetic.

## C.3 Blocker 16, table row and new note

- **Original row:** "Adoption of Alpha-Spending with a declared gamma sequence", cleared by "Owner: approval, with the wealth ledger and per-cell fields".
- **Replacement row:** the same blocker label, cleared by "Owner: record the blocker as superseded by the adopted uniform policy, or adopt the gamma-sequence representation. The implementation it also asks for is missing either way". Followed by a new note under the table.
- **Reason:** the original conflated a policy the owner has approved with a different procedure the blocker names, and with an implementation that does not exist. It could be read either as asking for a decision already made or as claiming that decision had closed the blocker.
- **Evidence:** the owner's approval of uniform allocation over a declared maximum with per-slot level 0.05 divided by M, recorded at Telegram 89735384 and carried in the adoption record; `09_governance_audit` §7 row 16 for the blocker's original wording; `11_alpha_spending_spec` §13 item 9 for the absence of an implementation.
- **Blocker status effect:** none. Blocker 16 remains OPEN. The note states that the approval does not adopt the gamma sequence and does not close the blocker.

## C.4 Section 3, the release safeguard

- **Original:** "the release rule does not yet carry the prohibition on being informed by data inside the incoming hypothesis's evaluation window".
- **Replacement:** three named statements. The safeguard itself, in the form "No release or replacement decision may be informed by data from the incoming hypothesis's evaluation window". Then that it is procedural and not proof of statistical validity, does not establish the slot-level condition and does not close Gate B. Then that the slot-level condition remains unjustified for every possible occupant and slot, with the four reasons.
- **Reason:** the original stated the gap without its limit, which implies the sentence closes it.
- **Evidence:** Governance Revision 3.3 §1.2 and §1.4 for the safeguard and its classification; Revision 3.4 §1 for the slot-level condition; Revision 3.5 §1 for the statement that procedural safeguards do not establish it.
- **Blocker status effect:** none. No blocker is closed. A3 remains unjustified.

## C.5 Unchanged

Sections 2, 4, 5, 6 and 7 are unchanged in substance. Revision 3.6 integration was already correct and is preserved: N103, N104 and N105 eligible in principle; N101 not frozen; N102 awaiting approval; N501 not eligible; registered, allocated, preregistered and testable all zero; registration needs no slot or maximum; allocation needs a declared maximum; the register implementation is missing.

---

# D. Final status

**Blockers.** Eleven open, eight partially evidenced, none documentarily resolved. The counts and the per-blocker statuses are unchanged from revision 2.

**Windows.** None qualifies. 2016-2025 remains RESERVED. 2013-2015 is a third spent window, not a fallback.

**Hypotheses eligible for registration in principle:** three, N103, N104 and N105.

**Registered: zero. Allocated: zero. Preregistered: zero. Testable: zero.**

**Execution.** None authorised and none performed. No backtest, no new cell, no parameter optimisation, no price-data calculation, no reserved-window inspection, no allocation, no registration, no preregistration, no test, no trade, no blocker closure and no historical verdict change.

**Verdict, unchanged and not upgraded.** GOVERNANCE CLEARANCE BLOCKED BY BOTH. Missing evidence and unresolved mathematical validity are each independently sufficient, and neither repair touches the other. Three findings in this audit make the blocking clearer rather than weaker: the block behind blocker 2 may have no defensible size, the procedure the owner approved is not the procedure blocker 16 names and neither is implemented, and the release safeguard is procedural and cannot substitute for the missing validity argument.
