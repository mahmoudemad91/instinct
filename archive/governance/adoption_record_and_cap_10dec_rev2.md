# Adoption record and allocation-cap analysis

Revision 2, 10 December 2026. Supersedes revision 1 of the same day.

Owner approval of the governing settings was given in writing at Telegram 89735384.

Revision 2 corrects one arithmetic error in revision 1: the effect-size consequence of raising the cap was stated as 13 percent and is 17.3 percent. It also adds an explicit eligibility ladder, separating the stages of a hypothesis's life that revision 1 ran together.

Recorded against the corrected specification `12_alpha_spending_independent_audit_10dec.md`, whose verdict is SPECIFICATION INTERNALLY CONSISTENT. That verdict was reached by an auditor that did not write the specification, after the auditor withdrew two defects found in the version before it.

---

# Part 1. The adopted settings

Alpha is 0.05.

**Allocation.** Uniform over a declared maximum number of slots. The level per slot is 0.05 divided by the declared maximum. No weighting, no unequal spending, no adaptive reallocation.

**Release.** Permitted only before data access, that is at the registered, allocated or preregistered stage. Every release records the reason, the decision and the person who authorised it. A hypothesis that has accessed data can never be released; its slot is permanent.

**Inner testing.** Single look by default.

**Group-sequential testing.** Permitted only where the joint null law is established before testing and documented with the code hash and the seed. Not admissible for path-dependent exits, path-dependent stops or overlapping windows unless the relevant distribution is actually shown.

**Anytime-valid testing.** Permitted only where a valid anytime-valid method has been established for the design.

**Scope.** These settings apply prospectively, to hypotheses registered after 10 December 2026. They do not apply backwards to anything already in the record.

---

# Part 2. Eligibility stages

Revision 1 treated eligibility as a single property. It is a ladder, and a hypothesis stands on exactly one rung. Registration eligibility is not testing eligibility.

**1. Proposed.** The hypothesis has been stated. Nothing else. A proposal may be withdrawn, restated or abandoned at no cost.

**2. Specification finalized.** The cell definition, the data range, the entry and exit rules, the sample size, the effect size that would be of interest and the exclusion rules are frozen in writing. Nothing in the specification can change after first data access without voiding the test.

**3. Registered.** The hypothesis is entered in the register with its frozen specification, its declared slot, its author and its date. Registration is a record, not a permission.

**4. Allocated.** A slot has been assigned from the declared maximum and the per-slot level is therefore fixed for this hypothesis. Allocation cannot be undone once made except by release before data access.

**5. Preregistered.** The allocation is deposited with its declared analysis plan, timestamped, in a form that cannot be edited afterwards. This is the last point at which the hypothesis can be changed or released at no cost.

**6. First data access.** The evaluation window has been opened for this hypothesis. From this moment the hypothesis is committed. No release, no restatement, no reallocation.

**7. Testable.** First data access has occurred, the window's conditional validity can be established, and the method declared at preregistration is admissible for the design. Testable is a property of the data and the design together, not of the hypothesis alone.

**8. Tested.** The test has been run under the declared method and the outcome is recorded, whatever it is. A tested hypothesis keeps its slot permanently.

Where the six retained hypotheses stand:

- **N101 to N105 and N501 are proposed.** All six are new hypotheses raised in this cycle. None has been tested. None is historical.
- **Four of them are in final specification form.**
- **N101 is not frozen.** Its specification was rewritten and needs freezing before it can move past rung 2.
- **N102 is not frozen.** It was restated into a risk-appetite cell on AUDUSD and that restatement awaits approval.
- **None is registered.** None is allocated. None is preregistered.
- **None is testable.** No evaluation window on disk has a conditional validity that can be established, so rung 7 cannot be reached regardless of governance.
- **None is tested.**

Revision 1 said the six were existing and untestable under the reservation. The second half was right for the wrong reason and the first half was wrong. They are new, so the reservation does not touch them; what stops them is the absence of a window, not their age.

---

# Part 3. The allocation cap

## What the cap does

The declared maximum sets the per-slot level, because the level is 0.05 divided by the maximum. The cap must therefore be fixed before the first allocation, and it cannot be increased later without a separately justified allocation, which is the entire purpose of declaring it in advance.

## Which hypotheses exist to spend it on

**New, never tested, eligible for registration: six.** N101 to N105 and N501, retained from the thirteen proposed in this cycle. Seven were abandoned unrun and are registered as such. They are not eligible and consume no slot.

**Existing historical cells: none eligible.** The historical block cannot be tested under the reservation, and its true count is not established. No historical cell consumes a slot.

**Nothing else is proposed.** No future cycle has been designed. The standing search is idle by instruction.

## The arithmetic

Level per slot is 0.05 divided by the declared maximum, one-sided critical value shown.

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

**The effect-size consequence.** Raising the cap from six to twenty raises the critical value from 2.394 to 2.807, a relative increase of 17.3 percent. Raising it from six to fifty raises it by 29.1 percent. Lowering it from twenty to six reduces it by 14.7 percent and admits three times fewer hypotheses.

This comparison holds only under the explicit assumption that the required effect scales proportionally with the critical value at a fixed sample size, under the same test assumptions. It is an approximation for comparing caps. It is not a power calculation, and it does not carry over to a design with a different sample size, a different dependence structure or a different endpoint. It should not be generalised beyond that.

## The cap decision

**Do not silently declare a cap of six.**

Six is appropriate only if those six hypotheses form the actual future testing family. That is a statement about intent, not about what happens to be on the table today. They cannot be tested today, so a cap of six would declare a level for a test with no data behind it.

If the next cycle is a fresh search, its hypothesis family must be determined first, and the maximum declared before the first allocation in that cycle. Not before, and not by default.

The cap must be fixed before allocation, and it cannot be increased later without a separately justified allocation.

No future hypothesis set is invented here. The standing search is not assumed to have resumed.

## What would make a cap responsibly selectable

Three things, none of which exist today:

- A hypothesis set with frozen specifications.
- An evaluation window whose conditional validity can be established.
- A decision on which of the six retained hypotheses survive the N102 restatement and the N101 freeze.

The first two are the binding constraints.

## Unresolved dependencies

- The N102 restatement, awaiting owner approval.
- The N101 specification freeze.
- The evaluation window, which does not exist on disk.
- The inherited historical block of 4,540 cells, which affects the historical record and not the cap.

---

# Part 4. Status

Governance settings: adopted.
Allocation cap: pending.
Hypotheses: six proposed, four in final specification form.
Evaluation window: unavailable.
Allocations: none.
Tests run: none.
Governance blockers: 19 remain open.

The 2016-2025 window remains reserved. Execution remains unauthorised.

No backtests, no new cells, no optimization, no reserved-window inspection, no trading and no historical verdict changes were performed. No governance blocker was closed.
