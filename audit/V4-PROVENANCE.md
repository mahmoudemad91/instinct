# v4 gate files: what produced them, and how a v4 row is identified

Status: NOT TO BE CITED as call-level evidence. The F1 and F3 v4 rows stand at the record level only; the
call-level count produced against them is withdrawn.

The rows in `F1v4_GATE.csv` and `F3v4_GATE.csv` were produced by the pre-A-73 revision of `run_family_v2.py`.
That revision hashed the book as a summary: exit-reason counts, the net R sum to six decimals, and the first
and last exit timestamp. It had no `digest_version` column. I overwrote that file in place, which destroyed it;
that was my error and it is recorded as such.

Identified by shape, not by hash: a v4 row's `book_digest` is a readable summary string such as
`stop=1261;target=1147|-212.358031|2010-03-12 12:00:00+00:00|2025-12-31 08:00:00+00:00`, not a 32-hex digest,
and the row has no `digest_version` field. A v5 row carries `v3-<8 hex>` in `digest_version` and a 32-hex
`book_digest`.

`run_family_v2.v4-summary.py` is a reconstruction of that revision, not the original bytes: same file with
`digest()` restored to the summary definition and the `digest_version` column removed. It is verified by
reproducing v4 digests exactly: the first three F1v4 rows reproduce byte-identical `book_digest` strings
(EURUSD L X1 theta 0.5, three b values, 3 of 3). sha256 of the reconstruction is in the report that carried it.

A summary digest cannot separate two books that share counts, sum and endpoints. That is why the v4 call-level
result is withdrawn, and why the v5 runs hash every trade.
