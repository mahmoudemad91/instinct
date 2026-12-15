# The 4.30 bar: family-wise calibration audit

**Documentary only.** No market data loaded, no holdout inspected, no coefficient estimated, no backtest run,
no change to the frozen specification, no new strategy or parameter search. Sources: the dated decision
record (7 to 9 December 2026), `trial_ledger.csv` (763 rows at the time of the audit), `METHOD_NOTES.md`, and the audit documents on
disk. Nothing here touches the cross-market holdout.

---

## Verdict

**Invalid calibration.** At the documented trial count the applicable one-sided threshold is **4.3283** and
4.30 is the correct threshold for a family of **5,854** trials. The documented count passed 5,854 on
9 December at 00:05, when it stood at 6,214.

**The exact calculation applicable when 4.30 was frozen.** First two-decimal statement, 8 December 2026
04:32:59: *"Bar for one cell after the whole project: M about 5,700 before me, 5,771 after, |t| 4.30 at
5%."* That is 0.05 / 5,771 = 8.664e-06, one-sided normal quantile **4.2968**, rounded to 4.30. One minute
later at 04:33:19: *"86 cells computed in total now, M 5,786, bar |t| 4.30"*: 4.2974. Both correct. At the
count of 5,804 reported the same day: 4.2983, still correct. At 6,214: 4.3132. At 6,654: **4.3283**.

**What this verdict does not say.**
- It does not say the method is wrong. The calculation is the programme's own, five percent one-sided, and
  it reproduces to four decimals at every count the record carries.
- It does not say a decision changed hands on it. Two rows in the 763-row ledger examined here mention a t inside the
  4.30 to 4.3283 band, and neither is a promotion: T510, at t -4.33 on its training half with net -0.1006R,
  dead at the first gate; and T567, whose note quotes the harness's cable overnight long at gross t 4.30 with
  net t 1.16 on the same figure, and says that figure is a different window from the one it tested and does
  not appear in its own top cells. No row was promoted on a positive t in the band. The gap has not been
  exercised. That is luck, not calibration.
- It does not propose a replacement number. Whether the bar becomes 4.33, becomes the formula, or stays at
  4.30 by explicit decision is his, and I have not amended the specification.

**Why not the other two categories.** *Resolved* is unavailable: the number does not survive the count it was
applied to. *Not resolved* would also be available, because the applicable count today cannot be established
from any record I hold, but it is the weaker of the two true statements: the third category holds on the
documented counts alone, and it holds for any count above 5,854, so it does not depend on closing the gap.
The shortfall at the last documented count is 0.0283 t-units and the true shortfall is larger, not smaller.

---

## 1. What count was in use when 4.30 was established, and was it complete

The count was **5,771**, described as *"M about 5,700 before me, 5,771 after"*. It was a hand-carried
running total and the record does not let it be checked. Three reasons, all documentary:

- **The count began as a documented floor.** 7 December 02:02:48: *"a cumulative log of 407 cells (plus a
  floor estimate of 300 for rounds 1-11)"*. 7 December 02:02:33: *"Honest M is 407 plus the real pre-round-12
  count, likely north of 500."* So the register's own history begins with an admitted undercount.
- **The count jumped about 4,500 cells in a day, from a source that is not on disk.** The last count reported
  on 7 December is ~1,231 with the bar at |t| 3.94. The next count in the record, on 8 December 04:32, is
  ~5,700. The only explanation in the record is the phrase "before me": the figure was inherited from a
  predecessor's register. No document itemises those 4,500 cells, and no such register exists in the files.
  I searched for it: the only cell table on disk is the audit's own (`audit_9dec_cells.csv`, 278 rows), which
  is not a programme register.
- **The count was not single-valued at one point.** 7 December 03:20:11 reports "M about 950"; 03:22:49, two
  minutes later, reports "M is now about 660, the corrected bar is |t| 3.60".

So: the count used was 5,771, it was the programme's own best figure at that moment, and **whether it was the
complete applicable family cannot be verified from any record I hold.**

---

## 2. What the family is made of

**The count is cells, not ledger rows, and the two are different quantities.** 8 December 23:55:45: *"The
ledger is at T482, not row 13. `trial_ledger.csv` has 482 data rows, T001 through T482... the trial count is
the only thing that corrects every t in the programme."* At that hour the ledger held 482 rows and the trial
count stood above 5,800. A cell is one parameterisation inside a family (one instrument, one lookback, one
exit); a ledger row is a trial or a family verdict.

The inclusion rule as stated is result-blind. 7 December 03:16:24: *"report the M honestly as you add
cells."* No document conditions inclusion on how a cell performed, and no document excludes any class of test
from the count.

---

## 3. Chronology of the counts and the bar

Every bar statement in the record, against the count it was stated at, with what the programme's own
calculation gives at that count. The test is one-sided in the predicted direction, as his own correction of
9 December requires: a negative t fails regardless of magnitude, so the rule is t >= bar, not |t| >= bar.

| when (EET) | count | bar as stated | calculation at that count | fits |
|---|---|---|---|---|
| 7 Dec 02:02:33 | 407 (+ a 300-cell floor) | 3.47 "to be credible at 5%" | 5%: 3.667, 10%: 3.485 | **10%**, labelled 5% |
| 7 Dec 02:27:15 | 567 | 3.56 | 5%: 3.751, 10%: 3.573 | 10% |
| 7 Dec 03:16:24 | "about 800 and rising" | 3.65 | 5%: 3.836, 10%: 3.662 | 10% |
| 7 Dec 03:20:11 | "about 950" | 3.7 | 5%: 3.878, 10%: 3.706 | 10% |
| 7 Dec 03:22:49 | "about 660" (down from 950) | 3.60, "corrected" | 5%: 3.789, 10%: 3.613 | 10% |
| 7 Dec 09:30:27 | "~1,025" | 3.9 | 5%: 3.897, 10%: 3.725 | **5%** |
| 7 Dec, later | "~1,077" | 3.91 "at 5%" | 5%: 3.913 | 5% |
| 7 Dec, later | "~1,231" | 3.94 | 5%: 3.944 | 5% |
| **8 Dec 04:32:59** | **5,771** | **4.30 at 5%** | **4.2968** | 5% |
| 8 Dec 04:33:19 | 5,786 | 4.30 | 4.2974 | 5% |
| 8 Dec, later | 5,804 | 4.30 | 4.2983 | 5% |
| 9 Dec 00:05:04 | 6,214 | "stays about 4.3" | **4.3132** | one decimal only |
| 9 Dec 19:54 | "about 6,654" | 4.3 | **4.3283** | one decimal only |

**Why each count moved.**
- 407 to 567 to ~1,025 on 7 December: successive rounds of new cells (160 cells, 36 cells, 152 cells, 19
  crosses, and the 36-cell correction are each named in the reports), plus the 300-cell floor being replaced
  as better figures appeared.
- ~1,025 to ~1,077 to ~1,231 on 7 December: 52 cells added across six families (compression 12, intraday
  reversion 4, the fix 4, triangulars 6, swing 9, seasonality 17), then the next round. Stated in the record
  as exactly that arithmetic: *"M goes from ~1,025 to ~1,077, so the bar is |t| 3.91 at 5%."*
- ~1,231 to ~5,700 between 7 and 8 December: inherited from a predecessor's register ("before me"). Not
  itemised anywhere.
- 5,771 to 5,786 to 5,804 on 8 December: the published-systems tranches (86 cells, then 18 more).
- 5,804 to 6,214 by 9 December 00:05: the overnight grid work, with T483 to T496 appended and the count
  restated in the same message.
- 6,214 to 6,654 by 9 December evening: the opening-range grid (126 cells), its 333-cell extension, and the
  day's other families.

**The level moved, and the record never says so.** Every statement up to 7 December 03:22 fits a **10
percent** one-sided family-wise level to within 0.02; every statement from 09:30 onward fits **5 percent**.
No document records a decision to tighten the level. Two readings are consistent with the early numbers: a
10 percent level, or a 5 percent level applied to a deflated effective unit count (3.47 at 5 percent
corresponds to about 192 effective units against the 407 stated). Neither is documented, and I do not pick
between them. What is established is that the 4.30 figure and everything after it sits on the 5 percent
level, which is the level in force when the bar was stated.

---

## 4. Do tests added after 4.30 was established belong to the same family

**Yes, on the documents, not by assumption.** Three independent pieces of evidence:

1. **The bar's own definition is whole-project.** 8 December 04:32:59: *"Bar for one cell after the whole
   project."* A family defined as the whole project cannot exclude tests run later within it.
2. **Every later report restates the bar against the updated count**, which is only meaningful if the count
   is cumulative. 9 December 00:05:04: *"trial count M now 6,214 and the single-cell bar stays about |t|
   4.3."* 9 December 19:54: *"against the programme's M of about 6,654 it needs 4.3."*
3. **The programme applies it to new work, not only to old work.** T543 was run on 9 December with its own
   pre-stated 126-cell family bar of 3.3, and the verdict then tests the same cell against the programme bar
   as well: *"the bar was pre-stated: best-of-126 needs 3.3 one-sided, against the programme's M of about
   6,654 it needs 4.3."* A test run that day is held to the programme count. That settles it.

I found no document arguing the opposite and no document excluding any class of test from the count.

---

## 5. Does 4.30 remain defensible at 6,654

**No, not as a two-decimal threshold.** 0.05 / 6,654 gives 4.3283. A threshold of 4.300 is the correct
threshold for a family of 5,854; the documented count exceeds that by 800 tests.

Stated without overstating it:
- A cell at t 4.31 or 4.32 passes 4.30 and fails the correct bar. The band is 0.0283 wide.
- The last documented count is 6,654. Many more cells have been run since (the 333-cell extension, the
  intraday reversion sweep, the mtf, bracket, vwap and other pre-registered families, everything through
  T763). No record states the count after 6,654, so the correct bar today is **at least** 4.3283 and of
  unknown size above it.
- **4.30 remains defensible as the one-decimal shorthand "about 4.3"**, which is what the last two
  statements in the record actually say and which is a correct rounding of 4.3283. The defect is that the
  two-decimal form 4.30 was never updated once the count passed 5,854, and that the two forms are quoted
  interchangeably in the same conversation.

This is exactly the point he flagged and it is not a technicality: a threshold that becomes more stringent as
the count grows preserves the family-wise rate only if the number in force is recomputed at the count in
force. Here the number in force stayed at 4.30 while the count went to 6,654 and beyond.

---

## 6. Was the growth of the count outcome-dependent

Three mechanisms are distinguishable in the record. Two are present. The third, an inclusion rule keyed to
results, is absent. What remains is that the timing of the testing is outcome-dependent, and that is stated
at the end of this section.

- **More tests conducted.** Documented repeatedly: "152 new cells", "86 cells computed in total now", the
  tranches, the grids. Volume, not results.
- **Bookkeeping correction.** The 300-cell aggregate for rounds 1-11 was recorded as *"a floor, not a
  count"* and later revised upward; the 36-cell round was reported as a "corrected" count and a "corrected
  bar". The count catching up with tests already run, not a rule keyed to an outcome.
- **The inclusion rule is result-blind.** 7 December 03:16:24: *"report the M honestly as you add cells."*
  Nothing conditions inclusion on how a cell performed. I found no case of a test being excluded from the
  count after it was run, and no case of a family being dropped from the count because it failed.
- **What is outcome-dependent, stated plainly:** the decision to keep testing followed failures. Each new
  family was run after the previous one failed to clear the bar, so the final size of the family is a
  function of how long the programme kept going, which is a function of results. That is ordinary
  optional-stopping. It does not make the count dishonest and it does not make the method wrong. It does mean
  a bar written at an early count cannot be carried forward: the family that eventually exists is larger than
  the one that existed when the number was written. The influence runs in the safe direction only if the bar
  is recomputed at the count actually reached, which is what the programme did everywhere except in the
  two-decimal number itself.

---

## 7. The decision required before the holdout can be touched

The original threshold cannot be defended as written, so the following is his decision and not mine. Three
options, with what each requires and what it costs. I have not chosen between them and have not amended the
frozen specification.

| option | what it requires | what it costs |
|---|---|---|
| restate the bar at the current count | a recomputed count, from an auditable register, recorded before the holdout is touched | needs the register that does not exist today; the bar will be above 4.3283 |
| keep 4.30 by explicit decision | a recorded decision that the threshold is 4.30 and that it under-corrects by at least 0.0283 at the last documented count | a stated family-wise rate slightly above 5 percent, on the record |
| adopt the formula as the rule | the bar computed from the count and stated at every verdict, with the count quoted beside it | removes the stale-number failure permanently; needs the count to be trustworthy, which returns to the register |

**Common prerequisite for all three: an auditable cell register.** The count is the only thing that corrects
every t in the programme, and it is currently a hand-carried figure that began as a documented floor and
once rose by about 4,500 cells from a predecessor's register that is not on disk. Until the count is
reproducible, no bar computed from it can be certified, whichever option he takes.

The holdout stays untouched until the threshold and the count it is computed on are both recorded.

---

## 8. O10 and C22, and authorisation

**O10 cannot close on this item.** Its condition was that the provenance of the 4.3 threshold be established
independently of 2016-2025 outcomes. The provenance is established and is outcome-free: the method is the
programme's multiplicity calculation, the inputs are a count of tests and a stated level, and the growth is
volume plus bookkeeping plus optional stopping, not results. The calibration is not established. The honest
state is: **method resolved, calibration invalid, one item open.** C22 carries the same item and is in the
same state.

Friday and phi = 0.10 are resolved as previously reported and are not reopened here.

**Whether the experiment may run is a separate question and his alone.** Nothing in this audit authorises or
blocks execution. It does not touch the frozen specification, and it does not change the holdout's status,
which remains certified unused within the chain and not certified unused before it.

---

## 9. The documentary evidence, in one place

| when (EET) | source | what it establishes |
|---|---|---|
| 7 Dec 02:02:33 | decision record | register starts at 407 cells plus a 300-cell floor; "at M=407 a cell needs \|t\| = 3.47 to be credible at 5%", which is a 10% number |
| 7 Dec 02:27:15 | decision record | M 567, bar 3.56 |
| 7 Dec 03:16:24 | decision record | "Bar is \|t\| 3.65 at M about 800 and rising"; the inclusion rule: "report the M honestly as you add cells" |
| 7 Dec 03:20:11 and 03:22:49 | decision record | M ~950 then "about 660" two minutes apart: the register was not single-valued |
| 7 Dec 09:30:27 | decision record | M ~1,025, bar 3.9, which is the 5% calculation |
| 7 Dec | decision record | "M goes from ~1,025 to ~1,077, so the bar is \|t\| 3.91 at 5%"; then M ~1,231, bar 3.94 |
| **8 Dec 04:32:59** | decision record | **4.30 first stated: "M about 5,700 before me, 5,771 after, \|t\| 4.30 at 5%"** |
| 8 Dec 04:33:19 | decision record | "86 cells computed in total now, M 5,786, bar \|t\| 4.30" |
| 8 Dec | decision record | "104 cells, M 5,804, bar \|t\| 4.30" |
| 8 Dec 23:55:45 | decision record | the ledger holds 482 rows while the trial count is above 5,800: a cell is not a ledger row |
| 9 Dec 00:05:04 | decision record | "trial count M now 6,214 and the single-cell bar stays about \|t\| 4.3" |
| 9 Dec 19:54 | decision record | programme M "about 6,654", bar 4.3, applied to a 126-cell family run that day |
| 9 Dec | `trial_ledger.csv` T426 | max-\|t\| bootstrap 4.31 on an 18-cell family: a second construction landing in the same place |
| 9 Dec | `prereg_*.md`, `METHOD_NOTES.md` | every pre-registration references "the bar" without a number; the number lived only in the decision record until it was written into METHOD_NOTES on 9 December |
| 9 Dec | `prereg_audit_9dec-27f0b0d2.md`, line 5 | "The 4.3 bar is unchanged in everything that follows": an inheritance, not a freezing act |

**There is no act of freezing anywhere in the record.** The nearest thing is the audit's statement that it
did not change the bar. The bar was restated at each count, to one and two decimals inconsistently, and that
inconsistency is the whole defect.

---

## 10. What the record does not settle

| open point | why it is open | what would settle it |
|---|---|---|
| the applicable count today | no register on disk; the count is hand-carried, began as a floor, and once jumped by ~4,500 from an absent register | the cell log the 7 December report refers to, or a recomputation from cell-level records |
| whether 5,771 was complete on 8 December | no register; described as "about 5,700 before me" | the same log, or the predecessor agent's count |
| the ~4,500 cells between 7 and 8 December | not itemised in any document | the predecessor's register |
| when and why the level moved from 10 to 5 percent | no decision recorded; inferred from arithmetic | the message or note in which the 5 percent level was adopted |

None of these four gaps changes the verdict. The verdict needs only that the documented count exceeded
5,854, and the record states 6,214 and 6,654.
