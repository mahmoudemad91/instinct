# Governance clearance: the nineteen blockers, short form, Revision 7.12

10 December 2026. Documentary audit only. Authorises nothing.

Revision 7.12 is an audit of Revision 7.11 against the source files held in this conversation (`09`, `11`, `12`, `04_register_design`, the cell inventory, the owner-approval transcript, the strategy inventory and the two FundingPips files). It corrects four wording or attribution defects in the 7.11 body, adds one unresolved item to Part 4, and adds Parts 6 to 9: a source-verification matrix, the original nineteen-blocker table with the Blocker 16 field-set comparison, a reconciliation of the programme-objective and FundingPips material, and the remaining evidence and owner decisions. Part 10 gives the final audit statement. No formula, ledger identity, worked figure, allocation bound, blocker status, status count, window, setting, historical verdict or execution restriction changes, and whether a second release is authorised stays unresolved.

**Verdict, unchanged: clearance is blocked by both missing evidence and unresolved mathematical validity.**

---

# PART 0. Executive summary of this audit

## 0.1 Status snapshot (carried forward, not changed)

| Item | Status |
|---|---|
| Governance blockers | 19 total: 11 open, 8 partially evidenced, 0 closed |
| Governance clearance | BLOCKED |
| Gate A (provenance) | Not satisfied |
| Gate B (statistical validity) | Not satisfied |
| Qualifying clean window | None identified |
| 2016-2025 | RESERVED |
| 2013-2015 | Spent / contaminated |
| Eligible for registration in principle | 3: N103, N104, N105 |
| Registered / allocated / preregistered / testable | 0 / 0 / 0 / 0 |
| M | Undeclared |
| `release_rule` | Unset |
| Register, wealth ledger, access log | None evidenced |
| S1' | Proposed, not in force |
| Execution authorised / performed | None / none |

## 0.2 What this audit found

Findings are classified so that drafting defects, source-authority gaps and unresolved owner decisions are not mixed.

| # | Finding | Class | Disposition in 7.12 |
|---|---|---|---|
| F1 | Theorem 1's C1 is stated in the source as "γ_i ∈ A_i, γ_i ≥ 0, Σ_i γ_i ≤ 1 a.s." (`11` §4.2). Revision 7.11 §2.8 lists the weight-sum condition as a premise additional to C1 and C2. It is a component of C1, not a third premise. | Drafting, corrected | Corrected in 1.4 and 2.8 |
| F2 | `11` §4.4 item 6 reads "A released slot re-charged twice." Revisions 7.10 and 7.11 describe it as using "different words" that omit "twice". Taken literally "re-charged twice" means two re-charges, which sits badly with "charged twice" meaning two charges in §7.5 and §10.6. | Drafting, corrected; the underlying wording conflict is recorded | Corrected in 1.3; recorded in Part 4 item 5 |
| F3 | The §10.6 worked example that 7.11 cites as a "charged twice" statement carries an arithmetic error that `12` corrects (lifetime total 1.0, not 0.96875). | Source reliability, recorded | Note added to 1.3 |
| F4 | Blocker 2's "at least 659" deduction needs 3,881 to be the exact "neither" count, which holds only if the 646 stated cells are disjoint from the 2,127 file-evidenced cells. The inventory says they may overlap. Only "at least 13" survives without that assumption. 2,773 is the upper end of the union, not a fixed figure. | Drafting / conditional arithmetic, corrected | Note on blocker 2 amended |
| F5 | The held owner transcript has two timestamped messages and no message ID; the "B / B / A-with-conditional-B" letters are not mapped to settings in it; and it contains no statement permitting replacement of a hypothesis released before data access. The second message is a task prompt addressed to another assistant. | Source-authority gap | New Part 4 item 13 |
| F6 | `04_register_design` is a count-based Bonferroni register (`bar(M) = Φ⁻¹(1 − 0.05/M)`, M the number of historical-plus-new cells). It has no γ, α_i or slot fields. It is a different multiplicity procedure from the uniform-slot construction the owner approved, and "M" means a different thing in each. | Unresolved owner decision (feeds Blocker 16) | Part 7.2 |
| F7 | The handoff's §3 table labels 4,527 as the distance from 6,654 to the recoverable union 2,773. That subtraction gives 3,881. 4,527 is 6,654 − 2,127 (the file total). The handoff also gives 763 data rows where `04` and the inventory say 764. | Handoff discrepancy | Part 6.3 |
| F8 | Handoff §17 FundingPips parameters conflict with the held record on the risk cap, the daily loss limit and the period framing. | Source discrepancy | Part 8 |
| F9 | The strategy inventory's header says "Failed (17)" over nineteen rows (#5 to #23), and labels one rule "verified cost-net positive" on an 85-event window spanning 2015-2026, which overlaps the reserved and spent windows. | Source discrepancy / status caution | Part 8.3 |
| F10 | `11` §7.5 states I1 and I2 over H_t, "the set of hypotheses holding a charge at time t". The "live rows" ambiguity that 7.11 §2.10 records is a rewording artefact, not a source ambiguity. | Drafting-only | Recorded in 2.10 note; invariant wording left as is |

## 0.3 What was checked, in the six categories

1. **Source text.** Each quotation in 7.11 Part 1.2 and the other quotations I could locate were compared character by character against the held files. All matched. Part 6.1 lists them.
2. **Owner-approved policy.** The held transcript approves three prospective settings and nothing else. Part 6.2.
3. **Proposed interpretation.** The two-use cap on R* remains the best-supported interpretation, not an express rule and not owner-approved.
4. **Mathematical consequence.** The bounds, identities and worked examples were recomputed by a separate state-machine simulation, not by reading the document's own tables. Part 6.4.
5. **Implementation evidence.** None. No register, ledger or access log is held.
6. **Execution evidence.** None. Nothing was run on price data or any window.

---

# PART 1. The ruling on R* reuse

## 1.1 The question

Revision 7 said three things that could not all be true. Section 2.9.1 said allocation events are unbounded under R*. Section 2.9.5 said a released slot may be charged again to at most one later hypothesis. Part 4 item 9 said R* sets no limit on releases per slot.

## 1.2 What the sources say

Four statements in the held specification, and one in the independent audit, bear on it. Each is quoted verbatim.

**Rule text, `11` section 7.5 rule R\* item 4:** "The slot s returns to the free pool. It may be charged again, to at most one later hypothesis, and the ledger records both uses against the slot."

**Rule commentary, `11` section 7.5, closing paragraph:** "Release lets a slot be charged twice over the life of the programme, so the total alpha allocated over all time can approach α even when some allocations were released."

**Worked example, `11` section 10.6:** "What this shows is the limit stated in §7.5: release lets a slot be charged twice over the programme's life, which is inside the guarantee and is a real increase in the number of hypotheses that can be tested at full budget."

**Cases covered, `11` section 4.4 item 6:** "A released slot re-charged twice. Covered by the release rule in §7.5, whose invariant is that each slot is charged to at most one live hypothesis at a time."

**Independent audit, `12` R5:** "A released slot may be charged to one later hypothesis, and the ledger records both uses."

## 1.3 The ruling

**Interpretation A. A slot has two uses in total: its initial allocation and at most one reuse after a permitted release.**

The operative language is item 4, and "the ledger records both uses against the slot" fixes the count at two. Two further statements in the same document say "charged twice" rather than "charged again and again": section 7.5's closing paragraph and the section 10.6 worked example. Section 4.4 item 6 does contain the word "twice" ("A released slot re-charged twice"), but it is a heading in a list of cases the composition must survive, and what it states as the rule is the live-slot invariant, so it is cited here as support for that invariant and not as a statement that fixes the count. Revisions 7.10 and 7.11 described it as using different words that omit "twice"; that description was inaccurate and is corrected here. Taken literally, "re-charged twice" means two re-charges, which is three charges in total and does not agree with "charged twice" in section 7.5 and section 10.6 meaning two charges. The looser reading, a slot charged a second time, is the likelier one, but it is an inference. The independent audit's R5 says "one later hypothesis". There is no sentence anywhere in the held record that permits a third use.

Interpretation B, repeated reuse, has no textual support. The invariant proof in section 7.5 is indifferent to the number of uses, which is a different thing from permitting more than two, and that is the distinction I collapsed in `adoption_record_and_cap_10dec_rev3` Part 3 when I wrote that "mathematically there is no limit" and recommended a limit of two releases per slot. The "no limit" claim is wrong as a statement about the rule, because item 4 caps a slot at two charges. The recommendation of two releases is a separate question and does not by itself carry a third use: a release is not an allocation and creates no charge. Revision 7.5 read the recommendation as necessarily meaning three uses. That was wrong and it is corrected here. Two releases are consistent with two charges, one per charge, and the slot is then uncharged and exhausted. The recommendation would exceed the rule only if each release were followed by a new charge, which is one of the two readings its own words leave open, and Part 4 records which is meant as unresolved. The "no limit" claim remains wrong and is mine, the record is in a document already delivered, and the rule text governs as against it, read on the two-use interpretation.

**Item 4's phrase "returns to the free pool" describes one release, not both.** It sits in the sentence that permits the second charge, so it describes a release that leaves the slot available for that charge. Applied to a release of the second charge it would be wrong, because the slot would then be uncharged and exhausted and no third charge is permitted. The text does not distinguish the two cases, which is part of why the second-release question stays open.

**What is still not airtight.** No sentence says "a slot may be reused at most once" in those words. The count of two is established by "both uses" and "charged twice", which are descriptions of the permitted case rather than an explicit prohibition on a third. A third use would contradict both phrases, so the operative reading is a cap of two, and a clarifying sentence in the specification would remove the residual doubt. That residual is recorded in Part 4. The two-use reading is the best-supported reading of the text. It is not an express prohibition, it is not an owner-approved rule, and whether a second release is authorised is a separate question that stays open.

**Source notes added in Revision 7.12.** Three observations on the same texts, none of which changes the ruling. First, item 4's words "to at most one later hypothesis" can be read per release: each release is followed by at most one later charge. Read that way they restate invariant I1 (one live occupant at a time) and by themselves set no cap on the number of release-and-recharge cycles. The cap of two rests on "both uses" and "charged twice", which describe the permitted case and do not state a prohibition. Second, the section 4.4 item 6 wording is discussed above. Third, the section 10.6 paragraph that contains one of the "charged twice" statements has an arithmetic error acknowledged by the independent audit (`12`): the lifetime total it gives as 0.96875 is 1.0, and `12` supplies a general counterexample to the reason offered. The quoted sentence is correctly quoted, but its force as support for a cap is weaker than 7.11 implied, and the sentence after it describes what Theorem 2(iv) forbids and not a limit on charges. The two-use reading remains the best-supported reading; these notes are a reason to ask the owner for the clarifying sentence rather than to rely on inference.

## 1.4 Consequences of each interpretation

Symbolic in M and alpha, with gamma = 1/M. The three columns are the two readings and the unresolved reading Revision 7 adopted. All three concern R*; under `release_rule = "none"` a slot's maximum is one allocation, and 2.9.6 treats that configuration.

| Consequence | A: two uses per slot (the ruling) | B: repeated reuse | C: unresolved |
|---|---|---|---|
| Uses per slot index | at most 2 | unbounded | unbounded |
| Release events per slot index | at most 2, one per charge, the second leaving the slot exhausted | unbounded | unbounded |
| State of a slot after a release | uncharged; available after the first, exhausted after the second | uncharged, still available | uncharged, still available |
| Maximum allocation events, all time | 2M | unbounded | unbounded |
| Maximum distinct hypotheses ever allocated | 2M | unbounded | unbounded |
| Maximum hypotheses reaching first data access | M | M | M |
| Maximum hypotheses actually tested | M | M | M |
| Can gross allocation exceed alpha | Yes, up to 2 alpha | Yes, without bound | Yes, without bound |
| Partition identity G = C + Rel = O + S + Lapsed + Rel | holds | holds | holds |
| Union-bound inequality, P(∪E_i) ≤ Σ P(E_i) | holds, unconditionally | holds | holds |
| FWER control by the union bound over tested hypotheses | valid given valid p-values at the allocated levels and at most M tested; Theorem 1's stated guarantee is sufficient under C1 and C2 | same | same |

**A release is not a use.** It reverses the charge of an allocation already made. What it leaves behind depends on which charge it ended: after the first, the slot is uncharged and available for its permitted second use; after the second, it is uncharged and exhausted and does not re-enter the allocatable pool. Nothing in the table above moves because a slot is released twice rather than once, except the release count: the allocation events stay at two for that slot and no third charge follows.

**Three separate claims, kept apart.** The inequality P(∪E_i) ≤ Σ P(E_i) holds for any countable family of events. It needs no condition belonging to this programme. FWER control at level alpha follows from it when at most M hypotheses are tested and each tested true null's p-value is super-uniform at the level it was allocated, which under a constant sequence is alpha/M for every one of them. That argument needs the bound on the number tested and the validity of the individual p-values at their allocated levels. It does not independently need predictable weights, because the allocated levels are fixed before any test. Theorem 1 is a separate statement, and it is stated here as it stands: its sufficient conditions are C1, predictable nonnegative allocation weights with sum at most one almost surely (`11` section 4.2 states C1 as "γ_i ∈ A_i, γ_i ≥ 0, Σ_i γ_i ≤ 1 a.s."), and C2, conditional validity of the inner test at the realised level. C1 does work the fixed-level argument does not need, and it is what an adaptive sequence depends on when the level for a later hypothesis is a function of earlier outcomes; for the constant sequence it is satisfied automatically, which is the subject of 2.8. C2, conditional validity, implies the unconditional validity at the allocated level that the fixed-level argument needs, and is stronger than it.

Neither route is available to this programme today. M is undeclared, so the bound on the number tested is absent, and no p-value's validity at its allocated level has been established, which is C2's content.

**The finding that matters.** The guarantee is unaffected by the choice. The bounds that the union bound uses are the two that do not move: at most M hypotheses reach data access, because a row that has accessed data can never release and so holds its slot permanently, and at most M are tested. The number of allocation events is bookkeeping about gross allocation, not a condition of the theorem. That is why the ambiguity could sit in the record without touching the verdict, and it is why resolving it changes no blocker, no count and no window.

---

# PART 2. The corrected short form

## 2.1 The nineteen

Eleven open, eight partially evidenced, none documentarily resolved. Partially evidenced means part of the record exists but the specific item that would clear it does not. Dependencies overlap: a blocker can need an owner decision and an implementation at once, so the counts classify blockers, they do not partition them, and the lists of who clears what do not sum to nineteen.

| # | Blocker, short label | Status | Who or what clears it |
|---|---|---|---|
| 1 | What RESERVED means | Open | Owner: one sentence, closed or a counted re-read |
| 2 | The 4,540 block and its relation to 3,881 | Partly evidenced | The four running totals re-read against their rows, or the block restated as unquantified |
| 3 | Whether the historical block may be an exception | Open | Owner: accept the exception or order reconstruction |
| 4 | T409's V1 number has no specification | Partly evidenced | T409's run file and inputs, or withdrawal |
| 5 | DEM in the session-block pair set | Open | Owner: substitute, drop the leg, or drop the family |
| 6 | Carry is off mission | Open | Owner: close by record, or lift the instruction |
| 7 | Turtle registered 8 instruments, ran 5 | Open | Owner: close on the five |
| 8 | N102's restatement and the ASX 200 option | Open | Owner: ratify, or authorise the data dependency |
| 9 | N501's mechanism, and whether it enters the maximum | Open | Owner: confirm M5, include or exclude N501 |
| 10 | N601 has no event calendar | Open | Data: a dated calendar with consensus and actual |
| 11 | The bar to declare for the next cycle | Open | Owner: a recorded choice with its basis |
| 12 | N104's WTI panel starts 2012 | Partly evidenced | A longer history, or acceptance |
| 13 | N101's four surviving limits | Partly evidenced | A euro-area total-return index on a synchronised close |
| 14 | Whether R901 to R903 are authorised as corrections | Open | Owner: authorise, labelled corrections |
| 15 | No defensible count of the 2016-2025 testing family | Partly evidenced | The row-to-cell mapping, or acceptance that the bar is a convention |
| 16 | Alpha-Spending with a declared gamma sequence as the register's procedure | Open | Owner: approval of section 4 as the register's procedure with the wealth ledger and the per-cell fields, naming the field set. Then a declared maximum, then an implementation |
| 17 | No unread window exists on disk | Partly evidenced | New data: a new instrument, a longer history, or an unread window |
| 18 | The Design A bar is understated | Partly evidenced | A decision on which prior-look count is authoritative |
| 19 | The promotion gate is defined on the window itself | Partly evidenced | A gate defined on data not yet read |

Eleven are owner decisions: 1, 3, 5, 6, 7, 8, 9, 11, 14, 16 and 19. Three need a document that exists somewhere and has not been produced: 2, 4 and 18. Four need data: 10 and 17, with 12 and 13 closing on acceptance. Two need a count or an implementation: 15 and 16. Blocker 16 appears in two groups because it needs an owner approval, a declared maximum and an implementation, and the groups are not exclusive.

### Note on blocker 2

4,540 is the recorded increment between two running totals, 5,771 less 1,231, taken on 8 and 7 December. 3,881 is a class of the documented total: the cells with neither a file nor a stated count, being 6,654 less the 2,773 recoverable union. One is an increment and the other is a stock.

The claim that the block was the largest component of both distances has been withdrawn, because a set of 4,540 cannot be a subset of a set of 3,881. That withdrawal stands.

The deductions are conditional. If the counts are exact and share a basis, then the 4,540 cells lie inside the 6,654, at least 659 of them carry a file or a stated count, and at least 13 carry a file, since only 4,527 of the 6,654 have no file. That is arithmetic on recorded numbers, not cell-level evidence.

**Revision 7.12 qualification.** The 659 figure needs one further condition. It uses 3,881 as the exact size of the class with neither a file nor a stated count, and 3,881 equals 6,654 less 2,773 only if the 646 stated cells are disjoint from the 2,127 file-evidenced cells. The cell inventory says they may already be inside the file count under names it could not match, in which case the union is smaller than 2,773 (it lies between 2,127 and 2,773) and the neither class is larger than 3,881 (up to 4,527). Without the disjointness assumption only "at least 13 carry a file" survives; with it, "at least 659 carry a file or a stated count". Equally, 2,773 is the upper end of the recoverable union, not a fixed figure. The handoff dossier's statement that 4,527 is 6,654 less 2,773 is an arithmetic slip: 4,527 is 6,654 less 2,127.

Two things keep it open. The four totals have not been reconciled against the rows that produced them, and the block is approximate in some sources and exact in another, so the conditional arithmetic inherits the precision of the counts it rests on.

### Note on blocker 16

The blocker is an approval of the register's procedure, not a question about the mathematics of allocation. The mathematics is settled: uniform fixed-M allocation is the constant finite-prefix member of the gamma-allocation family, 2.8 gives the argument, and that member is the setting he chose.

Three items clear it, in this order, and the row needs all three. First, his approval of section 4 of `09` as the register's procedure, with the wealth ledger and the per-cell fields, naming which field set he is approving, because three lists exist: `09` section 4.9, `04_register_design` section 4 and `11` section 9.1. Second, a declared maximum, which is blocker 11's subject. Third, an implementation. The approval on record at Telegram 12:36 is three statistical settings and covers none of the three.

Adopting the procedure clears this blocker and nothing else. `11` section 13 item 7: "seventeen of them would survive adoption of the procedure unchanged."

## 2.2 Does any window qualify

No. Two gates, neither substituting for the other.

**Gate A, provenance.** Not satisfied. No dated record fixes either window before its data were examined. The reads are documented: T483 onward, the T528 screen, the T537 pre-screen, T557, T646, T722, T733, T746, T749, T754 to T759. The promotion gate itself is defined on 2016-2025. There is no access log and the file inventory is not reconciled.

**Gate B, statistical validity.** Not satisfied for any hypothesis on any element. No null law, no enumerated filtration, no derived or bounded null distribution, no treatment of dependence or non-stationarity, no verifier sign-off. This is the condition the theorem needs as C2. It is absent, and the absence of a validity argument is what the gate tests; the gate is not satisfied, which is not a demonstration that the tests are invalid.

2013-2015 is a third spent window, not a fallback, and its bar is unsettled at 3.176, 3.2639 or 3.5411 depending on the enumeration.

The count behind the 2016-2025 family is not established: 84, 101, 116 and 299 are each defensible readings sharing only 85 rows, and 451 rows state no window at all.

## 2.3 Slot-level validity and the release safeguard

**S1', proposed, not in force.** No release or replacement decision may be informed by data from the incoming hypothesis's evaluation window. The approved rule already requires release before data access with a documented reason, decision and authoriser; S1' adds that the decision itself must not rest on data inside the window the incoming hypothesis will be tested on. It is a proposal until it is written into the release procedure.

**It is procedural and it is not proof of statistical validity.** It does not establish either route's condition and does not close Gate B. A control that keeps a decision away from data does not make the data independent of the decision.

**Two routes to FWER control, and they are not the same condition.** Neither is established for this programme. Nothing here chooses between them.

**Route A, Theorem 1's conditional route.** For every slot and for every hypothesis that could occupy it, including a replacement taking a released slot, the inner-test p-value must be super-uniform conditional on the complete information available before that test. That is the conditional-validity condition C2, which Theorem 1 uses as a sufficient condition together with C1.

**Route B, the fixed-level union-bound route.** For the hypotheses actually tested, at most M of them, each tested true null's p-value must be valid at the threshold it was allocated, which under the constant sequence is alpha/M for every one of them. Where candidate generation, selection or slot assignment is data-dependent, that validity must survive those processes. A p-value that is valid for a hypothesis considered in isolation does not automatically remain valid for a hypothesis that was selected because its data looked favourable. Selection-aware validity must be established, not assumed. This route does not independently require predictable weights C1, and it does not require the full conditional condition C2.

**What "complete" has to mean.** For route A the requirement is assessed against everything known when the p-value is produced, not against a convenient subset. The same information governs route B's selection question, because generation, selection and assignment are the steps that can break a validity argument. The following list is illustrative of that information set and is not a substitute for identifying the actual filtration for each hypothesis:

- prior data and prior test outcomes on any window that has been read;
- how the candidate was generated and how it was selected from the set considered;
- the hypothesis specification, and every change made to a specification;
- prior research decisions that influenced the selection, including decisions about what not to test;
- the allocation history, including which slot was taken and by which rule;
- release decisions, their reasons and their authorisers;
- reassignment history, where a slot was charged to a predecessor that never accessed data.

The mechanism is specified as uniform allocation over a declared maximum, but the maximum is pending, S1' is not in force, no allocation has occurred, and no such conditional-null assumption is justified for any hypothesis.

**Three things this does not say.** It does not say that independence is necessary: conditioning on the full history is route A's requirement, and a construction that satisfies it need not be independent. It does not say that conditional validity has been established for anything here; it has not. And it does not say that any inner test is invalid: C2 is absent from the record, and an argument not made is not an argument refuted.

## 2.4 The six hypotheses

| Hypothesis | Specification status | Registration in principle | Testing |
|---|---|---|---|
| N101 | Not frozen | No | No |
| N102 | Restatement awaiting owner approval | No | No |
| N103 | Final | Yes | No |
| N104 | Final, WTI limitation to be recorded on the row | Yes | No |
| N105 | Final, reading-order condition to be recorded | Yes | No |
| N501 | Contested: exit-timestamp defect unfixed | No | No |

Eligible for registration in principle: three. Registered, allocated, preregistered and testable: zero.

Registration requires no declared slot and no declared maximum. Allocation does require a declared maximum, and it remains undeclared. A register implementation is missing, so eligibility has not turned into a record entry.

The seven abandoned candidates, N201, N202, N203, N301, N302, N401 and N402, remain abandoned and unrun on the documents' own statements. No run log or register confirms that evidentially, because neither exists.

## 2.5 Order of dependency

Governance clearance needs all nineteen, plus the access log, the register implementation, the N101 freeze and the N102 approval.

Registration needs the freezes and a register to write into. Not the maximum, and not the window. Allocation needs the declared maximum and the procedure; without a maximum there is no per-slot level, so allocation is undefined rather than merely unpermitted. Preregistration needs the per-cell fields and the level. First data access needs a qualifying window and a validity argument, both, neither substituting for the other. Testing needs an inner design and an inner-test validity argument, and neither exists for any cell.

## 2.6 What is actually missing

**Documents that exist somewhere but are not produced:** the four running totals re-read against their rows, T409's run file, and the prior-look count for Design A.

**Records that do not exist and must be created:** an append-only access log; a register implementation with the ledger and per-cell fields; a dated provenance record fixing any future window before use; an independent sign-off per hypothesis.

**Mathematical arguments that do not exist:** a null law per hypothesis; an enumerated pre-test filtration; a derived or bounded null distribution; a stated treatment of dependence and non-stationarity; a selection-aware construction for each selection layer; and the inner-test conditional validity C2 requires.

**Owner decisions:** the eleven above, plus the declared maximum, plus the N501 exit fix.

## 2.7 The one-line position

The programme has a coherent governance specification and no evidence that satisfies it. The window is the binding constraint: no documentary work produces one that qualifies, because Gate A needs a dated record that does not exist and Gate B needs a derivation that does not exist. The same missing derivation is the theorem's second condition, so the allocation procedure cannot be claimed to deliver a guarantee even if fully implemented. Nothing here makes the programme testable, and nothing here closes a blocker or declares a maximum.

## 2.8 The equivalence and its condition

Take a declared maximum M and set gamma_s = 1/M for each slot index s = 1 to M, and gamma_s = 0 for s > M. Each weight is nonnegative; the weights sum to one; the level for every allocated hypothesis is alpha/M; the weights are constants, hence measurable with respect to any information set, so predictability holds trivially; at most M hypotheses can hold a charge at one time; and at most M can ever reach data access.

**Which bound belongs to which argument.** Three arguments are in play and they do not share a single set of bounds. Route A is Theorem 1's stated guarantee (`11` section 4.2): its sufficient conditions are C1 and C2 and no others. C1 is not predictability alone: the source states it as "γ_i ∈ A_i, γ_i ≥ 0, Σ_i γ_i ≤ 1 a.s.", so the weight-sum bound is a component of C1 and not a third premise. For this construction that component is met by the constant sequence together with invariant I1, as set out below, in the form that the sum of gamma_i over the rows holding a charge at any time is at most one. The bound of M on the number of tested hypotheses is a different bound, it belongs to Route B and to the accounting, and it does not supply the weight condition or stand in for it. Route B is the fixed-level union-bound argument: it needs at most M tested hypotheses and valid individual true-null p-values at their allocated levels, including selection-aware validity where candidate generation, selection or slot assignment is data-dependent. The bare inequality, P(∪E_i) ≤ Σ P(E_i), needs no assumption belonging to this programme at all. Neither route is established for this programme: Route A lacks C2, and Route B lacks a declared M and any established allocated-level validity. The number of allocation events is not a condition of either.

**The active-weight bound, and where I1 does the work.** The sequence fixes the weights: gamma_s = 1/M for each of the M slot indices, and the sum over all slots is exactly one. That is a statement about the sequence, not about any row. A separate statement is needed about the rows live at a given time, and invariant I1, that no slot is held by two live rows at once, supplies it. Each charged row holds one slot, and no two charged rows hold the same slot, so the sum of gamma_i over the rows in H_t is at most the sum over all slots, which is one. Reuse does not disturb this. When a slot is released and charged again, the weight passes to a new row after the old one has left H_t: the weight is reused, not duplicated across two simultaneously live rows. Without I1 the sum over H_t could exceed one, because two live rows on the same slot would both carry that slot's weight.

**Four quantities, kept apart.** The sum of the fixed slot weights is one by construction and depends on no history. The active-weight bound, that the sum over H_t of gamma_i is at most one, depends on I1 and on the weights being attached to slot indices rather than to rows. The number of hypotheses reaching data access or testing is at most M, and that depends on a charge being permanent once data are accessed. The cumulative number of allocation events is at most 2M under R*, and that is bookkeeping. These four do not stand or fall together. In particular the count of simultaneously charged rows, at most M, does not by itself give the active-weight bound. What gives it is that those rows occupy distinct slots whose weights sum to one, which is I1's contribution and not the count's.

**What that does and does not establish.** The active-weight bound is a property of the proposed construction together with I1. It is not a property of an operating register, since none exists, and it establishes nothing about C2. Nor does it by itself give FWER control: the fixed-level union-bound route still needs valid p-values at the allocated levels and a bound on the number tested, and Theorem 1 still needs C2. C1 and C2 remain separate conditions, and only the first is met, as a mathematical property of the construction.

**Uniform fixed-M allocation is therefore the constant finite-prefix member of the gamma-allocation family.** It is a special case, not a different procedure. The sequence is defined over slot indices, not over allocation events and not over hypotheses.

**The guarantee follows when both conditions hold.** Theorem 1 needs two: C1, predictable nonnegative weights with sum at most one, which the constant sequence supplies, and conditional validity of the inner test at the realised level, which the constant sequence neither supplies nor is asked to supply.

**C1, precisely.** The proposed uniform fixed-M construction satisfies C1 for any declared finite maximum M, because its weights are constant and therefore predictable. That is a mathematical property of the construction. M remains undeclared, no allocation system is implemented or exercised, and no allocation has ever been made, so C1 is not an exercised property of an operating register. The distinction governs what may be claimed: the construction cannot fail C1 by being predictable, and nothing here shows it operating.

C2 has not been established for any hypothesis, and nothing here establishes it. The conclusion is that the programme cannot currently claim the theorem's familywise guarantee.

Read that for exactly what it is. It is a failure to establish the guarantee, not a proof that any inner test is invalid. An argument not made is not an argument refuted, and a test whose validity is unknown may be valid or may not. The theorem is a sufficient-condition result and establishes no necessity, so nothing follows from its inapplicability about what the error rate of any test here actually is. What follows is that nobody has shown it is controlled.

What the equivalence does not carry, beyond C2:

- **It does not exercise the adaptive mechanism.** A constant sequence cannot move budget from a rejected hypothesis to a later one. That is a power difference and a consequence of his choice, not a defect.
- **The finite prefix is admissible only because the family is finite.** Declaring a maximum is exactly a statement that testing is not indefinite, so extending beyond M requires a new declared maximum and a separately justified allocation.

## 2.9 The ledger, stated exactly, under both release configurations

### 2.9.1 The units, and the bound in each

Seven things can be counted and they are not interchangeable. Confusing them is what produced the contradiction in Revision 6 and the wrong bound in Revision 7.

| Unit | Bound | Why |
|---|---|---|
| Slot indices | exactly M, fixed, never renumbered | The sequence has M terms. A slot keeps its index through every release and in the exhausted state, and is never retired |
| Uses per slot index | at most 2 under R*; at most 1 under "none" | R* item 4: "the ledger records both uses against the slot"; section 7.5 and section 10.6 both say "charged twice". Under "none" no release exists, so no slot can be charged twice. See Part 1 |
| Release events per slot index | at most 2 under R*; none under "none" | A release requires a live charge to return, and a slot has at most two charges. The second release leaves the slot uncharged and exhausted |
| Allocation events over all time | at most 2M under R*; at most M under "none" | Two uses per slot, M slots |
| Distinct hypotheses ever allocated | at most 2M under R*; at most M under "none" | A replacement is a new hypothesis with a new index, `11` section 7.6 item 1, and each allocation is one event |
| Hypotheses that reach first data access | at most M under both | A row that has accessed data can never release, so it keeps its slot for the life of the programme, and slots are distinct by invariant I1. At most M distinct slots means at most M such rows |
| Hypotheses actually tested | at most M under both | Testing follows first data access |

**Three states of a slot, and they are not the same.** Uncharged means the slot holds no outstanding allocation charge. Available means it may receive another allocation under the governing rule. Exhausted means that the slot has received the maximum number of allocation uses permitted under the selected release configuration. Under R*, that maximum is two; under none, it is one. A slot released after its first allocation is uncharged and available and may take its second use. A slot released after its second allocation is uncharged and exhausted: it is not in the allocatable pool, and B_t can be positive with no slot to spend it on. Under `release_rule = "none"` no release exists, so a slot is exhausted on its single allocation and is never available again.

The guarantee needs the last two bounds only. A hypothesis released before data access produced no p-value and is not counted in the theorem's accounting at all. That is why reuse is safe: the sum the union bound takes runs over tested hypotheses, each at level alpha/M, and there are at most M of them. The bound on allocation events is bookkeeping and nothing else.

### 2.9.2 The quantities

Notation. alpha is the target level. M is the declared maximum, undeclared in fact and symbolic here. gamma = 1/M. A row is charged at allocation and its charge is a = alpha/M. H_t is the set of rows allocated and not released at t, which includes rows that have closed: `11` section 9.1 defines Q3 over live rows "including withdrawn, failed and void rows". A row is open if it has not reached a terminal state and has not been released.

| Quantity | Symbol | Definition | Unit | Changes when |
|---|---|---|---|---|
| Allocation events | N_t | count of allocations made up to t | count | +1 at each allocation, never falls. Bounded by 2M under R* |
| Gross allocation | G_t | N_t alpha/M | alpha | +alpha/M at each allocation, never falls. Bounded by 2 alpha under R* and by alpha under "none". **Not a field in the specification** |
| Alpha returned | Rel_t | the sum of alpha/M over rows released by t | alpha | +alpha/M at each permitted release, never falls. No aggregate field; derivable from `gamma_released` and `budget_release` |
| Charges outstanding | k(t) | the number of rows in H_t | count | +1 at allocation, −1 at release, unchanged at a terminal outcome |
| Current charges, Q3 | C_t | k(t) alpha/M | alpha | +alpha/M at allocation, −alpha/M at release. **Net, not gross** |
| Open charges | O_t | the sum of alpha/M over rows open at t | alpha | +alpha/M at allocation, −alpha/M at release, −alpha/M at a terminal outcome. Not a field; equals Lambda_t minus Lapsed_t |
| Consumed at boundaries, Q4 | S_t | the sum over rejected rows in H_t of (alpha/M) f_i at the crossing look | alpha | rises only at a rejection, never falls |
| Lapsed | Lapsed_t | the sum over terminal unreleased rows of the charge less what was consumed | alpha | rises only when a row goes terminal without consuming its whole charge, never falls. This is the field `alpha_lapsed` |
| Unconsumed | Lambda_t | C_t − S_t = O_t + Lapsed_t | alpha | moves with C_t and S_t |
| Remaining alpha budget, Q2 | B_t | alpha − C_t | alpha | −alpha/M at allocation, +alpha/M at release. The amount available for a future hypothesis, which also needs an available slot |
| Remaining allocation weight, Q1 | R^w_t | 1 − k(t)/M | pure number | −1/M at allocation, +1/M at release |
| A row's own remaining level | for row i | (alpha/M)(1 − f_i(t)) | alpha | falls as that row's looks are taken. Not a cross-hypothesis quantity and not a budget |

**The identity that ties them.** Every charge ever made is, at time t, in exactly one of four states: held and open, returned, consumed at a boundary, or lapsed. So

> G_t = C_t + Rel_t = O_t + S_t + Lapsed_t + Rel_t.

That is a partition of gross allocation and it holds at every t under both configurations. It is not affected by how many uses a slot has, because each use contributes one term and each term is in exactly one state. The specification's own identities are the special cases: C_t + B_t = alpha exactly, and 0 <= S_t <= C_t.

**Note that gross allocation can exceed alpha.** Under R* with every slot used twice, G_t reaches 2 alpha while C_t never exceeds alpha. That is consistent and it is the point of the split: the guarantee bounds charges held, not charges made over history.

### 2.9.3 Three quantities called consumption, and the reserved charge

Four things are easily confused here, and the specification's own field name invites the confusion. Each is separate and each moves for its own reason.

| Quantity | What it measures | When it changes | Does it reduce the charge held |
|---|---|---|---|
| The reserved charge, alpha/M | The budget reserved for that row against the familywise total | Set once at allocation; reversed only by a permitted release | It is the charge. Nothing else touches it until release or terminal status |
| Cumulative spending reached at a look, within the row | (alpha/M) f_i(t_j), the nominal level the row's spending function has accumulated by look j | Rises at each look taken, whether or not it crosses | No |
| Consumed at boundaries, cross-hypothesis, S_t | The sum over rejected rows of (alpha/M) f_i at the crossing look | Rises only when a row crosses | No. The row keeps its whole charge |
| Lapsed | The charge less what was consumed, terminal rows only | Written when a row reaches a terminal state | No. The charge is already held |

**Why an active multi-look row keeps its full charge.** The charge is a reservation against the familywise budget and nothing returns it except a permitted release. A row that has taken any look cannot be released at all: release is confined to stages 2, 3 and 4 with `first_data_access_at` null and no `looks_taken` row, and a row that has looked is at stage 6, which is W3, which never releases. The first look is the point at which the charge becomes permanent, and every later look changes nothing about how much is held.

**Why its own remaining spending level can fall while the charge does not.** The spending function converts the charge into a boundary at each look. After look j the row's own remaining level is (alpha/M)(1 - f_i(t_j)), which falls as j rises. That level is a nominal boundary for that row's later looks. It is not a budget that can be moved to another hypothesis, and it is not what the cross-hypothesis ledger records.

**Why an interim look neither releases the charge nor lapses it.** S_t counts crossings. `11` section 9.1 defines `cumulative_alpha_consumed_at_boundaries` as the sum over rejected rows of alpha_i f_i at the crossing look, so a look that does not cross contributes nothing to it. Lapse is written only at terminal status, and an interim look does not produce one. The row stays in H_t, open, with its charge in O_t.

**The field name is ambiguous, and that is recorded rather than resolved.** "Consumed at boundaries" reads as though every boundary look consumes something, which is the within-row quantity, while the definition counts only crossings. The definition governs here. Part 4 records the ambiguity.

**The identity still holds.** An interim look moves nothing between O_t, S_t and Lapsed_t: the row's charge stays in O_t. So G_t = C_t + Rel_t = O_t + S_t + Lapsed_t + Rel_t is unchanged, whether the row has taken one look or ten, and under both release configurations, because an active row is never released.

`11` section 3.2 clause (vii) says "the difference Lambda_t has lapsed, it has not been saved". For an open row the second half is true and the first is premature, because Lambda_t contains O_t as well as Lapsed_t. The field definition is the precise statement and the prose is loose; Part 4 records that too.

### 2.9.4 The six cases, under the single-look default

With one declared look, f_i = 1 at that look, so a crossing consumes the whole charge.

| Case | Charge | Consumed at boundary | Lapsed | Charge reversed | Effect on k |
|---|---|---|---|---|---|
| Allocated, not yet at first look | alpha/M | 0 | 0 | no | in H_t, open |
| Open with a future declared look | alpha/M | 0 under single look | 0 | no | in H_t, open |
| Closes without rejection | alpha/M | 0 | alpha/M | no | stays in H_t, terminal |
| Rejects at the declared boundary | alpha/M | alpha/M | 0 | no | stays in H_t, terminal |
| Withdrawn before data access, released under R* | alpha/M | 0 | 0 | alpha/M | leaves H_t |
| Withdrawn before data access, no release, or release_rule "none" | alpha/M | 0 | alpha/M | no | stays in H_t, terminal |

Under a multi-look design the rejected row's consumed amount is (alpha/M) f_i at the crossing look and its lapsed amount is the remainder. f_i is cumulative spending, so the crossing-look value is that row's whole consumption and no look is counted twice. An interim look on a multi-look row raises that row's cumulative spending and lowers its own remaining level, and it changes neither the consumption recorded in the ledger, nor the lapse, nor the charge held, for the reasons in 2.9.3.

### 2.9.5 Under release_rule = "R*"

At allocation: k rises by one, C_t rises by alpha/M, B_t falls by alpha/M, G_t rises by alpha/M.

At a permitted release: the row must be W1 or W2, that is at stage 2, 3 or 4 with `first_data_access_at` null, the reason must be in the closed list Lambda, and `release_rule` must be "R*". Then gamma_i becomes 0 with `gamma_released` true, k falls by one, C_t falls by alpha/M, B_t rises by alpha/M, Rel_t rises by alpha/M, and G_t is unchanged.

**The reuse limit.** A third charge is not available under R*. A slot released after its first charge may receive its second and final charge, and it is uncharged and available in between. A slot released after its second charge is exhausted and cannot be charged again: it is uncharged but not in the allocatable pool. Either way the slot has two uses in total, and the ledger records both against it. A second release is a different event: it requires a live charge to return, so it can only arise on a slot whose second charge exists, and it produces the exhausted state. Whether the rule authorises it is not settled by its text, because the conditions in item 1 are stated per row and no clause counts releases per slot, while item 4 speaks of one reuse and does not mention a second release. The mathematical possibility and the documentary authorisation are separate questions, and Part 4 records the second as unresolved. On either reading the allocation bound is two. Invariants I1, no slot twice in H_t, and I2, the weights in H_t sum to at most one, hold under any number of uses and are not what imposes the limit; the rule text does. That is Theorem 2 of `11` section 7.5.

At a terminal outcome: k is unchanged, C_t is unchanged, and the charge moves from O_t to S_t or to Lapsed_t or partly both.

Release cannot recover budget from a row whose data have been accessed. Theorem 2(iv) bounds B_t at alpha minus the total charged to accessed rows, and that set only grows.

**Full capacity, and what each event restores.** While k(t) = M, B_t = 0 and no allocation is possible. Three events can lower k, and they do not restore the same thing.

- A release of a first charge restores budget and allocation capacity together: the slot is uncharged and available, k falls to M − 1, B_t rises to alpha/M, and the slot may take its permitted second charge.
- A release of a second charge restores budget only: k falls by one and B_t rises by alpha/M, but the slot is uncharged and exhausted, so no slot enters the available pool and the pool stays empty while B_t is positive.
- A terminal outcome restores neither: k is unchanged, C_t is unchanged, B_t is unchanged, and the charge moves from O_t to S_t or to Lapsed_t.

Allocation capacity is therefore restored only by a release that satisfies every condition above and leaves its slot available, and never by a terminal outcome. What bounds allocation is the number of available slots, which never exceeds M; B_t is a bound on spending, not a promise of somewhere to spend it.

### 2.9.6 Under release_rule = "none"

At allocation: as above. At a withdrawal: no release is possible at any stage, so a W1 or W2 withdrawal lapses its charge exactly as a W3 withdrawal does, k does not fall, and the slot is never recharged and never becomes available again: its single allocation exhausts it. N_t, k and C_t are then the same count of rows, Rel_t is identically zero, G_t = C_t, and B_t is non-increasing forever. While k = M, no allocation is possible and that state is permanent.

The specification works unchanged under this setting. `11` section 13 item 5: R* is "proved safe, not proved wise", and "none" remains available and stricter. Which value is in force is not recorded, because `release_rule` must be set before the first registration and no register exists.

### 2.9.7 Two examples, symbolic

Both use a declared maximum M and a level alpha, with gamma = 1/M. Charges are written in units of alpha/M. Both allocate to two distinct slot indices, a and b, so both assume M ≥ 2; at M = 1 neither example is available.

**R\*.** Allocate H1 to slot a and H2 to slot b, with a and b distinct. H1 is withdrawn at stage 3 with a reason in Lambda, `first_data_access_at` null, and released. Slot a is then uncharged and available, and H3 is allocated to it: that is the slot's second and final use. Test H2 at its single declared look, no crossing. Test H3 at its single declared look, crossing.

| Step | N_t | Rel_t | k | C_t | B_t | S_t | Lapsed_t | O_t |
|---|---|---|---|---|---|---|---|---|
| H1 allocated | 1 | 0 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H2 allocated | 2 | 0 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H1 released | 2 | 1 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H3 allocated to slot a, second use | 3 | 1 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H2 closes, no crossing | 3 | 1 | 2 | 2 | M−2 | 0 | 1 | 1 |
| H3 closes, crossing | 3 | 1 | 2 | 2 | M−2 | 1 | 1 | 0 |

Final check: G = C + Rel = 2 + 1 = 3 = N, and G = O + S + Lapsed + Rel = 0 + 1 + 1 + 1 = 3. Three allocation events against a bound of 2M, two hypotheses tested against a bound of M, and two rows reached data access against a bound of M.

**The boundary case, where the slot is released twice.** Take the same sequence and withdraw H3 at stage 3 before any data access, with a reason in Lambda, so that it is released instead of tested. Slot a then carries two charges and two releases, and it is uncharged and exhausted: no third allocation is possible and it is not in the allocatable pool. N_t stays at 3, Rel_t rises to 2, k falls to 1, C_t falls to 1, B_t returns to M − 1, S_t stays 0, Lapsed_t is 1 for H2, and O_t is 0.

| Step | N_t | Rel_t | k | C_t | B_t | S_t | Lapsed_t | O_t |
|---|---|---|---|---|---|---|---|---|
| as above, to H3 allocated | 3 | 1 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H2 closes, no crossing | 3 | 1 | 2 | 2 | M−2 | 0 | 1 | 1 |
| H3 withdrawn pre-access, released | 3 | 2 | 1 | 1 | M−1 | 0 | 1 | 0 |

Final check: G = C + Rel = 1 + 2 = 3 = N, and G = O + S + Lapsed + Rel = 0 + 0 + 1 + 2 = 3. Two releases, three allocation events, two uses of slot a, and no third allocation. The second release created no use, and the charge it returned was the second charge. That is the arithmetic the two-use reading requires, in the case Revision 7.5 described as impossible.

**"none".** Allocate H1 to slot a and H2 to slot b. H1 is withdrawn at stage 3 with a reason in Lambda. No release is possible. Test H2 at its single look, no crossing.

| Step | N_t | Rel_t | k | C_t | B_t | S_t | Lapsed_t | O_t |
|---|---|---|---|---|---|---|---|---|
| H1 allocated | 1 | 0 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H2 allocated | 2 | 0 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H1 withdrawn, lapses | 2 | 0 | 2 | 2 | M−2 | 0 | 1 | 1 |
| H2 closes, no crossing | 2 | 0 | 2 | 2 | M−2 | 0 | 2 | 0 |

Final check: G = C = 2 = N, and G = O + S + Lapsed + Rel = 0 + 0 + 2 + 0 = 2. The withdrawn row keeps its slot, so at M = 2 no third hypothesis could ever be allocated: k reached M and B is zero permanently. That is the difference the setting makes, shown without choosing it.

### 2.9.8 What the formulas assume, and what they do not establish

They assume that gamma = 1/M for each of the M slots, which needs M declared; that f_i and the information-fraction definition are declared on the row before the first look, which the schema requires; and that any release satisfies every condition of R*. They establish nothing about C2. S_t is bookkeeping about what inner tests consumed, not evidence that any was valid, and a large S_t is not a guarantee.

None of this is implemented. There is no register, no ledger, and no charge has ever been made.

---

## 2.10 Consistency recheck

Each row was checked against the definitions in 2.9.1 and 2.9.2, not against the prose that summarises them. No defect was found in the accounting. One row was defective in another way and is corrected here: it stated a condition of Theorem 1 as a condition of the union bound. Revision 7.6 corrects a second defect of the same kind, in 2.9.5 and 1.3, where a release was read as an allocation use.

| Claim or formula | Where stated | Result |
|---|---|---|
| A slot has at most two uses | 2.9.1, 2.9.5 | Verified. R* item 4 and three other statements in `11`; no source permits a third use |
| A release is not an allocation use | 2.9.1, 2.9.5, 2.9.7 | Verified. A release returns a charge already made and creates none. Two releases across a slot's two charges leave two allocation events for that slot, and no third allocation follows |
| Release events per slot index at most 2 under R*, none under "none" | 2.9.1, 2.9.5 | Verified arithmetically. One release per charge, and a charge is released at most once. Whether the rule authorises the second is unresolved in Part 4, and the bound does not depend on the answer |
| Uncharged, available and exhausted are distinct slot states | 2.9.1, 2.9.5, 2.9.7 | Verified. Uncharged is about charge, available about eligibility under the rule, exhausted about uses already made. A slot released after its second use is uncharged and exhausted, and B_t can be positive with no available slot |
| Allocation events at most 2M | 2.9.1 | Verified. Two uses per slot across M slots |
| Distinct hypotheses allocated at most 2M | 2.9.1 | Verified. One allocation event per hypothesis |
| Hypotheses reaching first data access at most M | 2.9.1 | Verified. A row that has accessed data can never release, so it holds its slot permanently, and no two rows hold the same slot at once by I1 |
| Tested hypotheses at most M | 2.9.1 | Verified. Testing follows first data access |
| Pre-access released rows are not in the tested count | 2.9.1, 2.9.5 | Verified. They produced no p-value and hold no charge at the time of any test |
| G_t = C_t + Rel_t | 2.9.2 | Verified. Every allocation event is either held or released, so N_t = k(t) plus the number of releases |
| G_t = O_t + S_t + Lapsed_t + Rel_t | 2.9.2 | Verified. Held charges partition into open, consumed at a boundary and lapsed, with each terminal unreleased row's charge split between the last two |
| An interim look changes no ledger quantity except that row's own remaining level | 2.9.3, 2.9.4 | Verified. S_t counts crossings only, lapse is written at terminal status only, and the charge stays in O_t |
| C1 and C2 are separate conditions | 2.8, 2.3 | Verified. C1 is a property of the proposed construction; C2 is an assumption about the world that no held document establishes |
| The union-bound inequality needs no condition of this programme's | 1.4 | Verified. P(∪E_i) ≤ Σ P(E_i) holds for any countable family of events |
| FWER control by the union bound needs valid p-values at the allocated levels and at most M tested | 1.4, 2.9.1 | Verified. Neither condition moves with the interpretation of R* |
| Theorem 1's guarantee is stated under C1 and C2 | 1.4, 2.8 | Verified. C1 is satisfied mathematically by the proposed fixed-M construction for any declared finite M; C2 is not established, and no necessity is claimed for either |

**Consistency statement on the allocation-use and release-event bounds.** The claims agree. Allocation uses per slot are at most two, fixed by item 4's "both uses" and not by the number of releases. Release events per slot are at most two, one per charge, and a release returns an existing charge without adding an allocation event, so a slot's release count can equal its allocation count and can never exceed it. Both identities hold in the released-twice case as well as the released-once case: G_t counts charges, Rel_t counts returns, and every charge is held, returned, consumed or lapsed at every t, which is why a second release moves alpha from C_t to Rel_t and leaves G_t unchanged. The tested-hypothesis bound is untouched, because a row released before data access produces no p-value and never enters the tested set, so at most M rows are tested whether a slot is released once, twice or not at all. In Revision 7.6 no underlying bound changed: one row was added to 1.4 and one to 2.9.1, and one sentence in 2.9.5 was wrong and is corrected. The displayed uses-per-slot maximum in 2.9.1 was later made configuration-dependent in Revision 7.8. The allocation-event bounds, 2M and M, have not changed at any point since Revision 7.

**Consistency check on the three slot states.** The states are coherent and each is used for one thing only. Uncharged is a statement about charge, available about eligibility under the rule, and exhausted about uses already made, so a slot can be uncharged and exhausted at the same time, which is the state Revision 7.6 described as free and unusable. The free pool named in item 4 is the set of available slots, and a slot released after its second use is not in it. The identities are unaffected: a release moves alpha from C_t to Rel_t whether or not the slot it leaves behind is available, because the identity counts charges and returns and not eligibility. Every passage that said a released slot returns to the free pool now says which release and which state. Revision 7.7 changed no bound in 1.4, 2.9.1 or 2.9.2; the configuration-dependent maximum displayed in 2.9.1 was corrected in Revision 7.8, and the allocation-event bounds remain 2M and M.

**Internal consistency checks.** Each was run against the definitions in 2.9.1 and 2.9.2 and the worked cases in 2.9.7, and re-run for this revision. They compare this document with itself. They are not independent verification and they do not establish anything about the authority of the source specification.

1. R* permits at most two allocation uses per slot. Confirmed: item 4, and the row in 2.9.1.
2. "none" permits at most one allocation per slot. Confirmed: 2.9.1 and 2.9.6.
3. A release is never counted as an allocation use. Confirmed: 2.9.2, where Rel_t counts returns and N_t counts charges, and a release adds to the first only.
4. A first-use release under R* permits one final allocation. Confirmed: 2.9.5, and the R* example in 2.9.7 where H3 takes slot a after H1's release.
5. A second-use release leaves the slot uncharged and exhausted. Confirmed: 2.9.5, and the boundary case in 2.9.7, where slot a ends at C_t = 1 and Rel_t = 2 with no further allocation.
6. No release under "none" restores availability. Confirmed: 2.9.6, where Rel_t is identically zero and the slot is exhausted on allocation.
7. The allocation-event bounds remain 2M under R* and M under "none". Confirmed: 2.9.1.
8. At most M hypotheses reach first data access or are tested. Confirmed: 2.9.1, under both configurations.
9. All ledger identities and worked examples are unchanged from Revision 7.7. Confirmed: no figure in 2.9.2 to 2.9.7 was edited in this revision.
10. No blocker, window, hypothesis or governance status was silently upgraded. Confirmed: Part 5 is unchanged except for the added summary of unresolved items, the remaining-defects paragraph and the closing confirmation.

**Review for Revision 7.11, by defect type.** No mathematical error was found in Revision 7.10. The three items corrected in this revision are wording defects, and two further ambiguities are recorded here rather than changed.

- Ambiguous wording, corrected: the sentence in 2.8 that called the M-bounds "the only bounds the theorem uses", which ran Theorem 1's allocation-weight condition together with the count bound used by the fixed-level route.
- Ambiguous wording, corrected: the capacity paragraph in 2.9.5, which did not separate budget restoration from allocation-capacity restoration.
- Ambiguous wording, corrected: "twelve unresolved decisions" in Part 5, where Part 4 item 5 is a residual drafting ambiguity and not a decision.
- Ambiguous wording, recorded and not changed: the letters A and B name interpretations in 1.3 and 1.4 and routes in 2.3 and 2.8. Each is introduced where it is used, but a reader moving between the two uses has to re-anchor.
- Ambiguous wording, recorded and not changed: I1 is stated over "live rows" while H_t includes rows that have closed without being released, and 2.9.2 reserves "open" for the subset that has not closed. 2.8 says "rows holding a charge" to avoid the ambiguity; the invariant's own wording is left as it stands. Revision 7.12 note: in the source (`11` section 7.5) H_t is defined as "the set of hypotheses holding a charge at time t" and I1 is stated over it, so the ambiguity arises from rewording and not from the source.
- Missing evidence: C2, the access log, the declared maximum and the section 4 approval. All are in Part 4, and none is supplied by this document.
- Unresolved source authority: whether a second release is authorised, whether "section 4" in blocker 16 means section 4 of `09`, and whether the adoption record's release limit means two releases or two reuses. All are in Part 4.

---

# PART 3. Change log

Changes from Revision 7.11 to Revision 7.12 are listed first, then those from 7.10 to 7.11 as carried forward.

**7.12.1** 1.4 and 2.8: C1 is stated as the source states it (predictable, nonnegative, sum at most one almost surely), and the sentence that listed the weight-sum condition as an addition to C1 and C2 is replaced. Why: `11` section 4.2 puts Σ_i γ_i ≤ 1 inside C1, so listing it separately implied a third premise the theorem does not have.

**7.12.2** 1.3: the description of section 4.4 item 6 is corrected, since the source says "re-charged twice"; a source-notes paragraph records the per-release reading of "at most one later hypothesis", the literal reading of "re-charged twice", and the arithmetic error in section 10.6 that `12` corrected. Part 4 item 5 cross-refers. Why: 7.10 and 7.11 described the source inaccurately and overstated the strength of the cap's textual support. The ruling is unchanged.

**7.12.3** Note on blocker 2: the 659 deduction is qualified by the disjointness condition, 2,773 is described as the upper end of the union, and the handoff's mislabelling of 4,527 is recorded. Why: the inventory says the 646 may overlap the file-evidenced cells.

**7.12.4** 2.10: a note that the source states I1 over H_t, "holding a charge". Why: the "live rows" ambiguity was a rewording artefact.

**7.12.5** Part 4: item 13 added (gaps in the held owner-approval record); Part 5 counts updated from twelve to thirteen items and the remaining-defects sentence updated. Why: the held transcript has no message ID, no letter mapping and no replacement statement.

**7.12.6** Parts 0, 6, 7, 8, 9 and 10 added: executive summary of the audit, source-verification matrix, original blocker table with the Blocker 16 comparison, objective and FundingPips reconciliation, remaining evidence and owner decisions, final audit statement. Why: the brief asks for these and 7.11 did not contain them. No blocker status, count, window, setting or restriction changed.

Changes from Revision 7.10 to Revision 7.11 are listed below, unchanged.

**7.11.1** 2.8: "The last two are the only bounds the theorem uses" is replaced by a paragraph headed "Which bound belongs to which argument". It states Route A, Theorem 1's sufficient conditions C1 and C2 together with the allocation-weight condition that the sum of gamma_i over rows holding a charge is at most one, met by the constant sequence with I1; Route B, at most M tested hypotheses and valid individual true-null p-values at their allocated levels including selection-aware validity; and the bare inequality, which needs no assumption belonging to this programme. It records that the M bound on tested hypotheses does not supply the weight condition, and that neither route is established here, Route A for want of C2 and Route B for want of a declared M and any established allocated-level validity. Why: the old sentence ran the two routes' conditions together, and the weight condition Theorem 1 uses is not the count bound the fixed-level route uses.

**7.11.2** 2.9.5: the capacity paragraph becomes "Full capacity, and what each event restores", with three cases. A first-use release restores budget and allocation capacity together. A second-use release restores budget only and leaves the slot uncharged and exhausted, so no slot enters the available pool. A terminal outcome restores neither. Why: the earlier paragraph said capacity returns only if the released slot is available, but did not separate the two restorations, and the three cases had to be read out of two sentences.

**7.11.3** Part 5: "Remaining unresolved decisions" becomes "Remaining unresolved items", and the sentence under it reads "Twelve items, all in Part 4". The matching phrase in the tenth consistency check is changed the same way. Why: Part 4 item 5 is a residual drafting ambiguity, not a decision.

**7.11.4** Part 5: the remaining-defects sentence no longer says the two Revision 7.10 corrections were the last known defects; it records that the three corrected in Revision 7.11 are listed in 2.10. Why: the old sentence was true of Revision 7.10 and false as a standing statement.

**7.11.5** 2.10: a review by defect type is added, separating what was corrected from two ambiguities recorded and left alone, and listing the missing evidence and the unresolved source-authority questions under their own headings. Why: the brief asks for additional defects to be identified rather than silently corrected, and for the kinds of defect to be distinguished.

**Earlier changes.** Revision 7.10's corrections from Revision 7.9, Revision 7.9's wording corrections from Revision 7.8, and earlier revisions' from their predecessors are not repeated here. They are recorded in the earlier files and remain in force.

---

# PART 4. Remaining ambiguities

Marked unresolved. None is resolved here, and none is resolved by assumption.

1. **UNRESOLVED. The label on Q3.** `11` sections 3.1 and 9.1 call C_t "cumulative alpha allocated" while defining it over a set that shrinks at a release, and section 3.2 clause (v) has B_t rising at a release, so C_t falls. The quantity is net current charge. Whether to rename the field or add a gross field beside it is a specification decision. This document uses C_t as net and defines gross separately.

2. **UNRESOLVED. Lambda_t against `alpha_lapsed`.** Section 3.2 clause (vii) calls C_t − S_t lapsed at every t; section 9.1 defines the field as Q3 minus Q4 restricted to closed rows. Both cannot be the definition. This document follows the field and treats the clause as loose prose, which is an interpretation.

3. **UNRESOLVED. The scope of the section 7.5 sentence on the total.** The sentence "the total alpha allocated over all time can approach alpha" is not false. Alpha is an attainable value: the independent audit's example 5 reaches exactly 1.0 in weight terms with one slot used twice, and a programme that reused no slot would also reach 1.0. What is wrong with the sentence is that it states a possible value where a reader will take an upper bound, and under the two-use rule the gross total can reach 2 alpha when every slot is used twice. A possible value and a bound are different claims and the sentence does not distinguish them. The correction is to state both: the total can reach alpha, and its upper bound under the two-use rule is 2 alpha. This document uses the 2 alpha bound and reads the sentence as a possibility, not a limit.

4. **UNRESOLVED. The adoption record's release limit.** `adoption_record_and_cap_10dec_rev3` Part 3 asks how many times a slot may be released and reused, says that mathematically there is no limit, and recommends a hard limit of two releases per slot index, treating a third as evidence that the specification process is broken. Two readings are open. Read as two release events across a slot's two charges, one per charge, the recommendation coincides with the ceiling the rule allows and exceeds nothing. Read as two releases each followed by a new charge, it requires three charges and exceeds item 4. The record's words do not settle which it means, and resolving it here would invent permission. Its "no limit" claim is about its own invariant, which counts neither charges nor releases, and is wrong as a statement about the rule. Revision 7.5 read the recommendation as necessarily meaning three uses; that was wrong, because a release is not a use. Item 4's phrase "returns to the free pool" sits in the sentence that permits the second charge, so it describes a release that leaves the slot available; it does not say what a second release leaves behind. Revision 7.7 records that state as uncharged and exhausted, which is a reading of the rule and not an authorisation. Unresolved. As between the record and the rule text, the rule text governs, read on the two-use interpretation, which is the best-supported reading and not an express statement.

5. **RESIDUAL, drafting only. The two-use cap is inferred, not stated.** No sentence says "a slot may be reused at most once". The cap rests on "the ledger records both uses", "charged twice" in two places, and "one later hypothesis" in the independent audit. A third use would contradict all four. A clarifying sentence would remove the residual doubt. Revision 7.12 adds that item 4's "at most one later hypothesis" can be read per release, and that section 4.4 item 6 reads literally "re-charged twice"; see the source notes in 1.3.

6. **UNRESOLVED. Whether "section 4" in blocker 16 means section 4 of `09`.** The row names no document. I take it to be `09` section 4 from three internal references: the opening summary says the procedure is "specified in full in section 4", section 8 says Alpha-Spending "as specified in section 4" is valid for future hypotheses, and 6.2 contrasts it with "the procedure in section 4 of this document". That is an inference from cross-reference.

7. **UNRESOLVED. Which field set an approval of "the per-cell fields" would cover.** Three lists exist: `09` section 4.9 with five fields including `wealth_ledger`; `11` section 9.1 with a twelve-field budget block; and `04_register_design` section 4 with a third set.

8. **UNRESOLVED. Whether any approval exists outside the held record.** Nothing in the transcript approves section 4, the wealth ledger or the per-cell fields; the only approval today is the three settings at 12:36. I do not treat silence as absence of an approval, only as absence of evidence for one.

9. **UNRESOLVED. Which release configuration is in force.** `release_rule` must be recorded before the first registration and no register exists. This document does not choose between R* and "none".

10. **UNRESOLVED. Whether an access log exists.** The adoption record states there is none and nothing held contradicts it. Without one, release cannot be audited, and the safe configuration is no release, which is a recommendation and not a finding.

11. **UNRESOLVED. The maximum.** Undeclared, and it is blocker 11's subject. Every formula here is symbolic in M for that reason.

12. **UNRESOLVED. `cumulative_alpha_consumed_at_boundaries` against the within-row spending.** The field name reads as though every boundary look consumes something, while its definition sums only over rejected rows at the crossing look. The two are different quantities: one is the nominal level accumulated inside a row, the other is what the cross-hypothesis ledger records. The definition governs in this document. Whether the field should be renamed, or the within-row quantity given its own field, is a specification decision.

13. **UNRESOLVED. Gaps in the held owner-approval record.** The held transcript has two timestamped messages and no message ID, so Telegram message 89735384 is not verifiable from it. It does not map "B / B / A-with-conditional-B" to the six settings listed in its second message. It contains no statement permitting replacement of a hypothesis released before data access, although the handoff attributes one to the owner. Its second message is a task prompt addressed to another assistant, so it records what the owner asked to have recorded, not a separately worded approval of each setting. `adoption_record_and_cap_10dec_rev3`, which 7.11 cites for the release-limit recommendation, was not held. This document treats the approval as covering the three prospective settings as stated in message 1 and nothing more, and does not treat replacement as owner-approved.

---

# PART 5. Final status

**Blockers.** Eleven open, eight partially evidenced, none documentarily resolved, none closed. Blocker 16 is open, type his decision, cleared by an owner approval of section 4 with the wealth ledger and the per-cell fields, a declared maximum and an implementation.

**Windows.** None qualifies. 2016-2025 remains RESERVED. 2013-2015 is a third spent window, not a fallback.

**Hypotheses eligible for registration in principle:** three, N103, N104 and N105. Registered, allocated, preregistered and testable: zero.

**Governing settings.** Adopted, prospective from 10 December 2026: alpha 0.05, uniform allocation over a declared maximum, release before data access only, single look by default, group-sequential only with an established joint null law, anytime-valid only with a valid method. The maximum is undeclared. `release_rule` is unset.

**Implementation.** No register, no ledger, no access log. S1' is proposed and not in force. This document is a specification and an audit of it, not a system.

**Execution.** None authorised and none performed. No backtest, no new cell, no parameter optimisation, no price-data calculation, no reserved-window inspection, no allocation, no registration, no preregistration, no test, no trade, no blocker closure and no historical verdict change.

**Independent audit verdict.** GOVERNANCE CLEARANCE BLOCKED BY BOTH. The reuse limit was a bookkeeping question. Correcting it changes no blocker, no count and no window. The theorem's guarantee is stated under C1, which the proposed construction satisfies as a mathematical property, and C2, which is not established for any hypothesis. The fixed-level union-bound route needs valid p-values at the allocated levels and a declared bound on the number tested; neither is in place, so that route is not available either.

**Remaining unresolved items.** Thirteen items, all in Part 4: the label on Q3; Lambda_t against `alpha_lapsed`; the scope of the section 7.5 sentence on the total; the adoption record's release limit, including whether a second release is authorised; the residual that the two-use cap is inferred rather than stated; whether "section 4" in blocker 16 means section 4 of `09`; which field set an approval of the per-cell fields would cover; whether any approval exists outside the held record; which release configuration is in force; whether an access log exists; the maximum M; `cumulative_alpha_consumed_at_boundaries` against the within-row spending; and the gaps in the held owner-approval record. None is resolved here and none is resolved by assumption.

**Remaining defects.** The thirteen unresolved items in Part 4 are the standing list. Within it, the two-use cap is inferred rather than stated in the source, and the adoption record's release recommendation still conflicts with the rule on one of its two readings. The evidential count in 1.3 and the missing active-weight argument in 2.8 were corrected in Revision 7.10. The three wording defects corrected in Revision 7.11 are listed in 2.10. The four defects found and corrected in Revision 7.12 (F1 to F4) are listed in Part 0 and Part 3. No further internal inconsistency is known as of this revision.

**Confirmation.** No execution occurred in preparing this revision, and this revision authorises none.

---

# PART 6. Source verification matrix

## 6.1 Quotations compared against the held files

Each quotation below was matched against the file named. "Verbatim" means the quoted string appears in the file exactly as quoted.

| Quotation used in 7.11 | Where it is in the source | Result |
|---|---|---|
| R* item 4: "The slot s returns to the free pool. It may be charged again, to at most one later hypothesis, and the ledger records both uses against the slot." | `11` §7.5 | Verbatim |
| "Release lets a slot be charged twice over the life of the programme, so the total alpha allocated over all time can approach α…" | `11` §7.5, paragraph after Theorem 2 | Verbatim (7.11 quotes the opening of the sentence) |
| "…release lets a slot be charged twice over the programme's life, which is inside the guarantee…" | `11` §10.6 | Verbatim; see 6.1 note on reliability |
| "A released slot re-charged twice. Covered by the release rule in §7.5, whose invariant is that each slot is charged to at most one live hypothesis at a time." | `11` §4.4 item 6 | Verbatim. The word "twice" is in the source; see F2 |
| "A released slot may be charged to one later hypothesis, and the ledger records both uses." | `12` R5 | Verbatim |
| "seventeen of them would survive adoption of the procedure unchanged." | `11` §13 item 7 | Verbatim |
| R* is "proved safe, not proved wise" | `11` §13 item 5 | Verbatim |
| "the difference Λ_t has lapsed, it has not been saved" | `11` §3.2 clause (vii) region | Verbatim |
| Q3: "Σ α_i over live rows, including withdrawn, failed and void rows" | `11` §9.1 | Verbatim |
| Blocker 16: "Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure" / "Approval of section 4, with the wealth ledger and the per-cell fields" | `09` §7 row 16 | Verbatim |
| Five fields: `gamma_i`, `alpha_i`, `wealth_ledger`, `looks_declared`, `prereg_hash` | `09` §4.9 | Verified |
| Twelve-field budget block | `11` §9.1 "Budget, online layer" | Verified: slot, gamma_i, gamma_rule, alpha_i, cumulative_allocation_weight, remaining_allocation_weight, cumulative_alpha_allocated, remaining_alpha_budget, cumulative_alpha_consumed_at_boundaries, alpha_lapsed, budget_release, release_rule |

**Reliability note on §10.6 (F3).** The worked example in `11` §10.6 states that the lifetime total allocated across slots 1 to 5 is 0.96875. `12` corrects this: slot 5 was charged twice at 0.03125 and slots 1 to 4 once for 0.9375, so the lifetime total is exactly 1.0, and `12` adds a general counterexample showing that the argument offered does not generalise. The "charged twice" sentence is still in the held text and is correctly quoted, but it sits in a passage whose own arithmetic the independent audit found wrong. It is therefore weak support for the cap. It is also not a cap statement: the sentence that follows it says release "does not let a slot be charged twice to hypotheses that both carry results", which describes what Theorem 2(iv) forbids, not an upper limit on charges.

## 6.2 Owner approval

The held transcript (`owner_approval_89735384_10dec`) contains two messages with timestamps 12:36:39 PM EET and 12:39:09 PM EET on 10 December 2026.

- Message 1 approves "B / B / A-with-conditional-B as the governing settings for future hypotheses", says to "record the three choices against the corrected specification", and restates that execution is unauthorised and 2016-2025 is RESERVED.
- Message 2 is a task prompt headed "[ChatGPT — Adoption Record and Remaining Allocation-Cap Task]". It lists the six adopted settings, states that they "apply only to hypotheses registered after 10 December 2026", leaves the declared maximum unset, and tells the recipient not to use six automatically.

Not in the transcript: the message ID 89735384 (the handoff cites it; the file has timestamps only); any mapping of the letters B, B and A-with-conditional-B to the six listed settings; any statement that the programme permits replacement of a hypothesis released before data access; and any approval of Section 4, the wealth ledger or the per-cell fields. The handoff's statement that "the owner also stated that the programme permits replacement" is therefore not supported by the held transcript. It may come from a message or document not held (7.11 cites `adoption_record_and_cap_10dec_rev3`, which was not uploaded). This is Part 4 item 13.

## 6.3 Handoff dossier figures checked against the cell inventory

| Handoff figure | Check | Result |
|---|---|---|
| 1,047 + 1,080 + 646 + 3,881 = 6,654 | arithmetic | Holds |
| File-only total 2,127 = 1,047 + 1,080 | arithmetic; inventory headline | Holds |
| Prose total 1,726 = 1,080 + 646 | arithmetic; inventory §3 | Holds |
| Recoverable union 2,773 = 1,047 + 1,080 + 646 | arithmetic | Holds as an upper end: the inventory §5 says the 646 may already be inside the 2,127 under names it could not match, so the union lies between 2,127 and 2,773 |
| 3,881 = 6,654 − 2,773 | arithmetic | Holds, and is a lower bound on the "neither" class for the same reason |
| "4,527 is the difference between 6,654 and 2,773" (handoff §3) | arithmetic | **Does not hold.** 6,654 − 2,773 = 3,881. 4,527 = 6,654 − 2,127, as in `04` §1 and the inventory headline |
| 4,540 = 5,771 − 1,231 | arithmetic | Holds |
| "763 data rows, last ID T764" (handoff §3) | `04` §1 and §7, inventory | Those say 764 rows. The ledger itself is not held, so 763 versus 764 is unverified |
| "4.30 is correct only for M = 5,854" | solved Φ⁻¹(1 − 0.05/M) = 4.30 | Exact M is 5,854.87, so 5,854 and 5,855 both round to 4.3000; the inventory uses 5,855 |
| Bar at M = 6,654 ≈ 4.3283 | recomputed | 4.3283 |
| 2013-2015 bars 3.176, 3.2639, 3.5411 | solved for M | M = 67, 91, 251 (integers, plausible) |

Bars recomputed for reference: M = 1,726 gives 4.0211; 2,127 gives 4.0700; 2,785 gives 4.1324; 5,771 gives 4.2968; 6,214 gives 4.3132; 6,654 gives 4.3283; 6,667 gives 4.3287. All match `04` §5 and the inventory §6. As both documents say, the 4.0700 figure is not available as a threshold: a missing file does not un-run a test.

## 6.4 Mathematical recomputation

The ledger was recomputed with a separate state-machine simulation that enforces I1 and the per-configuration use limit, not by reading the 7.11 tables.

| Case (M = 2) | G | C | Rel | O | S | Lapsed | G = C + Rel | G = O + S + Lapsed + Rel |
|---|---|---|---|---|---|---|---|---|
| R* example 1 (replacement crosses) | 3 | 2 | 1 | 0 | 1 | 1 | holds | holds |
| R* example 2 (second-use release) | 3 | 1 | 2 | 0 | 0 | 1 | holds | holds |
| "none" example | 2 | 2 | 0 | 0 | 0 | 2 | holds | holds |

A third allocation to a slot that had been charged and released twice was rejected by the simulation as exhausted, which matches 7.11 only under the two-use reading. That is a consequence of the assumed reading, not evidence for it. These checks verify the arithmetic. They do not verify that any register enforces anything.

**Derivation, Route A (Theorem 1, `11` §4.2).** Under C1 (γ_i ∈ A_i, γ_i ≥ 0, Σ_i γ_i ≤ 1 a.s.) and C2 (P(reject H_i at level α′ | H_i true, A_i) ≤ α′ for every α′), set α_i = αγ_i. Then P(∃ i true null, R_i = 1) ≤ Σ_i E[1{H_i true} P(R_i = 1 | A_i)] ≤ Σ_i E[α_i] = α E[Σ_i γ_i] ≤ α. Both conditions are used and no other premise. This re-derives the statement. `11` §13 item 1 says §4.2 is a standard union-bound argument written so that it can be checked, not the paper's own theorem; the proof as written in `11`, and the paper it cites, were not compared line by line.

**Derivation, active weight under reuse.** Every tested row has accessed data, so it holds its slot permanently (R* item 1 allows release only with `first_data_access_at` null). By I1 no two such rows share a slot. So Σ over tested rows of γ_{s_i} ≤ Σ over distinct slots of γ_s = 1. Rows that were released before access are never tested and carry γ_i = 0 after release, so they add nothing to the sum over rows that produce p-values. The cumulative sum of the weights charged over history can reach 2, which is the gross allocation 2α, and Theorem 1's condition is not stated over that cumulative sum. The point at which a reader must be careful is that "Σ_i γ_i ≤ 1" is stated in the source over hypothesis indices, and its proof via I2 (`11` §7.5) is stated over H_t at each time. The derivation above shows that the two coincide for the tested set. A statistician checking the four-line argument, as `11` §14.3 invites, should check that step explicitly.

**Derivation, Route B.** With at most M tested hypotheses each at allocated level α/M, P(∪ E_i) ≤ Σ P(E_i) ≤ M · (α/M) = α if each tested true null's p-value is super-uniform at its allocated level, unconditionally on the selection that put it in the tested set. The last clause is the selection-aware requirement and is not established.

---

# PART 7. The nineteen blockers and the Blocker 16 field sets

## 7.1 The nineteen, with original wording and clearing conditions

The wording, type and clearing condition below are copied programmatically from `09` §7 and are not paraphrased. Rows 1 to 14 are the fourteen carried from the earlier audit; rows 15 to 19 are the five added by `09`. The status column is Revision 7.11's and is unchanged. The short labels in 2.1 are 7.11's abbreviations, and the 2.1 label for blocker 2 differs from `09`'s original wording because 7.11 records that the original claim, that the 4,540 block is a subset of 3,881, was withdrawn.

| # | Blocker, original wording (`09` §7) | Type (`09`) | Original clearing condition (`09`) | Status (7.11, unchanged) |
|---|---|---|---|---|
| 1 | What RESERVED means | His decision | One sentence: closed, or a counted re-read permitted | Open |
| 2 | The 4,540 block cannot be a subset of 3,881 | Documentary evidence | The four running totals re-read against their rows | Partly evidenced |
| 3 | Whether the historical block may be an exception | His decision | Acceptance of the exception, or an instruction to attempt reconstruction | Open |
| 4 | T409's V1 number has no specification | Documentary evidence | T409's run file and inputs, or withdrawal | Partly evidenced |
| 5 | DEM in the session-block pair set | His decision | Substitute, drop the leg, or drop the family | Open |
| 6 | Carry is off mission | His decision | Close by record, or lift the instruction | Open |
| 7 | Turtle registered 8 instruments, ran 5 | His decision | Close on the five | Open |
| 8 | N102's restatement, and the ASX 200 option | His decision | Ratify, or authorise the data dependency | Open |
| 9 | N501's mechanism and whether it enters M_max | His decision | Confirm M5, include or exclude N501 | Open |
| 10 | N601 has no event calendar | Data dependency | A dated calendar with consensus and actual | Open |
| 11 | The bar to declare for the next cycle | His decision | Recorded choice with its basis | Open |
| 12 | N104's WTI panel starts 2012 | Recorded limit | A longer history, or acceptance | Partly evidenced |
| 13 | N101's four surviving limits | Recorded limits | A euro-area total-return index on a synchronised close | Partly evidenced |
| 14 | Whether R901 to R903 are authorised as corrections | His decision | Authorisation, labelled corrections | Open |
| 15 | No defensible count of the 2016-2025 testing family exists: 84, 101, 116 and 299 are all defensible readings, and 451 rows state no window | Documentary and his decision | Either the row-to-cell mapping the record cannot supply, or his acceptance that any bar in this cycle is a stated convention and not a guarantee | Partly evidenced |
| 16 | Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure | His decision | Approval of section 4, with the wealth ledger and the per-cell fields | Open |
| 17 | No unread window exists on disk, so no cell is testable out of sample | His decision and a data dependency | New data: a new instrument, a longer history, or a window neither programme has computed on | Partly evidenced |
| 18 | The Design A bar is understated and must be restated if Design A is used at all | Documentary | A decision on which prior-look count is authoritative, or dropping Design A | Partly evidenced |
| 19 | The promotion gate is defined on the window in `systems/backlog_prereg.md`, so the gate itself must be redefined before any future promotion | His decision | A gate defined on data not yet read | Partly evidenced |

Counts: 11 open (1, 3, 5, 6, 7, 8, 9, 10, 11, 14, 16), 8 partly evidenced (2, 4, 12, 13, 15, 17, 18, 19), 0 closed. 11 + 8 + 0 = 19. Under `09`'s Type column, eleven are "His decision" alone (1, 3, 5, 6, 7, 8, 9, 11, 14, 16, 19), matching 7.11 2.1. Two more carry an owner-decision component: 15 ("Documentary and his decision") and 17 ("His decision and a data dependency"). So thirteen blockers need an owner decision, and the classification in 2.1 counts the first eleven only. This is a classification note, not a status change.

## 7.2 Blocker 16: the three field sets, compared

Blocker 16 stays OPEN. The comparison below is for the owner to approve or reject. This audit does not choose.

| Feature | `09` §4.9 | `11` §9.1 | `04_register_design` §4 |
|---|---|---|---|
| What it is | Five fields added to a register that already carries `eval_window_prior_reads` | Full schema; the budget block alone has twelve fields, in a schema that also has identity, lifecycle, inner-layer and audit blocks | One append-only CSV, one row per cell; at least 27 named or implied columns (the `train_start ... holdout_end` range is elided in the text, so the exact count is not stated) |
| Multiplicity procedure | Alpha-Spending with declared γ | Alpha-Spending (online layer, slots, release rule R*) | Count-based Bonferroni: `bar(M) = Φ⁻¹(1 − 0.05/M)` with M the running count of cells, "M in force stays 6,654 as a floor" plus new cells |
| Unit counted | Cell, with a γ share | Hypothesis row, with a slot index | Cell (`cells` column; grids may declare n) |
| Meaning of M | Declared maximum (implicit) | Declared maximum number of slots, fixed | Total number of tests run, growing with each registration |
| γ / α_i fields | `gamma_i`, `alpha_i` | `gamma_i`, `alpha_i`, `gamma_rule`, `slot` | None |
| Ledger / budget fields | `wealth_ledger` | Q1 to Q4, `alpha_lapsed`, `budget_release`, `release_rule` | `count_at_registration`, `bar_at_registration` (a count, not a budget) |
| Look declaration | `looks_declared` | `repeated_look_count`, spending function, `null_joint_distribution` | None |
| Pre-registration hash | `prereg_hash` | `specification_hash`, `analysis_code_hash`, `ledger_hash` | `prereg_sha256` |
| Release / replacement | Not mentioned | R*, with closed reason list Λ | Not mentioned |
| Window fields | Not mentioned | `development_window`, `evaluation_window`, `prior_data_exposure` | `train_start` … `holdout_end`, holdout may be `RESERVED` |
| Historical import | Not addressed | Not addressed | Import 764 rows as `record`, mark the ~4,540 inherited cells `inherited_unknown` |

What the comparison shows, and what it does not decide:

1. The three lists are not three formats for one procedure. `09` and `11` describe the alpha-spending procedure the owner's settings point to. `04` describes a different multiplicity rule, in which the family is the historical count of 6,654 plus new cells and the bar rises by about four ten-thousandths of a t-unit per new cell. The two cannot both be the register's rule for future hypotheses without a decision on how they relate.
2. "M" is used in two senses: the declared maximum number of slots (owner settings, `11`) and the running test count (`04`). The owner's settings declare the first and say nothing about the second.
3. The overlap is small: `prereg_hash`, `specification_hash` and `prereg_sha256` are the same idea; `gamma_i` and `alpha_i` appear in `09` and `11` only.
4. `04` §9 step 1 lists two open owner questions (which bar option, and whether 2016-2025 may be used). The second is closed by the owner's message 1 (RESERVED). The first is blocker 11.

What the owner would have to approve to clear the first of the three conditions of Blocker 16: Section 4 of `09` as the register procedure (the identification of "section 4" with `09` §4 is an inference, Part 4 item 6); which field set, or a stated reconciliation of them; the wealth ledger; and, separately, a declared maximum and an implementation. No ceremonial wording is required.

---

# PART 8. Programme objective, FundingPips parameters and strategy inventory

## 8.1 Objective

The aim recorded in the dossier is a genuinely validated FX edge that can satisfy FundingPips challenge constraints, together with a complete and auditable history of the research performed. Two success questions are reported separately: whether any strategy has trustworthy statistical evidence after selection, multiplicity and costs (governance Gates A and B), and whether a sized strategy can meet the challenge's targets and loss limits. A challenge simulation that passes is not evidence of an edge, and an edge is not evidence of challenge compliance. Nothing in this revision tests either.

## 8.2 FundingPips parameters: handoff against the held files

The held FundingPips files are the compliance note (8 December, quoting the firm's pages) and the corrected research record (7 December). The handoff table (§17) is the user's recorded modelling set. It was compared, not replaced.

| Parameter | Handoff §17 | Held source | Status |
|---|---|---|---|
| Model | Two-step | "2-Step Standard Model" | Consistent |
| Account size | $5,000 | The record prices tiers from 5k to 100k; it does not fix $5,000 as the modelled size in the passages checked | Not confirmed from held files |
| Phase 1 target | $400 | 8% of initial size, counted only with every trade closed; $400 at $5,000 | Consistent if $5,000 |
| Phase 2 target | $250 | 5% of initial size; $250 at $5,000. The compliance note argues Phase 2 is a separate account at the purchased size, but says the firm's pages do not state its opening balance | Consistent if $5,000; the Phase 2 opening-balance reading is the note's inference, not a stated firm rule |
| Maximum loss floor | $4,500 equity | 10% of starting size, static, including floating loss; $4,500 at $5,000 | Consistent if $5,000. This coincides with the dossier's "historical 10% drawdown floor", so the dossier's warning to keep them apart is about origin, not value |
| Daily loss limit | $250 | 3% or 5% depending on the configuration purchased ($150 or $250 at $5,000) | $250 is the 5% configuration only; the record elsewhere prices the 3% one |
| Risk cap | $100 per idea | "Not more than 1% per trade, trade idea, or position", in the Responsible Trading Policy rather than the hard-breach list; $50 at $5,000 | **Conflict**: $100 is 2%, not 1% |
| Period framing | Rolling 50-day periods; pass more than 70% of periods | A 45-calendar-day objective for both phases together, which is the user's own goal; the firm sets no time limit on either phase | **Conflict**, and no ">70% of rolling periods" criterion was found by text search in the two files. It may be in a source not held |
| Total configurations tested | not stated in handoff | The record says "about 5,700 configurations"; the ledger documents 6,654 cells | Different bases; not reconciled |

These are the user's modelling assumptions where they differ from the firm's published terms, and 7.12 does not replace either. They need the user's original specification to settle. The compliance note itself says its quotations were fetched on 8 December and the firm's terms were not rechecked for this revision.

## 8.3 Strategy inventory (as of 6 December)

- The inventory lists 23 numbered rows: 1 labelled verified cost-net positive, 1 real but dead by 2021, 1 below the null, 1 positive but not established, and rows 5 to 23 under "Failed (17)". Rows 5 to 23 are nineteen rows, so the header count is wrong by two, or two rows are misclassified. Which is not determinable from the file.
- The one "verified cost-net positive" row (FOMC pre-announcement drift, 85 events 2015-2026, a seven-instrument equity, metal and oil basket) is labelled verified against the document's own bar. It was not tested under the governance procedure, its window overlaps the reserved 2016-2025 window and the spent 2013-2015 window, and it is not one of N101 to N105 or N501. It is an unverified reported result for governance purposes and is not promoted, registered or made eligible by this revision. The same document's closing arithmetic says no arrangement of verified edges reaches the challenge target without leverage.
- The research record carries the earlier USDJPY London-breakout rejection and the unverified USDJPY swing-trend-reclaim figures. This revision preserves both: the rejection stands, and the +65.09%, profit factor 2.05, 450-trade, 1.46% drawdown figures remain unverified because the data, code, ledger and cost model have not been reconciled.
- Counts from different documents (32 dead, 5 unclosed, 13 mismatched, 36 untested, 8 data-blocked in an earlier summary; 764 ledger rows; 6,654 cells) are not interchangeable with the Revision 7.11 figures and are not reconciled here.

---

# PART 9. Remaining evidence and owner decisions

## 9.1 Evidence not held, needed to complete verification

1. `adoption_record_and_cap_10dec_rev3`, cited in 7.11 Parts 1.3 and 4 item 4.
2. The owner's message with ID 89735384 as an original record, and any message mapping B, B and A-with-conditional-B to settings or stating the replacement permission.
3. The source paper and the full proof text of Theorem 1, to compare line by line.
4. `trial_ledger.csv` (to settle 763 against 764 rows) and the files behind the four running totals (Blocker 2).
5. T409's run file and inputs (Blocker 4); the prior-look count for Design A (Blocker 18).
6. Revisions 7.9 and earlier, only if their changes are to be re-verified.
7. The user's original FundingPips specification, simulation code, configuration grid, results and trade or equity logs, for Part 8.2.
8. Full read-through of `11`, `12` and the 110 KB research record. This audit read §4, §5.7, §7.5, §9.1, §10.6 and the relevant parts of `11`; the targeted passages of `12`; all of `09` §4.9 and §7; all of `04`, the cell inventory, the strategy inventory and the owner transcript; and the FundingPips files by keyword search for the parameters in 8.2, not line by line.

## 9.2 Owner decisions

The eleven in 2.1; the further owner components of Blockers 15 and 17; the declared maximum M (Blocker 11); which release configuration is in force; whether a second release is authorised; a clarifying sentence on the reuse cap; approval of Section 4 and the field set (Blocker 16); how the count-based register in `04` relates to the slot procedure; the N501 exit-timestamp fix; and the N101 freeze and N102 approval.

## 9.3 Evidence and artefacts that do not exist

An append-only access log; a register implementation with ledger and per-cell fields; a dated provenance record fixing any future window before use; a per-hypothesis independent sign-off; a null law, enumerated filtration and selection-aware construction for each hypothesis.

---

# PART 10. Final audit statement

1. **Is the document internally consistent?** Its arithmetic and bounds are consistent: the identities, bounds and three worked examples were recomputed by a separate simulation and hold. It had four drafting or attribution defects (F1 to F4), corrected here, and thirteen recorded unresolved items. No known internal inconsistency remains in the corrected text. Internal consistency is not source authority.
2. **Is the statistical procedure mathematically justified under its stated assumptions?** Yes, conditionally. Route A follows from C1 and C2 as stated in `11` §4.2, and Route B follows from at most M tested hypotheses with valid, selection-aware p-values at α/M. The statement of Theorem 1 was re-derived. Its proof and source paper were not checked line by line.
3. **Are those assumptions evidenced for this programme?** No. C2 is not established for any hypothesis, M is undeclared, no p-value's validity at its allocated level is established, and no selection-aware argument exists. This is "not established", not "invalid".
4. **Is there a qualifying clean test window?** None identified. 2016-2025 is RESERVED and 2013-2015 is spent. No claim is made that none exists anywhere, since the search evidence is the file inventory only.
5. **Are any hypotheses registered, allocated, preregistered or testable?** No: zero of each. N103, N104 and N105 are eligible for registration in principle only.
6. **Are all nineteen blockers closed?** No. Eleven are open, eight are partly evidenced, none is closed, and Blocker 16 remains open.
7. **Is any execution authorised?** No, and none was performed in preparing this revision.

**What this report does not authorise.** It does not register or allocate any hypothesis, declare M, set `release_rule`, approve a field set or Section 4, adopt S1', establish Gate A or Gate B, identify or release a window, change a historical verdict, close or downgrade a blocker, or permit any backtest, new cell, optimisation, price-data calculation, reserved-window access, preregistration, test or trade. A request for a revision, a status update or a documentary review is not an authorisation to execute anything.

**Confirmation.** No execution occurred. The only computation was arithmetic on figures stated in the documents, a normal-quantile calculation for the bars, and an in-memory simulation of the ledger rules. No price data, trial result or window was read.
