# Provenance of the code and result files

The originals of several of these files were destroyed when the execution sandbox was wiped on 15
December 2026. What is in this repository is what actually ran, and three files are reconstructions.
This file names each one and says what evidence shows it is faithful. A repository that presents a
reconstruction as an original is the one thing here that could genuinely mislead a reader.

All files are byte-identical to the copies that produced the numbers in [FINDINGS.md](../FINDINGS.md).
Their hashes are in [MANIFEST.sha256](../MANIFEST.sha256) and in
[docs/ARTEFACT-MAP.md](../docs/ARTEFACT-MAP.md).

## Engine and scripts

| file | provenance |
|---|---|
| `engine/engine5.py` | **Partly reconstructed.** Lines 1 to 155 are the recovered original, extracted verbatim from the transcript of the run that produced the trade book. The final ten lines were written by the recovering agent because the original tail did not survive. The engine logic is untouched. The evidence it is faithful: it reproduces the destroyed audit pack exactly, 3,153 / 2,951 / 3,012 / 2,374 trades and +0.0795 / +0.0334 / +0.0384 / +0.2140 net. |
| `engine/m1_lib_fixed.py` | **Not the original.** The original loader was never in any transcript and died with the volume. This is a reimplementation written against the refetched minute panel, and it is the loader the rebuilt book actually ran through. It converts HistData stamps from New York local to Europe/London, sorts, and drops duplicate timestamps. It should be read as the loader that reproduced the book from fresh source files, never as the original. |
| `engine/mkcells.py` | Recovered or written by the recovering agent, and it ran as sent. |
| `engine/ceiling.py` | Recovered or written by the recovering agent, and it ran as sent. |
| `engine/rebuild.py` | Recovered or written by the recovering agent, and it ran as sent. |
| `engine/blocks3.py` | Written on 15 December 2026. It produces the three block tables. |

## What is not here yet

The two independent implementations of every rule are not in this repository. They are the family
modules (`f1_a.py` to `f7_b.py`, each file pair holding an array-construction version and a
sequential-loop version) and the shape modules (`sr/spec.py`, `sr/sr_a.py`, `sr/sr_b.py` and their
`a2`/`b2`/`a3`/`b3` pairs), plus the independent AUDJPY reproduction. Until they are added, the
two-implementation gate cannot be re-run by a reader, and the engine above is the only code present.
This is stated here rather than left to be discovered.

## Absolute paths inside the scripts

`engine5.py` and `ceiling.py` contain absolute paths such as `/downloads/systems`,
`/downloads/audit_pack` and `/downloads/data/hist`. They are inert outside the environment the
programme ran in and reveal nothing. The files are left byte-identical and the paths are noted here
rather than edited, so that the hashes stay honest.

## Result files

| file | provenance |
|---|---|
| `results/book/book4_rebuilt_full.csv` | The rebuilt trade book, 11,490 rows plus a header, sha256 bbe2a129...dcd51. Rebuilt from the refetched minute panel after the wipe, and it reconciles against the reported audit figures. |
| `results/blocks/ceiling_grid.csv` | The ceiling grid, as produced. |
| `results/ledgers/trial_ledger.csv` | The trial ledger, as produced. |

Still to be added: `results/engine-output/` (engine output before cost, every family),
`results/blocks/blocks3.csv`, `results/book/book4_rebuilt.csv`, and the recovered partial ledger with
its note.
