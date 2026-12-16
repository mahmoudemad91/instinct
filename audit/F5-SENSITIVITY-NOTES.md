# F5 censoring sensitivity, spec F4-SPEC-v2.md 8A.3 to 8A.5 applied unchanged

Table: out/F5_SENSITIVITY.csv, 540 cells, sha256 4d0331b3f0ccfcfc5d13fb524115567d57af850a9574ff25e64768487211b412.
Same method as F4's, so the two families are measured the same way: primary statistics from the booked
trades, sensitivity with each censored trade closed at c[N-1] with reason censored_close_at_last_bar and
the same 1.06 basis point cost. Implementation A only; the gate established A equals B in all 540 cells.
Plain one-sample t, not cluster-aware (criterion 3.1).

## What changed

227 cells have at least one censored entry, 227 in total. Largest shift in a cell mean net R: 0.001989.
Largest shift in a cell t: 0.039124. Largest censored share: 0.1348 percent. Cells whose t crossed 3.052
or 4.899: none. Cells whose mean changed sign: one.

The sign change: USDJPY, mode L, arm X1, theta 3.0, a 1.5, b 2.0. 1,261 booked entries and 1 censored.
Mean net R -0.000246 primary against +0.000210 sensitivity, a shift of 0.000456. t moves from -0.00746 to
+0.00638. It is a cell sitting on zero to within a quarter of a thousandth of an R, and one trade of 1,262
moves it across. It is material under scenario A and it changes no decision, because a cell at t = 0.007
is not near any registration boundary.

## Named scenarios

A, primary classification (1.00 percent, 0.001 R): 66 cells material.
B (0.25 percent, 0.005 R): 0 cells material.
C (0.10 percent, 0.001 R): 124 cells material.
Cells moving between scenarios: 66 between A and B, 58 between A and C, 124 between B and C.
B classifies nothing again, for the same reason as in F4: its share test is tighter but its mean test is
looser, so on these numbers neither test binds.

## What this does to the F5 decision

Nothing. No cell reaches either nominal t boundary in either run. The best cell in the family is USDJPY
mode S X1 theta 5.0 a 1.5 b 3.0 at t 1.7251 primary and 1.7530 sensitivity. The family median cell t is
-0.6962 primary and -0.6939 sensitivity; the median cell mean net R is -0.021391 and -0.021322. F5 is
dropped on its own numbers before and after the correction.

## What cannot be reported yet

Rank among the seven families, for the same reason as in F4: the gate files carry no R values, so a
rebuilt-family ranking needs the per-cell statistics pass over all seven, which has not been run, and the
pre-rebuild grid files must not be mixed into it.

## Boundary A-79: censored entries are outside every digest (recorded, not fixed)

The digest covers the booked book. Censored entries never enter a book, so nothing in this tree certifies them:
no test here would notice if a censored entry changed. The F4 and F5 sensitivity reads take `stop_px` and
`tgt_px` out of that separate, uncertified population. Any sensitivity number quoted from it inherits that
status: it is a bound over a population the checker does not cover, and must be read that way.
