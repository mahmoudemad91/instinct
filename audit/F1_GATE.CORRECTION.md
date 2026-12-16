# Correction to the F1 gate notes

The stage 3 F1 gate records 540 cells, gate strict 270/540, gate at 1e-9 540/540, maximum absolute
net R difference 1.53e-12, bias scattered in the 270 that differ.

**The explanation given for that split on 16 December at about 10:00 was wrong and is withdrawn.** It
said the 270/540 split was float rounding landing near half the cells by chance, and that the even
135-per-group structure was the coincidence. The split is structural, not chance.

The structure: the F1 grid carries 270 distinct configurations, each appearing twice, once labelled
entry L and once entry S. f1_a_v2's run() takes no entry-mode argument and the stage 3 runner passes
none, so the two labelled copies of a configuration run identical code on identical data. A
configuration whose two implementations agree exactly produces two strict passes; a configuration
whose two implementations differ in the last bits of the floating-point arithmetic produces two
strict failures. 135 configurations differ and 135 do not, which is 270 strict failures and 270 strict
passes out of 540 cells, with the failures arriving in pairs.

So the even split is a consequence of the duplication, and the "chance" reading was ours and wrong.
The mechanism found for why the two implementations differ at 1.53e-12 is not in question and is
unaffected by this correction.

This correction does not reinterpret the gate result. It records that the result was described with
the wrong explanation, and the pre-registration reconciliation (F1 declares entry readings E1 and E2
in CLEAN_SWEEP_PREREG.md lines 112-115, the grid carries the label, and the implementation does not
consume it) is what governs what F1 is.
