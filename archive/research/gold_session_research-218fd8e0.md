# XAUUSD session structure: what the data supports

Direction 4 of the research batch. Two gold-only files, no proxies, no synthetic bars, no
interpolation. Hypotheses and rules were written to a pre-registration file before any return was
computed (`gold_session_prereg.md`); nothing was tuned afterwards.

## 1. Scale check (confirmed before anything else)

| Check | Stated | Found |
|---|---|---|
| M15 median close (÷100) | 1919.93 | 1919.93 |
| M15 median spread (÷1000) | 0.208 | 0.208 |
| M15 median bars/day | 92 | 92 (max 92, 23h session) |
| M15 median ATR20 | ~2.45 | 2.45 |

The M15 file is structurally sound: 141,646 bars, 2020-01-01 to 2025-12-31, no duplicate
timestamps, 92-bar sessions with a one-hour maintenance break that moves with US DST (21:00-22:00
UTC in summer, 22:00-23:00 UTC in winter), week opening Sunday 22:00 UTC. Realised vol 16.0%
annualised. Range by time of day peaks at 13:30-15:00 UTC, spread widens into the roll. All of that
is gold's actual shape.

## 2. The M1 file cannot serve as a 2026 check

- 248,488 rows reduce to 173,090 unique minutes (75,398 exact duplicate timestamps).
- Only Mondays (99 dates) and Fridays (98 dates) are present: 197 dates across 2025 and 2026.
- `spread_px` is exactly 0.00 on 36,986 rows: **14.9% of the raw file**, 21.4% of the deduplicated
  file. It reaches 30.0.
- The file is internally coherent in volatility. One-minute returns on true consecutive minutes have
  a standard deviation of 4.43 bps, which implies 17.1 bps per 15 minutes, and its own 15-minute
  changes measure 16.7 bps. That is a consistent minute series. It runs 60% hotter than the M15 file
  (10.4 bps per 15 minutes). An earlier draft of this section called it "three times too volatile";
  that figure came from return differences taken across coverage gaps and duplicates and is wrong.
- It does not share an intraday path with the M15 file. On the 5,216 joined rows that are exactly 15
  minutes apart, close-to-close changes correlate **-0.0065**. A lag scan from -24 to +24 bars (six
  hours either way) peaks at 0.187, at a three-hour shift. No alignment anywhere in that window.
- A pooled correlation of close-to-close changes on the joined frame does come out at 0.7811, and the
  reason is worth recording: 151 of the 5,366 joined steps (2.8%) are jumps across a weekend,
  overnight break or coverage gap. Those steps have 13 times the standard deviation of a real
  15-minute step (1.43% against 0.106%) and correlate 0.9523 with each other. That alone reproduces
  the 0.78. It measures the gaps, not the bars.
- The price offset between the two files at the same timestamp wanders: median absolute $6.3,
  within-day standard deviation $9.4, maximum $28.5. Two feeds of one instrument at the same instant
  do not differ by 15 bps on a $4,000 price when the spread is $0.20.

I am not going to say why the two files differ, because the data does not say. What it does
establish is the thing that matters here: the M1 file cannot confirm or refute anything the M15 file
shows, so there is no 2026 out-of-sample era for this work.

## 3. Cost per R, the first number

R is one ATR20(M15) measured over the 20 bars before entry. Cost is the full spread charged once: a
long pays the entry spread, a short pays the exit spread. No averaging, no half-spread, no extra
slippage or commission.

| Window | Median ATR20 at entry | Median cost per R |
|---|---|---|
| Asian session (00:00-06:00 UTC) | $1.69 | 13.5% |
| London open (08:00-10:00 London) | $1.89 | 10.5% |
| London morning (08:00-12:00 London) | $1.89 | 10.5% |
| Overlap (13:00-16:00 London) | $2.50 | 7.9% |
| New York open (09:30-11:30 ET) | $3.00 | 6.1% |
| COMEX close (13:00-15:00 ET) | $4.00 | 5.3% |

The spread is roughly fixed at $0.20 while the bar range moves 1.7 to 4.0 dollars across the day, so
the same trade costs 2.5 times more in R in Asia than it does into the COMEX close. The 8.5% figure
quoted for a median bar is right on average and wrong for every individual session.

## 4. The eight rules

Directional rules, time exits, no stops. Trade count, gross and net R per trade, hit rate, worst
trade, era split, and the p-value against a coin-flip null that keeps each rule's exact bars and
spread but flips its direction 10,000 times.

| Rule | n | Gross R | Net R | Cost/R | Hit | t | Worst trade | 2020-21 | 2022-23 | 2024-25 | p vs coin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 London open drift | 1507 | +0.051 | **-0.057** | 0.109 | 49.8% | -0.89 | -11.8R | -0.051 | -0.110 | -0.011 | 0.79 |
| R2 London breaks Asian range | 439 | -0.029 | **-0.137** | 0.108 | 49.7% | -1.18 | -10.4R | -0.250 | -0.239 | +0.084 | 0.41 |
| R3 NY open continues London | 1509 | +0.082 | **+0.019** | 0.064 | 49.0% | +0.23 | -12.1R | -0.258 | +0.350 | -0.040 | 0.87 |
| R4 NY open reverses London | 1509 | -0.082 | **-0.148** | 0.065 | 48.7% | -1.85 | -21.2R | +0.131 | -0.509 | -0.062 | 0.15 |
| R5 Overlap breaks London range | 380 | +0.130 | **+0.051** | 0.078 | 51.8% | +0.21 | -15.5R | -0.461 | -0.419 | +1.045 | 0.83 |
| R6 COMEX close reverses NY morning | 1484 | +0.008 | **-0.048** | 0.056 | 49.5% | -1.41 | -10.3R | +0.028 | -0.074 | -0.098 | 0.60 |
| R7 Asia continues prior NY day | 1507 | -0.079 | **-0.218** | 0.139 | 45.5% | -2.14 | -18.7R | -0.291 | -0.288 | -0.078 | 0.22 |
| R8 Continuation through the roll | 1552 | -0.018 | **-0.152** | 0.134 | 43.2% | -3.29 | -9.9R | -0.177 | -0.229 | -0.049 | 0.34 |

Bonferroni threshold for eight tests at family-wise 5% is p < 0.00625. Nothing comes close.

**Every one of the eight sits inside its own random null.** The null mean is negative (-0.056 to
-0.139 R) because it pays the same spread on the same bars, so the honest comparison is against that
null and not against zero. R8's -0.152 net against a null of -0.133 is the rule adding nothing;
it is not a discovery of a losing edge. The two rules with a positive net (R3 +0.019, R5 +0.051)
have p-values of 0.87 and 0.83: random direction on the same bars lands at least as far from zero
87% and 83% of the time.

Day-block bootstrap 95% CIs of mean net R: R1 [-0.18, +0.07], R2 [-0.37, +0.09], R3 [-0.14, +0.17],
R4 [-0.31, +0.01], R5 [-0.43, +0.52], R6 [-0.11, +0.02], R7 [-0.42, -0.02], R8 [-0.24, -0.06].
Only the two reliably losing rules exclude zero, and both are at their cost floor.

Worst day: each rule takes at most one trade per session, so a rule's worst day is its worst trade,
-9.9R to -21.2R. Across all eight running together, the worst day is -25.6R (2020-02-05) and the
average is -0.52R per day.

The one era cell that looks interesting is R5 in 2024-25 at +1.045R per trade (n=126). Run against
an era-max null that asks how large the best of three era cells gets from coin flips alone, it
scores p=0.049, and the full-sample version of the same rule is +0.05R with p=0.83. It is the best
of 24 era cells, and it does not survive.

## 5. The one thing that did clear costs, and why it is not real

An unconditional long in the first two hours after the daily roll earned +0.398 gross R and +0.256
net R per trade, t=5.66, n=1509, positive in five of six years. That is the only number in the whole
exercise that beats the spread.

It is a data artefact. Enter one bar later and it is -0.074R (t=-1.66). Enter two bars later,
-0.108R. The entire effect is in the first bar of the session:

| Bar position in session | Mean open-to-close | Share where open = bar low |
|---|---|---|
| 1st bar | **+0.312R** (t=11.9) | **20.9%** |
| 2nd bar | +0.055R | 6.5% |
| 3rd bar | -0.027R | 5.8% |
| All other bars | +0.005R | 3.5% |

One session in five opens exactly at its own low, and never at its high (2.8%). The first print
after the maintenance break is a stale or wide quote. It appears in every year (+0.20R to +0.54R).
Nobody gets filled there, and any rule that enters on the session's first open inherits a fake edge.
This is also why R8, which enters exactly there, looked strange.

## 6. What the frequency implies for the 60-day clock

Trade counts per 60 calendar days, from six years of history: 41.3 for each daily rule, 10-12 for the
two range-breakout rules, 271 for all eight together.

- To turn +10% in 60 days at 1% risk per trade on 41 trades, a rule needs **+0.244R net per trade**.
  The best observed is +0.051R, and it is inside its null.
- At 1% risk the challenge becomes a race between +10% and -10% inside 60 days. For six of the
  eight rules, breaching -10% first is more likely than reaching +10% first (R7: 59% versus 40%,
  R4: 55% versus 40%, R8: 54% versus 16%). The other two are 49% versus 47% and 39% versus 37%.
  That is a coin flip with the odds tilted against, and it comes from variance, not edge: per-trade
  standard deviation is 1.3R to 4.7R, so 41 trades give a 20% swing band.
- The tails are the binding constraint. The worst single trades are -9.9R to -21.2R. To keep one of
  those inside a 5% daily loss limit, risk per R has to be 0.24-0.51%. At that sizing, the 60-day
  probability of reaching +10% falls to 0-6% for every rule.

So the clock is not the problem: 41 trades in 60 days is plenty of frequency. The per-trade edge is
the problem. There is none net of spread, and the left tail is heavy enough that the sizing which
respects a 5% daily limit makes the target arithmetically unreachable.

## 7. Bottom line

Gold's session structure produces nothing net of spread. Seven of eight session rules lose money
after the spread, the two that do not are indistinguishable from coin flips on the same bars, and
nothing survives the eight-test correction. The spread is 5-14% of an R depending on the window,
which is more than any directional structure found here.

Two data points worth keeping:
1. The minute file cannot serve as a second opinion on gold. Its 15-minute path is unrelated to the
   M15 file's, so it neither confirms nor refutes anything here. If a 2026 era matters, it needs a
   different intraday gold source.
2. The M15 file's first bar of each session is not tradable. Any future test on this file should
   start entries at the second bar of a session.
