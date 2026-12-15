TASK ONE. Return per unit of gross notional, 2018-2026. Returns are after spread and
commission, BEFORE financing, so they compare directly to the 1.5% line. 1R = 0.5% of
equity; gross notional time-averaged over each book's own trade timestamps.

  book                    ann%    vol%  sharpe  notional%  per-notional%   vs 1.5   corr
  ----------------------------------------------------------------------------------------------
  S15 XS mom crypto        10.95   41.12    0.27      100.0         10.95   survives  +0.17
  S3_chandelier_f0.25      11.89    3.86    3.08      128.1          9.28   survives  +0.00
  S3 stops>=20bp (n=241)    4.62    2.84    1.62       74.5          6.20   survives  +0.02
  S11_rsi2                  0.73    1.51    0.48       12.6          5.79   survives  +0.13
  IBS (mtm)                 5.05   11.38    0.44      101.4          4.98   survives  +0.81
  PAIR carry+IBS            3.84    4.98    0.77       97.7          3.93   survives  +1.00
  carry 4-major XS          3.68    3.96    0.93      100.0          3.68   survives  -0.12
  carry                     3.27    4.35    0.75       96.0          3.41   survives  +0.69
  carry10 XS                2.96    3.89    0.76      100.0          2.96   survives  -0.07
  S13_tsmom                 3.27    4.61    0.71      187.8          1.74   survives  -0.02
  trend 6m 1x               1.23    6.33    0.19      100.0          1.23   DEAD      +0.01
  S15 XS mom equity         0.71    4.53    0.16      100.0          0.71   DEAD      -0.12
  S2_turtle55_20            0.41    0.97    0.42       76.9          0.53   DEAD      +0.07
  S4_turtle_soup+1         -0.18    1.73   -0.10       45.5         -0.39   DEAD      +0.01
  S15 XS mom FX            -1.21    6.70   -0.18      100.0         -1.21   DEAD      +0.10
  S15 XS mom all 2x        -2.09   10.24   -0.20      100.0         -2.09   DEAD      +0.04
  S15 XS mom comm          -5.24   16.33   -0.32      100.0         -5.24   DEAD      -0.07
  S1_turtle20_10           -6.03    1.44   -4.19       79.5         -7.57   DEAD      +0.02

STRUCTURALLY DEAD (per-notional under the 1.5% financing line, cannot be rescued by weighting):
  trend 6m 1.23%, S15 XS momentum on equities 0.71%, S2 Turtle 55/20 0.53%, S4 Turtle Soup+1 -0.39%,
  S15 XS momentum FX -1.21%, S15 XS momentum all-asset 2x -2.09%, S15 XS momentum commodities -5.24%,
  S1 Turtle 20/10 -7.57%. Session books S5/S6 (Ranaldo GMT blocks) are also dead at t -9.87 and -7.89
  and negative per unit of notional; their legs are intraday blocks, so their notional is bounded by
  the block rather than by a stop and I have not put them through the same machinery.

SURVIVE: carry 3.41%, carry 4-major 3.68%, carry10 2.96%, IBS 4.98%, the pair 3.93%, S13 12m TSMOM
1.74%, S11 RSI2 5.79%, S3 with stops >= 20bp 6.20%, S15 crypto 10.95% (at 41% vol).

YOUR TREND ARITHMETIC IS CONFIRMED. Trend earned 1.23%/yr on the 2018-2026 window. As a 1x book that
is 1.23% per unit of notional against 1.5%; at your 123% notional it is 1.0%. Dead either way. The
full 25-year history is 3.49%/yr, so trend was a real factor once and has not been one since 2018.

ONE CONFLICT I HAVE NOT RESOLVED: S3 Turtle Soup. Raw it shows 11.89%/yr, Sharpe 3.08, but that is
driven by trades with sub-20bp stops whose notional runs to 6x. Dropping those, it is 4.62%/yr,
Sharpe 1.62, 6.20% per notional. That still clears the screen, while the programme's own ledger
records S3 as dead once tiny stops are rejected. Two of my own measurements disagree and I am not
going to pick one. It matters because S3 is the biggest weight in the task-three optimum.

NOT IN MY HANDS: range break, session effects, weekend gap, daily reversion, breadth, entry
confirmation. Those are sibling tasks and their result files are not in this programme's directory.
I can only screen what this programme built. If you want them in the same table, send the files.
TASK TWO. VALUE OFF PPP.
Source: World Bank PA.NUS.PPP, PPP conversion factor GDP (LCU per international dollar),
annual 1990-2025, 10 currencies plus the US numeraire. The euro-area aggregate is not in that
indicator, so EUR is proxied by Germany. The factor for year Y is used from 1 July of Y+1, so
no lookahead. Signal = log(fair USD per LCU / spot).

Cross-sectional: long the cheapest third, short the richest third, monthly, gross notional 1.0
(0.5 each side), 2.5bp per leg per rebalance.

  variant              window   n    ann      vol    sharpe  t      edge vs matched null
  XS value             2018+   103  -0.28%   6.82%  -0.04  -0.42   +0.07%/yr (null se 1.98)
  XS value             full    432  -0.36%   7.36%  -0.05  -1.02
  TS value             2018+   103  +0.10%   5.83%  +0.02  +0.18   +0.09%/yr (null se 1.42)
  TS value             full    432  -0.45%   4.69%  -0.10  -1.98

Value is dead. Not "no edge in the last eight years": no edge in 36 years of PPP data, in either
construction, and the edge over a matched demeaned null is under 0.1%/yr with a standard error of 2.
Correlation to the pair is +0.60 monthly (0.59 to IBS, 0.33 to carry), so even a live version would
have been a poor diversifier. That is the hole closed with a number.

TASK THREE. MAX-SHARPE WITH FINANCING INSIDE THE OBJECTIVE.
In notional units each stream carries mu_i - 1.5% per unit of notional, so n* ∝ Sigma^-1 (mu - 1.5%).
2018-2026 daily, streams at the Swing commission.

  stream        ann/notional   vol     net sharpe
  carry            4.32%      4.18%      0.675
  IBS              5.36%     12.71%      0.304
  trend            3.94%      6.50%      0.376
  S3_soup          7.69%      3.28%      1.886
  S11_rsi2         0.75%      1.54%     -0.486
  S13_tsmom        3.43%      5.15%      0.375

  subset                                net Sharpe   weights
  all six                                 1.611      S3 +44%, S11 -32%, carry +12%, S13 +7%, trend +4%, IBS +2%
  without S3 and S11                      0.835      carry 51%, S13 26%, trend 15%, IBS 8%
  carry + IBS + trend                     0.754      carry 71%, trend 19%, IBS 10%
  carry + IBS (the pair)                  0.714      carry 89%, IBS 11%
  current inverse-vol pair (75/25)        0.658      -

It beats 0.425 on every subset, including the two-stream one. The largest single improvement is not a
new stream: it is that the inverse-vol weights over-weight IBS by roughly three times what the
financing-adjusted objective wants. Financing is charged per unit of notional, IBS deploys 101%
notional to earn 5.36% and carry deploys 96% to earn 4.32%, so at the margin IBS is the expensive leg
and the hand-picked 62/38 or 72/28 is not the optimum.

THE CAVEAT THAT MATTERS: the weights are in-sample and most of them are not stable. Half-sample:
carry +11.5% then +20.4% (stable), IBS -0.4% then +12.4%, trend +2.4% then -5.1% (flips),
S13 +6.8% then -13.4% (flips), S11 -43% then -7% (flips). Only carry has a weight that survives the
split. So the 0.835 is a fit, and the 0.714 pair result is the part of it I would defend, because
carry and IBS are the only two streams whose weights point the same way in both halves.

The one stream that would make the combination robust is S3, and S3 is the one whose validity the
ledger disputes. I am not going to let a 44% weight rest on the number I flagged as unreconciled.
