# Gross edge versus round-turn cost as a function of horizon
## EURUSD and GBPUSD, M15 / H1 / H4 / D1

Registration FX-HORIZON-COST-2026-12-17, sha256
b64ca1ad76dc3a525265b023dcd7fc200b54cdfdb96df21b02c5954dd546d3f2, 8,631 bytes,
frozen 2026-12-17T06:57:43Z, before any statistic of this test was computed.

## Verdict

No horizon is tradeable by the registered bar. Gross R never exceeds cost in R on
either instrument at any horizon, no gross t reaches 2.0, and no hold-out cell has
a positive net.

But the ratio moves, and it moves the way the question asked. Cost in R falls by
a factor of 11.4 from M15 to D1 on EURUSD and 11.5 on GBPUSD, because the stop is
denominated in ATR and ATR grows with the holding period: 8.0 pips at M15 to 94.8
at D1 on EURUSD, 10.2 to 120.6 on GBPUSD. Gross R does not fall with it. Gross R
sits at zero at every horizon: -0.017R and -0.014R at M15, -0.011 and -0.011 at
H1, +0.000 and +0.003 at H4, -0.005 and +0.006 at D1.

So the answer to the question as posed is: cost falls faster than gross. Gross
does not rise with horizon at all. The ratio improves from -0.51R a trade to
-0.05R a trade entirely because the denominator falls, and it never crosses zero.

What that means in the currency the programme actually trades in: the price of
admission per trade is 0.50R at M15, 0.22R at H1, 0.11R at H4 and 0.04R at D1. A
rule at D1 needs 4 percent of a stop distance of gross edge to break even. A rule
at M15 needs 50 percent of it, on every single trade. Everything this programme
has measured so far has been H4 or shorter, where the hurdle is 0.09R to 0.50R.

The honest limit of that reading, stated before the run and true after it: this
instrument has no edge at D1 either, so the test does not show that a D1 edge
exists. It shows what one would have to be worth. At D1 the 95 percent interval on
mean gross R is plus or minus 0.018R, and its upper bound (+0.014R on EURUSD,
+0.024R on GBPUSD) sits below the 0.044R and 0.038R cost. D1 is not underpowered
for this question: it is a measurement that excludes the hurdle, not a shortage of
data.

## The tables

Table 1 is the point of the exercise: ATR, cost in R, and the hurdle by horizon.
Tables 2 to 4 give the cells, the split and the exit mix. Table 5 scores the
registered bar. All are in `table.md`, reproduced here.

TABLE 1. ATR, cost in R, and the break-even hurdle

| pair | horizon | median ATR (pips) | mean ATR (pips) | cost R (mean) | cost R (median) | hurdle as x M15 | trades | trades/yr |
|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 8.0 | 9.1 | 0.4952 | 0.4383 | 1.000 | 541,340 | 23,537 |
| EURUSD | H1 | 16.9 | 18.8 | 0.2233 | 0.2076 | 0.451 | 137,188 | 5,965 |
| EURUSD | H4 | 35.3 | 38.8 | 0.1055 | 0.0991 | 0.213 | 34,227 | 1,488 |
| EURUSD | D1 | 94.8 | 101.9 | 0.0435 | 0.0411 | 0.088 | 4,786 | 208 |
| GBPUSD | M15 | 10.2 | 11.5 | 0.4366 | 0.3931 | 1.000 | 545,874 | 23,734 |
| GBPUSD | H1 | 21.6 | 23.8 | 0.1954 | 0.1855 | 0.448 | 137,859 | 5,994 |
| GBPUSD | H4 | 44.9 | 48.8 | 0.0931 | 0.0892 | 0.213 | 34,287 | 1,491 |
| GBPUSD | D1 | 120.6 | 128.5 | 0.0379 | 0.0365 | 0.087 | 4,792 | 208 |

TABLE 2. Full sample 2003-2025

| pair | horizon | trades | win % | gross R | sd(R) | t | t NW(1) | cost R | net R |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 541,340 | 45.1 | -0.0171 | 0.667 | -18.86 | -18.91 | 0.4952 | -0.5123 |
| EURUSD | H1 | 137,188 | 45.9 | -0.0106 | 0.651 | -6.03 | -6.04 | 0.2233 | -0.2339 |
| EURUSD | H4 | 34,227 | 47.9 | +0.0002 | 0.652 | +0.06 | +0.06 | 0.1055 | -0.1053 |
| EURUSD | D1 | 4,786 | 47.7 | -0.0045 | 0.639 | -0.49 | -0.49 | 0.0435 | -0.0480 |
| GBPUSD | M15 | 545,874 | 45.7 | -0.0136 | 0.671 | -14.94 | -14.99 | 0.4366 | -0.4502 |
| GBPUSD | H1 | 137,859 | 46.3 | -0.0107 | 0.655 | -6.09 | -6.08 | 0.1954 | -0.2062 |
| GBPUSD | H4 | 34,287 | 48.0 | +0.0031 | 0.657 | +0.87 | +0.87 | 0.0931 | -0.0900 |
| GBPUSD | D1 | 4,792 | 50.3 | +0.0057 | 0.631 | +0.62 | +0.62 | 0.0379 | -0.0322 |

TABLE 3. In-sample 2003-2016 and hold-out 2017-2025

| pair | horizon | IS n | IS gross | IS cost | IS net | OOS n | OOS gross | OOS cost | OOS net |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | M15 | 325,164 | -0.0191 | 0.4116 | -0.4307 | 216,176 | -0.0140 | 0.6210 | -0.6351 |
| EURUSD | H1 | 83,502 | -0.0098 | 0.1871 | -0.1969 | 53,686 | -0.0119 | 0.2795 | -0.2914 |
| EURUSD | H4 | 20,720 | +0.0030 | 0.0880 | -0.0850 | 13,507 | -0.0040 | 0.1323 | -0.1363 |
| EURUSD | D1 | 2,909 | -0.0124 | 0.0364 | -0.0488 | 1,877 | +0.0078 | 0.0545 | -0.0467 |
| GBPUSD | M15 | 329,017 | -0.0146 | 0.3870 | -0.4016 | 216,857 | -0.0120 | 0.5118 | -0.5239 |
| GBPUSD | H1 | 84,145 | -0.0129 | 0.1729 | -0.1857 | 53,714 | -0.0074 | 0.2308 | -0.2382 |
| GBPUSD | H4 | 20,779 | +0.0031 | 0.0821 | -0.0790 | 13,508 | +0.0030 | 0.1100 | -0.1070 |
| GBPUSD | D1 | 2,909 | +0.0133 | 0.0335 | -0.0202 | 1,883 | -0.0062 | 0.0447 | -0.0508 |

The D1 cost column includes swap: 0.0045R of the 0.0435R on EURUSD and 0.0034R of the 0.0379R on GBPUSD, so transaction-only cost at D1 is 0.0390R and 0.0345R. The other three horizons contain no swap, because a bar-anchored holding window never contains the 17:00 New York rollover. Cost in R is higher in the hold-out at every horizon on both instruments, because
the same fixed pip cost is divided by a lower ATR. That is the 2017-2025 low
volatility regime showing up directly in the hurdle.

TABLE 5. The registered bar, scored

| horizon | gross>cost EURUSD | gross>cost GBPUSD | t>=2 EURUSD | t>=2 GBPUSD | OOS net>0 EURUSD | OOS net>0 GBPUSD | tradeable |
|---|---|---|---|---|---|---|---|
| M15 | no | no | no | no | no | no | no |
| H1 | no | no | no | no | no | no | no |
| H4 | no | no | no | no | no | no | no |
| D1 | no | no | no | no | no | no | no |

The bar was fixed in advance as: mean gross R above mean cost R on both
instruments in the full sample, t of mean gross R at or above 2.0 on both
instruments in the full sample, and mean net R above zero on both instruments in
the hold-out. All three, all four horizons, or not tradeable. Not met anywhere.

## What the numbers say that the bar does not

1. Gross R is flat across a 96-fold change in holding period. That is the whole
   result. Nothing about the directional content of a one-bar momentum entry
   improves with horizon: at M15 and H1 it is small and significantly negative
   (t -18.9 and -6.0 on EURUSD), at H4 and D1 it is indistinguishable from zero.
   The short-horizon negative is short-horizon reversal, and fading it would earn
   +0.017R a trade against a 0.50R cost, so it is not a strategy either. It does
   confirm the sign of the effect is real rather than noise.

2. The cost ratio is a pure price-to-price comparison. Because both the stop and
   the time exit are denominated in ATR, cost R and gross R scale together with
   stop width: a wider stop lowers both and leaves their ratio unchanged. What
   sets the ratio is the cost in pips divided by the typical price excursion over
   the holding period. At M15 that is 3.5 pips against an 8-pip ATR. At D1 it is
   3.5 pips against 95. That is the entire mechanism, and it is why the horizon
   matters and the stop multiple does not.

3. The measured fall in cost in R is 11.4x across a 96-fold increase in holding
   time, against 9.8x if ATR scaled exactly with the square root of time. ATR
   grows slightly faster than square root, which is the fat tail of FX.

4. Win rates cluster at 45 to 50 percent and the exit mix is the same at every
   horizon: about 85 percent of trades leave at the horizon close, 12 to 13
   percent at the stop, 2 percent at the target. The 1R stop over a one-bar
   window is rarely touched, which is why the win rate is not 25 percent and why
   the R distribution has sd 0.64 to 0.67 rather than the 1.0 a pure 1R/2R bet
   would give.

## What was run

Sample 2003-2025, hold-out 2017-2025. 46 vendor files, 8,133,647 EURUSD and
8,075,514 GBPUSD one-minute quotes after cleaning. Bars built on the FX day grid
anchored at 17:00 New York (DST-aware), so all four horizons share one
construction and a D1 bar is a trading day.

Entry: sign of the prior bar's return, at the bar close. Stop 1 x ATR(14) of the
entry horizon, target 2 x ATR, exit at the close of the next bar if neither is
touched. Trades tile the timeline one per bar, so they do not overlap; the
Newey-West(1) t confirms it (it equals the plain t to two decimals at every
horizon).

Costs: EURUSD 3.5 pips round turn (1.0 spread + 2.0 slippage + 0.5 commission),
GBPUSD 4.0 pips. Swap 0.4 pip per night adverse, applied once to D1 trades and to
intraday trades only where the holding window strictly contains the rollover,
which by construction it never does. Swap is therefore 0.0045R on EURUSD and
0.0034R on GBPUSD at D1 and zero elsewhere. It is inside the D1 cost column and
the net figures above; transaction-only cost at D1 is 0.0390R and 0.0345R.

## The clock

Two independent checks, run after the freeze, no acceptance gate:

- Weekend gap boundaries: the modal last-Friday stamp is 16:59 (876 of 1,208
  gaps on EURUSD, 860 on GBPUSD) and the modal Sunday open is 17:00 (1,008 and
  888). The minority stamps at 16:29 and 16:30 are the early closes before
  holidays. A fixed-offset clock cannot produce 16:59 Friday and 17:00 Sunday in
  both January and July.
- US employment report: 271 months on EURUSD, 270 on GBPUSD. 70.8 and 68.1 percent
  of months put the largest one-minute range inside 08:29-08:31 on the stamped
  clock, 64.2 and 59.6 percent exactly at 08:30, modal minute 08:30 in both,
  summer 65.8 and 61.4 percent. This matches the 67.7 and 61.6 percent of the
  prior run on the same vendor data, with the misses in the sparse early files
  and in months where the 08:30 bar is missing. No stop condition was set or hit.

## Data caveats

- 2001 and 2002 are excluded: those vendor files are missing whole weekdays,
  which would bias both the bar construction and the cost ratio. This is the same
  exclusion as the earlier H4 work.
- 2026 is excluded; the sample ends 2025-12-31.
- The D1 cell excludes Fridays. Friday's holding day is Saturday, which has no
  bar, so the registered rule (no trade where the next bar is missing) drops it.
  D1 is therefore a Monday-to-Thursday measurement, 208 trades a year, and it is
  the smallest cell in the study.
- The H4 and M15 cells drop the last bar of each week for the same reason. That
  is one bar in 96 at M15 and one in six at H4 on Fridays only.
- Costs are fixed at one level for 23 years. Real spreads were wider before 2008
  and tighter after 2019; the fixed level is the one used by the earlier work in
  this programme, kept for comparability. In the direction that matters here, a
  fixed cost understates the pre-2008 hurdle and overstates the post-2019 one.

## Limitations, as registered

1. One mechanical entry rule measures the cost ratio at each horizon. It does not
   establish that a better entry exists at any horizon, and it does not establish
   that no entry does. It establishes what an entry would have to be worth.
2. D1 has 208 trades a year, so its intervals are wider than the intraday cells'.
   The 95 percent interval on mean gross R at D1 is plus or minus 0.018R, which
   is still tight enough to exclude the cost hurdle on both instruments, so the
   D1 verdict is a measurement rather than a shortage of evidence.
3. Swap is a constant adverse charge, not a rate series. It is 0.004R at D1 and
   cannot change any verdict.
4. Nothing here says anything about instruments other than EURUSD and GBPUSD, or
   about horizons between the four measured.


## Verification of the engine

Two checks, both after the freeze:

- Exit resolution re-run independently on all 1,500 H4 trades of 2015, resolving
  each trade by scanning raw one-minute rows between the two bar boundaries
  rather than through the engine's index bookkeeping: 0 mismatches, maximum
  absolute difference 0.0000R.
- Bar counts: 1,555 H4 bars in 2015 against 1,560 expected from 260 trading days
  times 6 bars; the shortfall is the five holiday half-days.

## Reproducing this

`dl.sh` fetches the 46 vendor zips, `build.py` parses them to `PAIR_m1.npz`,
`engine.py` builds the bars, runs all eight cells and writes `out/results.json`,
`tablegen.py` writes `table.md` from that file, `clock_check.py` reproduces the
two clock checks above. Costs, ATR span, horizons and the entry rule are
constants at the top of `engine.py` and match the registration exactly.

## The one-line answer to the question asked

Cost in R falls by a factor of 11 from M15 to D1 while gross R does not move from
zero, so the ratio improves by 11 times and stays negative everywhere. The
binding constraint at H4 and below is cost, and at D1 the hurdle drops to 4
percent of a stop distance, which is the lowest bar this programme has measured.
No horizon clears its own bar with this instrument.
