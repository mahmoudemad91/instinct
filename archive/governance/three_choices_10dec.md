# The three open choices

The specification is internally consistent and awaiting approval. These three decisions are the only thing left. Each has a recommendation attached; say nothing about one and the recommendation stands.

Alpha is 0.05 throughout.

---

## 1. The slot sequence

How the total error budget is divided across hypotheses in order of registration. This sets how many hypotheses the programme can ever test at a level worth testing.

| Option | What it is | Cost |
|---|---|---|
| A. Geometric, gamma = 2^-i | Slot 1 gets 0.025, slot 2 0.0125, slot 6 0.00078 | Built for thousands of hypotheses. At six slots it is punitive: slot 6 is 32 times harder than slot 1 |
| B. Uniform over a declared maximum | 0.05 / M_max each. At M_max = 6 that is 0.00833 | Flat and predictable. Requires declaring the cap up front, and the online setting ends at the cap |
| C. Slow power decay, gamma proportional to i^-2 normalised | Slot 1 gets 0.0304, slot 10 gets 0.0061 | Keeps late slots usable. Front-loads less than geometric, so the first hypothesis is tested slightly weaker |

**Recommendation: B, uniform over a declared maximum equal to the slots this cycle will use.** The programme's family is small and known in advance, which is the case geometric decay was not designed for. It also matches the 0.008333 six-cell bar already in the record, so nothing downstream has to move.

**What it commits:** the maximum number of hypotheses that can be tested before the budget is exhausted, and therefore whether a second cycle is possible without a new budget.

---

## 2. The release setting

Whether an allocation can be returned to the pool.

| Option | What it is | Cost |
|---|---|---|
| A. No release | A slot, once allocated, is never returned | Simplest and strictly safe. A withdrawn hypothesis wastes its slot permanently |
| B. Release before data access | Permitted at registered, allocated or preregistered, for a closed list of reasons | Recovers wasted slots. Needs a rule that is audited rather than trusted |
| C. Void without reuse | The slot is voided and its lineage kept, but the budget is not returned | No reuse risk and no wasted lineage, but the budget is lost anyway |

**Recommendation: B.** It cannot touch the guarantee, because the proof is that a hypothesis which has accessed data can never be released, so tested slots stay permanent. All it recovers is a slot spent on a hypothesis that never saw data. The stricter setting is available unchanged if you would rather not carry the audit.

**What it commits:** whether the record has to show a release decision for every withdrawal, and who may make it.

---

## 3. The inner testing design, per hypothesis class

How a single hypothesis is evaluated when it may be looked at more than once.

| Option | When it is admissible | Cost |
|---|---|---|
| A. Single look | Always | No interim monitoring. Weakest for long-horizon tests |
| B. Group-sequential boundary | Only where the joint null law is derived or calibrated, recorded with seed and code hash | Most powerful. Unavailable for path-dependent exits, overlapping windows and path-dependent stops |
| C. Anytime-valid test | Always, under optional stopping | Robust with no joint law needed. Loses power against a correct boundary |

**Recommendation: A as the default, with B allowed only where the joint law is established and recorded.** Most of this programme's designs have path-dependent exits or overlapping windows, so a boundary computed for them would rest on an assumption known to be false. Single look is the honest default and it costs power rather than validity.

**What it commits:** which designs the programme may run at all. Anything needing interim looks has to establish its joint null law first, and that is work before the test rather than after.

---

## What approval does not do

Adopting the specification does not repair any historical verdict, does not validate any existing candidate, does not lift the reservation on 2016-2025, and does not authorise a backtest, a new cell, optimisation or trading. It governs hypotheses that do not yet exist.

No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.
