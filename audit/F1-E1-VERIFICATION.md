# F1 entry reading: clause-by-clause verification against the pre-registration

The rule is CLEAN_SWEEP_PREREG.md section 12, the amendment made after the first E1 pass failed step 3,
which supersedes the shorter definition in section 6. Each clause below names the line that implements it
in each implementation, and a case that would come out differently if the clause were implemented another
way. The cases are run, not asserted: f1_e1_verify.py prints each one and its result.

## Clause 1, the asymmetric tie rule

Text: "A pivot low at bar p requires p-2 and p+2 to exist, l[p] equal to the minimum of the five bars
p-2..p+2, l[p] STRICTLY below both bars p-2 and p-1, and l[p] AT OR BELOW both bars p+1 and p+2. The
asymmetric tie rule is deliberate: it stops a flat bottom registering as two pivots."

Implementation A: f1_a_v2.py line 20, `l[i]==min(l[i-2:i+3]) and l[i]<min(l[i-2:i]) and l[i]<=min(l[i+1:i+3])`.
Implementation B: f1_b_v2.py line 56, `l[p]==min(seg_l) and l[p]<min(l[p-2:p]) and l[p]<=min(l[p+1:p+3])`.

Falsifying case: a flat double bottom, lows at bars 3 and 4 both 8.0 with the rest at 9.0. Under the rule
the left bar registers and the right does not, so the level 8.0 comes into force at bar 5. A symmetric
strict rule would register neither and the level would never come into force; a symmetric non-strict rule
would register both and the level would come into force at bar 4. Result: level first in force at bar 5,
which is the rule's answer and neither of the alternatives.

## Clause 2, usability from p+2

Text: "A pivot is usable from bar p+2 onward."

Implementation A: f1_a_v2.py lines 22-23, `j=i+2; if j<n: lastlo[j]=lo`, with the forward fill at line 26.
Implementation B: f1_b_v2.py line 53, `for p in range(t-2,1,-1)`, which cannot see a pivot newer than t-2.

Falsifying case: a single pivot low at bar 3, then a signal at bar 4. Under the rule the pivot is not yet
usable at bar 4 and there is no earlier pivot, so no level is in force. A rule that allowed use at p+1
would have 8.0 in force at bar 4. Result: level at bar 4 is NaN and at bar 5 is 8.0.

## Clause 3, the most recent usable pivot regardless of price distance

Text: "The level in force at bar t is the most recent usable pivot of the required kind, regardless of
price distance. E1 requires |l(t) - pivot low| <= theta x ATR for a long."

Implementation A: the forward fill at f1_a_v2.py lines 24-27, which carries the last pivot forward, and
the distance test at lines 51-59.
Implementation B: the backward walk at f1_b_v2.py line 53 with `break` at line 58, which stops at the
first (most recent) pivot found, plus the same distance test.

Falsifying case: pivots at bar 3 with low 8.0 and at bar 7 with low 8.5, and a price at bar 9 near 8.0. A
rule that chose the closest pivot in price would use 8.0; the rule as written uses 8.5, the more recent,
and a signal at 8.0 would then fail the theta x ATR distance test. Result: level at bar 9 is 8.5.

## Overall

All three clauses PASS against implementation A's exposed pivot function, each with a case that
distinguishes the rule from its plausible alternatives. Implementation B's pivot logic is inline inside
run() rather than exposed, so the same cases cannot be driven through it directly; what tests it is the
end-to-end gate, where the two implementations agree exactly on all 540 cells at 1e-9. That is a weaker
check than the three cases above and is recorded as such rather than presented as equivalent.

## The wiring, and the proof it took effect

The stage 3 runner called both implementations without the strict argument, so every cell ran the default
E2 loose whatever its label. run_f1_v2.py passes it and records `reading_executed` per cell beside the
label the grid requested. Of the 540 rows, 270 executed E1_strict and 270 executed E2_loose. For every
one of the 270 configurations that appears under both labels, the two readings produce a different trade
count: 270 of 270 differ, none identical. That is the evidence that the flag reached the implementation
and changed behaviour, rather than being recorded as passed and ignored.
