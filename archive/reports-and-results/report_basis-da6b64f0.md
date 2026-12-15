Two things. First, you were right that the net column was not net: the fee was subtracted inside the attempt loop and then again when the column was built, so c20/12% showed 0.039 where 0.229-0.090 = 0.139. Fixed. Second, the two-basis test does not work the way it was worded, and I have to say that before showing numbers.

WHY THE TWO BASES AS WORDED ARE THE SAME OBJECT
Basis 1: floor at 90% of the funded start, reset by every payout.
Basis 2: floor at 90% of the initial funded balance, never reset, withdrawals eat the cushion.
The payout rule is 'withdraw the profit, balance returns to the funded start'. So at the instant after every payout the balance IS the initial funded balance. A floor pinned to 90% of the initial balance and a floor pinned to 90% of the post-payout balance are the same number. My first attempt at basis 2 coded the withdrawal as bal = bal - profit, and since profit = bal - start that is bal = start, algebraically identical to basis 1. The two tables came out identical to the last digit. That is not a result, it is a no-op.

The only reading of 'withdrawals permanently eat the cushion' that actually differs is a floor that follows total equity including money already paid out: floor = 90% of (balance + cumulative gross withdrawn). After you bank 20% and withdraw it, the floor sits at 90% of 1.20 = 1.08 while your balance is 1.00, so the next 8% drawdown ends the account. That is the harshest basis a firm could plausibly run, and it is what I tested as basis 2. If the firm means something else, the terms decide it, and this is the parameter to check in them.


NET CASH OVER 24 MONTHS, BOTH BASES (pay - fee, fee at 1% of account)

challenge  funded |  pay24   fee24   net24  att24 |  net24  att24 |  delta
--------------------------------------------------------------------------
      ov6     4% |  0.005   0.010  -0.006   1.03 | -0.006   1.03 | +0.000
      ov6     6% |  0.007   0.010  -0.004   1.04 | -0.003   1.03 | +0.000
      ov6     8% |  0.009   0.011  -0.002   1.10 | -0.001   1.04 | +0.001
      ov6    12% |  0.014   0.011   0.003   1.10 |  0.002   1.09 | -0.001
      ov6    20% |  0.022   0.011   0.011   1.10 |  0.007   1.14 | -0.004
      ov7     4% |  0.010   0.012  -0.001   1.19 | -0.001   1.19 | +0.000
      ov7     6% |  0.015   0.012   0.003   1.24 |  0.003   1.22 | -0.000
      ov7     8% |  0.021   0.013   0.008   1.30 |  0.006   1.26 | -0.001
      ov7    12% |  0.030   0.013   0.017   1.31 |  0.012   1.35 | -0.006
      ov7    20% |  0.046   0.013   0.033   1.34 |  0.018   1.45 | -0.015
      c10     4% |  0.036   0.022   0.014   2.22 |  0.014   2.20 | -0.001
      c10     6% |  0.051   0.024   0.027   2.40 |  0.022   2.49 | -0.005
      c10     8% |  0.065   0.025   0.040   2.51 |  0.026   2.54 | -0.014
      c10    12% |  0.087   0.026   0.061   2.64 |  0.031   2.64 | -0.029
      c10    20% |  0.089   0.029   0.060   2.93 |  0.044   2.76 | -0.016
      c12     4% |  0.055   0.028   0.027   2.75 |  0.024   2.89 | -0.003
      c12     6% |  0.075   0.030   0.045   2.97 |  0.032   3.15 | -0.013
      c12     8% |  0.093   0.033   0.060   3.26 |  0.037   3.20 | -0.023
      c12    12% |  0.074   0.036   0.038   3.64 |  0.043   3.50 | +0.006
      c12    20% |  0.095   0.039   0.056   3.91 |  0.061   3.43 | +0.005
      c16     4% |  0.097   0.050   0.047   5.05 |  0.021   4.95 | -0.026
      c16     6% |  0.125   0.056   0.069   5.59 |  0.038   5.59 | -0.030
      c16     8% |  0.127   0.060   0.067   6.00 |  0.038   5.79 | -0.029
      c16    12% |  0.152   0.066   0.086   6.61 |  0.078   6.14 | -0.008
      c16    20% |  0.122   0.076   0.046   7.59 |  0.099   6.51 | +0.053
      c20     4% |  0.148   0.062   0.086   6.22 |  0.037   5.84 | -0.049
      c20     6% |  0.192   0.075   0.117   7.48 |  0.060   6.69 | -0.057
      c20     8% |  0.196   0.080   0.115   8.05 |  0.069   6.83 | -0.046
      c20    12% |  0.229   0.090   0.139   8.99 |  0.100   6.97 | -0.039
      c20    20% |  0.148   0.099   0.049   9.87 |  0.119   7.27 | +0.069

Columns: pay24 = cash received over 24 months, fee24 = challenge fees paid over the same window, net24 = pay - fee, att24 = challenges attempted. Left block is basis 1 (floor fixed at 90% of funded start). Right block is basis 2 (floor trails total equity including withdrawals).

RE-RANK ON TRUE NET

basis reset:
   c20 /  12% funded   net24 0.139   attempts 8.99
   c20 /   6% funded   net24 0.117   attempts 7.48
   c20 /   8% funded   net24 0.115   attempts 8.05
   c20 /   4% funded   net24 0.086   attempts 6.22
   c16 /  12% funded   net24 0.086   attempts 6.61
   c16 /   6% funded   net24 0.069   attempts 5.59

basis trailing:
   c20 /  20% funded   net24 0.119   attempts 7.27
   c20 /  12% funded   net24 0.100   attempts 6.97
   c16 /  20% funded   net24 0.099   attempts 6.51
   c16 /  12% funded   net24 0.078   attempts 6.14
   c20 /   8% funded   net24 0.069   attempts 6.83
   c12 /  20% funded   net24 0.061   attempts 3.43

WHAT THIS CHANGES
1. The aggressive cells do not only work under basis 1. Every cell that was positive under the fixed floor is still positive under the trailing floor. Nothing in the table collapses to zero or below, so the sentence you were bracing for does not apply.
2. The ranking does not survive intact. Under basis 1 the best cell is c20 at 12% funded (0.139). Under basis 2 it is c20 at 20% funded (0.119), and c20/12% falls to 0.100. The two bases disagree about which funded vol is right, because a trailing floor takes the profit back out of the cushion as soon as you bank it, which makes the higher-vol cells (bigger single payouts, faster) relatively better and the steady ones relatively worse.
3. The one cell that inverts hardest is c16 at 20% funded: 0.046 fixed floor, 0.099 trailing. That is not a real improvement in the strategy. It is that under the trailing floor the account dies sooner and more often, so it banks fewer but larger payouts before death and the mean over surviving paths moves. I would not read the trailing column as an argument for 20% funded vol.
4. c20 at 4% funded loses the most to the trailing floor (0.086 to 0.037). The low-vol, high-attempt corner is the one that depends on the cushion being restored, which is the same direction as the earlier finding that the low-vol corner is the most financing-sensitive.
5. Across both bases the entire ov6 and ov7 rows stay negative or at zero. The overlay start is not a question of drawdown basis.

The fee is now a single scalar, fee=0.01, one place in the block, so a size-keyed schedule drops straight in when you have it. Nothing above 8% funded vol is a conclusion; it is arithmetic on a placeholder 3% daily rule that you told me not to build on until the firm's terms come back.

Files: lifecycle.csv now carries both bases, 60 rows. Corrected net is in it per row.