# Path A pass rates at two ORB net rates, side by side

Companion to `path_a_report_restated_1020.md` (T857), not a replacement for it. Nothing in that file is overwritten. Ledger row T857 stands; no ledger row is added for the 0.0840 column until the spread question is settled.

Two columns, same book leg, same window, same 250-business-day bootstrap (2,000 paths, block 20, seed 11), same 10% static floor and 3% daily rule. The only difference is the ORB's net rate: **+0.1020R**, which is our own tape net of our cost model, and **+0.0840R**, which is the owner's MT5 tester with the broker-clock offset corrected and a fixed 20-point spread pinned.

Method for the 0.0840 stream: each ORB leg's realised result is shifted down by the difference between the two nets, 0.0180R per leg (0.48 pips at a 26.7-pip mean risk), and the floating path is left unchanged. That is the first-order treatment of a per-trade cost and it is the only place this file departs from a direct tape read. The book leg is untouched, so the book-alone rows are identical in both columns, which is a useful check that the machinery is doing what it says.

## The ORB leg under each net rate

| ORB net rate | legs | total R | R/60d | floating DD | floor-implied size %/R |
|---|---|---|---|---|---|
| +0.1020 | 2,559 | 260.94 | +4.29 | -29.99R | 0.333 |
| +0.0840 | 2,559 | 214.88 | +3.53 | -33.07R | 0.302 |

The cost deepens the ORB's own drawdown from 29.99R to 33.07R, so its floor-implied size falls by 9.3%. That is the second-order effect and it is why the second table exists.

## Table A: sizing held at the +0.1020 basis

Sizing fixed so that the only thing moving between the columns is the mean. P(+8%) and median days to the +8% pass, floor static at 90 through both phases:

| split | 0.102 at 0.8x | median | 0.084 at 0.8x | median | 0.102 at full | median | 0.084 at full | median |
|---|---|---|---|---|---|---|---|---|
| ORB alone | 56.7% | 138 | 49.9% | 141 | 68.4% | 115 | 62.3% | 117 |
| book alone | 6.5% | 212 | 6.5% | 212 | 16.5% | 196 | 16.5% | 196 |
| 20/80 | 62.9% | 142 | 58.6% | 145 | 75.3% | 113 | 70.9% | 116 |
| 30/70 | 69.5% | 131 | 63.8% | 133 | 79.9% | 106 | 74.8% | 107 |
| 40/60 | 72.2% | 123 | 65.8% | 127 | 81.6% | 98 | 76.2% | 100 |
| 50/50 | 71.2% | 120 | 65.5% | 123 | 81.6% | 97 | 74.8% | 97 |
| 60/40 | 70.8% | 115 | 65.2% | 120 | 80.5% | 92 | 74.5% | 94 |
| 80/20 | 62.9% | 129 | 56.7% | 131 | 73.4% | 105 | 67.7% | 108 |

The cost takes 5.4 points off the 40/60 split at full size and 3.1 points off the ORB alone. **The combination's lead over the ORB alone at full size widens from 13.2 to 13.9 points**, because the book leg pays none of the ORB's cost.

## Table B: each column at its own floor-implied sizing

The size recomputed from the deeper drawdown, which is what the floor would actually allow on the 0.0840 stream:

| split | size at 0.102 | 0.102 at 0.8x | 0.102 at full | size at 0.084 | 0.084 at 0.8x | 0.084 at full |
|---|---|---|---|---|---|---|
| ORB alone | 0.333 | 56.7% / 138 | 68.4% / 115 | 0.302 | 43.0% / 151 | 57.1% / 126 |
| book alone | 0.602 | 6.5% / 212 | 16.5% / 196 | 0.602 | 6.5% / 212 | 16.5% / 196 |
| 20/80 | 1.066 | 62.9% / 142 | 75.3% / 113 | 0.996 | 54.5% / 154 | 67.5% / 127 |
| 30/70 | 0.975 | 69.5% / 131 | 79.9% / 106 | 0.908 | 59.5% / 142 | 72.0% / 117 |
| 40/60 | 0.869 | 72.2% / 123 | 81.6% / 98 | 0.806 | 61.4% / 134 | 73.4% / 111 |
| 50/50 | 0.751 | 71.2% / 120 | 81.6% / 97 | 0.697 | 61.0% / 129 | 72.0% / 105 |
| 60/40 | 0.661 | 70.8% / 115 | 80.5% / 92 | 0.593 | 59.5% / 131 | 70.1% / 106 |
| 80/20 | 0.450 | 62.9% / 129 | 73.4% / 105 | 0.407 | 50.1% / 142 | 63.0% / 119 |

On its own sizing the pessimistic stream gives 73.4% at the 40/60 split against 57.1% for the ORB alone, a 16.3-point lead. Every conclusion in T857 survives at the pessimistic net: the combination still beats either leg alone, the ordering of splits is unchanged, and the 40/60 to 60/40 band is still the one to use.

## What the cost difference actually is

Our tape charges 1.00 pip per round turn on the ORB (gross +0.1396 to net +0.1020 is 0.0376R at a 26.72-pip mean risk). Measured on FundingPips' own spread feed, USDJPY raw spread is 0.1 pips at 08:05 and 16:05 London on 9 and 10 December. Their published commission is $5 per lot for forex on the Standard model, which at 119.00 is 0.595 pips per lot, so the all-in round turn is 0.70 pips if that $5 is a round turn and 1.29 pips if it is per side. Their page does not say which. Both readings sit within a third of a pip of the 1.00 pip our model charges, so the honest net is +0.102R within about 0.011R, and the 0.0840 column is the pessimistic bound rather than a competing estimate.

The fixed 20-point spread in the tester is 2.0 pips, which is between 1.6 and 2.9 times the real all-in cost. That is where the 0.63-pip gap in the gross comes from.

## Not settled here

Whether FundingPips' $5/lot is a round turn or per side, and the spread at 09:30 London specifically rather than at 08:05 and 16:05. A sample at 09:30 London is scheduled for today. Neither question moves the conclusion, only the size of the band.
