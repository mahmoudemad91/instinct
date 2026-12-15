# Hash register

The rule: no run starts without a hashed artefact on disk, and this register holds the hash of the
bytes the run used. A file that is appended to daily is registered by its HEADER hash plus the hash of
its first written block, and is declared append-only from that point, so the register records a
starting state rather than a moving target.

| artefact | sha256 | when | state |
|---|---|---|---|
| PREREGISTRATION.md | 16b748d885691e56f8d735b43022b3d1dd4088ba28324cb3b89f7429e9ec9221 | 11 Dec 2026 07:56 EET | fixed; no arm had a row when hashed |
| forwardA.py (recorder) | c7e2f5bbc1b650e4cfc671e7cc11111aa6c6237c8766c85ebf9b7794e2607b4a | 11 Dec 2026 08:27 EET | code; adds coverage_inert. Supersedes ab595bc2 (08:22). |
| line5m.py | 6ab8c4b65422c6aa9a5d6b57dc9b09830c2ef18aa4b856a4ba6706f8368408f7 | 11 Dec 2026 08:22 EET | code; hash re-taken after every change |
| forwardA_5m_log.csv v1 | c0ea609a7922a85ee34303d960d4edc65e950f22e311d771e9ff216639ef20d3 | 11 Dec 2026 08:21 EET | SUPERSEDED 08:27 the same day: rewritten to add the coverage_inert column. Kept as the record of what was first written; the trade set is byte-identical in v2. |
| forwardA_5m_log.csv v2, first written block | 451f2258d4f86a7b0e47ffe31a585f182e98cb2284b0b3a1ad4314ab76d5941d | 11 Dec 2026 08:27 EET | 767 rows, 13 labels / 10 distinct trade sets x 59 weekday sessions, 2026-09-21..2026-12-10 (every weekday, none missing). APPEND-ONLY FROM HERE |
| forwardA_5m_log.csv v2, header line | d67dc4b7d8421bd8683b7361cdf1f2ce6758fe612ef8e01d549681c1db71ca9b | 11 Dec 2026 | includes the new coverage_inert column; check this first |
| METHOD_NOTES.md section 18 | 44d65f9dcb13d07b6144a312a704f53bdcb6107266d6a26e8c013b0109b27af2 | 11 Dec 2026 08:22 EET | the 5m declaration as first written, before the comparability paragraph |

HASH CONVENTION, stated because two correct answers exist and a checker must know which it holds:
every hash of a line of text here includes that line's trailing newline. The header line of v1 hashed to
cf4085d0 WITH its newline and 9d7272a2 WITHOUT it; v2's header hashes to d67dc4b7 with and
16c4e2b7 without. Both are true; the register uses the first.
A check that strips the newline and gets 9d7272a2 has not found a rewritten schema.

Verification of the append-only file: the header hash must still match, and the first 767 data rows
must still hash to the block above when taken as the first 768 lines. Any change to those bytes is a
rewrite of the starting state and has to be reported as one.
