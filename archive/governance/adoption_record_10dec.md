# Adoption record: statistical governance settings

Approved by the owner on 10 December 2026, in writing, at Telegram 89735384.

Recorded against the corrected specification: `12_alpha_spending_independent_audit_10dec.md`, whose verdict is SPECIFICATION INTERNALLY CONSISTENT, AWAITING USER APPROVAL. That verdict was reached by an auditor that did not write the specification, after withdrawing two defects in the version before it.

Alpha is 0.05.

---

## The three settings

**1. Slot sequence: uniform over a declared maximum.**

The error budget is divided equally across a maximum number of slots declared before the first allocation. At a declared maximum of six the level per slot is 0.00833.

**2. Release setting: release before data access only.**

An allocation may be returned to the pool only for a hypothesis that has not yet accessed data, that is, at the registered, allocated or preregistered stage. Every release records the reason, the decision and the person who authorised it. A hypothesis that has accessed data can never be released, so its slot is permanent.

**3. Inner testing design: single look by default, group-sequential boundary only where its joint null law is established.**

A hypothesis is evaluated at a single look unless a group-sequential boundary is admissible. A boundary is admissible only where its joint null distribution is derived or calibrated, established before testing, and recorded with the code hash and the seed. A boundary is not admissible for path-dependent exits, path-dependent stops or overlapping windows merely because those designs are common; the relevant distribution has to be shown.

An anytime-valid test is admissible only where a valid anytime-valid method has been established for the design.

---

## What these settings commit the programme to

- A declared maximum number of hypotheses. A second cycle does not reset the budget; it needs a separately justified allocation.
- A documented release decision on every withdrawal before data access, naming the reason and the authority.
- No design may take interim looks without first establishing its joint null law, and that work happens before the test, not after.

## One value still to be set

The declared maximum is not yet named. It is the only number the first setting needs and cannot supply itself: without it there is no per-slot level, and no allocation can be made.

The recommendation was that it equal the number of hypotheses the cycle will actually test. That number is not six by default. The six retained cells are existing hypotheses under the reservation and are not testable under it, so a maximum set to six would only be right if those are the hypotheses to be tested, which they are not today.

## Scope

These settings govern hypotheses registered after this date. They do not apply backwards.

## What approval does not do

- It does not repair any historical verdict and cannot.
- It does not validate any existing candidate, including the six retained cells.
- It does not lift the reservation on the 2016-2025 window.
- It does not authorise a backtest, a new cell, optimisation or trading.
- It does not close any of the nineteen governance blockers.

Execution remains unauthorised.

No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.
