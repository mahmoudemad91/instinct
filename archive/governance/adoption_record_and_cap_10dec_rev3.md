# Adoption record and allocation-cap analysis

Revision 3, 10 December 2026. Supersedes revisions 1 and 2 of the same day.

Owner approval of the governing settings was given in writing at Telegram 89735384.

What revision 3 changes, and why:

- **The eligibility ladder had a defect.** Revision 2 placed first data access before testability, so a hypothesis could permanently consume its allocation and only afterwards be found to sit on an invalid window. The sequence is corrected in Part 2, with the circularity guard made explicit.
- **Slot release had no accounting.** Revision 2 permitted release before data access and said nothing about what happens to the slot. Part 3 now specifies it, including the invariant that makes reuse safe and the condition under which it is not safe.
- **One comparison was imprecise.** Revision 2 said lowering the cap from twenty to six admits three times fewer hypotheses. Six is 30 percent of twenty: a 70 percent reduction, or 3.33 times fewer slots. Corrected in Part 4.

Recorded against the corrected specification `12_alpha_spending_independent_audit_10dec.md`, whose verdict is SPECIFICATION INTERNALLY CONSISTENT, reached by an auditor that did not write it.

---

# Part 1. The adopted settings

Alpha is 0.05. These are settled and are not reopened here.

**Allocation.** Uniform over a declared maximum number of slots. The level per slot is 0.05 divided by the declared maximum. No weighting, no unequal spending, no adaptive reallocation.

**Release.** Permitted only before data access, that is at the registered, allocated or preregistered stage. Every release records the reason, the decision and the person who authorised it.

**Inner testing.** Single look by default.

**Group-sequential testing.** Permitted only where the joint null law is established before testing and documented with the code hash and the seed. Not admissible for path-dependent exits, path-dependent stops or overlapping windows unless the relevant distribution is actually shown.

**Anytime-valid testing.** Permitted only where a valid anytime-valid method has been established for the design.

**Scope.** These settings apply prospectively, to hypotheses registered after 10 December 2026. They do not apply backwards.

---

# Part 2. Eligibility stages

A hypothesis stands on exactly one rung. Registration eligibility is not testing eligibility. Testability is not a property of the hypothesis; it is a property of the hypothesis, the window and the method together.

**1. Proposed.** The hypothesis has been stated. A proposal may be withdrawn, restated or abandoned at no cost, and consumes nothing.

**2. Specification finalized.** The cell definition, the data range, the entry and exit rules, the sample size, the effect size of interest and the exclusion rules are frozen in writing.

**3. Registered.** Entered in the register with its frozen specification, its declared slot, its author and its date. Registration is a record, not a permission.

**4. Allocated.** A slot is assigned from the declared maximum and the per-slot level is fixed for this hypothesis.

**5. Preregistered.** The allocation is deposited with its declared analysis plan, timestamped, in a form that cannot be edited afterwards. This is the last point at which the hypothesis can change or be released at no cost.

**6. Verified before access.** This rung is the correction in revision 3. Before any data is touched, the following five conditions are independently verified and documented:

  a. The evaluation window is identified, by rule and by date range, from provenance that predates the data.
  b. The window's conditional validity can be established from that provenance.
  c. The declared testing method is admissible for the design.
  d. The analysis plan and every relevant specification are frozen.
  e. The allocation and the preregistration are complete.

  Each condition carries a named verifier who did not author the hypothesis.

**7. First data access.** Permitted only after rung 6 is complete and documented. At this moment the hypothesis and its allocation become permanent: no withdrawal, no restatement, no release, no reallocation.

**8. Tested.** The test has been run under the declared method and the outcome is recorded, whatever it is. A tested hypothesis keeps its slot permanently.

**The circularity guard.** Access to the evaluation data may never be used to establish whether that same evaluation window is valid. Condition (b) is a claim about provenance, not about returns. It is answered by asking whether the window was fixed before the data existed and whether any specification, selection or design decision in this programme ever touched it. It is never answered by looking at the window and judging whether it looks usable. A window whose validity can only be established by inspecting it is not valid for this purpose, and no amount of inspection converts it.

Where the six retained hypotheses stand:

- **N101 to N105 and N501 are proposed.** All six are new hypotheses raised in this cycle. None has been tested. None is historical.
- **Four of them are in final specification form.**
- **N101 is not frozen.** Its specification was rewritten and needs freezing before it moves past rung 2.
- **N102 is not frozen.** It was restated into a risk-appetite cell on AUDUSD and that restatement awaits owner approval.
- **None is registered, allocated, preregistered or verified.** All six sit at rung 1 or rung 2.
- **None is testable.** No evaluation window on disk has a conditional validity that can be established, so rung 6 condition (b) cannot be satisfied for any of them, regardless of governance.

---

# Part 3. Slot release and reuse

Revision 2 allowed release but did not say what happens to the slot. This part does.

## The invariant that makes reuse safe

The FWER guarantee of uniform allocation rests on one fact: every hypothesis that reaches a test has level 0.05 divided by the declared maximum, and the number of hypotheses that ever reach a test does not exceed that maximum. It does not rest on how many hypotheses were proposed and abandoned along the way.

So reuse is safe if and only if this holds:

> **At most M hypotheses ever reach first data access, where M is the declared maximum.**

A released hypothesis never reaches a test, so it does not enter the family and does not consume a slot in the accounting that matters. Reassignment is therefore admissible when, and only when, the previous holder provably never accessed data.

## The accounting rules

**The slot keeps its index.** A released slot is not renumbered and not retired. Slot 3 stays slot 3. The register always shows exactly M slot indices, and the count of indices never changes.

**Reassignment is permitted.** A released slot may be assigned to a replacement hypothesis, subject to the invariant above.

**Lineage is recorded as a chain, not a replacement.** The register keeps every holder of the slot, in order, with four facts for each: the hypothesis identifier, the date it took the slot, the date it left it, and how it left. The only admissible ways to leave a slot are *released before access, with reason and authoriser* or *tested*. There is no third way, and a hypothesis that accessed data cannot leave.

**A released hypothesis is permanently dead.** It cannot be re-proposed, re-registered, or re-enter under a new identifier if it is materially the same hypothesis. Otherwise the chain could be laundered by releasing and re-proposing the same cell, and the release would become a free restatement after the fact.

**How many times a slot may be released and reused.** Mathematically there is no limit: the invariant above does not care. Operationally I recommend a hard limit of **two releases per slot index**, and I would rather defend a number smaller than the mathematics permits than one larger. The reason is not statistical. Each release is a human judgement that no data was touched, and the only thing standing behind that judgement is an access log. Two is enough for the ordinary case, a specification found wrong before any data is opened, and small enough that the register stays legible to an outside auditor. A third release should be read as evidence that the specification process is broken rather than as a routine event.

**The declared maximum and the total alpha budget do not change.** Reuse never creates an allocation and never raises M. The sum of levels over all hypotheses that ever reach a test is at most M times 0.05 divided by M, which is 0.05. If a slot is reused, the level stays 0.05 divided by M, because the level is a function of the declared maximum and not of the slot's history.

## How an audit proves no accessing hypothesis was released

Three records, in order of strength:

1. **An append-only access log**, one entry per hypothesis, written at the moment of access and never edited. Each hypothesis carries exactly one terminal state: *released, no access, timestamp T, authoriser X* or *accessed, timestamp T*. A release recorded after an access is a violation on its face, and the timestamps settle it without judgement.

2. **A preregistration deposit** whose timestamp precedes the release, so the release decision provably came before any access.

3. **A register showing every slot's full chain**, with no gaps in the indices and no hypothesis appearing on two chains.

**If the access log does not exist, release cannot be audited, and therefore release should not be permitted at all.** That is the recommendation I would act on today. There is no access log in this programme. Until one exists, an allocated slot should be treated as permanently committed, and the safe answer is no release rather than a permissive rule that cannot be verified after the fact.

This is a new implementation requirement. It is not claimed to be one of the nineteen open blockers, whose list I have not re-read here.

---

# Part 4. The allocation cap

## What the cap does

The declared maximum sets the per-slot level, because the level is 0.05 divided by the maximum. The cap must be fixed before the first allocation. It cannot be increased later without a separately justified allocation, which is the entire purpose of declaring it in advance.

## Which hypotheses exist to spend it on

**New, never tested, eligible for registration: six.** N101 to N105 and N501, retained from the thirteen proposed in this cycle. Seven were abandoned unrun and are registered as such; they are not eligible and consume no slot.

**Existing historical cells: none eligible.** The historical block cannot be tested under the reservation and its true count is not established. No historical cell consumes a slot.

**Nothing else is proposed.** No future cycle has been designed. The standing search is idle by instruction.

## The arithmetic

Level per slot is 0.05 divided by the declared maximum. One-sided critical value shown.

| Declared maximum | Level per slot | One-sided critical z |
|---|---|---|
| 2 | 0.025 | 1.960 |
| 3 | 0.016667 | 2.128 |
| 4 | 0.0125 | 2.241 |
| 6 | 0.008333 | 2.394 |
| 8 | 0.00625 | 2.498 |
| 10 | 0.005 | 2.576 |
| 20 | 0.0025 | 2.807 |
| 50 | 0.001 | 3.090 |

**The effect-size consequence.** Raising the cap from six to twenty raises the critical value from 2.394 to 2.807, a relative increase of 17.3 percent. Raising it from six to fifty raises it by 29.1 percent.

This comparison holds only under the explicit assumption that the required effect scales proportionally with the critical value at a fixed sample size, under the same test assumptions. It is an approximation for comparing caps. It is not a power calculation and does not carry over to a design with a different sample size, dependence structure or endpoint. It should not be generalised beyond that assumption.

**The slot-count consequence.** Lowering the cap from twenty to six reduces the number of slots by 70 percent, from twenty to six, which is 3.33 times fewer slots. Six is 30 percent of twenty.

## The cap decision

**Do not silently declare a cap of six.**

Six is appropriate only if those six hypotheses form the actual future testing family. That is a statement about intent, not about what happens to be on the table today. They cannot be tested today, so a cap of six would declare a level for a test with no data behind it.

If the next cycle is a fresh search, its hypothesis family must be determined first and the maximum declared before the first allocation in that cycle. Not before, and not by default.

The cap must be fixed before allocation and cannot be increased later without a separately justified allocation.

No future hypothesis set is invented here. The standing search is not assumed to have resumed.

## What would make a cap responsibly selectable

- A hypothesis set with frozen specifications.
- An evaluation window whose conditional validity can be established from provenance, without inspecting it.
- A decision on which of the six retained hypotheses survive the N102 restatement and the N101 freeze.
- An access log, if release is ever to be used.

## Unresolved dependencies

- The N102 restatement, awaiting owner approval.
- The N101 specification freeze.
- The evaluation window, which does not exist on disk.
- The access log, which does not exist.
- The inherited historical block of 4,540 cells, which affects the historical record and not the cap.

---

# Part 5. Status and verdict

**Governance settings: adopted.** Alpha 0.05, uniform allocation over a declared maximum, release before data access only, single look by default, group-sequential only with an established joint null law, anytime-valid only with a valid method for the design. Prospective, from 10 December 2026.

**Remaining specification and implementation requirements.** N101 freeze. N102 restatement approval. An access log, without which release cannot be audited and should not be used. A window whose conditional validity is established from provenance.

**Allocation cap: pending.** Not six by default, and not declared until the testing family is known.

**Hypotheses: six proposed, four in final specification form. No allocations, no tests.**

**Evaluation window: unavailable.**

**Governance blockers: 19 remain open.** None closed here.

**Execution: unauthorised.** The 2016-2025 window remains reserved.

No backtests, no new cells, no optimization, no price-data calculations, no reserved-window inspection, no trading and no historical verdict changes were performed. No hypothesis was registered or allocated.

The purpose of this document is to make the governing record unambiguous. It authorises nothing.
