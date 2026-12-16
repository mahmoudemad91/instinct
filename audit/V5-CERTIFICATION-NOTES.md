# v5 certification notes: what the numbers do and do not establish

## The F1/F3 strict-equality contrast, both sentences

Bit identity of the two implementations is not something this programme can rely on across families: it holds
for F3's pair and fails for F1's. Equality to 1e-9 is the standard applied to every family, and a family's
strict-equality count measures that pair's arithmetic, not the method's numerical stability.

Sentence two: for F1 the row digest cannot by itself separate a different result from the same result computed
along a different float path, which is why the divergence probe was run before any ranking was computed.

## The divergence probe (F1, three cells, both readings)

Method: take a non-identical cell, run both implementations with the row's recorded exec_* values, compare the
two books trade by trade over all six fields.

- EURUSD L X1 theta 0.5 a 1.0 b 1.0, 2408 trades: only `net_r` differs, in 2399 of 2408 trades. First
  divergence at trade 0: -1.032755479484159 vs -1.0327554794841585, difference 4.44e-16 (one unit in the last
  place). Largest difference over the book 9.02e-14. Every entry_ts, entry_px, exit_ts, exit_px and exit_reason
  is identical in all 2408 trades.
- EURUSD S X1 theta 0.5 a 1.5 b 1.0, 684 trades: only `net_r`, 680 of 684 trades, first at trade 0 with
  2.06e-16, largest 4.29e-14. All event fields identical.
- The strict-0 set is exactly the X1 arm (270 cells, both readings); all 270 X2 cells are strict-identical.

## The cause, measured rather than inferred

Not the ATR seed. `f1_a_v2.atr_wilder` and `f1_b_v2.atr_series` return bit-identical arrays on the EURUSD 4h
panel: 0 of 25,724 entries differ, and atr[14] is the same double in both (0.0055857142857142572448). The seed
disagreement the auditor measured on independent draws does not occur on this panel.

The cause is one line, and it is why the divergence is confined to the X1 arm by construction:

- `f1_a_v2.py`, X1 branch: `stop=entry-a*A` then `risk=abs(entry-stop)`. Risk is recovered as the exact
  difference between the entry and the stop it will use, so the two sides differ only in which rounding of the
  same quantity they carry into the R denominator.
- `f1_b_v2.py`, X1 branch: `risk=a*atr[t]` then `stop=entry-risk*s`. Risk is the product itself.
- Both files, X2 branch: `stop=inv-cbuf*atr[t]` then `risk=abs(entry-stop)`. The same expression on both sides.

Measured on EURUSD 4h theta 0.5: X1 with a 1.0 gives 2400 of 2408 trades with differing risk_dist and 2399 with
differing net_r; X2 with cbuf 0.75 gives 0 differing risk_dist and 0 differing net_r in 1862 trades. Trade 0 X1
risk 0.0044577274489483453834 vs 0.0044577274489483471182, net -1.0327554794841589114 vs -1.0327554794841584673.
Trade 0 X2 risk and net_r are identical to the last bit.

Consequence: same trades, same entries, same exits, same exit reasons; net R differs by about one unit in the
last place, largest 9.02e-14 over a 2408-trade book. Nothing moved by more than rounding, and no exit changed
hand. The digest is a function of the book, so a changed book changes the digest; for F1 an equivalent book can
also change it, so an F1 digest mismatch is not by itself evidence of a change, and the 1e-9 comparison is what
decides.

## The X1 formulation difference is a strength, not a caveat

The two sides reach the same stop by different arithmetic in X1 and by the same arithmetic in X2, so the X1
comparison is the harder test, because an agreement between two implementations that shared the route would be
partly tautological. A reader who assumed both sides compute the same quantity the same way would be wrong in
X1, and that is worth knowing before they cite the agreement.

## Reproducing a cell

Every cell can be recomputed from its own row's recorded parameters, which checks the record against itself. It
cannot detect a run that used different parameters from the ones it recorded.
