# Derived-value audit

Scope: the runner and implementation sources of the seven strategy families, as supplied on
16 December 2026. One question per line: does the value that reaches the arithmetic come from
the specification's declaration, or from somewhere else.

No gate file, implementation or runner was changed. Nothing was run. No performance figure,
verdict, ranking or comparison between families appears in this document. Where a statistic is
mentioned at all it is the plain one-sample t that the programme uses, which is not
cluster-aware, and the programme's own record (criterion 3.1) already carries that as a failure.

## What was audited

Sixteen source files and one CSV, all read in full. SHA-256 of each as received:

| file | sha256 |
| --- | --- |
| run_grid.py | 74b483ff24b3a37f95f53a4e4a4e085fe53c345702be016c79bfcd50c8bbd0e1 |
| run_f1_v2.py | 84ebe3a76ad50567efd6e42a8a69965c35715f4dc3cc2722793a681d09d86b4c |
| run_f5.py | c7f41fa21368d90159b76821df3e658ea3b3efe1c0c01ea4481db665d7138c16 |
| run_f6.py | d0746d0382af5da48323c1d09434ef000f3c2c4a3feeaee24e3b6608da196a4c |
| run_f4_v3.py | eaed894319c4d3080e0640d7804f2d3450cf488ef4bf516a5bb71d1d93c98987 |
| run_family_v2.py | 7115be9b8b923e9e293dfe8da4dc4a76edcfa043f8727e3b595673b33ea2197b |
| percell_stats.py | b37d99dcb36bdc7071933c583e9dfeca4f8c5931a046ff81b21353d18b1d4ea6 |
| check_parameters.py | 0fd74c4e925e4cda97c1c756aaa3d205ed3a05ab45296f86d0e2d8bec566a7ed |
| f4_sensitivity.py | 1bcdb81a14a9390c5fe3863713579d757f56101b8ce3bd0af0f04752887ae0e3 |
| f5_sensitivity.py | c31fad25e5737436be0b319eeba8ac19de0f7ca81050a4ff10c084dadb5020a6 |
| f1_a_v2.py | 5f9bf077701f8ddb4403286c6980877a794b2807e59a3eca36a14aafd5c79461 |
| f1_b_v2.py | d59d246bb9ebb408a053f0aae5b2fb9006db2b3d66786adb4a0a982e8a8a0f66 |
| f2_a_v2.py | c83fd4e6c5a3ba49081af2c913b1f8336031f8a3f4575115bd060cf7e36f6a44 |
| f2_b_v2.py | 1f7773e25bfc1f7b42ce3c3be2fb2d7f9ba70486d7692e4bb157bc2da41492c3 |
| f4_a_v3.py | 3492c6a44eb1a54a5f3ffdd862b303696c2cf11b2d28a42a33a081fde864bc9d |
| f4_b_v3.py | 233eda9d5b8fc8e15cc00044913a6ed0d59b93a3f93ac50d8735832c8f737e17 |
| PERCELL_F1.csv | d69e459ceca9ed1fa8c5cc336d10bc677100084621a1e4cde5f7da9228ca4650 |

Method: the twelve defect forms and the clearance rules in DERIVED-VALUE-CHECKLIST.md. A line is
cleared only when the declared value is traced from its declaration through the argument to the
arithmetic, with both ends named. A clearance covers one hop, not a file. A clearance of a
mapping covers every grid column that varies.

Three limits, stated up front rather than buried.

1. The specification texts were not in the file set. Where a value's declaration is cited below
   it is cited from the docstrings and comments of the supplied files, which quote the
   pre-registration. A value I record as unbound may be correctly bound in a document I cannot
   see. The finding in that case is about the code: nothing in the code ties the value to a
   declaration.
2. The frozen originals and code-manifest.sha256 were not supplied, so the instrumented copies
   could not be diffed against the originals they claim to be copies of.
3. f3, f5, f6 and f7 implementations were not supplied. Every finding that depends on them is
   recorded as unverified rather than as cleared.

## What was cleared

Twenty-nine traces. Each names the declaration and the consuming line.

| # | Where | What was traced | Both ends |
| --- | --- | --- | --- |
| C-01 | run_grid.py:66 | the panel the ledger counts are computed on | same `tf` value passed to `run` at :58-62, read from the same panel file |
| C-02 | run_grid.py:73 | F2 level construction panel | `A._levels(pair,tf)`, same `tf` |
| C-03 | run_grid.py:77 | F2 ledger signal | `theta` and `mode` from the row, both reach `A.signal` |
| C-04 | run_grid.py:80 | F3 ledger events | `theta` and `mode` from the row |
| C-05 | run_grid.py:84-85 | F4 ledger blocks | `theta` from the row, reaches `A.blocks` |
| C-06 | run_grid.py:90 | F5 ledger sentinel `raw=-1` | documented sentinel, flows only into `recon_ok` at :92, never into a value |
| C-07 | run_grid.py:54 | resume key | includes `tf`, so a panel change invalidates the row. Contrast A-23 |
| C-08 | run_f1_v2.py:36-37 | the entry reading | `strict` passed to both implementations; consumed at f1_a_v2:51-58 and f1_b_v2:51-63 |
| C-09 | run_f1_v2.py:31 | `theta` | direct `float(r['theta'])`, raises if absent. Loud, unlike A-20 |
| C-10 | run_f5.py:29,33-34 | mode | `entry=r['mode']` reaches `mode=` in both calls |
| C-11 | run_f6.py:32 | `k`, `a`, `b` | read from named columns, no fallback |
| C-12 | run_family_v2.py:49-52 | per-arm routing | X1 gets `p1` as `a`, X2 gets `p1` as `cbuf`, and the choice is recorded in `exec_a`/`exec_c` at :68 |
| C-13 | run_family_v2.py:54-57 | F1 reading | `strict=(mode=='S')` with `mode` from the grid's `entry` column |
| C-14 | run_f4_v3.py:44-45 | mode and ledger | `mode=entry` from the row, ledger collected from A only for counting |
| C-15 | run_f4_v3.py:52 | reconciliation | `recon_ok` also requires `unlabelled==0`, stricter than the sibling runners |
| C-16 | f4_sensitivity.py:48 | `b` | from the gate file's `p2` column, which carries `b` |
| C-17 | percell_stats.py:13-20 | the t statistic itself | plain one-sample t, `n-1` variance, `t=0` when `sd==0`. Arithmetic cleared. Not cluster-aware, as recorded |
| C-18 | f1_a_v2.py:78-79 | `a` on X1 | `stop=entry-a*A`, `a` reaches the arithmetic |
| C-19 | f1_b_v2.py:74 | `a` on X1 | `risk=a*atr[t]` |
| C-20 | f2_a_v2.py:81 | `a` on X1 | `risk=a*A` |
| C-21 | f2_b_v2.py:84 | `a` on X1 | `risk=a*A` |
| C-22 | f4_a_v3.py:91 | `a` on X1 | `risk=a*A` |
| C-23 | f4_b_v3.py:109 | `a` on X1 | `risk=a*A` |
| C-24 | f1_a_v2.py:76, f1_b_v2.py:70, f2_a_v2.py:77, f2_b_v2.py:82, f4_a_v3.py:88, f4_b_v3.py:106 | `cbuf` on X2 | `cbuf` reaches the stop price in all six |
| C-25 | f1_a_v2.py:36,55,57; f1_b_v2.py:27,58,62; f2_a_v2.py:44; f2_b_v2.py:53; f4_a_v3.py:31; f4_b_v3.py:30 | `theta` | reaches the threshold or the band in every implementation |
| C-26 | f1_a_v2.py:77-79; f1_b_v2.py:72,74; f2_a_v2.py:79,81; f2_b_v2.py:82,84; f4_a_v3.py:89,91; f4_b_v3.py:107,109 | `b` | reaches the target price in every implementation |
| C-27 | f2_a_v2.py:49,58,73; f2_b_v2.py:64,67,73 | `mode` | read on both branches of the signal and in the exit arm choice |
| C-28 | f4_a_v3.py:76,80; f4_b_v3.py:49,52 | `mode` | read in the trigger test, both implementations |
| C-29 | every `run` signature | `cost_bp` | read at the cost line (f1_a:96, f1_b:90, f2_a:97, f2_b:100, f4_a:111, f4_b:117). Its binding is A-34 |

## What was found

Thirty-four findings. Each names the form from the checklist, the line, what is declared, where
the value actually comes from, and whether the declared factor still varied in the executed
result. "Unguarded" means the value agrees with the declaration today and nothing ties the two
together, so the next edit can break it silently.

### The three already known

**A-01. run_grid.py:51. Forms D2, D1, D7.**
`tf = q.tf or ('4h' if entry=='L' else '30min')`. The pre-registration declares one panel for the
family; the code derives it from the entry label and falls back to a literal. The panel that ran
depended on a column that has nothing to do with the panel. Effect: F1's S half ran on M30 while
its L half ran on H4. Declared factor varied: no, the panel was determined by the wrong column.

**A-02. run_grid.py:53. Forms D1, D8.**
`tf = q.tf or '4h'` on the branch taken by every mode family. A runner default stands in for the
declared panel, inside the branch that handles those families. Effect: F7 ran H4 against a
declared M30. Declared factor varied: no.

**A-03. run_grid.py:58-62. Forms D3, D5.**
`A.run(pair,theta,p1,p2,...)` binds the grid's `p1` to the `a` argument in both arms. The X2 arm
does not read `a`: it builds its stop from `cbuf` (f1_a_v2:76, f1_b_v2:70, f2_a_v2:77,
f2_b_v2:82, f4_a_v3:88, f4_b_v3:106), which keeps its 0.25 default. The declared c factor reached
no argument. Declared factor varied: no, three cells that should differ were one cell three
times.

### The same class, still live in the files that are current

**A-04. run_f1_v2.py:32. Form D1.** `tf='4h'`. Unguarded. Correct for F1 today.

**A-05. run_f1_v2.py:32. Form D7.** `p2=float(r['p2'] if 'p2' in g.columns else r['b'])`. Two
different declared factors share one argument slot, and which one arrives depends on the grid's
shape rather than on the declaration. Effect today: F1's grid carries `p2`, so `b` never arrives.
The seam is A-19's mirror image.

**A-06. run_f1_v2.py:34. Form D7.** `strict = (entry=='S')`. This matches the declared mapping
(L is E2 loose, S is E1 strict), so it is a cleared mapping with one edge: any label other than
`S`, including a typo, becomes loose silently. Low severity, recorded because the same expression
is copied into two other files (A-13, A-21).

**A-07. run_f1_v2.py:36-37. Forms D3, D5.** This runner does not filter by arm, so it also wrote
the grid's X2 cells, and it passes `p1` as `a` without ever passing `cbuf`. The X2 half of that
run did not execute the declared c sweep. Superseded for X2 by run_family_v2, but the file is
still in the tree and still wrong for X2.

**A-08. run_f5.py:29. Form D1.** `tf='4h'`. Unguarded. Correct for F5 today.

**A-09. run_f5.py:29,33-34. Forms D3, D5.** `a=float(r['p1'])` passed into `a` for both arms, no
`cbuf` argument. The F5 gate's X2 half did not execute the declared c sweep. This is the file
that produced F5_GATE.csv.

**A-10. run_f6.py:33. Forms D7, D1.** `theta=float(r['theta']) if 'theta' in g.columns else 0.0`.
A declared factor silently becomes zero when the column is absent, and `theta` is then passed to
the implementation as though it were declared. check_parameters.py:28 does not list `theta`
among F6's declared parameters, so either the fallback is masking a factor F6 does not declare,
or F6 ran every cell at theta 0.0. Both readings are defects and the file cannot settle which.

**A-11. run_f6.py:34. Form D1.** `tf='30min'`. Unguarded. Correct for F6 today.

**A-12. run_f6.py:56-57. Form D7, unverified.** The disposition counts are read by name with
`.get(name,0)`, and the names used (`no_stretch_history`, `stretch_nonpositive`,
`no_trigger_in_session`, `risk_nonpositive`) do not match the column headers written at :25-26
(`no_stretch`, `stretch_le0`, `no_trigger`, `risk_le0`). If the engine emits the header names,
four columns silently record zero. The f6 modules were not supplied, so this is recorded as
unverified rather than as a defect.

**A-13. run_family_v2.py:13-20. Forms D1, D9.** The per-family panel is a literal in a code
table. This is the fifth copy of the same value in the file set (run_grid:51, :53, run_f1_v2:32,
run_f5:29, run_f6:34, percell_stats:11, plus the `tf='4h'` default in all six implementations).
The copy that F7 needs is now correct here and still wrong in A-18. Five copies of a declared
value with no single source is how the F7 defect survived the first repair.

**A-14. run_family_v2.py:45. Form D7.** `p2=float(r['p2'] if 'p2' in g.columns else r['b'])`.
Same seam as A-05. Note the precedence is the opposite of A-19.

**A-15. run_family_v2.py:49-52. Form D9.** `a_arg=1.0` and `c_arg=0.25` restate the
implementations' defaults in the runner. On the executed path each is inert, because the arm
ignores the parameter it does not use. They are still two constants written in two places with
nothing tying them together: if an implementation's default moved, the X2 cells would silently
run at the runner's 0.25 while the record said the default.

**A-16. run_family_v2.py:46. Form D11.** `tf=d['tf']`. The panel comes from the code table and
any `tf` column in the grid is ignored. The record is honest about it (`exec_panel`), but the
grid cannot override the table, so a grid that declared a different panel would run the table's.

**A-17. run_f4_v3.py:40. Forms D1, D3, D5.** `tf='4h'` and `a=float(r['p1'])` passed into `a` for
both arms with no `cbuf`. Unguarded panel, and the X2 half of F4v2_GATE.csv did not execute the
declared c sweep. This is the stage-5 F4 runner, which the parent's own note calls the F4 runner.

**A-18. percell_stats.py:11. Forms D1, D8.** `'F7':('f7_a_v2','4h')`. The statistics runner still
carries F7 at H4, where the pre-registration declares M30. The gate half of F7 was repaired to
M30 today; this half was not. If F7 statistics are computed with this file as it stands, they are
computed on the panel the repair removed. Not run here, and not run for F7 at all.

**A-19. percell_stats.py:39. Forms D6, D7.** `p2=float(r['b'] if 'b' in g.columns else r['p2'])`.
Prefers `b`; run_family_v2:45 prefers `p2`. On any grid that carries both columns the statistics
runner and the gate runner execute different cells, and neither record shows which value it used.
This is the disagreement that produces a per-cell table that does not describe the gate's cells.

**A-20. percell_stats.py:40. Form D7.** `theta=float(r['theta']) if 'theta' in g.columns else 0.0`.

**A-21. percell_stats.py:41. Form D7.** `entry=r['mode'] if 'mode' in g.columns else
(r['entry'] if 'entry' in g.columns else '')`. Three-step fallback ending in an empty string,
which then feeds A-06's `strict=(entry=='S')` at :49, so a missing column turns the F1 reading
loose without a word.

**A-22. percell_stats.py:49-51. Forms D3, D5.** `A.run(pair,theta,p1,p2,arm=arm,...)` with no
`cbuf` argument. The X2 cells in the per-cell table did not execute the declared c sweep. Checked
against the output rather than argued: in PERCELL_F1.csv all 90 X2 groups (pair, entry, theta, p2)
hold one distinct mean_net_r across their three p1 values, and all 90 are complete triples, while
0 of the 90 X1 groups are identical. The identity is the finding; the magnitudes are not reported
here. So the X2 half of that table is one cell counted three times. The file is used for F1, F2, F3, F6
and F7; the F1 evidence above is measured, and the other four follow from the same call unless
their X2 arms read `a`, which the F6 signature is unverified for (see Not verified).

**A-23. percell_stats.py:31,43. Form D12.** The resume set is keyed on
(pair, entry, arm, theta, p1, p2, k) and the written row carries `tf`. `tf` is not in the key, so
a panel change does not invalidate existing rows: correct the FAM table at :11 and re-run, and the
old rows are skipped as done. This is the same class of fault as the duplicated rows the earlier
attempt hit, in the other direction. run_grid.py:54 does include `tf` in its key, so the two
runners disagree.

**A-24. check_parameters.py:19,21,23,25,29. Forms D11, D12.** The check reads one gate file per
family, and for four families that file is the pre-repair one: F2 (:19) `out/F2_GATE.csv` where
the current file is F2v3, F3 (:21) likewise, F5 (:25) where it is F5v3, F7 (:29) where it is F7v3
and where F7_GATE.csv is specifically the H4 file the repair replaced. F4 (:23) reads only
`stage5/out/F4v2_GATE.csv`, which holds the X1 half; the X2 half is F4v3_GATE.csv, so half of F4
is unexamined. F1 (:17) reads F1v2_GATE.csv and F6 (:27) reads F6_GATE.csv, which for those two
families is the current file. The check that exists to prove the panel and the c sweep therefore
passes or fails on artifacts that are not the runs it is meant to certify, for four families
outright and half of a fifth.

**A-25. check_parameters.py:45. Form D4.** `sig_params=[p for p in inspect.signature(M.run).parameters ...]`
is computed and never used. The docstring's test B, "every grid column that varies, against the
parameter the implementation actually reads", has no code path that performs it. The one check
that would have caught A-03 and A-09 before the re-runs is described in the file and absent from
it. This is the defect the programme calls a declared-but-unconsumed factor, inside the checker
built to find those.

**A-26. check_parameters.py:62-63. Forms D1, D12.** The line "Declared parameters not reaching a
parameter of the implementation" prints a literal: a fixed sentence for F1 and `none found` for
every other family. It is a hardcoded verdict in a file whose purpose is to derive verdicts, and
it is the line a reader would take as the check's result. `none found` is not computed anywhere.

**A-27. f4_sensitivity.py:50. Forms D1, D3, D5.** `A.run(pair,theta,a,b,arm=arm,tf='4h',mode=entry,...)`
with `a=float(r['p1'])` and no `cbuf`. Two consequences: the panel is a literal, and for X2 rows
the sensitivity book is not the cell's primary book, because the primary book was produced with
`cbuf=p1` and this re-run uses `a=p1` with `cbuf` at its default. The delta between primary and
sensitivity for an X2 row therefore mixes the censoring change with a stop-method change.

**A-28. f4_sensitivity.py:52. Form D1.** `pd.read_pickle('/workspace/data/bars_v2/%s_4h.pkl'%pair)`.
The panel in the path is a literal, the same value as A-27 and unbound to any declaration.

**A-29. f4_sensitivity.py:13,64,70-72. Form D9.** `COST=1.06e-4`, the boundaries `3.052` and
`4.899`, and the three materiality thresholds are restated in code. Each is a number the
specification fixes, written again here with nothing making the two one value.

**A-30. f5_sensitivity.py:29,31. Forms D11, D12.** Reads `out/F5_GATE.csv`, the stage-3 file, while
the repaired X2 half is `out/F5v3_GATE.csv`; and reads `out/F5v2_CENSORED.csv`, whose writer was
not in the file set (run_f5.py writes no censored file). Re-running this script today would build
F5's sensitivity on the pre-repair cell population.

**A-31. f5_sensitivity.py:50,52. Forms D1, D3, D5.** Identical to A-27 and A-28: `tf='4h'` literal,
`a=p1` for both arms, no `cbuf`, and `%s_4h.pkl` in the path.

**A-32. f1_a_v2.py:17-28. Form D4.** `swing_ok(h,l,atr,theta,strict)` accepts `strict` and never
reads it; the reading is implemented in `signals` (:51-58). run_grid.py:69 calls
`A.swing_ok(h,l,atr,theta,False)` for its ledger, which reads as though the reading were wired
there and does nothing either way. A parameter that exists, is passed, and is not consumed is the
hardest form of this defect to see, because every call site looks correct.

**A-33. f2_a_v2.py:5 and f2_b_v2.py:5. Forms D9, D11.** `GRID={'EURUSD':0.0100,...,'NSXUSD':250.00}`
is a per-instrument constant table inside both implementations, keyed by pair, used to build the
round-number levels at f2_a_v2:40 and f2_b_v2:63. Nothing in the file set ties those five numbers
to a declaration. Worse for the two-implementation gate: the table is identical in A and B, so a
wrong value cannot be caught by A against B.

**A-34. every implementation's `run` signature. Forms D5, D9.** `cost_bp=1.06` and the ATR period
`n=14` (atr_wilder / atr_series / atr_list) are set as signature defaults and passed by no runner
in the file set. They reach the arithmetic, so they are not unconsumed, but their binding to a
declaration exists only in the signature.

## Not verified, and why

| Item | Why |
| --- | --- |
| f3, f5, f6, f7 implementations | not supplied. run_grid:80 (F3 `structure_events`), :87 (F7 `signals`), run_f5's ledger fields, run_f6's `run` signature and disposition names, and percell_stats' F6 call order all depend on them |
| frozen originals and code-manifest.sha256 | not supplied. The instrumented copies' declared change lists could not be diffed |
| the specification texts | not supplied. Every "declared" above is quoted from a docstring or comment in a supplied file |
| F5v2_CENSORED.csv and its writer | not supplied (A-30) |
| whether F6's grid carries a theta column | grid not supplied (A-10) |
| whether F1's grid carries both `p2` and `b` | grid not supplied (A-05, A-19) |

## The count

- 29 traces cleared, each with both ends named.
- 34 findings. Forms per finding, counting a line once per form it carries:
  D1 substituted literal 13, D7 silent fallback 9, D5 default by omission 8, D3 dropped mapping 7,
  D9 restated constant 5, D11 externally sourced 4, D12 recomputation over declaration 4,
  D4 unconsumed declaration 2, D8 branch override 2, D2 foreign derivation 1, D6 aliased factors 1.
  D10 implicit conversion found nothing: no unit or scale change happens between a declaration and
  its arithmetic in any supplied file.
- 6 items recorded as unverified rather than cleared.
- Three findings are in run_grid.py, which is kept as history: A-01, A-02, A-03. The other 31 are in
  files that are current for at least one family or in the checker.
- 16 change what a run or a check actually executes or reads, rather than only what a file records:
  A-01, A-02, A-03, A-07, A-09, A-17, A-22, A-24, A-25, A-26, A-27, A-30, A-31, and conditionally
  A-10 (only if F6's grid lacks a theta column), A-19 (only if a grid carries both p2 and b) and
  A-18 (only if F7 statistics are run from this file as it stands).
- The remaining 18 are unguarded bindings: the value agrees with the declaration today and nothing
  ties the two together, so the next edit breaks it without a signal.

The single most consequential pair is A-22 with A-25. A-22 says the per-cell statistics for the X2
half were produced without the declared c sweep, and it is visible in the output file rather than
inferred from the code. A-25 says the checker built to prove exactly that had the test described in
its docstring, no code to run it, and printed a literal `none found` in its place.

# Second pass, 16 December, after file set 3

Nine more files: the F3, F5, F6 and F7 implementation pairs, the stage-0 manifest, and the rebuilt
checker. Same method, same checklist, same scope limits. Hashes as received:

| file | sha256 |
| --- | --- |
| f3_a_v2.py | 9379221071ee8bef3a28360cd0cea31f5d86609e4b4b0f3fbe625b1d9efd6598 |
| f3_b_v2.py | ab9f16dc2493ad190ce81bb58e62176e478ee3d4678fd5e1d1f0c1972e10eb |
| f5_a_v2.py | 02f7173b7b4b1934ff86845252c12b5b6f848579d4bcb7569cb1a5bbee917f03 |
| f5_b_v2.py | 346a63110cdcaeb46c19da09312555b0be91b03a37f23c2c007e1ee658c3d0ec |
| f6_a_v2.py | 90433fa8766756de9d0aad345f468dca2034a93953c691144f71d5020d96ce0b |
| f6_b_v2.py | 9e679671b990b91c9e461c9839acc12f25c976f4f70464bd3c6edbc83226b37d |
| f7_a_v2.py | 761333f2537dcdeb8cb5c77c15df8e92b713b1a30ac3f60bb92359d32d95d7c4 |
| f7_b_v2.py | 26f5e9b30c889df4f25ed9429c8e0bcefa3d0bc5849967c4929669e86ac8a256 |
| code-manifest.sha256 | 02702b9232b5bb6f1cfa872e873f3efa4ed5cb06679bf55141b69dff47d24418 |
| check_parameters.py (rebuilt) | 1f09f3e3c5992e7348c8d185fcd50453556e1af286cce0a58b8a900d6da90f33 |

## Cleared in the second pass

| # | Where | What was traced | Both ends |
| --- | --- | --- | --- |
| C-30 | f3_a_v2.py:37,51 | `a` on X1 | `risk=a*A` |
| C-31 | f3_b_v2.py:24,60 | `a` on X1 | `risk=a*atr[t]` |
| C-32 | f3_a_v2.py:48; f3_b_v2.py:57 | `cbuf` on X2 | reaches the stop price in both |
| C-33 | f3_a_v2.py:25; f3_b_v2.py:38 | `theta` | `th=theta*atr[t]`, gates the break at :26/:31 and :39/:44 |
| C-34 | f3_a_v2.py:28,33; f3_b_v2.py:41,46 | `mode` | selects BOS against CHoCH on both branches |
| C-35 | f3_a_v2.py:15 | `structure_events` signature | `(h,l,c,atr,theta,mode)` matches run_grid.py:80's call exactly, positionally and by name |
| C-36 | f5_a_v2.py:47,76; f5_b_v2.py:39,67 | `a` on X1 | `risk=a*A` in both |
| C-37 | f5_a_v2.py:73; f5_b_v2.py:64 | `cbuf` on X2 | reaches the stop price in both |
| C-38 | f5_a_v2.py:62; f5_b_v2.py:53 | `theta` | `width>theta*A`, the channel-width gate |
| C-39 | f5_a_v2.py:64; f5_b_v2.py:55 | `mode` | `mode=='S' and not su<sl`, the slope gate |
| C-40 | f5_a_v2.py:53-70,95,106 | the ledger taxonomy | the seven dispositions plus `entered` match run_f5.py:7's REASONS exactly, and the censored record carries the fields run_f4_v3-style dumps need |
| C-41 | f6_a_v2.py:40,70; f6_b_v2.py:30,66 | `a` on X1 | `risk=a*A` in both |
| C-42 | f6_a_v2.py:67; f6_b_v2.py:63 | `cbuf` on X2 | reaches the stop price in both |
| C-43 | f6_a_v2.py:54; f6_b_v2.py:49 | `k` | `up=orh+k*S`, `longtrig=orh+k*S` |
| C-44 | f6_a_v2.py:49,52,63,72,94; f6_b_v2.py:44,47,60,68,86 | the disposition names | match run_f6.py:56-57's `.get()` names exactly, which closes A-12 as cleared |
| C-45 | f7_a_v2.py:16,36; f7_b_v2.py:17,29,32 | `theta` and the reading | `th=theta*atr[t]` gates the failed break; `mode` selects strict; run_grid.py:87's seventh positional is indeed `strict` |
| C-46 | f7_a_v2.py:42-44; f7_b_v2.py:39-41 | `cbuf` on X2 and `a` on X1 | reaches the stop price on the arm that reads it |
| C-47 | percell_stats.py:47 | F6 call order | `(pair,theta,k,p1,p2)` matches f6_a_v2.py:40's `(pair,theta,k,a,b)` |
| C-48 | code-manifest.sha256 | what it covers | 95 entries, all stage-0 files, including the fourteen frozen originals at lines 14-32. It contains no instrumented copy, so it cannot certify them. Recorded as a limit, not a clearance |

## Findings in the second pass

**A-35. run_grid.py:69-70 and :87. Form D4.** The ledger emitters hardcode the reading as `False`
while `run` uses the row's reading. For F1 the call is `A.signals(o,h,l,c,atr,theta,False,ll,lh)`;
for F7 it is `A.signals(o,h,l,c,atr,theta,False)`, where f7_a_v2.py:16's seventh positional is
`strict`. So `raw_signals` is the loose count on every S cell of both families. The same line in F1
also passes `False` to `swing_ok`, which never reads it (A-32). Two ways to be wrong on one line,
and nothing downstream notices, because of A-36.

**A-36. run_grid.py:91-92, and its siblings. Form D12.** `recon_ok` cannot fail. `inc=len(bA)` makes
`inc==len(bA)` an identity; `exc=raw-inc` makes `raw==inc+exc` an identity. So `recon_ok` is exactly
`raw>=0`, which is true for every family except F5. The same tautology is the second clause of
run_f5.py:40 (`raw==sum(1 for x in lA if x['disposition']!='')`) and of run_f6.py:44
(`raw==sum(cnt.values())`). run_f4_v3.py:52 is the only one with a real clause beyond the entry
count, `unlabelled==0`. A reconciliation that cannot fail is a declared check with no code path
that can detect anything.

**A-37. f6_a_v2.py:40 and f6_b_v2.py:30. Form D4.** `theta` is accepted by both F6 implementations
and read by neither: it appears only in the signature in both files. So A-10's fallback is worse
than a silent default. `theta` is not a factor of F6 at all, yet run_f6.py:32-33 reads a theta
column, defaults it to 0.0, passes it, records it in the row and puts it in the resume key at :18.
On a grid that varies theta, F6 would write one row per theta value for cells that execute
identically. And because both implementations ignore it, the A-against-B gate cannot see it.

**A-38. f6_a_v2.py:40 and f6_b_v2.py:30. Form D4.** `sess_end=16` is accepted by both and read by
neither. The session is the calendar day: f6_a_v2.py:23-31 groups bars by `d.date()`, f6_b_v2.py:20-29
likewise. So a declared session end does not reach the arithmetic, and the London session is
whatever the calendar day is. This one matters more than it looks: it is a declared boundary of the
strategy that no code enforces, and both implementations share the omission, so the gate is blind
to it.

**A-39. f6_a_v2.py:1-12 and :73-79. Docstring against code.** The header says "THREE declared
changes, and no others" and then lists four. Change 4 is described as `px` and `et` being reset at
the start of each session, implemented at :73-74, and that reset is dead: :79 re-declares
`px=None; et=None` inside the exit loop, so the per-session reset is overwritten on the first
iteration. The behaviour is safe, because the inner reset is stronger. The claim is not: the line
the header points at does nothing, and a reader checking change 4 against :73-74 would pass it.

**A-40. f6_b_v2.py:1-8. Docstring against the covering message.** f6_b's header declares three
changes and no `px`/`et` reset. The message that carried these files says both implementations carry
the per-session reset as declared change 4. f6_b needs no reset, because its exit loop assigns and
breaks in the same iteration (:72-83), so nothing stale survives. The file is fine; the claim about
the file is wrong, which is the same gap as A-39 seen from the other side.

**A-41. f5_b_v2.py:49-50. Form D6, low.** B folds line unavailability into the `atr_unavailable`
label, where A gives it its own `line_unavailable` (f5_a_v2.py:58-59). Two causes share one label,
so the ledgers of the two implementations are not comparable by disposition even where the trading
logic agrees. No consequence today: run_f5.py:34 collects B's ledger into `lB` and never reads it.

**A-42 to A-48: the rebuilt checker.** These are findings about the checker itself, in the order
they affect a reader's trust in its verdicts.

**A-42. check_parameters.py, whole file. Form D4.** The negative control is not in the file. There
is no fixture, no self-test, no assertion, no reference to a broken runner: a grep for control,
negative, broken, assert, self-test, fixture and expect returns nothing. What the covering message
describes is a demonstration someone ran by hand, not a test the file performs. The mechanism it
used is real, `--gate FAMILY=PATH` at :67-72, and I reproduced the verdict it reported (see the
fixture table below), so the demonstration was probably genuine. It is still not a control: nothing
stops the checker regressing, and nobody can re-run the demonstration without the broken runner.

**A-43. check_parameters.py:46-48. Form D12.** Test B verifies the record, not the call. `vals` are
read from the `exec_*` column the runner wrote, so a runner that writes `exec_c=p1` while passing
`cbuf=0.25` to the implementation passes all three tests. Fixture C below is exactly that, and it
passes. This is the one-hop rule from the checklist: the checker stops at the runner's own record,
which is the same place the original defect lived.

**A-44. check_parameters.py:60. Form D1.** `len(v)==3` hardcodes three c values. A grid that
declares four c values and routes them all correctly fails test C. Fixture D below. The number of c
values is a property of the declaration, not of the checker.

**A-45. check_parameters.py, whole file. Form D4.** No uniqueness test on the gate rows. A gate file
with every row duplicated passes all three tests, and the duplication is invisible in the panel
count and the group count. Fixture B below. This is the fault that produced duplicated rows twice
in the earlier attempt at the per-cell work, and the checker built afterwards cannot see it.

**A-46. check_parameters.py:24-25. Form D12.** `EXECCOL` maps `theta` to the column `theta` and `k`
to the column `k`. Those are the grid's input columns copied into the row, not executed values. So
for the two factors most exposed to a positional mistake, theta everywhere and k in F6, the test
reads the declaration and calls it execution, and passes whenever the grid varies.

**A-47. check_parameters.py:20,22-23. Form D11.** F6's factors `a` and `b` map to `exec_a` and
`exec_b`, which the file run_f6.py writes do not have (its columns are `p1`, `p2`, `k`). So F6 fails
test B permanently, on the record rather than the wiring, and F6's gate path at :23 is the only one
not pointing at a v3 file. A permanent FAIL on a correct run is how a check stops being read.

**A-48. check_parameters.py:51-52. Forms D1, D12.** `out['x2']=dict(ok=True, why='no c factor
declared for this family')` is written in for F6 by a literal branch, not computed from the
declaration table. If F6 ever declared c, this line would still pass it.

**A-49. check_parameters.py:15-21. Form D9, low.** The per-family panel is one more copy of a
declared value, in a literal table, with nothing tying it to the pre-registration.

## The rebuilt checker, tested

The checker takes `--gate FAMILY=PATH`, so it can be pointed at a fixture. Five fixtures, all built
in my own workspace, none of them a gate file, nothing in the tree touched. Each has two X2 groups
of three c values and X1 rows that vary `a`; theta, b and mode vary across the groups so the factor
test has something to find.

| fixture | what it represents | panel | factors | X2 |
| --- | --- | --- | --- | --- |
| A honest | routing correct, record correct | PASS | PASS | PASS |
| B duplicated | fixture A with every row duplicated | PASS | PASS | PASS |
| C clean record, broken run | `exec_c` carries p1, `exec_a` says None, the run actually used `cbuf=0.25` | PASS | PASS | PASS |
| D four c values | routing correct, the grid declares four c values | PASS | PASS | FAIL |
| E broken record | the original defect, recorded faithfully: `exec_c` empty, `exec_a` carries p1 | PASS | PASS | FAIL |

What that says, in answer to the question I was asked.

- The checker can fail, and it fails on the shape of the original defect. Fixture E reproduces the
  verdict the covering message reports for the broken runner, and the arithmetic behind that
  verdict is the code at :54-63, so the demonstration was real.
- The negative control is a demonstration, not a test. Nothing in the file performs it (A-42).
- PASS is weaker than it reads. Fixture C is the original defect with a record that looks right, and
  it passes every test, because the checker never leaves the runner's own record (A-43).
- Two holes produce wrong verdicts in both directions: three c values assumed (A-44, fixture D) and
  duplicates invisible (A-45, fixture B).

So: real capability, real demonstration, no control, and a PASS that certifies the record rather
than the call. The only evidence that a factor reached the arithmetic remains reading the call site,
which is what this audit did, plus a behavioural comparison of books, which is the programme's own
replacement test.

## Corrections to the first pass

- **A-12 is cleared.** run_f6.py:56-57's `.get()` names match the dispositions both F6 engines emit
  exactly (C-44). The header labels differ from the engine's names, which is untidy, not a defect.
- **A-10 is worse than recorded.** It is not a silent default in front of a used parameter. `theta`
  is not read by either F6 implementation at all (A-37).
- **A-24 is fixed** in the rebuilt checker: the gate paths at :22-23 are the v3 files for F1 to F5
  and F7, which is where the repaired cells are.
- **A-25 is partly fixed.** Test B is now computed rather than described, but it measures the
  record, not the call (A-43), and `sig_params` and `inspect` are gone entirely, so nothing
  inspects an implementation signature any more. The test that would have caught A-03 at its source
  is not the one that replaced it.
- **A-26 is fixed**, except for the F6 exemption at :51-52 (A-48). Every other verdict printed is
  computed from the file it read.

## Still unverified after the second pass

| Item | Why, and what would close it |
| --- | --- |
| the fourteen frozen originals | not supplied. Without them no declared-change claim can be checked: "no trading logic is altered", f6_a's four changes, and whether the mid-bar rule is the only logic change in F6. This is the one gap I would close next, because two of my findings (A-39, A-40) are exactly claims about a file that only a diff can settle |
| the broken runner used for the negative control | not supplied, so the demonstration cannot be reproduced (A-42) |
| the specification texts | not supplied. Every "declared" here is quoted from a docstring or comment in a supplied file |
| F5v2_CENSORED.csv and its writer | not supplied, though f5_a_v2.py:103-108 now shows the fields exist for it to be built from |
| the seven grid files | not supplied, so A-19's precedence question (does any grid carry both p2 and b) and A-37's (does F6's grid vary theta) stay open |

## Counts after both passes

- 48 traces cleared, each with both ends named.
- 49 findings raised: 34 in the first pass, 15 in the second. 48 stand, A-12 having been cleared and
  A-10 restated as worse.
- Of the second pass's 15, seven are about the checker itself (A-42 to A-48) and one is about a
  check that cannot fail (A-36).
- Unverified: five items, listed above, down from six.

The pair that matters most is unchanged and now has a third member. A-22 said the per-cell X2 halves
were computed without the declared sweep. A-25 said the checker described the test and did not run
it. A-43 says the rebuilt checker's replacement still cannot see a sweep that was recorded but not
executed, and A-45 says it cannot see the duplicated rows that fault has already produced twice.

# Third pass, 16 December: the frozen originals, the seven grids, the control and the censored population

This is the pass that settles the claims rather than describing them. Fourteen frozen originals, seven
grids, the negative-control runner, the F5 censored population and its writer.

## Cleared in the third pass

**C-49. Provenance.** All fourteen originals match code-manifest.sha256 on hash and byte size:

f1_a b8a65b1a, f1_b 4aa5cdeb, f2_a 2117e71f, f2_b cf8ec182, f3_a c69c2d90, f3_b 2931fbb0,
f4_a ccf42e5b, f4_b 0962c593, f5_a de7552e1, f5_b 259db28d, f6_a 6108d73d, f6_b 826e5106,
f7_a 34ef91fb, f7_b b35a60a6. Fourteen of fourteen, sizes included. So the originals are the frozen
ones, and every diff below is a diff against the frozen code rather than against a claim about it.

**C-50. f1_a, f1_b, f2_a, f2_b: the declared change lists are complete.** Each diff is exactly three
things: the header, `bars/` to `bars_v2/`, and the `book` append. No other line differs. For f1_a
and f1_b the trade tuple is rebuilt as `rec` before appending and is identical field for field.

**C-51. f3_a, f3_b: the same.** Two declared changes, nothing else, three hunks each.

**C-52. f7_a, f7_b: the same.** Two declared changes, nothing else.

**C-53. f6_a change 3, the mid-bar rule, is implemented as the header describes it.** The original
scanned `for j in range(i,e)`; the instrumented version computes `start_i = i if entry == o[i] else i+1`
and scans from there. Where the bar opened beyond the level the fill is the open and the fill bar is
scanned; where the fill is the level itself the scan starts at the next bar. That is the declared rule,
in both implementations.

**C-54. f6_b needs no px/et reset and has none.** Its exit loop assigns and breaks in the same
iteration, so nothing stale survives into the next session. The header is right to declare three
changes. (The covering message was wrong, not the file: A-40.)

**C-55. f4_a_v3 and f4_b_v3 implement the five claimed specification changes as described.** Armed
lifetime with `chk` tracking, void evaluated from the arming bar forward, several blocks armed with
the earliest confirmation winning and only the trigger consumed, mode S leaving the block armed, and
the ledger, book and bars_v2. Both files, both arms.

**C-56. The broken runner's break is exactly as described.** Two hunks against run_family_v2: the
output file becomes NEGCTRL_GATE.csv, and X2 becomes `a_arg=p1; c_arg=0.25; exec_a=p1; exec_c=None`.
No other line differs.

## Findings in the third pass

**A-50. f5_a_v2.py:1-4 and f5_b_v2.py:1-4. Docstring against diff.** Both headers say "Two declared
changes: run() also appends a full trade record to `book`, and it reads the rebuilt UTC panels". The
diff has four: those two, the per-bar ledger (`led`, `_rec`, a disposition on every continue), and
change 5's censored-record fields. Both additions are logic-neutral, which is what "no trading logic
is altered" claims, and that part is true. The change list is not: it omits the two changes that
matter most for anything downstream, the ledger the gate reads and the censored fields the
sensitivity reads.

**A-51. f6_a_v2.py:1-12. Docstring against diff. Documentation only, restated.** The header says
"THREE declared changes, and no others" and lists four. The diff has five: the four listed, plus the
per-session ledger (`_rec`, `led`, dispositions). The ledger is undeclared. Nothing else in the
original wording of this finding survives; the correction section below records what I got wrong and
what was measured.

**A-52. f6_b_v2.py:1-8 and :30. Docstring against diff.** The header declares three changes. The diff
has five: those three, the per-session ledger (undeclared), and `sess_end=16` added to the signature,
which the frozen f6_b.py did not have (f6_a.py did). So f6_b's signature was changed to match its
sibling and the change is not in the list. Neither added parameter is read by anything: A-38.

**A-53. f6_a_v2.py:77 and f6_b_v2.py:71. Form D7.** The mid-bar rule branches on `entry == o[i]`, a
float equality. When the open sits exactly on the trigger level, `entry` is the level and equals
`o[i]`, so the branch classifies "opened exactly at the level" as "opened beyond the level" and
scans the fill bar. The declaration says the fill bar is scanned only where the bar opened beyond the
level. The case is rare and both implementations classify it the same way, so the A-against-B gate
cannot see it. It is the one place where the rule as written and the rule as implemented can differ,
and it is invisible to every check in the tree.

**A-54. f4_a_v3.py and f4_b_v3.py. Form D4, four undeclared changes each.** Both diffs contain, in
addition to the five claimed: `run` returns `book` instead of `trades` and the `trades` list is gone;
a `_prep` cache keyed on (pair, tf, theta) is added; `entry` and the ATR value are cast with `float()`;
and in f4_a_v3 the block zone bounds are cast with `float()` inside `blocks()`. The header says "all
of them are the specification change, none is a convenience", which these four are.

**A-55. f4_a_v3.py:92 and f4_b_v3.py:110. Form D12, and the one with teeth.** `if risk<=0` became
`if not (risk>0)`. Those differ when risk is NaN: the original falls through with NaN stop and target,
the exit scan never triggers, and `if not done: break` truncates the rest of the book. The new version
skips the bar and carries on. So exit behaviour on a NaN risk is changed, and f4_a_v3's header states
"Exit logic, ATR, block formation, entry price and cost are unchanged from the frozen original". The
change is probably an improvement. It is not declared, and a reader trusting the header would not
know the exit path had moved.

## Correction: A-51, and the three claims that decide it

I reported that change 4's line (f6_a_v2.py:73-74) is dead. That was wrong, and it was wrong in a way
worth recording: I compared the two writers of `px` and `et` and concluded the inner one dominates,
without asking on which paths the inner one does not run at all. The header said, in its own words,
"when the exit loop did not run they kept the previous session's values". That is the path I failed to
examine.

**Claim 1, that `range(start_i, e)` can be empty: holds, with one correction of the builder's
wording.** `start_i` is `i` when the fill is the open and `i + 1` when the fill is the level. The
trigger loop gives `i <= e - 1`, so `start_i` reaches `e` only when `start_i = i + 1 = e`, that is
when the fill is at the level and `i` is the session's last bar. So the empty scan needs a level fill
on the final bar, not any fill on the final bar: a bar that opened beyond the level on the final bar
gives `start_i = e - 1` and the loop runs once. The distinction matters only for how often the path is
reached, not for whether it exists.

**Claim 2, that the removed-line variant reproduces the differing trades: I cannot reproduce it, and
I do not dispute it.** The panels under data/bars_v2 were never supplied, so no cell can be re-run
here. What I can say is that the mechanism produces exactly the symptom reported. With the line, `px`
is `None` on the empty-scan path, so :91-92 closes the trade at the session's last close with reason
`session`. Without it, `px` and `et` hold the previous session's exit, which is a price and a reason
from an earlier trade, and :91's `if px is None` is false, so the trade books at that stale price with
that stale reason. A reported pair of 1.05652 with reason `session` against 1.05428 with reason `stop`
is what that looks like. Three trades in 136 is also the order I would expect for a path that needs a
level fill on the final bar of a session.

**Claim 3, that the frozen original cannot reach the stale path: holds, from the diff.** The original
scanned `range(i, e)` with `i <= e - 1`, so the loop always ran at least once, and its first statement
is the `px=None; et=None` line the diff shows as unchanged context. So the in-loop reset always fired
and no state could survive a session boundary. The defect was latent in the frozen code and live only
under the amended rule, which is what the header says and what I should have taken at face value.

**So change 4 is live and load-bearing, and line 73 is the only writer on the path that matters.**
A-51 narrows to the header's arithmetic: three claimed, four listed, five in the diff, with the
per-session ledger undeclared. A-40 is unaffected, since f6_b needs no reset and has none.

On keeping the line where it is rather than moving it: that is the right call for the reason given. A
cosmetic move would change the file that produced F6's gate, and a certificate that survives a change
to the code it certifies is worth nothing. The line is load-bearing, so moving it is not cosmetic.

One question the correction leaves open, and it is the one that decides whether F6's numbers rest on
repaired code: whether the F6 gate file was produced from a file that contained line 73. The file I
audited does contain it. Whether the gate was written before or after that line was added cannot be
told from the file set I hold, and it is the builder's record rather than mine that answers it.

## The grids answer three questions

**Does any grid carry both p2 and b? No.** F1 carries `p2`; F2 to F7 carry `b`. So the precedence
disagreement between percell_stats.py:39 and run_family_v2.py:45 (A-19) cannot bite on any of the
seven grids: for F1 both read `p2`, for the rest both read `b`. A-19 is latent, not live. It stays in
the audit because the code still disagrees, and the next grid with both columns would split the two
runners silently.

**Does F6's grid vary theta? No, and it has no theta column at all.** f6_grid's columns are pair, arm,
k, p1, b plus the recorded result columns. So A-37 resolves as a dead declaration, not a wasted
re-run: run_f6 defaults theta to 0.0, records 0.0 in every row, and the resume key carries the same
constant, so no cell was duplicated. Nothing was recomputed for a factor that reaches nothing. The
phantom is in the record: the F6 gate file has a theta column whose only value is 0.0.

**Do the grids' declared factors match what the runners consume? Yes, for all seven, with one
exception.** F1 declares pair, entry, arm, theta, p1, p2 and the runners pass theta, p1 as a or c by
arm, p2 as b, and the entry reading. F2 to F5 and F7 declare pair, mode, arm, theta, p1, b, and the
implementations read theta, a or cbuf, b and mode. F6 declares pair, arm, k, p1, b and the
implementations read k, a or cbuf and b. The exception is the theta run_f6 passes that neither the
grid declares nor the implementations read (A-37).

One thing to record rather than fault: every grid also carries `n`, `meanR`, `t`, `R60` and `hit`,
which are the earlier sweep's results. No runner reads them. They are the grid's own history sitting
in its input file, which is worth knowing before anyone diffs a grid to see what changed.

## The negative control, with the control file in hand

The break is two hunks, and one of them matters for what the control proves. The broken runner routes
`p1` into `a` and leaves `cbuf` at 0.25, and it also writes `exec_a=p1` and `exec_c=None`. So the
checker fails it because the record is empty, not because the checker observed the misrouted call. A
broken runner that routes wrongly and records as though it had routed correctly passes all three
tests, which is fixture C from the second pass.

So the control is real in the narrow sense and weaker than it reads in the important one. It proves
the checker can fail when a runner records no executed c. It does not prove the checker can fail when
a runner records an executed c it never passed. To become a control for the second case, the broken
copy would need a third hunk: route wrongly and record the intent. That is a five-line change to the
broken runner and no change to the checker, and it is the version worth keeping in the tree.

## The F5 censored population

f5_censoring_backfill.py reads `F5_GATE.csv`, the pre-repair file, and says so in its header
("read, never written"). It re-runs each cell through both implementations with `p1` into `a` and no
`cbuf`, which is what produced that gate file, so the population is self-consistent with the file it
was built from and inherits the X2 defect that file has (A-30, A-31). 227 rows, the same count the
gate reports, with the fields f5_a_v2.py:103-108 now emits.

Two things in that script are better than anything in the runners and worth saying so: it asserts the
censored count per cell against the gate's own number, and it asserts that A and B agree on the five
identifying fields of every censored entry. Those assertions can fail. They are the only reconciliation
in the tree that can (contrast A-36).

## What remains unverified

| Item | Why |
| --- | --- |
| the specification texts | still not supplied. Where a value's declaration is asserted, it is asserted from a docstring in a supplied file. A-55 and A-50 are exactly that dependency: to say a change is undeclared I need the change list, and the change list is the file's own header |
| the broken runner's recorded gate file | not supplied, so the demonstration is repeatable in principle but its output is not in the file set |
| F5_ENTRIES.csv | written by the backfill script, not supplied |
| the panel files under data/bars_v2 | not supplied, so nothing here re-executes a cell. The audit reads code and records; it does not reproduce a run |

## Counts after three passes

- 56 traces cleared, each with both ends named.
- 55 findings raised: 34, then 15, then 6. A-12 was cleared, A-10 was restated as worse, and A-51 was
  corrected from a code finding to a documentation finding, so 54 stand and one of those is now
  documentation only.
- Unverified: four items, all of them about documents rather than code.

The most useful sentence in this pass is that eight of the fourteen implementation pairs have change
lists that are exactly their diff, and six do not. The six are the two F5 files, the two F6 files and
the two F4 files, which is to say every file that had a second reason to change. The files whose only
job was instrumentation were instrumented honestly. The files that also carried a specification change
or a repair are the ones whose headers drifted from their code, and those are exactly the files whose
headers someone is most likely to read instead of the diff.

# Fourth pass, 16 December: the selftest and the deep test

Four files: the rebuilt checker with `--selftest`, the control runner with its third hunk, the runner
with the digest column, and the twelve rows the control runs over.

## Cleared in the fourth pass

**C-57. The uniqueness test exists and is keyed properly.** check_parameters.py:70-75 builds the key
from every factor column the file has, which for a v3 gate is (pair, mode, arm, theta, p1, p2, tf),
the same key run_family_v2 uses for its resume set. A duplicated gate file now fails. A-45 is fixed.

**C-58. The c-level count comes from the grid, not a literal.** :62-66 reads the grid's own X2 p1
values, so four c values no longer produce a false FAIL. A-44 is fixed. Verified on a fixture with
three levels and on the code path that would carry four.

**C-59. c is now a declared factor in its own right** (DECLARED at :16-22, EXECCOL at :26), so the
sweep is tested as a factor as well as a routing. That is more than the finding asked for.

**C-60. The deep test's conviction of the current control is genuine, and the mechanism is the one
claimed.** broken_runner.py:49-53 passes `a_arg=1.0, c_arg=0.25` on X2 while recording `exec_a=''`
and `exec_c=p1`. The re-run at :109-119 reconstructs from the record, so it runs the intended route
and produces a different book. The mismatch is real and it is a mismatch between the record and the
arithmetic, not between two readings of the same record.

**C-61. The docstring states the limit honestly.** :84-87 says the re-run takes its inputs from the
row's own `exec_*`, that this is circular for value fidelity, and that what it catches is a row that
cannot reproduce itself. That is exactly right, and it is the sentence the file needed.

**C-62. The nine X2 control rows are three complete c-groups** (b = 1.0, 2.0, 3.0, each with p1 at
0.0, 0.25 and 0.5), so the X2 record test is not convicting on incompleteness.

**C-63. With the panels absent the selftest fails loudly.** broken_runner raises on the missing
pickle, `check=True` propagates, and the process exits non-zero. It cannot pass silently.

## Findings in the fourth pass

**A-57. check_parameters.py:26-27. Form D4, and it is a regression.** `EXECCOL` now maps `theta` to
`exec_theta` and `k` to `exec_k`. No runner writes either column: run_family_v2 writes exec_panel,
exec_a, exec_b, exec_c and exec_reading only. So test B now reports "no executed-value column" for
theta in F1 to F5 and F7, and for k in F6, on every file the tree can currently produce. Demonstrated
on a fixture carrying exactly run_family_v2's columns with correct routing: panel PASS, unique PASS,
X2 PASS, and `theta:FAIL`. This is A-46's fix in the wrong direction: it replaced a test that read the
declaration with one that can never pass. A permanently failing check is what A-47 warned about. The
fix is either to write exec_theta and exec_k in the runners, which is one line each, or to keep the
input column and label that verdict "declared, not executed" instead of PASS.

**A-58. check_parameters.py:64. Form D11.** The X2 test opens `GRIDS[fam]` with no existence check, so
the checker now crashes with FileNotFoundError on any machine without the grid, which is the same
portability limit as the panels. Worse, `levels` comes from the default grid rather than from the file
being checked, so `--gate FAMILY=PATH` pointed at a file produced from a different grid is judged
against the wrong level count.

**A-59. The selftest's sample is one stratum, and two rows of it are all that is deep-tested.**
neg_grid.csv is twelve rows in a single (pair, mode) stratum, EURUSD L, at theta 0.0 only: nine X2
cells of 270 and three X1 cells of 270, which is 1 of F3's 10 strata and 1 of its 3 theta values. And
`deep` picks one row per (pair, mode, arm) stratum (:99-103), so with neg_grid's two strata only 2 of
the 12 control rows are ever re-run. A control that misroutes GBPUSD, or mode S, or theta 0.25 and
0.5, passes the selftest. The coverage claim in the parent's message, one row per stratum, is true of
the real file (20 of 540 cells) and is generous for the control.

**A-60. The three X1 control rows cannot detect an X1 routing break.** All three sit at p1 = 1.0, so
a = 1.0, which is exactly the value a hardcoded-a X1 break would pass. A future runner that dropped
the X1 sweep would reproduce those three rows exactly and the deep test would clear it. X1 routing is
exercised in name only.

**A-61. check_parameters.py:134. The selftest does not assert the narrowness of the conviction.** `ok`
requires the control's deep test to fail and the real file's to pass. It does not require the control
to pass the record test, so the claim in the comment at :132-133, that the record alone cannot convict
or clear a run, can become false while the selftest stays green. Adding `neg['x2']['ok'] is True` to
the condition makes the selftest test the claim it prints.

**A-62. check_parameters.py:104. The fallback is chosen by the file under test.** `used` is 'digest'
only if `book_digest` is in the first row's columns, so a runner that omits the column gets count-only
deep evidence, and the checker cannot tell a historical file from an evasive one. Today that is every
v3 gate file, so every real deep verdict is count-only, and the F7 lesson applies to all of them: 509
trades either way with 35 moving from stop to target is exactly a change a count cannot see. A
`--require-digest` flag, or failing deep when the column is absent and no override is given, closes it.

**A-63. The selftest is not hermetic.** It deletes `out/NEGCTRL_GATE.csv`, writes a new one, and
requires `out/F3v3_GATE.csv` to exist and clear. So its verdict depends on the state of the tree
rather than on the checker alone, and it writes into the tree's own output directory. A control that
lives inside the checker should not depend on a result file that other work regenerates.

**A-64. check_parameters.py:128-129. The diagnostic is swallowed.** `subprocess.run(..., check=True,
capture_output=True)` raises CalledProcessError with the child's stdout and stderr captured and never
printed, so when the panels are missing the operator sees a traceback with no reason. Loud, and
uninformative.

**A-65. check_parameters.py:65, low.** The generator reuses the name `g` for the grid row while `g` is
the group dict from :60. It is safe in Python 3 because a generator expression has its own scope, but a
refactor to an explicit loop would overwrite the groups and the X2 test would then pass everything.

## The three attacks, answered on the code

1. **Can the digest be satisfied by a control that misroutes and records that route's digest?** Yes,
   and it is the documented circularity, not a hole in the digest: the re-run takes its inputs from the
   record, so a runner that records what it did reproduces what it did. The digest raises the cost of
   the *other* attack, a misroute that keeps the count, but only for files that carry one.
2. **Can the fallback be reached by omitting the digest column?** Yes, trivially, and that is the state
   of every v3 file today (A-62).
3. **Does the selftest fail loudly without the panels?** Yes, non-zero exit with a traceback, and the
   reason is captured rather than printed (A-64).

## On deferring the censored population

The deferral is sound and the status line is the right instrument. One gap: `F5_ENTRIES.csv`, written
by the same script from the same pre-repair gate, carries the same defect and would need the same
status line, or a reader will quote its entry denominators as F5's. And two figures already reported
downstream rest on those files: the 227 censored entries and the sensitivity deltas reported at 12:32.
Both are now superseded by their own provenance rather than by a correction, which is worth saying in
the record so neither is quoted later as a description of the repaired family.

# Fifth pass, 16 December: the frozen checker, and what its verdicts do and do not certify

Two files: check_parameters.py as frozen, and neg_grid.csv at 24 rows. One design, three tests plus
the deep test, and the brief is to find what is wrong inside it rather than propose a fourth.

## Cleared in the fifth pass

**C-64. The control can now be convicted only by the deep test.** The selftest requires the control to
pass the record test and fail the deep test (:144), so the claim in the docstring cannot quietly become
false. A-61 is fixed.

**C-65. The selftest no longer depends on tree state.** It writes both files it uses into /tmp/selftest
and runs the repaired runner to produce the positive fixture, so it no longer reads a result file that
other work regenerates. A-63 is fixed.

**C-66. A missing digest now fails with a reason instead of falling back.** :107-109. A-62 is fixed for
any file produced from here on.

**C-67. The X1 rows can now catch a hardcoded `a`.** All twelve sit at p1 = 1.5, so a = 1.5, which is
not the value a broken route would use. A-60 is fixed.

**C-68. The control is broken on one arm only, and the positive fixture is the same grid through the
repaired runner.** So the selftest compares two runs of the same rows differing in the routing, which
is the right shape for a control.

**C-69. A missing grid now reports FAIL with the OSError text** instead of crashing (:64-66), which is
half of A-58. The other half is A-68 below.

## Findings in the fifth pass

**A-66. check_parameters.py:105. Form D7, and it is the one that could quietly disarm the control.**
The deep test samples the first row of each stratum in file order, and the conviction depends on the
picked row's `exec_c` differing from the 0.25 default, because a re-run at 0.25 reproduces a control
that ran at 0.25 exactly. Today all four X2 picks sit at p1 = 0.0, so the control is caught. Re-order
the control's rows, or give a family c values that include 0.25 first, and the picked row reproduces
its own book and passes. One line fixes it inside the design: for X2 strata pick the row with the
largest |exec_c - 0.25|, or pick the row whose exec_c differs from the implementation's default.

**A-67. check_parameters.py:172. Form D12, reporting.** The deep line prints "%d sampled across %d
strata" using the number of strata that exist, not the number covered. With --deep 6 on F3 that reads
"6 sampled across 20 strata", which a reader takes as twenty strata covered. It is six rows covering
six of twenty. Print both numbers.

**A-68. check_parameters.py:64. Form D11.** The X2 test reads `GRIDS[fam]`, the hardcoded default
grid, regardless of what `--gate` points at. So the comment at :62-63, "declared levels come from the
GRID's own p1 column for X2 cells", is true only when the file under test came from the default grid.
Nothing breaks today because neg_grid and f3_grid both carry three X2 p1 values, but a file produced
from a grid with a different number of c levels is judged against the wrong count. Inside the design,
accept `--grid FAMILY=PATH` beside `--gate`.

**A-69. run_family_v2.digest, as consumed at :122. Form D12.** The digest is a summary: exit-reason
counts, the sum of net R to six decimals, and the first and last exit timestamps. It catches the case
that matters, because a change that moves exits moves the reason counts, so the F7 shape (509 trades
either way, 35 stop-to-target) now fails. It cannot separate two books that share those three facts,
which is a narrow but non-empty class. No new test is needed: hash every trade's (entry_ts, exit_ts,
exit_reason, net_r) plus the count, and the residual closes inside the frozen design.

**A-70. Attack 1 cannot be closed inside this design, and the cost should be stated.** A runner that
routes wrongly and records the values it actually passed reproduces its own row, so the deep test
clears it. That is documented at :86-89 and it is the right thing to document. The cost is precise: the
deep test certifies that a row is self-consistent, not that the call was correct. Only a re-run from
the grid's declared factors reaches the call, and that is a design change, so this is a decision
rather than a defect.

**A-71. Attack 2 cannot be closed inside this design either, and the cost is the sample size.** The
deep test takes one row per stratum, so with `--deep 6` the F1 and F3 certification rests on six cells
of 540, one per stratum, all at the first theta and the first b in file order. A misroute confined to
b = 2.0 or 3.0, or to a pair outside the first three, or to X2 at theta 0.0 and 0.5, is invisible. The
fix is arithmetic rather than structural: sample every row, or sample per (pair, mode, theta, arm),
at a cost of one re-run per sampled cell.

## The F1 tolerance: what the record can and cannot settle

The question is whether the one-part-in-a-billion tolerance was fixed before or after seeing that only
270 of 540 F1 cells agree exactly.

What the code shows. The criterion is written in the stage-3 runner at run_grid.py:39-45 with its
rationale and with five columns that exist to answer the objection a tolerance invites: the maximum
absolute difference, the counts of positive, negative and zero signed differences, and a bias column
that says whether the differences are scattered or one-directional. run_f1_v2.py:27 and :42-53 carry
the same pair of columns and the same five. Six runners carry it, and both the strict result and the
tolerant result are written side by side in every row, so the file discloses the split rather than
substituting the tolerance for it. That structure is what a criterion agreed before a run looks like.

What the code cannot show. Nothing in the file set dates the criterion relative to the first F1 gate
run. The comment attributes it to an auditor's signed condition, and that attribution is a claim
written by the same hands that wrote the file, so it is evidence of intent rather than a record of
ordering. The deciding documents are the stage-0 audit correspondence or the git history of that
comment, and neither is in the file set.

What follows for the verdict, which is the part that matters. A tolerance of 1e-9 R cannot change any
decision this programme makes. The smallest declared materiality is 0.01 R, seven orders of magnitude
above it, and the registration bars are t statistics. If the tolerance had been chosen after seeing the
result, what it would have concealed is that the two implementations agree only numerically in half the
cells, and the record already shows that in the strict column of every row. So the honest statement is
that the tolerance is disclosed, immaterial, and undated; it is not a post-hoc threshold being used as
a pass, and it is also not a documented pre-commitment.

## What the v4 verdicts do and do not certify

For F1 and F3 the reported verdicts are panel PASS, unique PASS, factors PASS, X2 PASS 90 of 90 and
deep PASS on six sampled.

- Panel, unique, factors and X2 all read the record. They certify that the file says the right things:
  one panel, no duplicated rows, every declared factor present with at least two executed values, and
  ninety complete c-groups. That is a real and useful certification of the record, and it is the first
  one this programme has had.
- Deep is the only test that leaves the record, and it does so for six cells. It re-runs each from the
  row's own recorded values and compares the digest. So the certification is: 6 of 540 cells reproduce
  their own record. It is not a statement about the other 534, and A-67's printed line makes it read
  wider than it is.
- The factor test's PASS is worth one caution: it is satisfied by two distinct values anywhere in the
  family, so it certifies that the record shows a sweep, not that the sweep reached the call. That is
  the design, and it should be quoted that way.
- One dependency I cannot check: the checker now reads exec_theta and exec_k, and the copy of
  run_family_v2 I hold writes book_digest but neither of those. So these verdicts rest on a runner
  version that was not in the file set. Send it and the verdicts can be traced end to end; without it,
  what I can certify is the checker's behaviour against files, not the files' provenance.

# Sixth pass, 16 December: the runner behind the v4 verdicts, the digest, and the slice seams

One file: run_family_v2.py as it now stands, which the covering message says is the version that
produced the F1 and F3 v4 files.

## The finding that comes first

**A-72. run_family_v2.py:27-33. The digest is unchanged. Form D4, and it contradicts the covering
message.** The message says A-69 was fixed and the digest is now a hash over every trade's entry_ts,
exit_ts, exit_reason and net_r plus the count. It is not. Diffing this file against the copy I held
before, the change set is exactly three things: `exec_theta` and `exec_k` added to COLS and to the
row, `--grid` and `--out` added, and the output renamed to v4. `digest()` is byte for byte the
previous version: exit-reason counts, the sum of net R to six decimals, the first and last exit
timestamps, and a docstring that still says so.

So the F1 and F3 deep verdicts were produced against the summary digest, not a per-trade hash, and
the residual I named in attack 3 is open on the two files called certified.

**A-73. The digest is unversioned shared code between the producer and the verifier. Form D12.** The
checker imports `digest` from this file (:97 of check_parameters.py), so the verdict is computed with
whatever definition is in the runner at the moment the checker runs, while the row carries whatever
definition was in the runner when the row was written. Change the definition and every earlier row
becomes a mismatch, and the failure is attributed to the run rather than to the change. Two
consequences worth acting on before the remaining five families run: fix the digest now and expect F1
and F3 to need one more re-run, or keep the summary and state the limit; and add a `digest_version`
column so a change is visible in the file instead of silent. That column costs nothing and closes the
class.

**A-74. run_family_v2.py:41-50. Two seams in the slice structure, both in the file rather than in the
computation.**
1. The header can be lost. `new = not os.path.exists(out)` and `open(out,'a')` at :45 happen before the
   header is written at :47-50, and the only flush is after the first row at :85. A slice killed
   between creating the file and flushing its first row leaves an existing empty file; the next slice
   sees `new` False, reads no rows, and appends data with no header. Every later read then treats the
   first data row as the field names. It fails loudly, as a crash on `r['mode']` or a panel FAIL, but
   the family's file is lost. One condition fixes it: `new = (not os.path.exists(out)) or
   os.path.getsize(out) == 0`.
2. A killed row can duplicate itself. A truncated final line parses with missing fields, the resume key
   is built from it with a None in it, so the cell it belonged to is not recognised as done and is
   written again. The uniqueness test catches the duplicate, so it is loud; the resume logic does not
   catch it, so the file needs repairing. A field-count check on the last line at resume time closes
   it.

## Cleared in the sixth pass

**C-70. No result-bearing state crosses cells, so a slice boundary cannot change a cell's book.** The
only module-level state in the implementations is caching, and every cache is keyed on every input its
contents depend on: f2_a_v2.py:15-17 `_levels(pair, tf)`, f5_a_v2.py:32-34 `line_arrays(pair, tf)`,
f5_b_v2.py:38-42 `CACHE[(pair, tf)]`, f4_a_v3.py:44-52 and f4_b_v3.py:69-77 `_prep(pair, tf, theta)`.
A restart empties them and changes nothing but speed. The `done` set is rebuilt from the file at
startup, so the file is the only accumulator.

**C-71. The resume key is exact.** :56 carries pair, mode, arm, theta, p1, p2 and tf, which is every
column that identifies a cell, so a resumed slice neither skips nor repeats a cell on an intact file.

**C-72. The executed columns are written from the values actually passed.** `exec_theta` is the theta
passed at :65 and :69, `exec_k` is the grid's k, and `exec_a`/`exec_c` are the routed arguments. So
the record now matches the call for every factor the checker reads.

## The two questions, answered

**Does 540 of 540 on digest evidence close attack 2?** With the digest that is actually in the file,
no. Two different books can share the exit-reason counts, the net R sum to six decimals and the first
and last exit timestamps, and the summary cannot separate them. With a per-trade hash over the four
outcome fields it closes for any change that alters a trade's entry timestamp, exit timestamp, exit
reason or net R, which is every behavioural change I can construct. The residue would be changes
confined to stop_px, tgt_px, risk_dist or entry_px, and changes with no effect on any trade; neither
is a difference in what the strategy did.

**Does the slice structure create a seam?** Not in the computation (C-70), and yes in the file, in the
two ways A-74 sets out. Both are loud rather than silent, and both cost a slice rather than a verdict.

## One thing I cannot verify

The reported slices are "200 of 540 cells reproducing their own record, each slice covering 8 of the
20 strata". The checker I hold samples one row per stratum (`picks=[v[0] for v in
list(strata.values())[:n]]`, :105), so it can return at most 20 rows for F3 whatever `n` is, and it
cannot produce a count of 200. The per-row sampling must therefore be in a checker version newer than
the one sent for this pass. I cannot check that loop until I have it: in particular that it re-runs
every row rather than the first row per stratum, that the strata accounting still means what it says,
and that a 540-row deep pass does not quietly reuse one book across rows.

# Seventh pass, 16 December: the per-trade hash, the version stamp, and the per-row loop

Two files: run_family_v2.py and check_parameters.py as they now stand. A-72 is fixed: the digest is a
per-trade sha256 with the count, version-stamped, written in every row, and the checker imports it
rather than keeping its own live copy.

## Cleared in the seventh pass

**C-73. The hash is the one that is used.** run_family_v2.py:27-37 defines `DIGEST_VERSION` and a
sha256 over each trade's entry_ts, exit_ts, exit_reason and net_r at six decimals plus the count, and
:86 writes both the hash and the version into every row. check_parameters.py:107 imports the pair, so
the two sides of the comparison are one definition rather than two.

**C-74. The hash does close the residual, and the reason is worth recording because it is not
obvious.** The hash does not cover stop_px, tgt_px or risk_dist, so on its face a change in the stop
multiple could pass. It cannot, because every exit type's net R carries the risk distance. A stop exit
is exactly -1 gross, but the cost term is `cost_bp * 1e-4 * entry / risk`, so net R for a stop exit is
-1 minus a term proportional to entry over risk and moves with any change in the stop distance: at a
risk of 0.002576 the cost is about 0.043 R and at 0.003191 about 0.035 R, an eight-thousandth of an R
apart, far above the six-decimal resolution. A target exit is `b * A / risk`, which moves with the
risk directly. So a change in a, b or c moves net R on every trade it touches. What remains invisible
is a difference below 1e-6 R on every trade, and a change that alters no booked trade's timestamps,
reason or net R at all, neither of which is a difference in what the strategy did.

**C-75. A runner cannot escape by lying about the version.** The version check at :145 only skips the
hash comparison for stale rows; the comparison that decides is the hash, computed by the verifier from
its own copy of the function. So a row stamped with the current version and carrying an old digest
still fails at :147.

**C-76. The per-row path exists and can produce a count out of 540.** :116-117 takes every row when
`n >= len(r)`, and main wires `--deep-offset` and `--deep-chunk` through at :191, so a family can be
verified cell by cell in slices.

**C-77. The verdict line now separates the two claims.** :199-202 prints record-level (panel, unique,
factors, X2) and call-level (deep, with cells reproduced of cells total and strata covered of strata
existing). A record-level pass can no longer be read as a reproduction.

**C-78. The empty-file seam is closed.** :45 `new = (not os.path.exists(out)) or os.path.getsize(out)
== 0`. A-74's first seam is gone.

## Findings in the seventh pass

**A-75. check_parameters.py:83-91. Form D4, and it is the shape of the defect that caused A-72.**
`book_hash()` is defined and never called: one occurrence in the file, its own definition. Its body is
identical to `run_family_v2.digest`, so nothing is wrong today. It is still a trap: there are now two
definitions of the digest, one live through the import and one dead, and a reader editing the dead one
sees no change in any verdict. That is exactly how the last one got missed. Delete it, or have `deep`
call it and delete the import.

**A-76. run_family_v2.py:27. Form D12.** `DIGEST_VERSION` is a hand-written string with nothing tying
it to the function it labels. The two directions fail differently. Change the function and forget the
string, and every earlier row becomes a mismatch that reads as a run defect. Bump the string and leave
the function, and every new row passes while the label lies, which is the mirror of A-72 and is
invisible. One line closes it: derive the version from the function, for example
`DIGEST_VERSION = digest(FIXED_TEST_BOOK)[:8]` over a small literal book, so the label cannot drift
from the code.

**A-77. check_parameters.py:115-128. Form D1, low but real.** The `n` argument no longer counts
anything. The `[:n]` slice is gone and the ternary at :121, `(items if n<len(items) else items)`, is a
no-op that reads as a decision. So `--deep 6` now samples one row per stratum, twenty rows for F3, not
six. The printed count is honest, so no verdict is misstated; the parameter's name and its default of
2 are what mislead.

**A-78. check_parameters.py:117. Form D7.** `list(r)[offset:offset+chunk] if chunk else list(r)` means
`--deep-offset` is silently ignored unless `--deep-chunk` is also given. A slice invoked with the
offset alone re-runs the whole family and reports 540 of 540, which reads as the slice having worked.
Since the family passes are being run in slices, that is a live trap: require both or refuse the
offset.

**A-79. Not a defect, a boundary worth writing down.** The hash covers the booked book. Censored
entries never enter a book, so no test in this tree covers them, and the F4 and F5 sensitivity reads
stop_px and tgt_px from that separate population. Whatever certifies a family's gate does not certify
its censored records.

## The three questions, answered

**Does the per-trade hash close the residual?** Yes, for the reason in C-74: the risk distance rides
into net R through the cost term on stop exits and through the gross on target exits, so any change in
a stop or target distance that touches a trade moves a hashed field. The residue is sub-1e-6 R per
trade, and changes with no effect on any booked trade.

**Can the version-mismatch path be satisfied dishonestly?** Not by a runner lying about the version,
because the hash still decides (C-75). But the label can drift from the function in the direction that
makes everything pass, and that is undetectable from the file. A-76 is the fix.

**Is the per-row loop the one that can produce a count out of 540?** Yes, C-76, with the two wrinkles
in A-77 and A-78.

## The v4 rows' provenance

The v4 rows are identifiable without their producer: their `book_digest` column holds a readable
summary string rather than a 32-hex hash, and they carry no `digest_version`. So a reader can tell a
v4 row from a v5 row by shape alone, which is the part that matters for not confusing them.

What the tree has lost is the ability to say which code produced them, by the programme's own
standard: every other artefact in this programme is pinned by a hash in a manifest, and the v4 runner
was overwritten instead of kept as history the way run_grid.py was. That is acceptable here only
because the v4 call-level result is withdrawn: nothing load-bearing now rests on reproducing it. If a
v4 row is ever quoted as evidence, it must be quoted with the summary-digest caveat, and the old
runner should be put back in the tree with a hash so the row and the code can be tied together again.

# Eighth pass, 16 December: the guards, the derived label, and the restored runner

Three files: run_family_v2.py and check_parameters.py as they now stand, and the reconstruction of the
v4 runner.

## Cleared in the eighth pass

**C-79. The version label is derived from the code and I reproduced it independently.** run_family_v2.py
:39-43 builds `DIGEST_VERSION` as `'v3-' + digest(FIXED_TEST_BOOK)[:8]` over a two-trade literal. I
recomputed it from the literal and got v3-a44182aa, the value the rows carry, and an empty book gives
v3-03a9b09f, so the label moves when the function or the book moves. A-76 is closed properly rather
than by promise.

**C-80. One digest definition.** `book_hash` is gone from the checker: zero occurrences. The live
runner has the only copy, reached by the import. A-75 is closed.

**C-81. Both CLI guards fire.** I ran them: `--deep-offset 5` without `--deep` exits with the
slice-would-be-ignored message, and `--deep 540 --deep-offset 5` without `--deep-chunk` exits with the
offset-would-be-ignored message. A-78's command-line half is closed.

**C-82. `items[:n]` is back**, so `n` caps the strata sampled and the parameter means what it says in
the sampled case. A-77 is closed.

## Findings in the eighth pass

**A-80. check_parameters.py:109-111. Form D4, and it is the same defect as A-25 in a new place: a
guard that cannot fire.** The slice-of-a-sample refusal sits inside `if n >= len(r)` and tests
`if chunk and n < len(r)`. Those two conditions cannot both hold, so the branch is unreachable and the
message it prints can never appear. What actually happens when a slice is asked for with `--deep`
smaller than the file: the `else` branch samples `n` strata and the offset and chunk are dropped
silently. I transcribed the control flow and ran it: `--deep 6 --deep-chunk 200` on a 540-row file
yields six sampled strata, no refusal, no slice. So the semantic half of A-78 is still open, and the
refusal the covering message says was verified by invoking it cannot have been this one.

**A-81. check_parameters.py:108. Form D1, low.** The full-pass trigger is `n >= len(r)`, a comparison
against the row count. A file with one extra row, which is exactly what a duplicated row produces,
turns a requested full pass into a silent sample: `--deep 540` on a 541-row file samples twenty strata
and reports twenty of 541. A `--deep-all` switch removes the ambiguity, and the uniqueness test already
flags the duplicate, so this is a reporting trap rather than a data risk.

## The restored v4 runner: not the original, and the original is not lost

The reconstruction is not the file that produced the v4 rows. Against the actual v4 runner, which was
sent to me at 14:51 and which that message attests produced the F1 and F3 v4 files, it differs in four
places: the digest body is rewritten (a hand-rolled count instead of `collections.Counter`, same
output), it carries the A-74 empty-file guard that the v4 runner did not have, a comment is added on
`OUT`, and the docstring says it is a reconstruction. So the file is a reconstruction carrying at least
one later fix, and its routing, resume and column logic are the post-fix versions rather than the
versions that ran.

Three of three digest strings reproduced is good evidence for the digest definition specifically, and
that is the only part of the file a v4 row's identity depends on. It is not evidence for the rest of
the file, because the rest of the file was re-derived from the current one.

The important point is that the original is not lost. The bytes are in the file set: the runner sent
at 14:51 has sha256 561dadf923d8fee9b1017e4cd8f20eba273344768c332d2e4777597c9ecf2827, and that is the
file to put in the tree as `run_family_v2.v4.py`. Keeping a reconstruction beside it as a behavioural
cross-check is fine if it is labelled as one; keeping the reconstruction as the producer is the false
comfort the question was worried about.

## What record-level certification plus the gate certifies, and what it leaves uncovered

The proposed plan: record-level certification plus the A-versus-B gate for all seven families,
statistics and ranking from those files, and a full deep pass only on families at or above the bar.
Four things sit underneath that plan and only three of them are covered.

**Covered by the record tests.** Every row is unique, every declared factor is present, the c sweep is
complete within the record, the stratum counts match the grid, and the resumed rows agree with the
unresumed ones at 1e-9. This is a real certificate about the file: no row is missing, duplicated,
mis-stamped or lost to a restart.

**Covered by the gate, but only in one direction.** Two independent implementations agreeing cell by
cell at 1e-9 certifies that the numbers are not an artifact of one person's coding. It does not certify
either coding against the specification, because both were written from the same text and a shared
misreading is invisible to the comparison. It also cannot see a runner misroute at all, since both
implementations are handed the same arguments. A-33, A-38 and A-37 are all live examples: in each, the
gate passes and both sides are wrong in the same way.

**Covered by a full deep pass, in part.** It certifies that the runner's record of each row is
self-consistent with a recomputation from that row's own recorded parameters, and that the resume did
not change the numbers. It does not reach the call with declared parameters, so it cannot close attack
1: a recorded route that was not the route actually run reproduces perfectly.

**Not covered by any of the three.** Whether a family's implementation matches its specification.
Nothing in the tree compares the code to the text. The only things that would are an independent
implementation written from the specification by someone who has not read this code, or a line-by-line
review against the text. Both are outside what I can do here, since I do not have the specification
texts.

### The recommendation, in signable terms

I would sign this:

> For every family: the record is internally consistent, no row is duplicated or missing against the
> grid, every declared factor appears in every row, the c sweep is complete in the record, and the two
> implementations agree cell by cell at 1e-9. For every family, additionally: one row per stratum
> reproduces its own record under a deep pass. For any family with a cell at or above the bar, every
> cell reproduces its own record, and the top cells reproduce from the grid's declared parameters
> rather than from the record. I cannot sign that any implementation matches its specification,
> because nothing in the tree makes that comparison.

Two changes to the proposal, both cheap:

The per-stratum deep pass for all seven. The systematic defects this programme has actually had, a
buffer never applied, a reading not wired, the wrong panel, a wrong grid path, depress or displace a
whole family rather than one cell. One row per stratum catches every one of them and costs a fraction
of a full pass, where a full pass is five calls. So the false-negative risk that comes from skipping
deep on the dropped families can be removed for all seven at about the cost of one.

The bar must be fixed in writing before the statistics exist. Choosing which families get a full deep
pass after seeing which are near the bar is a selection that the audit cannot then review, because the
choice is not in the file. Fixing it now, even at a low screening value, keeps the choice reviewable.

What my version still leaves uncertified: cells outside the per-stratum sample in families below the
bar, and the specification question in every family. The first is the residual false-negative risk and
it is bounded by the fact that a misroute is systematic; the second needs the specification texts and
a reviewer who has not seen this code.

# Ninth pass, 16 December: A-80 and A-81 exercised, and the switch label

check_parameters.py as it now stands, sha256 c98715cb7dc3c93b1363594b182adf90a1d095aee435a26baf00b9d967e4e36a.
I exercised the argument handling by loading the module with its entry point suppressed, stubbing the
implementation so a call returns a one-trade book, and driving `deep()` against a synthetic 540-row gate
built from the real F3 grid. The branch, the count and the label are therefore measured, not read.

## Cleared in the ninth pass

**C-83. A-80 is closed.** The refusal now sits at :109-112, above the full-pass branch, and fires:

| invocation | sampled | of cells | switch label |
| --- | --- | --- | --- |
| `--deep 2` (default) | 2 | 540 | L |
| `--deep 6` | 6 | 540 | L |
| `--deep 6 --deep-chunk 200` | 0 | refused | why: a slice is a slice of the full pass, not of a sample |
| `--deep 6 --deep-offset 100 --deep-chunk 50` | 0 | refused | same message |
| `--deep 540` | 540 | 540 | S |
| `--deep-all` | 540 | 540 | S |
| `--deep-all --deep-offset 100 --deep-chunk 50` | 50 | 540 | L |
| `--deep 540 --deep-chunk 50` | 50 | 540 | L |
| `--deep 600 --deep-chunk 9999` | 540 | 540 | S |

A slice of a sample can no longer be reported as a pass: the request is refused before any branch runs,
and the refusal carries no count. A legitimate slice is still available through `--deep-all`, and an
overshoot clamps to the file. A-78 is closed.

**C-84. A-81 is closed at the branch.** `--deep-all` selects the full pass without arithmetic against the
row count, and `--deep N` at or above the count still does. One extra row can no longer demote a full
pass to a sample.

**C-85. The version label is confirmed from the runner itself.** Importing run_family_v2.py and reading
`DIGEST_VERSION` gives v3-a44182aa, the third independent confirmation of C-79.

## A-82. The switch label is overwritten before it reaches the verdict. Form D1, moderate, and it
defeats the purpose of the A-81 fix.

:116 sets `mode` to the switch description ('all-cells via --deep-all' and so on). :136 then rebinds the
same name, in the same scope, to the row's mode column:

    mode=x.get(MODE_COL.get(fam,'mode'),'') if fam!='F6' else ''

so by the time the result dict is built, `pass_mode` holds the last pick's mode letter. The table above
shows it: a full pass reports 'S', a six-cell sample reports 'L', and neither reports which switch
produced the count. For F6 alone the expression yields the empty string and the switch description
survives, so the label works for one family out of seven.

The count is still honest, so a reader who compares `sampled` to `cells_total` is not misled. But the
sentence "the verdict line names the switch that produced the count" is not true as written, and this is
the fourth time today that a described behaviour is absent from the file. The fix is a rename: :136 to
`row_mode`, with the two uses at :143-144 (`strict=(row_mode=='S')` and `mode=row_mode`) following it.

## The F1 and F3 strict contrast

Yes, it belongs in the record, and it needs one more sentence than a contrast.

F1 reproduces bit for bit on 270 of 540 cells and to 1e-9 on all 540; F3 reproduces bit for bit on all
540. Read plainly, that says bit-identity is a property of the individual implementation pair, not of the
method, and 1e-9 is the operative standard for every family. That is worth recording so the F1 figure is
not read later as a programme-wide weakness.

There is a second consequence that should be recorded with it. The row digest is this programme's
identity mechanism: a row is trusted because its digest reproduces. For F1, half the cells produce a
different digest for an equivalent run, so for F1 the digest cannot by itself distinguish "a different
result" from "the same result reached along a different float path". It does not weaken the version check,
which is computed over FIXED_TEST_BOOK and not over a book, but it does mean an F1 digest comparison has
to be read with the tolerance, and that a future F1 row whose digest does not reproduce is not by itself
evidence of a changed result.

The question worth one cheap answer: take one of the 270 non-identical F1 cells, find the first trade
where the two books diverge, and say which field moved and by how much. If it is a float accumulation
order, the contrast is benign and the note above is the whole story. If a field moved by more than
rounding, the 1e-9 pass is covering something and the F1 row set needs a closer look. I cannot do it
here: both books live under out/ and the panels are not in this environment.

## The withdrawn-label file

`F3v5_GATE.withdrawn-label.csv` is correctly kept rather than deleted, and percell_stats.py takes an
explicit `--family` and `--grid`, so no script in the set will pick it up on its own. The risk is only in
ad-hoc shell use: any `out/*GATE*.csv` glob would read it as a current file. Either rename it outside the
pattern or note it where the statistics are run.

# Tenth pass, 16 December: A-82 closed, the F1 probe, and two sentences I would not sign

check_parameters.py sha256 as received, V5-CERTIFICATION-NOTES.md read.

## Cleared in the tenth pass

**C-86. A-82 is closed.** :139 binds `row_mode`, :145-146 use it, and :114-119 keep the switch
description in `mode` alone, so `pass_mode` at :155 now carries the branch's own text. Nothing else in the
function rebinds `mode`.

**C-87. The divergence probe settles the size and the location.** Two cells, both books compared trade by
trade over six fields: only net_r differs, first difference 4.44e-16 and 2.06e-16, largest over a book
9.02e-14, every entry_ts, entry_px, exit_ts, exit_px and exit_reason identical. That is enough to say the
1e-9 agreement is not covering a different trade, a different price, a different exit or a different exit
reason. The 270-cell figure is not evidence that F1's results are wrong.

**C-88. The two implementations compute net_r from the same expression.** f1_a_v2:95-96 and
f1_b_v2:89-90 both read `gross=(exit_p-entry)*s/risk` and `cost=cost_bp*1e-4*entry/risk`, then
`net_r=float(gross-cost)`. So the difference is upstream of net_r, in `risk`, and not in the R conversion.

## The mechanism the note claims, and what the code says

The note says the cause is "float accumulation order in net R". The accumulation is one level up, in the
ATR that produces risk. f1_a_v2:15 seeds the Wilder recursion with `tr[1:n+1].mean()` over a numpy array;
f1_b_v2:20-24 seeds it with `sum(seed[1:n+1])/n` over a Python list. numpy's reduction does not sum in the
same order as Python's for a fourteen-element array, and I measured the disagreement rate on independent
draws: 38,945 of 200,000, about 19.5 per cent. One differing seed then propagates through the recursion,
so a pair whose seed differs once has every later ATR differ, which is why nearly every trade in a
diverging book differs rather than a handful.

That mechanism is real, and it explains the size, the field and the near-universal rate inside a cell. It
does not explain the boundary, and the boundary is the part that would become a false sentence in the
record. The seed comes from the panel and the pair. It knows nothing about the arm. So this mechanism
predicts divergence in the X2 arm as well, and the note says the X2 arm is strict-identical in all 270
cells. Two candidates remain, and they are distinguishable in one measurement: either the X2 books are
built from the rounded `rec` tuples (`round(float(gross-cost),6)` at f1_a_v2:98, f1_b_v2:88) rather than
from the live floats, which would make both sides agree at six decimals by construction, or the X2 cells
are not producing the books their row count implies.

Until that is measured, the record should say the divergence is confined to the X1 arm **as observed**,
and not that it is confined to the arm that sweeps a, which is what the note currently implies by naming
the arm and the sweep in one sentence.

## Two sentences in the note I would not sign

**"bit-identity of the two implementations is a property of that implementation pair, not of the numerical
method."** Two families cannot carry a general claim about the method. F3's pair is bit-identical and F1's
is not, which is a fact about two code pairs. What I would sign:

> Bit identity of the two implementations is not something this programme can rely on across families: it
> holds for F3's pair and fails for F1's. Equality to 1e-9 is the standard applied to every family, and a
> family's strict-equality count measures that pair's arithmetic, not the method's numerical stability.

**"Every cell is reproducible from its own row through check_parameters.py, which reads exec_* from the
row."** The checker recomputes a cell from the parameters the row *recorded*. That is the check's whole
value and also its limit, and the sentence as written will be read as "the run can be re-executed", which
is not true here: the panels are not in the audit environment, and the recorded parameters are the thing
attack 1 puts in question. What I would sign:

> Every cell can be recomputed from its own row's recorded parameters, which checks the record against
> itself. It cannot detect a run that used different parameters from the ones it recorded.

## Still open on this file

A-80, A-81, A-82 closed. A-79 stands: the per-trade hash covers the booked book, and the censored
population that F4 and F5's sensitivity reads never enters a book. A-33, A-37 and A-38 stand as examples
of defects the gate cannot see.

# Eleventh pass, 16 December: the cause is found, and both of my candidates were wrong

## Conceded

I gave two candidates for the arm boundary and both are wrong, measured against the files:

- The ATR seed reduction differs in the code (numpy mean over an array, sequential sum over a list) and I
  showed it disagrees on 19.5 per cent of independent draws. On this panel it never disagrees: the two
  ATR arrays are bit-identical, 0 of 25,724 entries, and atr[14] is the same double on both sides. A real
  difference in the code that the data does not exercise is not a cause, and I should have measured before
  proposing it.
- The rounded-`rec` candidate is out as well: both books append live `float(...)` values, and
  `round(float(gross-cost),6)` reaches only the `trades` list, never the book or the digest.

## The cause, confirmed in the source

I read the two branches rather than the note's description of them.

- f1_a_v2:79-80, X1: `stop=entry-a*A` (sign on the direction), then `risk=abs(entry-stop)`.
- f1_b_v2:74, X1: `risk=a*atr[t]; stop=entry-risk*s`, so risk is the product itself.
- f1_a_v2:76-80, X2: `stop=inv-cbuf*A`, then `risk=abs(entry-stop)`.
- f1_b_v2:70-71, X2: `stop=inv-cbuf*atr[t]`, then `risk=abs(entry-stop)`.

So in X2 both sides recover risk by subtracting from the same expression, and in X1 only one does. That is
arm-specific by construction, which is exactly what the observation needed and what neither of my
candidates provided. The stop levels agree in X1 too: `entry-a*A` and `entry-(a*atr)*s` are the same
double when s=+1, and multiplication by a direction of one is exact, so the trades, the exits and the exit
reasons are identical and only the R denominator moves. Consistent with the six-field comparison.

One correction to the note's phrasing, which matters because it is the difference between describing a
rounding and alleging a fault. "Risk is recovered by subtracting two nearly equal floats, which loses about
one unit in the last place" reads as a defect in f1_a. It is not one. The subtraction is exact in IEEE
double because entry and stop are within a factor of two of each other, so f1_a's risk is the exact
distance from the entry to the stop it will actually compare prices against. f1_b's risk is the product
before that stop was rounded into a double. They are two roundings of the same quantity, and neither is
more correct. The observed difference at trade 0 is 1.7e-18 on a risk of 4.46e-3, well inside the half-ULP
of the stop that the rounding can produce, and the largest net R difference over the book, 9.02e-14, is
what a sub-ULP error in the risk denominator gives on a trade whose gross R is around two.

## The three questions

**Should the formulation difference be recorded?** Yes, and as a strength rather than a caveat. The gate's
value rests on two implementations reaching the same number by different routes; if they shared the route,
agreement would be partly tautological. Record which branch differs and how, because a reader who assumes
the two sides compute the same quantity by the same arithmetic would be wrong in X1, and the agreement
being certified there is agreement to 1e-9 between a product and a distance recovered by subtraction. That
is a harder test, not an easier one, and the record should say so in one sentence.

**Does the note say only what was measured?** Almost. One sentence still conflicts with sentence two. "The
digest still identifies the book, and the 1e-9 standard covers the difference" will be read as "an F1
digest mismatch means a changed book", which sentence two denies. Suggested replacement: "The digest is a
function of the book, so a changed book changes the digest. For F1 an equivalent book can also change it,
so an F1 digest mismatch is not by itself evidence of a change; the 1e-9 comparison is what decides."
With the "loses one unit" phrase corrected as above, the note then says what was measured and nothing more.

**Should F1's record carry net R at all?** Yes. Suppressing the quantity the ranking rests on would be
worse than carrying it with a tolerance, and the tolerance is not close to binding: 9.02e-14 against a
materiality of 0.01 R is eleven orders of magnitude. Three things make it safer still. The per-trade
differences are signed and near-symmetric, so a cell mean averages them toward zero rather than
accumulating the maximum. Reporting mean net R to six decimals puts the whole difference below the
reported precision. And the trade count behind each mean should sit next to it, since that is the number a
reader needs to judge the mean and it is the one this programme has most often left out.

## One risk in the running set

F2 is described as complete in X2 at 270 and at 220 of 270 in X1 when the call was cut. A cut run must not
leave a file that a later reader takes for a complete family. The record-level tests catch it, since the
panel and uniqueness tests compare against the grid, but only if the verdict is run on that file and the
verdict states the row count. Every verdict in this record should print the row count and the expected row
count side by side.

# Twelfth pass, 16 December: the row-count rule works, and nothing fails

check_parameters.py sha256 597888fbc53a471c9751ab324d92aa5c9d0bf95e10b3c214cf5afbd692da5f6a, and
V5-CERTIFICATION-NOTES.md, whose five edits are in and whose wording now says what was measured.

## Cleared

**C-89. The row-count rule works both ways.** I ran the real command line against two synthetic files built
from the F3 grid, a complete one and its first 200 rows:

    F3 RECORD-LEVEL: rows 540 of 540 expected PASS | panel PASS ({'4h': 540}) | ...
    F3 RECORD-LEVEL: rows 200 of 540 expected PARTIAL - a partial file cannot pass | panel FAIL ({'4h': 200}) | ...

The expected count comes from the family's grid (:37), a missing grid gives `expected=None` and therefore a
PARTIAL rather than a silent pass, and :211 couples the row test into the panel token
(`p='PASS' if (v['panel']['ok'] and rw['ok']) else 'FAIL'`). A truncated file can no longer wear a PASS on
the panel line. The `factors FAIL [mode:FAIL]` in both of my lines is an artefact of my synthetic fixture,
not a finding about F3.

**C-90. The note is accurate.** The "loses one unit" phrase is replaced by the exact-difference sentence,
the digest sentence no longer contradicts sentence two, the X1 formulation difference is recorded as the
harder test, and mean net R is kept with six decimals and the trade count beside it. Every sentence in it
is one I would sign.

## A-83. There is no aggregate verdict and the checker always exits 0. Form D1, and it matters now.

`main()` prints one line per family and falls off the end. Both of my runs above exited 0, the complete one
and the 200-row partial one. So the row-count rule demotes the panel token and nothing else: the process
status is success either way, and a program that reads the exit status, which is what the statistics pass
will be, cannot tell a partial file from a certified one. The `--json` path returns before any verdict is
printed at all, though it does carry the `rows` object.

Fix, a few lines at the end of `main()`: exit non-zero when any family has `rows.ok` false or any of panel,
unique, factors, x2 or deep not ok, and print one aggregate line naming the families that failed. Until
that exists, the statistics script must read the `rows` field of each family itself and never the exit
status, and the record should say so where the statistics are described.

# Thirteenth pass, 16 December: the ranking

RANKING.md and RANKING.csv, six families, 3,240 cells. Findings by consequence.

## A-84. The per-cell statistics never pass the c-buffer, so half of every family's cells are mislabelled and duplicated. Critical for the ranking, and the top cell survives it.

percell_stats.py calls the implementation at :66-69 with no `cbuf` argument in any branch:

    if q.family=='F6':  A.run(pair,theta,k,p1,p2,arm=arm,tf=tf,book=book)
    elif q.family=='F1': A.run(pair,theta,p1,p2,arm=arm,tf=tf,strict=(entry=='S'),book=book)
    else:               A.run(pair,theta,p1,p2,arm=arm,tf=tf,mode=entry,book=book)

`run()` in f1_a_v2:61, f3_a_v2:37 and f7_a_v2:33 all take `cbuf=0.25` as a default, so every cell was
computed at a c-buffer of 0.25 whatever its p1 column says. run_family_v2.py:67-70, which produced the
gate files, does pass it (`c_arg=p1` for X2). So the gate is right and the statistics are not: the two
halves of the programme ran different configurations, and the ranking's numbers are not the v5 books.

Measured on F1, grid against per-cell file, the X2 arm for one pair, mode, theta and p2:

| p1 (declared c-buffer) | grid trade count | per-cell trade count |
| --- | --- | --- |
| 0.00 | 2124 | 2019 |
| 0.25 | 2030 | 2019 |
| 0.50 | 1932 | 2019 |

All 90 X2 groups vary with p1 in the grid and none vary in the per-cell file. The per-cell count matches
the 0.25 case, which is the default. Consequences:

- All 270 X2 cells per family are mislabelled: the p1 a row reports was never used.
- 1,080 of the 3,240 rows in the ranking are duplicates of 360 others, so the sweep holds 2,160 distinct
  results, not 3,240.
- The F2 "best cluster_t" cell in RANKING.md is an X2 cell labelled p1 0.5; its figure is the 0.25 run.
- The top cell, F1 NSXUSD L X1, is an X1 cell, which does not use cbuf, so the headline figure is
  unaffected. Every X1 cell in every family is unaffected. Every X2 cell and every cell count is not.

This is the one condition that was set before the numbers existed, "every per-cell figure from the v5 books
and never from a mixture", and it fails on the half of the design that sweeps c.

## A-85. The multiplicity is the whole reading of the table. Arithmetic, no judgement.

Across the 3,240 cells the largest plain t is 3.617. Under the null, with independent cells, the expected
largest of 3,240 statistics is 3.608, and the expected number of cells at or beyond 3.617 is 0.97. Over the
2,160 distinct cells the same figures are 3.54 and 0.65. The observed maximum is what the null produces.

| threshold | expected cells of 3,240 | observed |
| --- | --- | --- |
| abs t > 2.0 | 147 | not reported |
| abs t > 2.5 | 40 | not reported |
| abs t > 3.0 | 9 | not reported |
| abs t > 3.617 | 1.0 | 1 |

The programme's own bar is sound: 4.899 is more conservative than a Bonferroni correction for 5 per cent
over 3,240 cells, which needs 4.322. So the conclusion "nothing clears the bar" is the right one and the
bar was set correctly before the numbers existed. What the table does not say is that the single cell above
the nominal bar is the expected maximum of a pure-noise sweep, and that is the sentence a reader needs.

The per-family count of cells at abs t > 2, 2.5 and 3 would turn this from a comparison against an assumed
null into a direct one: if the sweep has about 147 cells above 2 the families are noise, and if it has far
more there is structure somewhere that the per-cell maxima are not showing. It is one pass over the CSVs.

## A-86. The cluster_t column has no producer in the file set and is arithmetically impossible as described. Critical.

percell_stats.py computes only the plain one-sample t and says so in its own docstring ("Plain one-sample t,
not cluster-aware"). Nothing I hold computes a cluster statistic or a distinct-entry-day count. So the
cluster column of the ranking comes from a script I have not seen and cannot check.

It is also inconsistent on its face. For a cluster-mean t of the same trades, t_cluster = t_plain when
clusters are equal-sized, and the correction moves it by a few per cent when clusters are near-singletons.
Measured on the ranking's own six named cells:

| cell | trades | entry days | trades/day | plain t | cluster_t | ratio |
| --- | --- | --- | --- | --- | --- | --- |
| F1 top | 493 | 488 | 1.01 | 3.617 | 3.492 | 0.97 |
| F2 best cluster | 1727 | 1553 | 1.11 | 1.654 | 2.913 | 1.76 |
| F3 best cluster | 1470 | 1439 | 1.02 | 2.880 | 3.262 | 1.13 |
| F4 top | 1525 | 1434 | 1.06 | 1.674 | 1.672 | 1.00 |
| F5 best cluster | 1713 | 1625 | 1.05 | 1.491 | 2.297 | 1.54 |
| F7 best cluster | 8173 | 3745 | 2.18 | -3.123 | +1.627 | -0.52 |

F2 is the demonstration. A plain t of 1.654 on 1,727 trades implies a per-trade sd of 1.863. A cluster mean
over 1.11 trades has sd about 1.768, and the t of those per-day means over 1,553 days is about 1.65, not
2.913. No cluster-size composition can produce a 76 per cent increase when clusters and trades are that
close in number. F5 has the same shape at 54 per cent. F7 does something stronger: a cell whose trade-
weighted mean is 3.1 standard deviations below zero is reported with a cluster statistic of +1.627, which
would require the day-weighted mean to be positive while the trade-weighted mean is negative.

So the reading "3.617 against 3.492 shows the result survives clustering" is valid only for the F1 cell,
where days and trades are 493 and 488 and the two statistics must nearly coincide. For four of the six
families the cluster column is either a different quantity or a broken one, and in one it flips a sign.
Until the producing script is read, no cluster figure should be quoted and the ranking's cluster columns
should be dropped rather than footnoted.

## A-87. F7's timeframe is declared four different ways and the routing check cannot see it.

- check_parameters.py DECLARED: `'F7':dict(panel='30min', ...)`.
- verify_routing.py FAM: `'F7':dict(..., panel='30min', ...)`.
- percell_stats.py FAM: `'F7':('f7_a_v2','4h')`.
- The F7 grid in my file set is a 4h sweep: its trade count for the negative cell is 1,236, and the
  ranking reports 8,173 for that cell, a factor of 6.6. The best plain-t cell is 64 against 584, a factor
  of 9.1. A 30-minute panel carries about eight times the bars of a 4-hour one, which is the size of both.

The routing verification cannot settle this, because it compares parameters and never the grid's declared
trade count against the run's. `exec_panel` is in its expected tuple, but it is hard-coded in the same file
as '30min' and compared against rows that also say 30min, so the check agrees with itself.

One comparison settles it and no script in the set performs it: for every cell, the grid's `n` against the
gate row's `k`. If they agree the panel is right; if they are off by the bar-count ratio the family ran a
different panel from the one its grid declares.

Until that is settled, no F7 figure should be quoted, and the sentence already given to the user about the
negative cell rests on numbers whose panel is unknown.

## The negative cell, once the numbers stand

The decomposition given is gross -0.006065 R and cost 0.043209 R, with 5,467 of 8,173 trades negative
before cost. That reading holds and it settles the sign question in the opposite direction to the worry:
the cell is not losing on price, it is losing on cost, and a cost-dominated cell cannot be reversed into an
edge, because the cost is paid either way. Reversing would give a gross of about +0.006 and a net of about
-0.037 R. So "a systematically losing configuration" is right and "a systematically winning configuration
run backwards" is wrong.

The number worth keeping is the cost term itself: 0.0432 R per trade is 4.3 per cent of risk per trade, on
gold, at a flat 1.06 basis points. That implies an entry-to-risk ratio near 400, which is what a tight stop
on a 2,000 dollar instrument gives. Gold's spread has not been measured in this programme, and if it is
wider than the flat assumption that cell gets worse, not better.

## The bit-identity sentence, rewritten

Not as adopted, and the rounding finding is why. F1 and F2 store `float(gross-cost)`; F3, F4, F5 and F7
store `float(round(float(gross-cost),6))`, in both implementations of each family. What I would sign:

> Strict equality of the two implementations' books is not comparable across families, because four
> families store net R rounded to a millionth and two store it unrounded. In the four rounded families the
> comparison cannot see a difference smaller than half a millionth, which is the size of the difference
> that makes F1 fail strict equality in half its cells; so F3's 540 of 540 shows that F3 rounds the
> evidence before comparing it, not that F3's pair is more consistent than F1's. What every family does
> share is agreement within its own storage precision: a millionth in the four rounded families and a part
> in 1e-9 in the two unrounded ones. Both are at least four orders of magnitude below the hundredth of an R
> the programme treats as material, so no figure moves, and the standard belongs in the record per family,
> because it is a property of how each implementation stores net R.

The consequence drawn is right and the reason needs the correction above: the 1e-9 comparison does not
hold for every family, it holds to each family's storage precision, which is a millionth in four of them.
The conclusion, that no figure moves, survives on the margin: four orders against materiality.

One further consequence to record: in the four rounded families the per-trade digest has a quantisation
floor of a millionth, so a change smaller than that cannot change a row's digest. Below materiality, but it
means a digest match in those families is not evidence of agreement finer than a millionth.

## The routing verification

**The X2 mapping is right.** run_family_v2.py:67-70 is the authority and it agrees with the script:
X2 passes `a_arg=1.0, c_arg=p1` and records `exec_a=None, exec_c=p1`; X1 passes `a_arg=p1, c_arg=0.25` and
records the reverse. There is no c column in any grid, so deriving the X2 expectation from p1 is correct.

**The mapping is also confirmed empirically, by the test the routing script does not run.** If p1 were
being read as a risk multiplier in X2 rather than as a c-buffer, the trade counts would not move with it,
because a risk multiplier scales R without changing which trades are taken. In the F1 grid all 90 X2 groups
move: 2124, 2030, 1932 for c-buffer 0, 0.25, 0.5. That is the c-buffer's signature. The same test applied
to the per-cell file returns flat counts, which is how A-84 was found.

**Yes, the check can be defeated, and not hypothetically.** Two routes. First, the wiring it encodes was
derived from run_family_v2.py rather than from the preregistration, so a runner and a verifier that share a
misreading of what a grid slot means agree with each other; the only authority that closes that is
CLEAN_SWEEP_PREREG.md section 5, which I do not hold. Second, it compares parameters and not quantities: a
family run on the wrong panel, the wrong cost constant, the wrong implementation module or the wrong
timeframe passes every comparison it makes, because none of those appear in its expected tuple except
`exec_panel`, and that one is hard-coded in the same table it is checking against. A-87 is that defeat
happening in this programme rather than a hypothetical.

What the check does close, and it is worth stating: it rules out a runner that recorded one route's
parameters while running another's, which was the deepest hole named by the outside readers, and it does so
from files on disk at no cost. The residual is not a reason to distrust it, only a boundary to state.

## What the table omits that would change the reading

- **The panel disclosure is quantified on the wrong instrument.** It gives EURUSD: 723 of 25,700 bars, and
  the headline cell is NSXUSD. A reader is told how much the panel moved on an instrument that carries no
  result and nothing about the one that does.
- **A close difference of 0.00934 is 93 pips**, which is not a price revision. It is what a re-cut bar
  boundary gives, so the sentence should say the bars are re-cut on the corrected time grid rather than
  that 723 closes were corrected. The distinction matters because re-cut bars mean the v5 trades are not
  the same trades as the baseline's, not that a few prices were tidied.
- **No sd_net_r column**, so no reader can recompute a t, judge a mean, or see that a cell with a large t
  has a small effect.
- **No statement that the top cell is the maximum of 3,240**, and no per-family counts at abs t > 2.
- **No split-half check.** Sixteen years is long enough that the cheapest possible falsification is one
  run: the top cell's first eight years against its last eight. It costs one cell and it is the only test
  in reach that could turn the cell from a maximum into a finding.
- **F6's exclusion reason is not stated.** percell_stats can compute F6, so the exclusion needs a reason
  in the record, and the reason has to predate the results for the exclusion to be safe.

## The arithmetic, checked

493 trades x 0.127620 R over 16 years is 30.8 trades a year and 3.932 R a year; at one per cent of 5,000,
50 dollars a risk unit, that is 196.6 dollars a year. The figures relayed are right, and the per-year
reading of one trade per active day is right.

Two things to put beside it. The cell's own 95 per cent interval, from its own dispersion, is 1.80 to 6.07 R
a year, which is not the problem. The problem is that it is the largest of 3,240, so the honest form is
"about four risk units a year, which is the most that 3,240 cells produced and about what the most would be
if none of them were real".

# Fourteenth pass, 16 December: is the top cell a finding or the top of a noise sweep

The question the holdout decision turns on. I have one per-cell file, PERCELL_F1, which is the v4 file;
it is the right file to use because its numbers are the v5 numbers for F1: the top cell's k, mean and t
match the ranking to sixteen digits (493, 0.12761991884350712, 3.6165257965176507), and the deep pass
showed v5 reproduces v4 at 1e-9. Deduplicated to the 360 distinct cells that the c-buffer defect leaves
(270 X1 + 90 X2), the F1 sweep reads:

    n = 360 distinct cells, mean t -0.304, sd 1.198, min -4.39, max +3.62
    131 cells positive, 229 negative

| threshold | positive observed | expected under noise | negative observed | expected under noise |
| --- | --- | --- | --- | --- |
| t > 1.5 | 25 | 24.1 | 48 | 24.1 |
| t > 2.0 | 10 | 8.2 | 22 | 8.2 |
| t > 2.5 | 3 | 2.2 | 12 | 2.2 |
| t > 3.0 | 2 | 0.5 | 8 | 0.5 |
| t > 3.5 | 1 | 0.1 | 7 | 0.1 |

The positive tail is the noise expectation at every threshold up to 2.5, and its small excess at 3.0 is
not two findings: the two cells are NSXUSD L X1 theta 1.5 at p1 1.5 and at p1 2.0, which is one
configuration at two adjacent risk levels. So the sweep contains one configuration that appears once, at
its own maximum, and no excess anywhere else on the right.

The negative tail is a different object. Eight cells sit below -3 where noise gives half a cell, and seven
below -3.5 where noise gives a tenth of one. They are the high-frequency cells: EURUSD and GBPUSD, mode L,
theta 0.5, 1,500 to 2,400 trades, mean -0.06 to -0.13 R. That is structure, and it is the only structure in
the sweep.

So the answer to the question is that the top cell is what the maximum of a noise sweep looks like, and the
reason is not the multiplicity arithmetic alone. It is that a family with a real edge somewhere would show
an excess in its right tail, and F1 shows none: its right tail is the null's and its left tail is sixteen
times the null's. What F1 actually demonstrates is a set of reliably losing configurations, which is a
finding about cost and parameter range rather than about edge.

One consequence worth carrying: those losing cells are cost-dominated, and the programme's own tick data
says the flat 1.06 basis points is conservative on EURUSD by roughly five times. If the cost is corrected
to the measured spread, the losing tail is the part of the sweep whose sign could move, not the winning
cell. That is where a corrected-cost re-run would produce information.

## Correction to my own earlier arithmetic

The "expected largest of 3,240 independent null statistics is 3.608" figure assumed zero-centred,
independent cells. The per-cell distribution shows both assumptions are wrong: the cells have a mean t of
-0.30 and an sd of 1.20, and adjacent cells share panels, instruments and parameters, so the effective
number of independent tests is far below the row count. The tail comparison above does not need either
assumption, and it gives a clearer answer, so it supersedes the earlier figure as the primary evidence. The
earlier figure is not wrong as arithmetic; it is a weaker test than the one now available.

## The cluster statistic: no producer

Across the 55 Python files I hold, every occurrence of the word cluster is a disclaimer that the statistic
is *not* cluster-aware: f4_sensitivity:5 and :41, f5_sensitivity:5 and :41, percell_stats:4 and :34. No
file computes a cluster statistic, a per-cluster mean or a distinct-entry-day count. The ranking's cluster
column therefore came from something outside this file set, which is a larger finding than a wrong formula:
the number is unattributable.

# Fifteenth pass, 16 December: the left tail is cost, and how much

Second question from the ranking: which cells make up the left tails, and does the loss scale with trade
count the way a fixed per-trade cost implies. F1 is the only per-cell file I hold, and it answers both.

**Composition.** Twelve cells at t below -2.5, and eleven of the twelve are theta 0.5 on the two lowest-
spread majors: EURUSD L (8 cells, 1,381 to 2,408 trades, mean -0.060 to -0.130 R), GBPUSD L (3 cells,
1,503 to 2,285 trades, mean -0.065 to -0.092 R), and one EURUSD S cell. Every one is the tightest-theta,
most-frequently-trading corner of the sweep.

**Scaling.** Within an X1 group the cells differ only in the risk multiplier a, and the cost term is
`1.06e-4 * entry / (a * ATR)`, so it falls as 1/a while a stop exit is still -1 R and a target still +b R.
A cell that is losing its cost therefore improves as a rises, by exactly the change in c/a. Fitting that
two-point difference on the losing groups gives an implied cost of 0.056, 0.142 and 0.047 R per trade at
a = 1 for the three EURUSD theta 0.5 groups, and 0.054 for theta 1.0 p2 1.0.

So for the worst F1 cell, mean net -0.0882 R, the implied cost is about 0.056 R, which puts the mean gross
at about -0.032 R. Two thirds of the loss is cost and one third is the price behaviour of the
configuration. With the programme's own measured EURUSD spread, 0.20 basis points against the assumed
1.06, the cost term falls to about 0.011 R and the cell moves to about -0.043 R: still negative, still the
same corner of the sweep, but roughly half the size.

That is a better result than "the sweep measured cost and nothing else", and it is the one the numbers
support: the tight-theta cells lose about a third of their R on price and two thirds on cost, and a
corrected cost halves the loss without removing it.

**One line to add to the per-cell pass while it is being fixed.** The book already carries `gross_r` and
`cost_r` per trade, so `mean_gross_r` and `mean_cost_r` columns cost nothing and turn the estimate above
into a measurement. Everything I wrote in this section is inferred from a two-point difference across a,
which assumes the gross mean is the same at each a, and it is not exactly, because the trades change with
the stop distance. Two columns remove the assumption.

# Sixteenth pass, 16 December: what the frozen tests cannot see

## The 541st row

It is the header. Each PERCELL file is 543 lines: two comment lines, one header line, and 540 data rows.
Parsing them gives 540 rows in every file, 540 distinct keys, and (F7 aside) 540 distinct results. Whoever
counted 541 counted the header as data. There is no extra row in these six files.

The mechanism that would produce a genuine extra row is worth naming anyway, because it is in the resume
design. percell_stats.py keys its skip-set on `(pair, entry, arm, theta, p1, p2, kk_)` where `kk_` is the
grid's own `k` column. Regenerate the grid, so `k` changes for a cell already in the file, and the same
cell is appended a second time with different numbers and a different key. Both rows stay. The uniqueness
test compares keys and would pass, because the keys differ. That is the shape of a real 541st row, and no
frozen test would catch it.

## The inert-factor check, as asked

Group cells that differ only in one factor, and count the groups whose result signature is identical
across it. A digest is not in the per-cell files, so `(entered, mean_net_r, sd_net_r, t)` stands in for it.

| family | rows | distinct results | theta | p1 (risk or c-buffer) | p2 (target) | mode |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | 540 | 540 | 0 of 180 inert | 0 of 180 | 0 of 180 | 0 of 270 |
| F2 | 540 | 540 | 0 of 180 | 0 of 180 | 0 of 180 | 0 of 270 |
| F3 | 540 | 540 | 0 of 180 | 0 of 180 | 0 of 180 | 0 of 270 |
| F4 | 540 | 540 | 0 of 180 | 0 of 180 | 0 of 180 | 0 of 270 |
| F5 | 540 | 540 | 0 of 180 | 0 of 180 | 0 of 180 | 0 of 270 |
| F7 | 540 | **360** | **90 of 180, all mode L** | 0 of 180 | 0 of 180 | 0 of 270 |

So F7 is the only family with an inert declared factor, and it is exactly the long half: 90 groups, three
theta values each, one book. That agrees with the builder's count. No other family has a dead factor, and
the c-buffer fix is confirmed by the same test: F1 through F5 have 540 distinct results, so no X2 row is a
duplicate of another.

## The mechanism, in one line of each implementation

f7_a_v2.signals: `if (depth>=th) if strict else True:`, with `strict=(mode=='S')` from run().
f7_b_v2: `if (mode=='L') or (lo-l[t]>=th):`.

Both bypass the depth test in mode L. A writes it as a conditional expression and B as an `or`, and they
agree on every cell, which is why the A-versus-B gate passes. That is the gate's blind spot made concrete:
two independently written implementations encoding the same reading of the mode, and no test in the set
able to tell that reading from a shared mistake.

Whether it is a mistake depends on what mode L means. If L is the loose variant by design, then the design
should not sweep theta in the L arm, because the L arm cannot use it. If L is the long side, then the depth
filter is applied to shorts only. Either way the record should say which, because a declared factor that
cannot act is a defect in the design or in the code, and only the reader of the specification can say which.

## The frozen tests, and the failure each cannot see

Every test in the set compares a declaration with another declaration: a label with a constant, a count with
a count, a key with a key, a value with a value. The two that reach the book, the deep pass and the gate,
take their inputs from the record they are testing. Nothing in the set asks whether changing a factor
changes the book, which is the only question that catches F7.

**rows test.** Compares the row count with the grid's. It cannot see 540 rows of the wrong cells: another
panel, another family, the same cell repeated. Identity is not checked.

**panel test.** Compares the `tf` label with a constant. It cannot see a run reading a stale or wrong panel
under the right label, and it cannot see a grid and a gate that disagree about the panel, because each is
compared with the constant rather than with the other. The F7 grid in my file set is 4h while the constant
says 30min, and both tests pass.

**uniqueness test.** Compares keys. It cannot see two rows with different labels and the same book, which
is exactly F7's 270 theta clones, and it cannot see the resumed second row described above.

**factor test.** Asks whether a factor's executed values are distinct. It cannot see a factor that is
recorded distinctly and has no effect. F7's theta passes with three distinct values while theta cannot
change a long-side book.

**X2 completeness test.** Counts group membership. It cannot see whether the X2 wiring was used to produce
the members.

**A-versus-B gate at 1e-9.** Cannot see a shared misreading of the specification (F7's two implementations),
cannot see a runner misroute (both sides receive the same arguments), and in the four families that store
net R rounded to a millionth it cannot see anything below half a millionth.

**strict digest equality.** Not comparable across families, since four round and two do not, and in the
rounded four it has a floor of a millionth.

**deep call-level pass.** Reproduces the record from the record. It cannot see a run whose recorded
parameters differ from the ones it used, because it reads `exec_*` from the row it is testing.

**selftest / negative control.** Shows the deep test can fail on one known-bad runner. It says nothing
about any record test, and nothing about a defect the control does not embody.

**routing verification.** Compares parameters and never quantities, so a run on the wrong panel, cost
constant, module or timeframe passes. Its wiring is derived from the runner rather than from the
preregistration, so a shared misreading passes. Its `exec_panel` is hard-coded in the same table it checks
against, so it agrees with itself.

**The one test that would close the largest gap, and it costs nothing.** For each declared factor, group the
cells that differ only in that factor and require their books to differ. It runs on files already on disk,
takes seconds, and it found F7 in a single pass tonight. It is the only check in reach that asks whether a
factor acted rather than whether it was declared.

# Seventeenth pass, 16 December: which blind spots a file check can close

Three classes. **On disk** means a check that runs tonight on files already written, no re-run. **Spec**
means no file can settle it, because the file and the code agree with each other and the only authority is
the specification text. **Re-run** means the evidence does not exist yet and has to be produced.

## On disk, no re-run

| blind spot | check | what it found tonight |
| --- | --- | --- |
| rows test sees a count, not identity | compare the file's key set with the grid's key set, not just the counts | not yet run; F4 would pass it, because its keys are right and its quantities are stale |
| uniqueness sees keys, not books | group by result signature; identical books under different keys are duplicates | F7: 540 rows, 360 distinct books |
| factor test sees declared values, not effects | group cells differing only in one factor and require the books to differ | F7: theta inert in 90 of 180 groups, all mode L; the other five families clean on all four factors |
| X2 completeness sees membership, not wiring | within X2, trade counts must vary with p1, because a c-buffer changes which trades are taken while a risk multiplier does not | the acceptance test already in use, 2117 / 2019 / 1925 |
| panel test compares each artefact with a constant | compare the two artefacts with each other: grid `n` against gate `k`, per cell | F4 ratio 4.24 and F7 7.53 against 1.001 to 1.002 for the rest, which is a stale grid in both |
| digest equality is not comparable across families | read each implementation's net R expression and record the storage quantum per family | four families store a millionth, two store the full double |
| the resume key can append a second row for one cell | after any resume, the key set and the row count must equal the grid's | not yet triggered; the F4 regeneration is the live risk |
| routing verification hard-codes `exec_panel` in the table it checks | read the panel from the grid row, so the check compares two artefacts | not yet changed |
| the selftest covers one defect class | add one control per class: an inert factor, a duplicate book, a stale grid | not yet written |

## Spec, not a file

The gate's blindness to a shared misreading. F7's two implementations bypass the depth test in mode L, one
as `if (depth>=th) if strict else True` and one as `if (mode=='L') or (lo-l[t]>=th)`, and they agree on all
540 cells. Whether that agreement is correctness or a shared mistake is not in any file: it is a question
for the specification, answered by someone who has read it and not the code. The same applies to the wiring
of grid slots to parameters, which the routing verification takes from the runner.

## Re-run

The deep pass reads `exec_*` from the row it is testing, so a run that used different parameters from the
ones it recorded reproduces perfectly. Closing it needs the deep pass to take its parameters from the grid
row rather than from the results row. That is a change to the deep pass and then a deep pass, which is a
re-run, but a targeted one: the same cells, one parameter source.

A family whose grid is stale needs a re-grid or a re-run before its numbers mean anything. F4 is in that
state now.

## Calibration: what the deep pass does establish

The deep pass is weaker than it was being treated as, and stronger than "it proves nothing". It establishes
that each recorded book reproduces from the recorded parameters, which rules out non-determinism, a
corrupted resume, an implementation that drifted between runs, and a digest computed over something other
than the book. What it cannot establish is that the recorded parameters are the ones that ran. Those are
different claims and the record should make the first, not the second.

## F2's left tail, and a correction to what I told you

108 of 540 cells below t = -3. Composition: EURUSD 33, GBPUSD 32, NSXUSD 19, USDJPY 18, XAUUSD 6; mode S 67
against B 41; arm X2 80 against X1 28; theta spread evenly (38, 43 and 27 of 180 at each level); and p2 1.0
in 87 of the 108. The tail's median trade count is 3,521 against 2,139 for the family, and its median sd is
1.128 against 1.363.

That composition is not a price story. Every feature of it is the corner where the cost term should be
largest: the 1R target has the least payoff per win to absorb a cost, the X2 arm sets its stop from the
invalidation level and so trades tighter than a fixed ATR multiple, the tail trades 65 per cent more often
than the family median, and the two instruments that dominate are the tight-spread majors that trade most.

So the sentence I gave you, "the middle is killed by cost and the tail by price", does not survive this. The
tail's mean is three to six times the family's *median* implied cost, but the tail is precisely the subset
where the implied cost is not the median one. The price-versus-cost split inside the tail is unknown until
mean_cost_r exists per cell, which is stage one of tomorrow's list. Hold the sentence until that column
lands; the honest version tonight is that the whole family is cost-sensitive and the tail is where the cost
should be largest.

# Eighteenth pass, 16 December: what mode L and S mean, from the artefacts

The open question was whether mode L is the loose variant or the long side, and whether any artefact
settles it. It does, three ways, and the answer is loose/strict. No question needs to go to the owner about
the meaning; one design question remains and it is different.

**The parameter is named `strict` everywhere, and bound to `mode=='S'`.** In the frozen original f7_a:12-32,
`signals(o,h,l,c,atr,theta,strict)` takes `strict` and `run` passes `mode=='S'`. The same binding is in
f7_a_v2:36, f1_a (frozen):15 and :28, f1_a_v2, broken_runner:57-58, run_family_v2, percell_stats (which
writes `strict=(entry=='S')`) and every checker. Seven independent files agree on the binding, and the
frozen original is the one that predates the instrumentation.

**Mode cannot be a direction, structurally.** f7_a.signals generates the long signal (`sig=1`, failed break
down) and the short signal (`sig=-1`, failed break up) in the same loop, and the same `strict` flag gates
both. A direction filter cannot gate both directions. So L and S select two readings of the same rule, not
two sides of it.

**In every family, the `mode=='S'` branch adds selectivity.** F1 (frozen, :49-56) adds a swing-proximity
filter; F2 (:49) switches to the rejection construction; F3 restricts to CHoCH signals; F4 (:76, :80) adds a
zone filter; F5 (:64) adds an ordering condition; F7 requires the break to be at least `theta*ATR` deep.
Every one makes S the more selective of the two. L is the loose reading in all six.

## What follows for F7

F7's loose reading is "take every failed break", so there is no threshold for theta to set, and theta cannot
act in the L arm. That is not a code defect: it is what the loose reading of F7's rule is. The defect is in
the grid, which sweeps theta in the L arm anyway, so 270 of the 540 rows are 90 books replicated three
times. The correct statement in the record is therefore narrower and stronger than "not certified, the
specification is unclear":

> F7's grid declares a full theta by mode factorial. The loose reading of F7's rule has no theta threshold,
> so the 270 loose-arm cells are 90 books replicated three times, and F7's effective sample is 360 distinct
> cells. The family ran what it declares; the design swept a factor into an arm that cannot use it.

The design question that stays open is whether the grid should sweep theta in any loose arm, and that is a
question about the preregistration, not about the code.

## One cross-family caution

`mode` is a different modification in every family: a proximity filter in F1, a different construction in
F2, a signal-kind filter in F3, a zone filter in F4, an ordering condition in F5, a depth threshold in F7.
That is coherent under "loose versus strict reading of this family's rule", but it means the factor named
`mode` is not the same factor across families, and no cross-family statement about mode is meaningful. The
ranking should not put mode columns side by side across families as though they measured one thing.
