# Provenance of the 4.3 bar, the Friday treatment and phi = 0.10

**Scope.** Where each of the three parameters came from, from the decision record, independently of any
2016-2025 outcome. No holdout data was loaded, no coefficient estimated, nothing run. Where the record I
hold does not settle a question, it says so and names what would.

**Summary.**

| parameter | status | informed by a 2016-2025 outcome? |
|---|---|---|
| 4.3 evidence bar | derived by calculation, reproducible from the trial count | no. It is a monotone function of how many tests were run, not of what any of them returned |
| Friday treatment | decided on a stated principle before any data was loaded; the frozen rule **includes** Fridays with a weekend exit | no. The exclusion was explicitly rejected for that reason |
| phi = 0.10 | an assumption in the audit's power arithmetic, paired with 0.05, with the audit's own central case at 0.3 | not from a holdout outcome; the smaller value is the one favourable to the design, so it cannot have been chosen to flatter a result. Whether the design document fixed it as a registered value is **not established by any record I hold** |

---

## 1. The 4.3 bar

**Earliest record.** 8 December 2026, 04:32:59, the first tranche report on the published-systems sweep:
*"Bar for one cell after the whole project: M about 5,700 before me, 5,771 after, |t| 4.30 at 5%."*

**Then, as the trial count grew.** 9 December 00:05:04: *"trial count M now 6,214 and the single-cell bar
stays about |t| 4.3."* Ledger T543, 9 December: *"against the programme's M 6,654 the bar is 4.3."*

**The calculation, and it reproduces.** The bar is the one-sided normal quantile at a family-wise 5
percent across M trials: `bar(M) = Phi^-1(1 - 0.05/M)`.

| M | 0.05/M | one-sided z | quoted |
|---|---|---|---|
| 5,771 | 8.664e-06 | **4.2968** | 4.30 |
| 6,214 | 8.046e-06 | **4.3132** | "about 4.3" |
| 6,654 | 7.514e-06 | **4.3283** | 4.3 |

Two-sided would give 4.45 at M = 5,771, which is not the number in the record, so the one-sided form is
what was used, and it is the same one-sided-in-the-predicted-direction rule written into METHOD_NOTES on
9 December.

**Corroboration from a different construction.** T426 (S42, candidate 1) recorded a max-|t| bootstrap of
**4.31** over 2,000 year-resamples for an 18-cell family. A bootstrap null and a Bonferroni count are
different objects and they land in the same place, which is why the bar has been stable through the night
as M moved by a thousand.

**Inputs.** M, the running count of cells tested in the programme, and the 5 percent family-wise level.
Neither is a performance outcome.

**Was any 2016-2025 outcome involved?** No, in the sense that matters, and the reason is structural: the
bar is a strictly decreasing function of M alone. To move it from 4.3 to 4.0 you would need M of about
1,150, which would mean pretending some 5,500 tests were never run. A bar that responds only to the count
of tests cannot be fitted to the sign or size of any of them. What M does include is tests that were
scored on 2016-2025 data, so the count reflects how much testing happened there; that is a fact about
volume, not about results.

**What the cross-market design did with it.** It inherited the programme bar unchanged rather than
deriving its own. The audit states it at line 5: *"The 4.3 bar is unchanged in everything that follows."*
That inheritance is the right provenance: a design-specific bar would have been a new choice, and it would
have needed its own justification.

**Record gap.** METHOD_NOTES carries the bar as a standing number and, since this afternoon, as a rule
about one-sidedness, but it has never carried the formula. That is now recorded in METHOD_NOTES, sourced
to the transcript above.

---

## 2. The Friday treatment

**What the record shows, and it is the opposite of an exclusion.**

The question was put to the audit on 9 December 21:02:39, by the owner himself: *"Explain whether Friday
observations should: be excluded from the primary sample; be retained with a separately defined weekend
holding period; be treated using another definition."*

The audit's answer, section 5, is inclusion:

> **Friday events**: a 24-hour hold from Friday 17:00 New York exits Saturday 17:00, when the market is
> closed. The proposal does not address this. Rule: Friday events are **included**, and the exit is the
> first quote after the 24-hour mark (Sunday 17:00 New York, the weekly open). Excluding them would be a
> filter chosen for a reason that could later look result-driven. The ex-Friday subsample is reported as a
> secondary statistic with no promotion power.

Three things follow. The frozen rule contains **no Friday exclusion**. The reason for rejecting exclusion
is stated and it is not a result: exclusion would be a filter that could later be explained by its own
outcome. And the flaw register tags the original proposal as having left Friday **unaddressed** (F15, [S]),
not as having excluded it.

**Was any 2016-2025 outcome involved?** No. The decision was made in the same document that recorded the
proposal's silence on the question, before any price data was loaded, and the audit's stated ground for
inclusion is the one that makes the answer outcome-proof.

**What is not established.** Whether the proposal (`next_direction_9dec.md`, Part 4) had excluded Fridays
before that exchange, and whether any document in main's hands still carries an exclusion. I do not hold
the design documents; main does. If one of them still excludes Fridays, that is a discrepancy between the
frozen design and its own audit, and it is a defect to correct rather than a provenance question to
answer.

---

## 3. phi = 0.10

**Earliest record I hold.** The audit's section 3.7 table, which computes the effective independent units
of the full-sample slope design:

| Signed leg correlation rho | phi = 0.05 | phi = 0.10 | Required ratio | Basis points per 1 sd at a 60bp sd |
|---|---|---|---|---|
| 0.1 | 6,999 | 6,329 | 0.051 to 0.054 | 3.1 to 3.2 |
| 0.3 | 4,789 | 4,330 | 0.062 to 0.065 | 3.7 to 3.9 |
| 0.5 | 3,639 | 3,291 | 0.071 to 0.075 | 4.3 to 4.5 |

**The calculation, and it reproduces.** phi enters through the AR(1) variance inflation, so effective
units = base × (1 - phi)/(1 + phi). At rho 0.3 the two columns are 4,789 and 4,330: the ratio is 1.1059,
and (0.95/1.05)/(0.90/1.10) = 1.1059 exactly. Solving back, the base at phi = 0 is 5,293 units from 10,056
rows. The required ratio then follows as 4.3 divided by the square root of the effective count.

**Direction of the assumption.** A *smaller* phi means less variance inflation, a larger effective count
and a **smaller** required edge. So phi = 0.10 is the end of the range that is most generous to the design,
and phi = 0.3 is the audit's own description of the middle of the plausible range (section 3.3). The
audit's conclusion holds at both ends: the thresholded event design cannot reach the bar at any of them,
and the slope design needs 3.1 to 4.5 basis points per standard deviation, which it calls plausible.

**Was any 2016-2025 outcome involved?** Not in the direction that would matter. A parameter chosen to
flatter a result would have been pushed the other way, towards the larger phi that raises the requirement;
0.10 makes the design's hurdle easier and the auditor's conclusion harder to reach. That is an argument
from the sign of the effect, not a document, and it is labelled as such. What the record positively shows
is that phi was an assumption in a two-point sensitivity pair written in a document that loaded no data.

**What is not established, and this is the one open item.** Whether the design document fixed phi = 0.10
as its registered assumption, as opposed to the audit's table merely exploring it. The record I hold shows
the audit's table and the owner's own question about the ((1+phi)/(1-phi)) adjustment at 21:23:08, which
establishes that the design used the adjustment but not which value it registered.

**What would settle it.** The text of `next_direction_9dec.md` Part 4 and of the frozen design as
circulated (revision one, and revision two which supersedes it). Main holds all three. The specific thing
to look for is the sentence that names phi: whether it is stated as an assumption with a range, or fixed at
0.10 with a stated basis, and whether the basis is anything other than a priori.

---

## 4. What this does not do

It does not certify the holdout as previously unused. Two of the three parameters are clean on the record
and the third is an assumption whose registered value I cannot see. The correct status remains the one the
audit wrote: **certified unused within this chain, not certified unused before it.** The distinction is the
same as the `prior_R` cut, and so is the consequence: a fail would be clean evidence, a pass would not be.

It also does not change any part of the frozen design. No threshold, no parameter and no rule is proposed
for alteration here.
