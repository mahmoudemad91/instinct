# Adoption record and allocation-cap analysis

Owner approval given in writing on 10 December 2026 at Telegram 89735384.

Recorded against the corrected specification `12_alpha_spending_independent_audit_10dec.md`, verdict SPECIFICATION INTERNALLY CONSISTENT, reached by an auditor that did not write it after withdrawing two defects in the version before it.

---

# Part 1. The adopted settings

Alpha is 0.05.

**Slot sequence.** Uniform over a declared maximum number of slots. The level per slot is 0.05 divided by the declared maximum.

**Release.** Permitted only before data access, that is at the registered, allocated or preregistered stage. Every release records the reason, the decision and the person who authorised it. A hypothesis that has accessed data can never be released, so its slot is permanent.

**Inner testing.** Single look by default.

**Group-sequential testing.** Permitted only where the joint null law is established before testing, and documented with the code hash and the seed. Not admissible for path-dependent exits, path-dependent stops or overlapping windows unless the relevant distribution is actually shown.

**Anytime-valid testing.** Permitted only where a valid anytime-valid method has been established for the design.

**Scope.** These settings apply to hypotheses registered after 10 December 2026. They do not apply backwards.

**One correction to the previous record.** It said the six retained hypotheses were existing and untestable under the reservation. That was wrong. The six retained (N101 to N105 and N501) are new hypotheses proposed in this cycle, never tested. They are eligible for registration. They are not eligible for testing, because there is no evaluation window on disk whose conditional validity can be established, and that is a data problem rather than a governance one.

---

# Part 2. The allocation cap

## What the cap is for

The declared maximum sets the per-slot level. Without it no allocation can be made, because the level is 0.05 divided by the maximum. It cannot be revised upward later without a separately justified allocation, which is the point of declaring it.

## Which hypotheses exist to spend it on

**New, never tested, eligible for registration: six.** N101 to N105 and N501, retained from the thirteen proposed in this cycle. Seven were abandoned unrun and are registered as such; they are not eligible and do not consume slots.

Two of the six are not yet final. N102 was restated into a risk-appetite cell on AUDUSD and that restatement is still awaiting approval. N101's specification was rewritten and needs freezing. So the eligible set is six in principle and four in final form.

**Existing historical cells: none eligible.** The historical block cannot be tested under the reservation, and the count behind it is not established. No historical cell consumes a slot.

**Nothing else is proposed.** No future cycle has been designed. The standing search is idle by instruction.

## The arithmetic

| Declared maximum | Level per slot | One-sided z at that level |
|---|---|---|
| 2 | 0.025 | 1.960 |
| 3 | 0.016667 | 2.128 |
| 4 | 0.0125 | 2.241 |
| 6 | 0.008333 | 2.394 |
| 8 | 0.00625 | 2.498 |
| 10 | 0.005 | 2.576 |
| 20 | 0.0025 | 2.807 |
| 50 | 0.001 | 3.090 |

The required effect for a given sample size moves roughly with z. Going from a cap of six to a cap of twenty raises the required edge ratio by about 13 percent at the same n, and it cannot be undone later. Going from twenty down to six lowers it by the same amount and admits four times fewer hypotheses.

## The proposal

**Set the cap to six, if the intention is to register the six retained hypotheses. Set it to nothing yet if the next cycle is a fresh search.**

The reason not to default to six silently: a cap of six is right only if those six are the hypotheses the programme intends to test. They cannot be tested today, so the cap would be declaring a level for a test that has no data. It costs nothing and it is honest, but it binds the next cycle to those six, because the maximum cannot be raised without a new allocation.

If the next cycle is instead a fresh search for a new edge, which is what the standing programme is, then the cap should be declared when that cycle's hypothesis set is known, and not before. Declaring it now would set a level for hypotheses that have not been thought of.

## What would make a cap responsibly selectable

A testable set needs three things that do not exist today: a hypothesis set with frozen specifications, an evaluation window whose conditional validity can be established, and a decision on which of the six retained hypotheses survive the N102 restatement and the N101 freeze. The first two are the binding ones.

## Unresolved dependencies

- The N102 restatement, awaiting approval.
- The N101 specification freeze.
- The evaluation window, which does not exist on disk.
- The 4,540 inherited block, which affects the historical record and not the cap.

---

# Part 3. Status

No allocation has been made. No hypothesis has been registered. No test has been run.

Execution remains unauthorised. The 2016-2025 window remains reserved. None of the nineteen governance blockers is closed.

No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.
