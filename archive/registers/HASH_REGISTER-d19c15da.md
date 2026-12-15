# Hash register

The rule: no run starts without a hashed artefact on disk, and this register holds the hash of the
bytes the run used. A file that is appended to daily is registered by its HEADER hash plus the hash of
its first written block, and is declared append-only from that point, so the register records a
starting state rather than a moving target.

| artefact | sha256 | when | state |
|---|---|---|---|
| PREREGISTRATION.md | 16b748d885691e56f8d735b43022b3d1dd4088ba28324cb3b89f7429e9ec9221 | 11 Dec 2026 07:56 EET | fixed; no arm had a row when hashed |
| forwardA.py (recorder) | ab595bc29ff971f929137ba34306310b4d65d74571a880c3fa410bee988d9b3e | 11 Dec 2026 08:22 EET | code; hash re-taken after every change |
| line5m.py | 6ab8c4b65422c6aa9a5d6b57dc9b09830c2ef18aa4b856a4ba6706f8368408f7 | 11 Dec 2026 08:22 EET | code; hash re-taken after every change |
| forwardA_5m_log.csv (first written block) | c0ea609a7922a85ee34303d960d4edc65e950f22e311d771e9ff216639ef20d3 | 11 Dec 2026 08:21 EET | 767 rows, 13 arms x 59 sessions, 2026-09-20..2026-12-10. APPEND-ONLY FROM HERE |
| forwardA_5m_log.csv (header line) | cf4085d09f050977c4026e6ee2b8ca7d52ca80ab4344cab0f4b865393fe53dcf | 11 Dec 2026 | the schema must never change under the data; check this first |
| METHOD_NOTES.md section 18 | 44d65f9dcb13d07b6144a312a704f53bdcb6107266d6a26e8c013b0109b27af2 | 11 Dec 2026 08:22 EET | the 5m declaration as first written, before the comparability paragraph |

Verification of the append-only file: the header hash must still match, and the first 767 data rows
must still hash to the block above when taken as the first 768 lines. Any change to those bytes is a
rewrite of the starting state and has to be reported as one.
