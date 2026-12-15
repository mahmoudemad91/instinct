# Hash register

The rule: no run starts without a hashed artefact on disk, and this register holds the hash of the
bytes the run used. A file that is appended to daily is registered by its HEADER hash plus the hash of
its first written block, and is declared append-only from that point, so the register records a
starting state rather than a moving target.

| artefact | sha256 | when | state |
|---|---|---|---|
| PREREGISTRATION.md | 16b748d885691e56f8d735b43022b3d1dd4088ba28324cb3b89f7429e9ec9221 | 11 Dec 2026 07:56 EET | fixed; no arm had a row when hashed |
| forwardA.py (recorder) | 0de8a165c44aec4e82f0bb7141ac5e331c1fe3d3f5008d47d142a05775b941a7 | 11 Dec 2026 08:30 EET | code; per-trade USD/JPY conversion. Supersedes c7e2f5bb (08:27) and ab595bc2 (08:22). |
| line5m.py | 6ab8c4b65422c6aa9a5d6b57dc9b09830c2ef18aa4b856a4ba6706f8368408f7 | 11 Dec 2026 08:22 EET | code; hash re-taken after every change |
| forwardA_5m_log.csv v1 | c0ea609a7922a85ee34303d960d4edc65e950f22e311d771e9ff216639ef20d3 | 11 Dec 2026 08:21 EET | SUPERSEDED 08:27: rebuilt to add coverage_inert. NOT byte-identical to v2: see the v1-to-v2 delta below. |
| forwardA_5m_log.csv v2 | 451f2258d4f86a7b0e47ffe31a585f182e98cb2284b0b3a1ad4314ab76d5941d | 11 Dec 2026 08:27 EET | SUPERSEDED 08:30: rebuilt to convert USD/JPY at the spot on each trade's own date. Retained as forwardA_5m_log.v2.csv. |
| forwardA_5m_log.csv v3 | 42f3ee94b1efe03d1c89d3e91aa2f19cd34df949c95aead8187ee1dafec51e0f | 11 Dec 2026 08:30 EET | CURRENT. 767 rows, 13 labels / 10 distinct trade sets x 59 weekday sessions, 2026-09-21..2026-12-10 (every weekday, none missing). APPEND-ONLY FROM HERE. |
| forwardA_5m_log.csv v3, header line | 5cea71be0e7bd88e1e49b19a51ff8ece0649365542cd357d6801574c5620a899 | 11 Dec 2026 | header with the usdjpy_source column; check this first |
| METHOD_NOTES.md section 18, first issue | 44d65f9dcb13d07b6144a312a704f53bdcb6107266d6a26e8c013b0109b27af2 | 11 Dec 2026 08:22 EET | the declaration as first written, before the comparability paragraph and the coverage answer. Historical anchor only. |
| METHOD_NOTES.md, whole file, v2 issue | 43a86d04c1f45a6ea0fae48aa4fab4c75f913696c577bca357cef9bc15a635dc | 11 Dec 2026 08:28 EET | sections 1-18 including the coverage answer and the ten-trade-sets paragraph |
| METHOD_NOTES.md, whole file, CURRENT | 5fd00234ecba5b61dc332ab7554b8f62347748b1238e2cff06df04f7b1dc430a | 11 Dec 2026 08:31 EET | adds the USD/JPY conversion rule to section 18 |

HASH CONVENTION, stated because two correct answers exist and a checker must know which it holds:
every hash of a line of text here includes that line's trailing newline. The header line of v1 hashed to
cf4085d0 WITH its newline and 9d7272a2 WITHOUT it; v2's header hashes to d67dc4b7 with and
16c4e2b7 without. Both are true; the register uses the first.
A check that strips the newline and gets 9d7272a2 has not found a rewritten schema.

Verification of the append-only file: the header hash must still match, and the first 767 data rows
must still hash to the block above when taken as the first 768 lines. Any change to those bytes is a
rewrite of the starting state and has to be reported as one.

## v1 to v2 delta, stated exactly, because "byte-identical" is the phrase that stops the next person checking

Gross R, entry, stop, exit, direction and status are identical on all 767 rows. No trade moved.
177 rows differ outside the new coverage_inert column, all of them GBPJPY, because the USD/JPY
conversion constant was a LIVE SNAPSHOT: forwardA.py called yahoo_bars("JPY=X", rng="1d") and took the
last one-minute close at build time. v1 was built at 08:21 and carried 161.473; v2 was built at 08:27
and carried 161.462. Same code, a different minute, a different constant applied to all 59 sessions.
That is the defect section 18 now closes, not a bookkeeping slip.
  usdjpy        moved on all 177 GBPJPY rows
  cost_bp_worst moved on 1 row
  cost_R_worst  moved on 173 rows, by 1e-6 to 5e-6 R
  net_R_worst   moved on 173 rows, by 1e-6 to 5e-6 R
  lots          0.224 to 0.223 on 2026-12-09 gbpjpy_r30
  lots_ownsd    0.040 to 0.039 on the 2026-11-18 trade
