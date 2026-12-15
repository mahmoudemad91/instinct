# Preregistration: the frozen ORB rule across the universe

Written before any instrument is computed on. Nothing below is chosen after seeing a result.

## The object

One rule, unchanged, on every instrument in the store. 90-minute opening range measured from 08:00 London, entry on
the first minute that trades outside that range in the 08:00-16:00 session, stop at the opposite side of the opening
range, exit at the session close, R denominated by the opening-range width. No parameter is re-chosen per
instrument, no filter is added, no instrument is dropped after the fact.

## Declarations

**Design decade: 2005-2015.** Verdict window: **2016-2025.** The rule was built and its parameters fixed inside the
design decade. 2016-2025 is the only evidence that counts for this test. Nothing from the verdict window is used to
select an instrument, a parameter, or a filter.

**Pass criterion per instrument, the same terms as the five cells:** out-of-window mean gross R above zero with
t > 3, and net of the frozen cost model positive. An instrument that clears gross but not net is recorded as
cost-dominated, not as a pass and not as a fail of the rule.

**Count gate.** The number of instruments is fixed by the store, not chosen: 38 instruments (FX, metals, energy,
index CFDs). The nominal count is not the count of independent tests, so the gate is set on the effective number
N_eff, computed and written into this file before any instrument is run, by three declared methods: (1)
N/(1+(N-1)r) on the mean off-diagonal daily-return correlation over 2005-2015, (2) the participation ratio of the
correlation eigenvalues, (3) the number of eigenvalues above one. Method 1 is the gate; 2 and 3 are reported beside
it. If the three disagree by more than a factor of two the gate uses the largest of them, which is the
conservative choice.

**False-pass allowance at t > 3**, two-sided p = 0.0027: expected false passes = N_eff x 0.0027, and the pass bar is
the 95th percentile of a binomial(N_eff, 0.0027) computed with N_eff as declared above. The observed count is
reported against that number, and the identity of the passing instruments is reported beside it without ranking
them by attractiveness.

**Degenerate baseline, per instrument, applied before the run.** WHAT THE BASELINE IS COMPUTED FROM, stated
explicitly because the earlier five-cell work used the word for the rule itself with its structural stop: here the
baseline is a **drift and random-entry reference computed independently of the rule's own outcome**. For each
instrument it is the same geometry with the entry day randomised (random day, the rule's direction, the rule's
clock, exit at the close), replicated, and it is a property of the instrument's tape under a neutral day selection.
**The rule's own result on that instrument is not an input to the exclusion test, and no instrument is excluded
because of how the rule performed on it.** The exclusion runs off the randomised reference only, so it cannot
delete an instrument the rule works on. An
instrument is excluded loudly, before the run and before any result is looked at, if any of:
(a) it has fewer than 500 rule trades in the design decade, so recurrence fails the floor;
(b) the baseline's standard error over the design decade exceeds 0.05R, the size of the effect the five cells
showed, so the instrument cannot resolve an effect of that size;
(c) the baseline mean exceeds 0.05R in absolute value, so drift rather than the rule is what the test would measure.
Excluded instruments are listed with their reason and are counted as neither pass nor fail.

**Per-decade stability, per instrument.** Every instrument that clears the pooled verdict window is also reported
separately on 2005-2015 and 2016-2025. A rule that clears pooled while failing in one decade has averaged, not
transferred, and is recorded that way. Sign agreement across the two decades is a required field on every row.

**Recurrence, coverage, exclusions.** Fires per year and independent repetitions per decade on every instrument,
with anything under about a hundred per decade marked underpowered regardless of its numbers. Candidate
occurrences excluded (half sessions, holidays, missing bars, gaps jumping the entry or the stop) counted per
instrument with a reason breakdown.

**Second implementation.** The cell is built once from this specification and once again independently, and the two
are reconciled trade by trade before any figure is reported. An engine disagreement makes the result not ready,
not a footnote.

**This is one test per instrument, not a search.** No instrument is added, dropped or re-parameterised after the
count is seen.

**The near miss is settled here, before the count is seen.** One instrument clearing at t > 3 is the most likely
single outcome and it is neither a pass nor a null: it is recorded as **suggestive**, it triggers nothing, and
specifically it does not license widening the universe, adding instruments, dropping the ones that failed, or a
follow-up family aimed at the one that worked. Widening after a near miss is the selection this gate exists to
prevent.

**What comes to the parent before the count.** The exclusion list, with each excluded instrument's reason, and with
the rule's own figures withheld from that message so the exclusion cannot be read backwards into which instruments
passed.

## Status

The effective-count block below is filled in before the first instrument is run.

Filled in before the first instrument was run, from daily log returns over 2005-2015 on the 1,057 days common
to all 38 instruments (the intersection is set by the shortest history in the store):

mean off-diagonal correlation 0.1245
N_eff method 1 (N/(1+(N-1)r)): 6.8      method 2 (participation ratio): 6.3      method 3 (eigenvalues > 1): 9

The three agree within a factor of 1.4, so no conservative override is needed. **Gate used: N_eff = 9**, the
largest of the three, as the declared conservative choice.

Expected false passes at t > 3 (two-sided p = 0.0027) on 9 effective tests: 0.024.
Pass bar: binomial(9, 0.0027), P(X >= 1) = 0.024 and P(X >= 2) = 0.0003. **The family passes at two or more
instruments clearing t > 3 out of window.** One instrument clearing is recorded as suggestive and not as a pass of
the family, because one pass out of 38 correlated bets is what a 9-effective-test null allows about 2.4 percent of
the time.

Caveat to carry with the count: the nominal 38 is not 38 tests. If the store's instruments were treated as
independent the bar would be one pass in twenty; at N_eff 9 it is two. The effective count is the one used.

Instruments excluded as degenerate, with reasons: to be listed before the first cell is computed, by the three
criteria above. Not yet computed.
