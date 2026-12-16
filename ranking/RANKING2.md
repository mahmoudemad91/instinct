# The distribution, then the maximum

F1 | 540 rows, 540 distinct books | mean t -0.275 sd 1.190 | above +2 17 (null 12.3), +2.5 6 (3.4), +3 3 (0.7) | below -2 31 (12.3), -2.5 20 (3.4), -3 12 (0.7) | best NSXUSD L X1 th1.5 p1 1.5 p2 1.0 t +3.617, 493 trades, mean +0.127620 (gross +0.140892, cost 0.013272), 488 entry days | extent full 540 of 540 (--deep-all) | grid current | arithmetic failures 0
F2 | 540 rows, 540 distinct books | mean t -1.552 sd 1.832 | above +2 9 (null 12.3), +2.5 1 (3.4), +3 0 (0.7) | below -2 208 (12.3), -2.5 143 (3.4), -3 108 (0.7) | best XAUUSD B X1 th0.5 p1 2.0 p2 1.0 t +2.730, 1284 trades, mean +0.052049 (gross +0.063194, cost 0.011145), 1257 entry days | extent 20 of 540, one per stratum | grid current | arithmetic failures 0
F3 | 540 rows, 540 distinct books | mean t -0.375 sd 1.086 | above +2 10 (null 12.3), +2.5 2 (3.4), +3 0 (0.7) | below -2 36 (12.3), -2.5 16 (3.4), -3 4 (0.7) | best NSXUSD L X1 th0.0 p1 1.5 p2 2.0 t +2.880, 1470 trades, mean +0.088106 (gross +0.101972, cost 0.013866), 1439 entry days | extent 20 of 540, one per stratum | grid current | arithmetic failures 0
F4 | 540 rows, 540 distinct books | mean t -0.928 sd 1.013 | above +2 0 (null 12.3), +2.5 0 (3.4), +3 0 (0.7) | below -2 74 (12.3), -2.5 37 (3.4), -3 19 (0.7) | best EURUSD L X1 th1.0 p1 2.0 p2 2.0 t +1.674, 1525 trades, mean +0.043007 (gross +0.062927, cost 0.019920), 1434 entry days | extent 20 of 540, one per stratum | grid STALE: predates the 16 Dec re-specification, ratio 4.24 | arithmetic failures 0
F5 | 540 rows, 540 distinct books | mean t -0.760 sd 0.855 | above +2 0 (null 12.3), +2.5 0 (3.4), +3 0 (0.7) | below -2 36 (12.3), -2.5 10 (3.4), -3 4 (0.7) | best USDJPY S X1 th5.0 p1 1.5 p2 3.0 t +1.725, 979 trades, mean +0.080275 (gross +0.106653, cost 0.026378), 962 entry days | extent 20 of 540, one per stratum | grid current | arithmetic failures 0
F7 | 540 rows, 360 distinct books | mean t -6.452 sd 4.325 | above +2 0 (null 12.3), +2.5 0 (3.4), +3 0 (0.7) | below -2 469 (12.3), -2.5 454 (3.4), -3 417 (0.7) | best XAUUSD S X1 th1.0 p1 2.0 p2 3.0 t +0.646, 584 trades, mean +0.033209 (gross +0.063947, cost 0.030738), 565 entry days | extent 20 of 540, one per stratum | grid STALE: pre-rebuild 4h runs, ratio 7.53 | arithmetic failures 0

FAMILY-LEVEL LOCATION (the headline): mean t across the family, its standard error, and the z that follows.
  F1: mean t -0.275, sd 1.190, 540 cells, standard error 0.051, z -5.4
  F2: mean t -1.552, sd 1.832, 540 cells, standard error 0.079, z -19.7
  F3: mean t -0.375, sd 1.086, 540 cells, standard error 0.047, z -8.0
  F4: mean t -0.928, sd 1.013, 540 cells, standard error 0.044, z -21.3
  F5: mean t -0.760, sd 0.855, 540 cells, standard error 0.037, z -20.7
  F7: mean t -6.452, sd 4.325, 540 cells, standard error 0.186, z -34.7
  Standard errors assume the cells are independent, which they are not: cells share panels and adjacent
  parameter values, so these z values are an upper bound on the evidence. The statement that survives
  either way is that no family is centred at zero.

TOTAL: 3240 rows, 3060 distinct books. Expected largest two-sided null statistic among 3060 draws: 3.593. Expected count at or beyond the observed maximum 3.617: 0.91.


## F7

F7's grid declares a full theta by mode factorial. The loose reading of F7's rule has no theta threshold, so the 270
loose-arm cells are 90 books replicated three times and the family's effective sample is 360 distinct cells. The
family ran what it declares; the design swept a factor into an arm that cannot use it. Its panel is the declared
30min and its gross mean is slightly positive (best cell gross +0.063947 against cost 0.030738), so it is
cost-dominated rather than broken. Effective sample 360 of 540 rows.

## Two cost sentences, not one

F7's worst cell is cost-dominated with a positive gross: 16,190 trades, gross +0.008065 R, cost 0.280418 R, net
-0.272353 R. The family loses because a fixed 1.06 basis point charge is 0.28 R when the stop is small, not because
its trades are wrong. The F1 cell quoted elsewhere is the opposite case: EURUSD loose X1 theta 0.5 a 1.0 b 1.0,
2,408 trades, gross -0.046963 R, cost 0.041226 R, net -0.088189 R, negative before cost. One is a cost artefact, the
other is a losing rule, and they must not be grouped under one description.

## What the family-level z values are and are not

They assume the cells are independent, which they are not: cells share panels and adjacent parameter values. They are
an upper bound on the evidence, and the statement that survives either way is that no family is centred at zero.
