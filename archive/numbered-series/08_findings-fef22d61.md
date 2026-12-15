# Findings, 8 December 2026

Written for the record. Each line is backed by a table in the tranche reports
(02 tranche 1, 03 carry, 04 cross-sectional momentum, 05 challenge arithmetic,
06 vol ladder, 07 swap drag) and by the ledger.

## What is dead, and why

| family | best result | why it fails |
|---|---|---|
| Turtle breakout (20/10, 55/20) | +0.032R, t 0.29 | no gross edge |
| Turtle Soup | +0.223R, t 1.64 | under the bar; the t 5.42 version was a stop-metric artifact |
| Soup Plus One | -0.015R | no edge |
| Ranaldo intraday flow | +0.37bp/leg gross | gross edge is 15% of even the corrected 0.72bp spread |
| COT positioning | mean t -0.39 / +0.31 | dead both directions |
| RSI(2) | +8.55bp, t 0.85 | no edge |
| IBS | +5.10bp, t 1.79 | real-looking, under the bar, financing costs it 0.11 of Sharpe |
| TSMOM 12m | +14.6bp/mo, t 0.72 | no edge; 230% notional makes financing fatal |
| Cross-sectional momentum, 35 markets | +0.03bp/mo, t 0.00 | random-ranking null, p 0.45 |
| Carry, 8-currency | +14.8bp/mo, t 2.06 | survives financing to 0.85%, dies at 1.3% |

## Lessons that generalise

1. **R is only a risk unit when the stop is a real risk unit.** Trades with a
   stop closer than about 0.25N must be rejected, not floored. Flooring keeps
   their sub-1R losses while dividing winners by a real risk unit, and
   manufactures payoff: it printed t 5.42 on Turtle Soup where the honest number
   is 1.64.

2. **Decompose anything above t 2 before believing it.** The four-currency carry
   sort's t 2.31 was 98% one bilateral position, long GBP against short JPY, held
   44 months. The eight-currency version spread the contribution across four
   positive and four negative currencies and fell to t 2.06 with a negative spot
   leg.

3. **Test the long side against its own drift.** On the 35-market panel the
   momentum long leg earned +59.7bp/mo t 1.99 and the short leg lost 57.7bp/mo
   t -2.33: both legs were collecting the panel's +51bp/mo drift and the spread
   was +1.0bp. A long-only version of any of these books will look like a signal.

4. **A time limit is a parameter, and it can be the binding one.** Requiring 8%
   in 30 days demanded a Sharpe of 1.6 to 2.0. With no time limit the same book
   passes 86% of the time. The clock, not the edge, was the constraint.

5. **The challenge's own geometry is worth 55.6% to a book with no edge**, because
   the up barrier (8%) is nearer than the down barrier (10%). Any candidate has
   to be judged against 55.6%, not against 50%.

6. **Financing is a fixed percentage of notional, so it punishes books whose
   return per unit of notional is low.** Carry earns 1.75%/yr on notional and
   loses 0.18 of Sharpe to a 0.85% markup. The long-only panel earns 7.2%/yr and
   loses 0.06. IBS earns 4.4% on 104% notional and loses 0.11. Judge candidates
   on return per unit of notional, not return per unit of equity: that is the
   ratio the swap charges. Financing sensitivity is not a virtue in itself; it
   measures how much leverage a book needs to express its edge.

7. **Vol targeting is not de-leveraging.** A constant scale passes through the
   same fat days in proportion; a trailing-vol overlay is small exactly when
   realised vol is high, which is when the fat days happen. On the carry book it
   takes daily-rule deaths from 7.6% to 0.0% and lifts the joint pass from 75.7%
   to 79.6% at the same realised vol. On the panel it kills the daily deaths
   outright but costs pass probability at moderate targets, because the panel's
   Sharpe is thin. Apply it where the Sharpe is stable, not blind.

8. **De-leveraging a constant-size book can raise the daily-death rate.** Panel:
   20.8% of paths die on the 3% rule at 13% vol, 13.0% at 9.1%, 9.1% at 6.7%,
   then back up to 12.0% at 4.5%. At the low vol the static floor stops killing
   paths, so more of them live long enough to meet a fat day. The exposure window
   grows faster than the loss shrinks.

9. **A book that cannot be described in one sentence is not ready to be
   described to the user.** The equal-weight panel's Sharpe of 0.61 is beta; the
   cross-sectional book that would have been alpha is at 0.00. They share a name
   and nothing else.

## Open

- The swap markup magnitude is unverified: one source, which the cost agent
  itself distrusts on other numbers. Central case 0.85%/yr on notional,
  break-even for carry at 1.3%.
- IBS is the only trade book that survives financing with a real Sharpe (0.44
  with financing and a 6% overlay) and it is under the project bar at t 1.79.
- No family measured has cleared t 4.30. The best cell anywhere is carry's
  1973-1999 sample at t 4.19, in a universe that no longer exists.

## Financing, not signal, decides the ranking (8 Dec, planning case 1.5%)

The 0.85% markup was the optimistic end. At the honest planning case of 1.5% the
carry book dies and it was the best book at zero financing.

Two-step joint probability, 2018-2026 window, IBS marked to market:

| book | 0.00% | 0.85% | 1.50% | 2.50% |
|---|---|---|---|---|
| carry, natural vol | 64.1 | 57.2 | 33.8 | 6.1 |
| carry, 6% vol target | 59.6 | 32.2 | 19.4 | 6.1 |
| IBS, 6% vol target | 47.5 | 40.5 | 28.6 | 22.6 |
| carry+IBS, 6% vol target | 91.0 | 88.1 | 83.7 | 49.5 |

Carry earns about 1.75% a year on notional, the lowest return per unit of
notional of any book in the program. Financing is a fixed percentage of
notional, so it takes the largest share of the book that earns the least on it.
Carry was first at zero financing and last at 1.5%. The combination is the only
book that still passes more than half the time at the planning case.

The Sharpe cost of financing is c times notional divided by vol, so it is exact
for a constant-notional book and it makes the low-vol corner the most
financing-sensitive part of any vol ladder. Measured against the same book at
zero financing, at 1.5%: carry natural vol loses 0.33 of Sharpe (predicted
0.33), IBS natural 0.13 (0.13), the combination natural 0.30 (0.31).

## The zero-edge baseline is 27%, not 37% (8 Dec, corrected)

The 37% figure was the Gaussian two-barrier product, 10/18 times 10/15. On a
circular block bootstrap (block 21 days) of each book's own demeaned series it
is 26.6% for the combination and 27.4% at the 0.85% markup. Two independent
implementations, mine and the other agent's, agree to 1.5 points. Every pass
rate in this program should be read against the matched null of its own series,
not against a closed-form product: fat left tails kill paths at the static floor
without a matching upside, so the analytic baseline is about ten points too
generous.

Two-step joint against the matched null, 2018-2026, 6% vol target:

| book | joint at 0.85% | null | edge | joint at 1.50% | null | edge |
|---|---|---|---|---|---|---|
| carry | 32.16 | 22.51 | +9.65 | 19.31 | 19.11 | +0.20 |
| IBS | 40.54 | 22.34 | +18.20 | 28.55 | 21.86 | +6.69 |
| carry + IBS | 88.11 | 27.41 | +60.70 | 83.63 | 26.57 | +57.06 |

At the planning case carry has no edge at all: 19.31 against 19.11, edge 0.20
with a standard error of 2.0. That is a fact, where "below a baseline" was an
opinion.

## Why the pair survives and the single books do not

Floor versus daily deaths at the 6% target, 1.50% markup:

| book | joint | floor deaths | daily deaths | open |
|---|---|---|---|---|
| carry | 19.35 | 13.00 | 53.64 | 14.01 |
| IBS | 28.55 | 36.21 | 12.04 | 23.21 |
| carry + IBS | 83.68 | 7.13 | 0.00 | 9.20 |

Carry dies on the daily rule, not at the floor: 53.6% against 13.0%, because its
bad days are large relative to its annual return. The combination has zero daily
deaths in every era and every cut, because the two books' bad days do not
coincide. Diversification here buys survival of the daily rule, not Sharpe.

## An uncorrelated third leg is worthless without return (8 Dec)

Carry, IBS and the 6-month trend book are close to mutually uncorrelated on the
2018-2026 intersection: daily carry/IBS 0.133, carry/trend 0.066, IBS/trend
-0.039; monthly 0.274, -0.044, -0.020. Structurally the trend book is the third
leg the pair lacks. It still makes the three-way worse.

| book, 6% target, 1.50% markup | joint | floor deaths | median mo | matched null | edge |
|---|---|---|---|---|---|
| two-way (carry + IBS) | 82.79 | 7.40 | 40.40 | 24.08 | +58.71 |
| three-way | 40.81 | 42.60 | 20.55 | 30.20 | +10.61 |
| trend alone | 21.95 | 49.85 | 11.45 | 27.45 | -5.50 |

The reason is the sample, not the book. The trend record runs from 2002 and has
a Sharpe of 0.53 before 2018 and 0.19 after; the other two books do not exist
before 2018, so the three-way can only be walked on the eight years when the
trend book earned 1.23% a year gross against a 1.5% financing charge. Giving a
third of the risk to a book with a Sharpe of 0.06 dilutes the pair instead of
diversifying it.

The general rule: low correlation is a necessary condition for a leg to help and
never a sufficient one. The leg has to clear its own financing first.

## Speed is bought with variance, not with edge (8 Dec)

Vol target from 4% to 20% on the settled 72/28 pair at 1.5% financing, constant
scale, 36-month cap, 12-month pass columns:

| vol target | pass by 12 | pass by 36 | floor deaths | daily deaths | 3% headroom | edge over matched null |
|---|---|---|---|---|---|---|
| 6% | 1.16 | 36.40 | 26.14 | 0.00 | 1.00 | -0.45 |
| 8% | 12.76 | 40.25 | 30.86 | 6.31 | 0.75 | +3.63 |
| 10% | 18.87 | 26.58 | 22.24 | 43.28 | 0.60 | +4.35 |
| 16% | 18.54 | 18.73 | 17.53 | 59.08 | 0.38 | -4.42 |
| 20% | 23.69 | 24.99 | 17.62 | 52.86 | 0.30 | +4.97 |

On the book as actually built (dynamic vol overlay) the edge over the matched
null is flat across the usable range: +5.36 at a 6.0% target, +5.27 at 6.5%,
+5.26 at 7.0%, while blow goes 4.86 to 12.90 to 25.23. Raising the target does
not earn more, it only raises the chance of both outcomes.

Nothing inside a 15% blow bar passes by month three. The daily rule stops being
free above an 8% constant scale: headroom (3% divided by the worst day) falls
below 1 there and daily deaths run 43% to 59% from 10% up. Above roughly 8% vol
the daily rule, not the static floor, is what kills the account.

De-risking does not buy survival, because the floor is static: cutting risk
lengthens the time at risk without moving the floor. At a 6.5% target, banking
50% then halving cuts blow from 12.90 to 10.50 and pass-by-36 from 40.06 to
25.85.

## Attempt economics beats per-attempt probability (8 Dec)

Pass rate per attempt is the wrong objective when a blown attempt can be
re-bought. Expected months to a first funded account, 1.5% financing:

| config | attempts | fees x | months, unresolved=fail at 36mo | months, no time limit |
|---|---|---|---|---|
| book at 6.0% overlay | 2.53 | 2.5x | 73.2 | 22.6 |
| book at 7.0% overlay | 2.48 | 2.5x | 59.8 | 28.9 |
| 12% constant, 3% daily | 4.65 | 4.7x | 51.6 | 40.4 |
| 16% constant, 5% daily | 2.55 | 2.6x | 22.9 | 18.6 |
| 20% constant, 3% daily | 4.00 | 4.0x | 23.2 | 16.7 |

Attempts and fees barely move across configurations, 2.5 to 5.3 fees, while the
calendar time moves by a factor of three. The decision is about how long each
attempt lives, not how often you pay. Fast failures are the feature, not the
flaw: a book that blows in two months and can be re-bought is cheaper in time
than one that neither passes nor fails for three years.

Where the crossover sits depends entirely on how unresolved attempts are
treated. If they are charged the full cap and restarted, everything from 10% vol
up beats the book. If they continue, as the firm's no-time-limit terms allow,
10% and 12% are worse than the book and only 16% and 20% beat it.

## The challenge vol target dominates the economics (8 Dec)

Expected net cash as a fraction of the account, 1.5% financing, placeholder
payout terms (80% split, payout every 10 business days withdrawing the profit
back to the funded start, 90% static funded floor, fee 1%, immediate re-buy):

| challenge | funded 8% | funded 12% | funded 20% |
|---|---|---|---|
| book at 6.0% overlay | 0.009 | 0.013 | 0.022 |
| 12% constant | 0.093 | 0.074 | - |
| 20% constant | 0.195 | 0.228 | 0.147 |

Net over 24 months moves by a factor of seventeen between the book's own 6%
challenge and a 20% challenge. The book that survives the challenge best is the
worst at producing cash, because it rarely gets funded and the fees are paid
either way. Funded vol has an interior optimum around 8-12% for an aggressive
challenge and is monotone increasing for a conservative one: "aggressive in the
challenge, de-risk on funding" is a consequence of the challenge being the
binding constraint, not a general property.

## The 45-day goal is a target-to-window problem (8 Dec)

13% in 45 trading days is 73% a year. P(two-step pass in 45 days), 4,000 GBM
paths, 3% daily rule enforced:

| vol | 3% day is | Sharpe 4 | 6 | 8 | 12 |
|---|---|---|---|---|---|
| 6% | 7.9 sigma | 0.1 | 0.6 | 4.7 | 50.6 |
| 10% | 4.8 sigma | 9.3 | 31.7 | 63.9 | 98.0 |
| 18% | 2.6 sigma | 53.5 | 81.5 | 95.8 | 99.9 |

At the vol where the daily rule is genuinely safe, 45 days needs Sharpe 12. At
the vol where it is not, it needs 4. The book has 0.6. No book in this program
comes within a factor of four of the requirement, so the 45-day goal cannot be
met by finding a better book at 6% vol; it can only be met by running vol high
enough that the daily rule becomes the binding risk.

## 2026-12-08 06:10 — corrected net, and the two drawdown bases are one object

**Net column bug.** The fee was subtracted inside the attempt loop and again when the
column was built, so every net figure was double-charged. True net = pay - fee.
c20/12%: 0.229 - 0.090 = 0.139, not 0.039.

**Basis 2 as worded does not exist separately.** With a payout rule that withdraws the
profit and returns the balance to the funded start, a floor pinned at 90% of the funded
start and a floor pinned at 90% of the initial balance are the same number at every
moment that matters. Coding the withdrawal as `bal = bal - profit` is `bal = start`,
i.e. basis 1. The first two-basis run produced identical tables, which is a no-op, not
a finding.

**What was actually tested as basis 2.** A floor that trails total equity including
money already withdrawn: `floor = 0.90 * (balance + cumulative gross withdrawn)`. After
banking and withdrawing 20%, the floor sits at 1.08 while the balance is 1.00, so the
next 8% drawdown ends the account. This is the harshest plausible firm rule and is the
parameter to confirm in the firm's terms.

**Result.** No cell that was positive under the fixed floor goes negative under the
trailing floor. The ranking does change: best cell is c20/12% under the fixed floor
(0.139) and c20/20% under the trailing floor (0.119), with c20/12% down to 0.100. The
low-vol high-attempt corner loses most (c20/4%: 0.086 -> 0.037). ov6 and ov7 stay
negative under both. c16/20% moves 0.046 -> 0.099, which is a survival-selection effect
(fewer, larger payouts before death), not an argument for 20% funded vol.

Fee is now one scalar, `fee=0.01`, ready for a size-keyed schedule.

## 2026-12-08 06:15 — verified terms, and the Swing commission is not small

Reading B confirmed by the firm's own worked example (phase 2 is a new login at the
purchased size, target 5% of that size, floor $90k). Reading A dropped. Payout basis:
reset only; the trailing-equity basis was not this firm's rule. Min payout 1% of account.
Registration fee refunded at the 4th reward.

**Swing add-on is mandatory for this book** (Master auto-closes nightly without it) and it
costs three things, not one: 10% of the fee, commission doubling from $5 to $10 per lot on
FX and metals, and leverage falling to 1:30 FX / 1:5 metals.

**Commission is the expensive part.** +1bp round trip on the IBS leg = 1.01%/yr, because the
leg trades 145 times a year at 0.698 notional. On the combo that is 0.285%/yr and 0.060 of
Sharpe: 0.486 -> 0.425, a 12.4% cut to the edge. Pass rates fall 3-4 points.

**Leverage does not bind.** At the 20% vol target the book runs 411% notional and posts 24.1%
of equity as margin (metals at 1:5 is the binding leg at 12.5%). Four times the notional
would be needed to bind.

**3% config loses almost everywhere now.** Ahead in 10 of 30 cells at 24 months, but nine of
those are overlay cells where both lose and it loses less only on the lower fee. Among cells
that make money it wins exactly one (c12/4%, $230 vs $179).

**News clawback is a tail, not a filter.** Every entry is at the daily bar close and the data
has no intraday timestamps, so it cannot be counted. Uniform-spread bound: 0.69% of USD
high-impact events would cover a fixed clock, ~0.42 events/yr, 0.3% of entries, under 0.2% of
account per funded year. Becomes material only if a hold drops below 5 hours.

**Daily-rule baseline caveat.** The sim tests against opening equity; the firm tests against
max(opening balance, opening equity). The carried unrealised loss averages 0.49 sigma of the
book's daily move (p90 1.51), narrowing a 5% band to 4.82% at a 6% target and 4.39% at 20%.
Tables are slightly optimistic at the top of the vol range.

## 2026-12-08 09:10 — the notional screen, and value is dead

**The screen.** Financing is 1.5%/yr on gross notional, so the variable that decides survival is
return after spread per unit of notional. 1R = 0.5% equity, notional time-averaged by concurrency.

Structurally dead on 2018-2026: trend 1.23% (confirmed, at 1x notional; 1.0% at the 123% figure),
S15 XS momentum equity 0.71%, S2 0.53%, S4 -0.39%, S15 FX -1.21%, S15 2x -2.09%, S15 commodities
-5.24%, S1 -7.57%, session books S5/S6 negative. Survive: carry 3.41, carry4 3.68, carry10 2.96,
IBS 4.98, pair 3.93, S13 1.74, S11 5.79, S3(>=20bp) 6.20, crypto 10.95.

**S3 unreconciled.** Raw 11.89%/yr Sharpe 3.08 is an artifact of sub-20bp stops (notional 6x). At
>=20bp stops: 4.62%/yr, Sharpe 1.62. Still clears the screen, but the ledger records S3 as dead once
tiny stops are rejected. Two of my own measurements disagree.

**Value is dead.** World Bank PA.NUS.PPP, 10 currencies, EUR proxied by Germany, factor for year Y
used from 1 July Y+1. XS (long cheapest third / short richest third, monthly, gross 1.0): -0.28%/yr
2018+, t -0.42, -0.36%/yr full 1990-2026. TS: +0.10%/yr, t 0.18. Edge over matched demeaned null
+0.07 and +0.09%/yr with se ~2. Correlation to the pair +0.60 (0.59 IBS, 0.33 carry).

**Max-Sharpe with financing inside.** n* ∝ Σ⁻¹(μ − 1.5%). Net Sharpe: all six 1.611 (S3 +44%,
S11 -32%, unstable), without S3/S11 0.835, carry+IBS+trend 0.754, pair 0.714 (89% carry / 11% IBS),
current inverse-vol pair 0.658. The biggest gain is not a new stream: the inverse-vol weights
over-weight IBS about three times versus the financing-adjusted optimum. But only carry's weight is
stable across halves (trend and S13 flip sign), so 0.714 is the defensible part.

## 09:11 Resolutions (trend window, S3, S11, re-solve)

**Trend.** One series, two windows. Own 2018-2026 sample: 1.13%/yr per notional
(Sharpe 0.18). Task three's common window 2020-09 to 2026-03: 4.27%/yr (0.66).
The gap is 2018-01..2020-09, where trend lost 5.49%/yr (Sharpe -0.86). On the
decision window trend fails the 1.5% screen.

**S3.** All trades 341, 128.1% notional, 9.73%/yr per notional, vol 10.82,
Sharpe 0.90, halves 9.23/10.23, demeaned block-21 null se 3.59, z 2.69. Stop
>=20bp: 212 trades, 6.93%, vol 17.16, Sharpe 0.40, halves 0.15/13.71, z 1.24.
The exclusion destroys the half-sample stability, so the edge lives in sub-20bp
stops. Neither clears |t| 4.2; at that se the edge would need 15.08%/yr.

**Sharpe correction.** Evenly spreading a trade's P&L over its hold conserves
total return but understates daily variance. Every stop-based Sharpe in the
ledger was inflated: S3 3.08 -> 0.90 (all) and 1.62 -> 0.40 (>=20bp), S11 0.11,
S13 0.20. Per-notional returns are unaffected.

**S11.** 2.91% per notional but halves -2.74/8.56 and z 0.25: the negative half
is not persistent, so the -32% weight was a fit. Dropped.

**Re-solve.** Financing 1.5% inside the objective, gross 1x, own windows:
carry+IBS 0.453 (ret 1.99, vol 4.40, w 85.6/14.4); +S13 0.448; +S3 0.872;
+S3+S13 0.901. On the 2020-09 window the pair is 0.798 and with S3 1.234.
Honest figure 0.453, i.e. 0.028 above the lifecycle 0.425: the screen and
stability filters do not improve the combination, and the 0.714-0.835 range was
the late window S11 imposed. S13's 0.4% weight is noise. S15 excluded.

Ledger now 196 rows (12 added).

## 09:14 SHARPE COLUMN SUPERSEDED

The Sharpe figures in every row of this file written before 09:14 on 8 Dec are
void for any book built from trades with a stop. Those figures came from a daily
series that spread each trade's P&L evenly over its hold. That conserves total
return, so the per-notional column stands, but it leaves a stop-based book with a
smooth daily series and understates its variance by 2-4x. S3 read 3.08 that way
against 0.90 exit-booked; the >=20bp subset read 1.62 against 0.40. Corrected
values are in sharpe_rebuilt.csv and in the ledger rows dated 2026-12-08 with
engine rebuild_sharpe.py. Do not quote the old column.

## 09:14 S3 IS DEAD UNDER ITS OWN PREREGISTERED RULE

01_preregistration.md and analysis_S3.py reject a trade whose protective stop is
closer than 0.25N; they do not floor the risk. The 9.73% per notional, halves
9.23/10.23, z 2.69 reported at 09:11 was the FLOORED book of 341 trades, which
the preregistration forbids. Under the reject rule the same cell has 176 trades
and earns -0.76% (z -0.18, chandelier exit) or +10.29% (z 1.35, first-close-
beyond-5SMA exit). The exit proxy decides the sign and both proxies are
registered.

Walk-forward, financing inside the objective, gross 1x:
carry+IBS A 0.794 B 0.075 pooled 0.447 rolling 0.031.
+S3 chandelier reject: 0.235 / 0.093 / 0.178 / -0.597.
+S3 ma5 reject: 0.487 / 0.224 / 0.378 / -0.111.
+S3 floored: 0.813 / 0.559 / 0.684 / -0.338.
+S3 chandelier +S13: -0.587 / -0.336 / -0.475 / 0.380 (808 days only).
S3 loses to the pair on A, pooled and rolling on both registered exits. Dead by
the stated test.

The pair's rolling 0.031 comes from the 2022 refit shorting carry at -62% (train
2018-12..2021-11) and losing 7.41% that year; the 2023-2026 refits hold carry
+65% to +91%.

Grid, 80 cells: per-notional -25.66 to +46.63, median 7.19; 58 clear 1.5%, 38
clear with both halves positive. The edge rises as the stop threshold falls and
is largest in the region the preregistration excludes. One cell clears |t| 4.2:
lookback 20, ma5 exit, threshold 0.10, per notional 35.10 at 22.5% vol, z 4.75,
found by searching the grid.

Symbols: EURUSD, GBPUSD, USDJPY, AUDUSD, XAUUSD. All inside the challenge
universe; no index leg.

## 09:15 ORDER 13: THE REFIT INSTABILITY IS THE OPTIMIZER, AND ONLY RISK PARITY SURVIVES IT

Rolling 36m refit, 1m gap, financing inside the objective, gross 1x, OOS window
2022-01..2026-04 (1080 days, 5 refits):

max-Sharpe 0.031 | long-only 0.061 | shrink 0.25 0.175 | shrink 0.50 0.150 |
shrink 0.75 0.335 | inverse-vol 0.615 | +carry rank gate -0.454 | +carry
vol-scaled 0.006 | inverse-vol+gate 0.125. Carry alone 1.111, IBS alone 0.380.

Shrinkage improves monotonically with intensity, which is the signature of an
uninformative mean. The rate-differential gate is on 32% of months and destroys
the book. Only inverse-vol clears 0.425, and it estimates no mean at all.

Fixed inverse-vol on the full 2018-2026 sample (carry 0.714 / IBS 0.286) = 0.426,
which is the bar itself. In-sample tangency on the full sample = 0.453.

Two legs are too thin for mean estimation, not for observation count: SE of a
3-year mean is SR/sqrt(3), 0.435 Sharpe units for carry and 0.204 for IBS against
a 0.400 gap between the legs. Expected OOS SR^2 = in-sample SR^2 - p/T =
0.181 - 0.667 < 0. Defensible net Sharpe for this book: 0.43, not the 0.62.

## 09:16 ORDER 14: CARRY IS ONE REGIME, IBS IS NOT A LEG

Carry, full record 1999-07-01..2026-10-30 (6854 days; starts at CHF rate
coverage): 1.80%/yr gross per unit of notional against 1.5% financing = 0.30% net,
vol 5.25%, net Sharpe 0.06, max DD -32.81%, worst day -3.62%. Thirds 3.22 / -0.56
/ 2.76 gross. Regimes: pre-GFC 3.64, 2008-14 -0.72, 2015-19 0.56, 2020-21 0.09,
2022-23 hiking 7.01, 2023-24 plateau 1.28, 2025-26 4.29. The 1.111 Sharpe is the
hiking cycle; 2008-2021 averages -0.15%/yr.

Scaling that keeps the 10% static floor: 0.30x on the full record (0.09%/yr),
1.02x on 2018+ (1.58%/yr, floor cleared by 0.24 points in sample), 1.15x on 2022+
(3.10%/yr). Leverage cannot improve return per unit of notional.

Matched null z: 1.93 full, 2.10 on 2018+, 2.24 on 2022+.

IBS 2018+: 4.14% gross, 2.64% net, vol 11.11%, net Sharpe 0.24, max DD -29.29%,
worst day -6.80%, z 1.07. Edge over the zero-edge baseline on joint pass is +3.3
to +4.0 points at every leverage, against +14 to +48 for carry. Floor-intact
scaling 0.34x = 0.90%/yr.

Pair vs carry alone on the common window: 0.417 vs 0.408, +0.009 Sharpe for 2.8
points more drawdown. IBS does not earn a place; the book is one leg.

Defensible net Sharpe for single-leg carry: 0.36 on 2018-2026, 0.06 on the full
record. Plainly: it does not survive a 10% static floor with any margin.

## 09:19 ORDER 15: FINANCING HEADROOM, THE CHALLENGE OBJECTIVE, AND THE ZERO-EDGE FIX

Financing. Carry gross per notional 1.80%/yr full, 3.05% since 2018, 4.20% since
2022; those are the break-even markups. Full record at 0.85%: net 0.95%/yr,
Sharpe 0.18, floor-intact k 0.41x, 0.39% on capital. At 1.50% + swing (1.78%):
net 0.02%/yr. 2018+ at 0.85%: net 2.20%, Sharpe 0.51, k 1.03x, 2.26% on capital;
at 1.50%+swing net 1.26%.

Challenge objective, all books vol-targeted to 5%/yr, charge 1.50%. P(joint) and
median days: carry 2018+ 56.8% / 918d (zero-edge 22.1), pair 48.3% / 961d (16.2),
S3 ma5 79.4% / 805d (19.9), IBS 17.0% / 509d (14.4), S3 chandelier 4.5% (14.9),
trend 15.0% (19.3), carry full 29.9% (26.6). Nothing passes within 120 days except
S3 chandelier 0.19% and trend 0.26%; within 252 days S3 ma5 4.6% and trend 6.0%.
The joint measure is truncated by the sample end (29% for carry, 86% pair, 92%
IBS), so it is a lower bound and the baseline is truncated identically.

ZERO-EDGE ARTEFACT SETTLED. walk() agrees with a brute-force loop on 2611 of 2611
resolved starts. The 0.0 baseline was the sample: the demeaned 2018+ carry path
never gains 13.4% from any start (max excursion 12.78%). Simulated baseline over
300 block-bootstrapped paths: P(P1) 30.9% (sd 25.7), P(joint) 12.2% (sd 19.1).
Corrected edge at 1x: +41.2 on P(P1), +36.0 on P(joint). The sd across paths is
the real finding: 8.6 years pins the pass probability only to within ~20 points.

## 09:21 ORDER 16: S3 MA5 IS NINE TRADES, AND ONLY THREE BOOKS CLEAR ONE SD

S3 ma5 concentration: 176 trades, top 10 carry 115.5% of total P&L, top 5 67.8%,
top 1% (2 trades) 29.3%. Remove the top 5% (9 trades): per notional 10.29 -> -2.57,
P(joint) 81.3 -> 11.2, below its own zero-edge baseline of 20.6. Remove the top 1%
(2 trades): P(joint) 59.8. By third of sample the joint is 0.0 / 30.0 / 12.4, so
79.4 exists in no segment; it is a whole-path artefact of measuring from every
start across eight years.

Mechanism: identical entries, chandelier holds 5.63d mean and is in the market
33.9% of the time at 52.0% average notional; ma5 holds 1.93d and is in 11.6% at
18.6% notional. Shorter hold concentrates the same P&L over a smaller notional
denominator, doubling per-notional vol (22.07 vs 12.25), so vol targeting scales
it to k 0.23 against 0.41. At the common 5% vol the drift is +2.37%/yr against
-0.31%/yr. A 2.7-point drift gap at equal risk is the whole of 79.4 against 4.5.

Error bars: bootstrap sd of P(joint) is 18-25 points everywhere. Edge in sd above
own baseline: S3 ma5 2.64, pair 1.76, carry 2018+ 1.27, IBS 0.28, carry full 0.24,
everything else negative and inside one sd. Carry 2018+ against the pair is 8.5
points on an sd near 20: indistinguishable.

Money on the lifecycle mechanic ($10k, 16% challenge vol, 6% funded, $100 fee):
pair $1,181 net at 24m and $2,361 at 48m; carry 2018+ $1,018 / $2,118; trend $831
/ $1,174; IBS $581 / $1,227; carry full $462 / $1,080; S3 ma5 $263 / $633. The
$893 sits between carry full and carry 2018+. Caveat: the money column pays for
variance, not edge - trend earns $831 with a negative per-notional return.

## Order 17 — the structure priced (2026-12-08)

The money column in Order 16 said the challenge pays for variance. Priced properly,
that is the whole finding: with **zero edge**, the full loop returns **$1.60 of net
cash per $1.00 of challenge fee** over ten years, and $556 a year on a $10k account at
25% challenge / 25% funded vol. The multiple is 1.07 at 10/6 and 1.60–1.70 at 16–25%
challenge vol with 16–25% funded vol. The optimum is 25–30% in both phases; the binding
constraint is the 5% daily loss limit (P(joint) 0.346 at 25% vol, 0.300 at 32%, 0.185
at 50%), not the edge.

Why it is positive: a payout returns the balance to the initial size while the floor
stays at 90% (firm's own blog, quoted in the report). A driftless balance stopped at
0.90 therefore yields 10% of size in harvested profit, of which the trader keeps 80%:
0.8 x 0.10 x $10,000 = **$800 per Master account**, independent of vol. The simulation
gives $808–$822 for 6–25% funded vol. With P(joint) = 0.35 that is +$184 per attempt
before any strategy is involved.

Rules, priced one at a time on a frictionless reference (16% challenge / 6% funded,
24-month repeated purchase): 3 trading days 100% survives; 5% daily limit 100%; phase 2
fresh login 75%; 10-business-day cycle 58%; 1% minimum reward 43%; 3% daily limit 68%;
**35% consistency score −170%**; all stacked −5.5%. The consistency score is fatal and
it applies to exactly one cycle — the 100% on-demand one. The firm's FAQ states the
weekly and bi-weekly cycles are not subject to it, and the Striking System is listed
only under on-demand. The 80% cycle is the clean surface.

Edge on top at 25/16: carry 2018+ $398 per attempt (3.98x fee), pair inverse-vol $528
(5.28x), zero-edge baseline $184. S3 ma5 reads $11,469 (114.7x) on a Sharpe of 1.55 and
is arithmetic only: stripping the nine largest days leaves $3,047 (30.5x), still on a
book the programme has refused.

What makes it negative: not a missing edge but a negative drift. At 16/16 the loop
crosses zero at about **−8%/yr** (+$199 at −7.5%, −$381 at −10%); at 25/25 it is still
positive at −15%/yr. Financing is the drag that sets that floor: 1.5%/yr on gross
notional is 7.5%/yr at 5x leverage, so a zero-gross-edge book levered to 25% vol sits
at the crossing. Carry 2018+ (+9.3%/yr at 25% vol) and the pair (+14.1%) sit far above it.

Not priced: counterparty (fees non-refundable, the firm may change leverage and rules),
partial rewards (leaving profit in raises every number here), parallel accounts
(multiplies the annual dollar flow, leaves the multiple unchanged).

### Order 18 addendum — the two rows that looked contradictory

The rules table row "+ reward only every 10 business days, +$70.8, 58%" and the cycle
table row "bi-weekly 80%, -$16.9" are the same payout cycle in two different configs,
both at 16% challenge / 6% funded over 24 months. The first sits in an ablation whose
reference is frictionless: phase 2 continues from phase 1 equity, no minimum reward, no
daily limit, no minimum trading days, and only the cycle is switched. The second has all
of them on. Isolated, the 10-day cycle costs $50.7 of the $121.5 reference; the fresh
login costs $30.8; the 1% minimum costs $69.4; the 5% daily limit costs nothing at 16%
vol. The sign flip is those three, not the cycle.

Three measures at 25/25, zero edge, all rules, 80% cycle, all positive:
A single attempt 0.3435 x $822.01 - $100 = **+$182.36, 1.82x the fee**
B 10-year sequential loop +$5,530.77 on $3,471.57 of fees = **1.59x**, $553/yr
C 24-month sequential loop +$926.50 on $759.20 of fees = **1.22x**
A and B differ because in the loop a surviving Master account blocks the next purchase
and the last accounts are truncated at the horizon. A is the per-attempt price; B is the
realised rate.

Distribution at 25/25 over ten years: 5th +$210, median +$5,268, 95th +$11,559, 4.5% of
paths negative, 3.47 challenges bought a year, $347 a year in fees. Peak out-of-pocket
$400 at the median path, $1,700 at the 95th percentile, $3,780 worst of 3,000; the
bottom-5% runs peaked at a median $1,566. Over 24 months the same config reads p05
-$900, median +$656, 33% negative.

The daily rule is not what breaks it at 25%: 4.3% of failed challenges die on the daily
limit, 0.06% of path-days. At 30% it is 18.0% and 0.36%/day, at 35% 37.8% and 1.15%/day.
Median days from buying a challenge to a first payout is 67.5, conditional on getting one.

Both quoted facts check out verbatim (help/34501809112081 FAQ, retrieved 8 Dec 2026;
fundingpips.com/blog/prop-firm-payout, published 22 Nov 2026). The balance-reset
sentence is a worked example in an educational post, not contract text. If the balance
does not reset after a payout, every number in this section is negative.

## Order 19 — the 364-day accrual and the commission (2026-12-08)

FX swap accrues 1 day a day except Wednesday at 3, so a year of holding accrues
364 day-units over 252 business-day marks and every charge since 07 was 1.4444x
too small. Nominal 0.85 / 1.30 / 1.50 become effective 1.228 / 1.878 / 2.167 %/yr.

Carry full, per unit of notional: gross 1.857%/yr, vol 5.472. Net at nominal 0.85
+0.629% (Sharpe 0.115), at 1.30 -0.021% (-0.004), at 1.50 -0.310% (-0.057). Floor
intact k 0.358 / 0.298 / 0.278, net at k +0.225 / -0.006 / -0.086 %/yr. Carry
2018+: gross 3.152, vol 4.479. Net at 0.85 +1.924% (0.430), at 1.30 +1.274%
(0.285), at 1.50 +0.985% (0.220). k 1.031 / 1.025 / 1.023, net at k +1.984 / +1.306
/ +1.008 %/yr.

Break-even restated: the challenge-neutral break-even is an effective 1.30%/yr,
which is a NOMINAL markup of 0.90%, not 1.30%. At the central case of 0.85% nominal
the headroom is seven basis points a year, not forty-five.

Commission at $10/lot Swing (1 bp of notional per round turn), on measured turnover:
carry 2.06 units a year = 0.021%/yr; IBS 81.0 units = 0.810%/yr; pair 0.240%/yr;
S3 ma5 42.3 trades = 0.423%/yr. The 0.285%/yr carried since Order 15 was close for
the pair and wrong elsewhere: 12x too high for carry, half of IBS.

Order 17's edge-on-top at 25/25 with both corrections: zero edge $178 per attempt
(1.78x), carry 2018+ $279 (2.79x, was $366 on the old basis), pair $367 (3.67x, was
$467). The zero-edge row is untouched at 1.783x and the 25/16 row reproduces the
order-17 value of 1.835x exactly.

Wednesday rolls: carry 20.5% of position-days, IBS 19.8%, S3 ma5 21.6%, so the
accrual multipliers are 1.411 / 1.396 / 1.432. All three hold overnight and all pay;
364/252 = 1.4444 is the upper bound, a 252-row year with 52 Wednesdays gives 1.4127.

### Correction to the order-17 pair row

walkforward.series_all() adds 1 bp to ibs_mtm.COST_BP on each call instead of
setting it once, and order17c.py calls it twice, so the pair's IBS leg was charged
4.5 bp of spread rather than the 3.5 bp convention. The pair was understated, not
overstated: Sharpe 0.562 -> 0.615, drift at 25% vol 14.1% -> 15.4%. At 25/16 on the
old charge basis the corrected row is P(joint) 0.469, Master $1,430.89, +$571.09 per
attempt, 5.71x, against the 5.28x I reported. No other book is affected.

## Order 20 — the structure at $5,000, and the live fee (2026-12-08)

Live checkout, 2 Step Standard 5% daily USD, read 09:43-09:45 EET 8 Dec: $5,000
costs $39 (0.78% of size), $10,000 costs $72 (0.72%). The $100 carried since
order 12 was 28% too high, and the claim that the 5k is the better deal per
dollar of fee was backwards.

P(joint) is 0.3435 at both sizes; nothing in the rules has a dollar term. Master
$394.00 at 5k and $787.99 at 10k. Per attempt at 25/25: +$96.34 (2.47x) and
+$198.67 (2.76x).

Ten years at 25/25, 6,000 paths: 5k $315/yr on $135 of fees (2.33x), 5th pct
$514, median $3,021, 95th $6,249, 2.0% negative, 3.46 challenges a year, peak
cash $156 median / $585 p95 / $1,499 worst. 10k $651/yr on $249 (2.61x), $1,257 /
$6,241 / $12,679, 1.6% negative, peak $288 / $1,064 / $2,716. Twenty-four months
is where it looks worst: 28.2% of 5k paths and 27.2% of 10k paths are negative,
5th percentile -$359 and -$650.

The fee ratio does not move the optimum: both sizes peak at 0.25/0.25 on the
multiple and at 0.30/0.30 on dollars per year, and every per-fee cell at 10k is
the 5k cell times 1.083. The surface has two answers as it always did: the
multiple is maximised at or below 20% challenge vol, dollars per year at 30/30
($387 against $315 at 25/25, falling to $334 at 35/30 and $249 at 40/30).

Per dollar of p95 float over ten years: two 5k accounts on one wallet $0.95,
one 10k $0.61, one 5k $0.54, two 5k funded separately $0.67. The two-account
advantage exists only if a payout on one can pay the other's fees.

## Order 21 — cross-sectional momentum, second look (2026-12-08)

It was already run in tranche 4 (T071-T078) on the construction the order asked
for, and it was dead there: +0.99bp/mo gross, 0.96 cost, +0.03 net, t 0.00 over
286 months, random-ranking null at the 55th percentile. The two things the order
added do not change that.

Financing on 100% gross at the 364-day accrual is 10.2 to 18.1bp/mo depending on
the nominal markup, against a gross edge of one basis point a month. Net Sharpe
-0.15 at 0.85% nominal, -0.26 at 1.50%.

The rolling 36-month sign refit with a one-month gap is worse than doing nothing:
-24.60bp/mo at t -1.58, Sharpe -0.35, and -0.60 with financing. It held the short
side in 37.5% of months and lost on both sides, and the no-gap version is equally
bad, so the trailing sign is anti-predictive rather than mistimed.

Data inventory: the untouched blocks are CFTC positioning (7 FX plus gold,
weekly, 2015-2026) and the macro panel (DXY/SPX/VIX/TNX/FVX, daily, 2016-2026).
No M1, H1 or H4 data exists in this filesystem; the five 15-minute files have
already been through the harness's 5,700 trials.

## Order 22 — CFTC positioning (2026-12-08)

Built on CFTC TFF, 622 weekly reports 2015-01-06..2026-12-01, 7 FX plus gold,
positioning as (long-short)/open interest, z over 156 weeks, weekly
dollar-neutral tercile books, entry at the Monday close after the Friday
release. Financing 4.17bp/week on 100% gross.

Every cell is negative except momentum on dealers, which nets +1.12bp/wk at
t 0.48 and decays across thirds (+9.77, -0.24, -5.69). The null, 400 joint date
permutations, is centred at -0.7 because financing has no drift to pay it once
the timing dies; the best cell is the top of 400 draws. Lag: entering at the
release itself is worth 0.1 to 0.2 Sharpe and turns the best cell negative at a
one-week delay.

Positioning does not predict the pair's legs: correlations with next-week carry
and IBS are +0.02 and -0.03 at best over 411 weeks, and gating the pair on the
dealer or leveraged-money sign cuts its OOS Sharpe from 1.09 to 0.42.

Dead as a stream and dead as a conditioner. Nothing clears 0.3, so no
combination test.

## Order 23 — time-series momentum on the wide panel (2026-12-08)

31 instruments (18 equity, 9 commodity, 4 FX), monthly 2001-12..2026-11, sign of
own past return, equal risk per instrument scaled to a 10% ex-ante portfolio vol
from the trailing 36-month covariance. Gross notional deployed at 10% vol: FX
2.07x, equity 1.30x, commodity 0.92x, the 31-market book 1.71x. That is the whole
result: a low-vol universe needs more notional per unit of risk and the charge
lands on notional, so FX pays 4.5%/yr of capital to carry 10% vol against 2.8%
for equities and 2.0% for commodities.

Gross return per unit of notional: all 3.01% at 12m (3.25% at 6m), equity 1.96%,
commodity 1.50%, FX 0.32%. Ratio to the 2.167% charge: 1.39x, 0.90x, 0.69x,
0.15x. The 4.5% screen is missed everywhere, best 0.72 of it.

Net Sharpe at every lookback is 0.11 or below, and negative in most classes. No
lookback is stable across halves: every cell positive in the first half, every
cell at or below zero in the second. The 31-market gross Sharpe of 0.34 sits at
the 94th percentile of a random-sign null.

The pair's carry leg earns 1.86% per unit of notional, 0.86x of the charge, level
with equity trend. The universe is not the problem; the notional requirement is.

VIX: the 5-day change correlates -0.132 (t -2.78) with next week's pair return and
persists OOS at -0.099, but gating adds nothing (1.08 vs 1.04). Holding only above
VIX 20 gives 1.27, on a threshold picked from the same sample. Dropped.

## Order 24 — where trend stopped (diagnostic, 2026-12-08)

The break is in the world, and it is specific to trend. Quandt-Andrews sup-F on
monthly gross returns, critical value 8.85: 31-market book 13.79 at 2009-02,
equity 11.76 at 2009-02, FX 7.84 at 2009-01, commodity 6.46 at 2020-01. Rolling
36m Sharpe crosses zero in 2011-09 and the book never holds above zero for a year
again.

Every trend construction turns in the same quarter: trend6m_1x breaks at 2009-03
with sup-F 14.28, the largest in the file. Carry does not break, 3.45 at 2007-07,
and its Sharpe from 2013 is 0.45 against 0.40 over the full sample. IBS does not
break either.

Mechanism: panel realised vol is identical either side (0.195 vs 0.196) so the
vol regime is out. Dispersion fell from 0.184 to 0.162 but recovered to 0.178 by
2020-26 while trend did not. One-month autocorrelation went from +0.02 to -0.06
after 2013, worth about 13bp a month, too small. The direct measure is the 12m
sign hit rate: 54.1% in 2004-2011, 51.6% in 2012-2026, payoff +34.72bp per
instrument-month then -1.16bp. A 2.5-point hit-rate decay is the whole of it.

Consequence for everything downstream: a trend stream cannot be rebuilt by
changing the universe, the lookback or the vol target. The thing that paid
stopped being right, and it stopped being right everywhere at once in 2009.

## Order 25: the whole store re-run on the 27 equity and commodity markets

Universe 18 equity indices plus 9 commodities, crypto and the 4 FX dropped. Test
window 2013-01..2026-11 with the full sample beside it. Seven cells at a 10% vol
scale so the notional charge is comparable.

Nothing clears 0.6 net after 2013. Nothing is even positive net after 2013. The
best net Sharpe in the test window is -0.248 (RSI2), the best gross is 0.092
(RSI2 again), then TSMOM 12m at 0.090 gross and -0.255 net. The break-even
Sharpe implied by each cell's own notional is 0.19 to 0.34, and the cells deliver
between -0.32 and +0.09 of gross Sharpe. The gap is not close.

TSMOM on the 27 is slightly worse than on the 35-market panel that included
crypto and FX: full-sample gross Sharpe 0.283 at 12 months here against 0.340 on
the wider panel (order23_grid.csv, 12m/all). Notional required at 10% vol is 1.2 to
1.6x on the equities and commodities, against 2.07x on FX, so the charge is
milder here and it still does not work: 2.6% a year at 1.22x against a gross
return of 2.3% per unit of notional.

RSI(2), the one construction the order asked to move off FX, is the only cell
with a positive full-sample net Sharpe (0.251) and the only one positive on gross
return per unit of notional in both halves of the test window (0.63% and 1.56%).
It is still net negative after 2013 (-0.248) because its gross return per unit of
notional is 1.0% against a 2.167% charge. It also decays the way the trend cells
do: gross Sharpe 0.57 full sample, 0.09 after 2013.

Halves inside the test window show no cell positive net in either half except
TSMOM 1m in 2020-26 at +0.06, which is one cell of fourteen and inside noise.

Carry-like information outside FX: none exists in the store. Every file was
inspected. xsec_daily_yahoo holds one close per market; macro_daily holds five
index closes; bundle1 M15 holds OHLC plus spreads for five FX and gold;
fx_spot_daily holds spot rates; carry_rates_3m holds 3-month deposit rates for 9
currencies; the two COT files hold positioning for 7 FX and gold. No file holds a
second expiry for any market, so no futures curve and no roll yield is
computable. No dividend field, no total return series, no index basis.

Constructions that could not run on the 27: IBS (S12) needs OHLC and the panel is
closes only; the COT commercial index (S7) needs positioning per market and the
store has 7 FX and gold; pre-FOMC (S8) has no calendar. Month-end (S9) was
already killed on the project's own evidence at best |t| 1.45 over 36 windows.

Ledger: T128-T134 the seven cells, T135-T137 the three blocked constructions,
fourteen new result rows.

## Order 26: the crypto cell, BTC ETH SOL

Windows: BTC 2014-09-17, ETH 2017-11-09, SOL 2020-04-13, all to 2026-12-08.
Common window 2020-04-13..2026-12-08. Every crypto cell sits inside post-2013,
so there is no pre-2013 comparison. The registered constructions each start
later than the data: TSMOM 2022-04 (needs 3+ instruments and a 24-month vol
window), XS 12-1 2018-12, RSI(2) 2018-07. The TSMOM cell is 55 months and cannot
be lengthened without relaxing the registered rules.

The notional arithmetic inverts as the order expected. Reaching 10% vol needs
0.20x gross notional for the monthly books and 0.055x for RSI(2), against 1.2 to
1.6x on the 27 equity and commodity markets. Financing is 0.43%/yr for TSMOM 12m
and 0.12% for RSI(2), and break-even Sharpe falls to 0.01-0.06. Financing is not
what kills crypto.

Nothing clears 0.6 net. Best is TSMOM 1m at 0.320 (55 months, monthly t 0.69),
then RSI(2) at 0.298, then XS 12-1 at 0.209. Cost is not decisive: quadrupling
the spread from 5 to 20bp per side moves RSI(2) by 0.06 and the monthly books by
0.01-0.05, because the monthly books turn over once a month.

The ledger's 0.27 crypto number reproduces at 0.268 and was always the
three-name book: the S15 crypto class in the 35-market run was BTC, ETH and SOL
with min_n=2, so it is not a wider-panel artefact. It is net of 2.5bp cost and
gross of financing; at 10bp per side with financing it is 0.209.

A tercile split on three names is one name per third: long the best, short the
worst, middle never held. Not degenerate to nothing, but a single pair with no
diversification. The 1-vs-rest variant agrees (0.261 gross against 0.268), so
the answer does not depend on the choice.

The cells that look alive are carried by a handful of observations. RSI(2) is in
the market 286 days of 2,171 in 78 episodes, its top five days are 111% of the
total net, worst day -3.17%, monthly t 1.06. XS 12-1 has monthly t 0.59 and its
best three months are 162% of the total net. TSMOM 1m has monthly t 0.69 and its
best three months are 136% of the total.

Survival, not Sharpe, is the binding constraint. A 3% daily loss has a 1%-per-day
chance at 20.5% annualised vol and 0.1% at 15.4%. At 15% vol the best cell earns
4.8% a year on capital. The XS book as registered is 100% gross at 41% vol: 8.6%
a year with a 12.3% chance of a 3% day, which is certain over a year. The file's
own fee evidence says 5% daily and 10% max for 2-Step Standard, not 3%; at 5% the
ceiling rises to about 34% vol.

Ledger: T138-T145, fifty new result rows.

## Order 27: London opening-range breakout and Asia range breakout, five M15 instruments

Ledger first. Both constructions were already in the project, neither on these five
instruments. ORB is Round 29 of the range-break harness: US cash session, Fibonacci
retracement of the break leg, index CFDs, net -0.238R to -0.261R, gross -0.018R. The Asia
range break is Round 21: 14 crosses, n 35,104, net -2.55bp, t -14.9, and not one of the five
is in that universe. The ~5,700 trial sweep is the harness's cumulative M at Round 26, a
parameter search with walk-forward selection and flat per-pair costs, bar |t| about 4.2, and
ORB is not inside it. The forward book is the Asian range break on GBPUSD and EURUSD, paper,
Yahoo 5m, no overlap with ORB.

45 cells run, 75,697 trades, per-bar spread at entry and exit. One cell clears 0.6 net:
London ORB on USDJPY, 60-minute range, opposite-side stop, 16:00 exit, Sharpe 1.92 on 1,596
trades, +0.224R, t 4.84, maxDD -25.9R, 7/7 years positive, both legs positive in every full
year, best trade 4.8% of the net.

What the file's spread column actually is: a constant per instrument, not a per-hour series,
and raw ECN levels on FX (EURUSD 0.09bp, GBPUSD 0.23bp, USDJPY 0.14bp, AUDUSD 0.87bp) but
wider than retail on gold (10.83bp). The spread as a fraction of R decides the grid: 0.5-4.5%
of R with a range stop, 1.6-97% with a 1-ATR stop. Every one of the 20 ATR-stop cells is
negative, and their gross is already -0.17 to +0.02R because a 1-ATR stop on a 15-minute bar
sits inside the noise. Gold is dead in every cell at 10.83bp.

Decomposition: the break direction carries a real edge on USDJPY and GBPUSD (t 2.8-3.9) and
nothing on EURUSD or AUDUSD. On USDJPY 38% of the net is payoff geometry, not direction: a
coin-flip entry at the same bar with the same stop distance earns +0.083R (t 1.87) and the
fade of the break earns +0.058R (t 1.27). On GBPUSD the geometry is zero and the whole
return is the direction.

Not a hit. Out of sample cannot be tested: no pre-2020 M15 data for USDJPY, GBPUSD, EURUSD
or XAUUSD, so all 45 cells are in-sample on 2020-2026. The correction passes only
marginally (t 4.84 against 4.2; the direction component alone is 3.85). The 2x-spread
condition passes (+0.215R). The pass simulation has not been run. Next step if wanted: the
pass simulation on this cell, and the same rule on the harness's 14 crosses where 2015-2024
M1 data exists, which is a genuine out-of-sample universe.

Ledger: T146-T190, 45 cell rows plus 11 geometry rows.

## Order 28B: pass simulation, USDJPY London ORB r60 (FundingPips 2-Step Standard)
Earlier passsim numbers (100% daily breach) were a bug (balance started at 0); discarded and re-run.
Inputs: 1,596 trades, net +0.224R, one trade per day, max gap 4 days, worst trade -1.29R.
5,000 block-bootstrap paths (block 20) plus 320 historical rolling starts. Marks at trade exits.
Daily-loss (5% and 3%) and 30-day inactivity never bind: 0.0% in every cell. Only the static 10% binds.
Results in order28_passsim.csv. Ledger T191-T192. Part A (14 crosses) sits with the range-break agent.
Discarded: my attempt to measure intra-trade floating drawdown from M15 bars; stored exit_ts on stop trades is not the stop time, so the window includes bars after the stop.

## Order 29: reversion books as portfolio components (8 Dec, 10:44)
At his real all-in cost ($5/lot RT = 0.39bp + measured spread: EURUSD 0.48, GBPUSD 0.62,
USDJPY 0.53, AUDUSD 1.26, XAUUSD 11.22bp) the IBS book is Sharpe 0.36, day-clustered t 1.06,
4.06%/yr at 11.2% vol, 1,251 trades 2018-2026; RSI2 is 0.20, t 0.59. At the programme's old
5bp/leg convention IBS was 0.04 and RSI2 0.17, so the old cost model, not the signal, was
what made the reversion books look dead. The nine-cell IBS grid runs Sharpe 0.21-0.40, median
0.36: stable, small, no fitted spike.
But the daily rule, not the floor, is what caps them. Worst day in units of the book's own
daily sigma: IBS 9.7, RSI2 14.3, the London ORB book 1.6. At a 10% total-death budget IBS
needs 1,897 days and RSI2 2,496 against the ORB book's 665: 3.5x slower per unit of challenge
risk. IBS and RSI2 correlate 0.24 with each other, so the reversion family is one bet.
On the only window where the ORB book exists (2018-2024) IBS earns Sharpe 0.10 and RSI2 -0.03;
IBS's 0.36 comes from 2025-2026 (2.22bp/day against 0.46bp/day over 2018-2024). Joint pass sim
with tangency weights (ORB 82.9 / IBS 17.1 / RSI2 0) gives a 728-day median at 8.6% dead against
724 days at 9.1% for ORB alone. Equal risk gives 1,642 days. The combination closes 0% of the
13.6x gap. Correlation ORB/IBS -0.043, ORB/RSI2 -0.024; the tail is friendly (only 7 of 1,827
days with both in their worst decile, against 18 expected) but both reversion books hold
overnight, which this matrix cannot see.
Exploration, in-sample 2020-2026 on AUDUSD/USDJPY/XAUUSD: a 1.5xATR20 hard stop lifts IBS Sharpe
0.50 to 0.60, cuts the worst day from -11.1 to -6.3 sigma and the pass median from 1,826 to
1,177 days. It buys the tail down but not to the ORB book's 1.6 sigma, so the book stays
un-sizeable. Best of five stop levels on one sample; t 1.46 to 1.77 is inside the noise.
Ledger T193-T199 plus 5 result rows.

## Order 30: multi-week / multi-month trend, 42 markets, 2005-2025 (8 Dec, 12:00)
Universe: 18 equity indices, 9 commodities, 4 FX majors, 8 FX crosses built from the spot panel,
plus crypto (reported but out of scope; ex-crypto the best cell is 0.347 vs 0.388).
Ten structures, vol-scaled to equal risk per market, equal weight across markets.
Full-sample Sharpe, his cost: tsmom 63/21 0.388 (t 1.80, 8.77bp/trade, maxDD -9.3%), donchian 55
0.296, donchian 100 0.288, tsmom 252 0.291, tsmom 126 0.274, ma 50/200 0.168, ma 20/100 0.163,
ma 10/50 0.148, donchian 20 0.112, tsmom 21/21 0.062. Median 0.221, range 0.062-0.388.
WALK-FORWARD: the 2005-2014 winner (tsmom 63/21, 0.555) delivers 0.206 on 2015-2025, t 0.69.
Median out-of-sample Sharpe across the ten cells 0.018; six of ten negative out of sample.
By class on the best cell: equity indices 0.33 (t 1.55), FX crosses 0.40 (t 1.87), FX majors 0.19,
commodities -0.18 (t -0.83, maxDD -42.4%); 2015-2025 the same order gives 0.28 / 0.08 / 0.02 / -0.38.
Correlation to the ORB book: -0.018 to +0.024 across cells, -0.001 for the blend of all ten.
Pass simulation: trend alone at the 10% death budget needs ~0.20%/sd for a ~2,400-day median;
2015-2025 only, 0.15%/sd gives 10.0% dead and 2,655 days. Joint with ORB at correlation 0.00:
ORB alone 595 days at 8.9% dead; +15% trend 720 days; +30% 892; +50% 1,537.
The rule that comes out of it: at correlation zero a second book only helps if its Sharpe exceeds
the first's. ORB is 0.78, the trend family is 0.39 in sample and 0.21 out of sample, so it dilutes.
Cost: 4.3% of gross on the best cell (spreads doubled -> Sharpe 0.388 to 0.372); 39% of gross on the
21-day version, which is why the fast cells die. Ledger T200-T234, 10 result rows.

## Order 31: cross-sectional momentum, 42 markets, 2005-2025 (8 Dec, 12:03)
Long top decile, short bottom decile, inverse-vol within each side, dollar-neutral, weekly or
monthly rebalance, lookbacks 21/63/126/252 with and without a 21-day skip: 16 cells.
Full-sample Sharpe median 0.046, range -0.215 to +0.301 (best xs 21 skip0 weekly, t 1.40,
worst day -7.8sd, maxDD -38%). Eight of 16 cells positive.
Walk-forward: the 2005-2014 winner (xs 21 skip21 monthly, 0.317) delivers -0.305 on 2015-2025,
t -1.03. Median out-of-sample Sharpe 0.052; best out-of-sample 0.485 on xs 126 skip21 monthly
(t 1.72) which selection would not have picked.
Correlation to the ORB book -0.017 to +0.005, blend -0.006: genuinely independent, and worth nothing.
Joint with ORB: 0% 595d/8.9% dead, 15% 689d/7.7%, 30% 692d/9.4%, 50% 1,098d/7.9%.
The 15% arm is the only case in three families where adding a book raised portfolio Sharpe
(0.78 to 0.79) and it still costs 94 days, because its worst day is 7.8 sigma against 1.6.
BUG FOUND AND FIXED IN MY OWN CODE, recorded because it produced plausible nonsense: the first
run set non-selected names to zero, replaced zeros with NaN and forward-filled, so every name ever
selected stayed in the book. Gross exposure 6.2x on a book meant to be 1.0x and drawdowns of -200%.
Fixed to explicit zeros at each rebalance with a vol floor and a weight cap; the numbers above are
the corrected run.
THE FAMILY-LEVEL FINDING: everything uncorrelated to the ORB book has Sharpe 0.0-0.4 and a worst day
of 6-14 sigma; the ORB book has 0.78 and 1.6. A second stream only helps if its daily tail looks like
the ORB book's, which means intraday, flat by the close, one position at a time.
Next candidate proposed: 52-week-high proximity on the equity and commodity panel, monthly rebalance,
1-3 month holds, walk-forward; second choice the close-to-open drift on the same indices.
Ledger T235-T254.

## Order 32: 52-week-high proximity, 27 equity and commodity markets (8 Dec, 12:05)
Signal P/max(P,252d), long the names closest to the high, inverse-vol within each side, holds of
21/42/63 days in overlapping monthly cohorts, long-only and long/short, 2005-2025, his cost.
Twelve cells, Sharpe median 0.162, range -0.306 to +0.422. Every long/short cell is at or below
zero: the short leg earns nothing and the long leg carries the book. Worst day -5.6 to -10.0 sigma
standalone, the worst tail of any family tested.
Walk-forward: the 2005-2014 winner (h63 LO top33, 0.364) delivers 0.495 on 2015-2025, t 1.67. First
family where the selection winner was also the best out-of-sample cell. Median OOS 0.105, 7 of 12
positive. Correlation to the ORB book -0.006 to -0.033.
Joint pass sim, three seeds: ORB alone 595/606/598 days at 0.45%/sd and 8.9-9.7% dead (at 0.50% it
reaches 512-515 days but 11.5-12.2% dead, over budget). With 20% in the 52-week book at 0.50%/sd:
500-504 days at 8.8-9.0% dead. With 30%: 489-496 days at 8.3-9.3%. Portfolio Sharpe 0.78 -> 0.86.
The first genuine improvement in four families, 16-18% off the median, stable across seeds.
Why it works: its bad days are crash days and the ORB book is flat then. Joint worst day -3.1 sigma
against ORB's -1.6, so the fat tail is diluted not removed.
Why it is not a hit: the improving book is long-only equity and commodity beta with no working short
leg, the sample's crashes are 2008 and 2020, the gain rests on one construction chosen on the
selection split, and 489 days is still eight times sixty.
Ledger T255-T270.

## Order 33: stressing the 52-week joint improvement (8 Dec, 12:08)
Baseline ORB alone on 2015-2024: 600 days at 0.45%/sd, 9.3% dead, Sharpe 0.78.
1. Construction: five of six long-only cells at 30% beat the baseline (top33 hold63 487, hold42 497,
hold21 496; top10 hold63 509, hold42 515). The exception is top10 hold21 at 638, worse than baseline.
Three names a side is too few; nine is enough.
2. Universe: equities only 427 days (Sharpe 0.89), commodities only 665 (worse than baseline). The
improvement is an equity effect and equities alone give more of it than the combination.
3. Sub-periods: 2015-2019 634 -> 488; 2020-2024 766 -> 531. Both halves improve.
4. Ex-2020: 905 -> 611, 32% improvement. But 2008 is not in the joint window at all (ORB starts 2015),
so the joint result has never seen a 2008-type crash and the book supplying the improvement is the
one most exposed to it.
5. Sizing: 10% 505, 20% 498, 30% 487, 40% 483. A plateau, not a peak.
Conclusion: the mechanism is that a long-only equity book's bad days are crash days the ORB book sits
out, not that the 52-week signal has an edge. Real but conditional, 600 -> 487 days, still 8x sixty.
Ledger T271-T289.

## Order 34: does the 52-week crash tail hold without the ORB window (8 Dec, 12:09)
The ORB book cannot be rebuilt before 2020: intraday history is GBPUSD/EURUSD/USDJPY/XAUUSD from
2020-01 and AUDUSD from 2018-01, no GBPJPY intraday, nothing intraday before 2018.
Equity-only 52w book (top third, hold 63), 2005-2025: 5.86%/yr at 14.75% vol, Sharpe 0.398, t 1.85, worst day -11.1sd.
Tail is a stable property, not 2020 luck: seven years produce clusters of worst-3% days - 2008 35
days (worst -8.40sd, year -59.4sd), 2009 17, 2011 17 (-5.71), 2015 8, 2018 6, 2020 19 (worst
-11.05sd, year +10.1sd), 2022 5, 2025 5.
Overlap 2015-2024: 52w worst 3% mean -2.74sd worst -11.05; the ORB book on those same days averages
+0.42sd with a worst of -0.79sd. ORB worst 3% mean -0.83sd worst -1.60; 52w on those days +0.09sd.
Joint 70/30 on the 52w tail days: mean -0.53 portfolio sd, worst -2.65 = -1.33% at 0.50%/sd.
2008 substitution using the ORB's 2020 crash window: at 30% weight a typical 2008 day is +0.45sd and
the worst is -3.04sd, i.e. -1.52% of equity against the 3% daily limit; the year costs about -5.0%
against the 10% floor (52w leg -8.9%, ORB leg +3.9%).
Not cleared: the substitution assumes the ORB behaves in a 2008 as it did in March 2020, one crash
observed not two, and sterling's 2008 collapse is exactly this book's instrument.
Ledger T290-T295.

## Order 35: the joint test with the real 2008 inside the sample (8 Dec, 12:14)
ORB rebuilt 2005-2025 (orb_hist_daily.csv), verified identical to the 2015-2024 series on the 2,608
common days (max abs diff 0.00). 2005-2024: 0.1241R/day, sd 2.6345, Sharpe 0.748, worst -5.63R.
Equity-only 52w overlay Sharpe 0.357 on the same window. 5,186 days.
Joint pass sim, each weight re-optimised on the 21-year series, four seeds:
0%  Sharpe 0.75, 0.45%/sd, 609-626 days, dead 8.2-9.1%
15% Sharpe 0.81, 0.50%/sd, 501-517 days, dead 8.4-9.6%
30% Sharpe 0.84, 0.50%/sd, 487-504 days, dead 7.8-8.7%
50% Sharpe 0.80, 0.40%/sd, 653 days at the fastest size inside budget; 0.50% gives 448-455 days at 21% dead
Worst day by year as % of equity: 2008 -0.36% at 0% weight, -2.02% at 30%, -2.63% at 50%; 2020
-0.37% at 0%, -1.73% at 30%, -2.88% at 50%. 2008 was a good year for the ORB book (+73.3R, Sharpe
1.82); the overlay is what makes it the joint's riskiest year.
Conclusion: the overlay survives a real 2008 and the recalibration. ~19% off the median (617 -> 495).
Bound: at 30% weight a crash day 1.5x worse than 2008's worst breaches the 3% daily rule; at 15% the
2008 worst day is -1.11% and the cost is 16 days of median.
Ledger T296-T299.

## Order 36: the 52-week overlay is long equity beta, not a signal (8 Dec, 12:18)
Vol-matched standalone 2005-2024: plain beta 18 equal-weight Sharpe 0.34 (t 1.56, worst -10.4sd),
inverse-vol 0.37 (1.69, -9.6), SPX only 0.41 (1.84, -10.7), 52-week equities-only 0.36 (1.62, -11.0),
random-9 control 0.35 (1.60, -10.9). Correlation of the 52-week book to plain equal-weight beta on
the same 18 indices: 0.930. To the random-9 control: 0.938.
Joint with the ORB book, 10% budget, 2005-2024: at 30% weight plain equal-weight beta gives 493 days
(dead 8.7%, 2008 worst -1.81%), inverse-vol beta 487 (8.6%, -1.84%), 52-week book 495 (8.4%, -2.02%),
random-9 control 491 (8.6%, -1.77%), SPX only 385 (9.7%, -2.32%). At 15% weight every arm is 511-516.
THE FINDING: the ranking adds nothing a random selection of the same breadth does not. The work is
done by being long equities for part of the risk budget, not by the signal. The optimisation problem
is now which equity exposure, what weight, and whether the crash day is worth it.
Pick: 18-index inverse-vol basket at 30% (487 days, 8.6% dead, 2008 -1.84%) over SPX at 30% (385 days,
9.7% dead, -2.32%) because SPX's edge is one market's best-in-sample run.
My own error, recorded: the vol-matching multiplier was wrong by 252x in the saved series, which
inflated ann/vol only; Sharpe, t, worst-in-sigma and every joint result are scale-invariant.
Ledger T300-T314.

## Order 37 — currency-level momentum on six currencies (S37)

**Answer: no, no, and only nominally.** Currency-level momentum is worse than the pair-level
version already killed (median full-sample Sharpe -0.029 against +0.046, and 6 of 8 cells
negative out of sample). Conditioning on the average forward discount, cross-sectional
volatility and dispersion does not survive: median out-of-sample Sharpe across the 30-cell
grid is -0.262 and 2 of 30 cells are positive. The one conditioning that looks alive (trade
only when foreign short rates sit above the USD, AFD q0.35 high) trades on 4% of
out-of-sample days because its 2005-2014 threshold almost never recurs after 2015. A size
exists that respects both the 3% daily rule and the 10% static floor, and at that size the
book earns 0.3% to 2.2% a year. Correlation to the ORB book is 0.00 to 0.05.

Data: `/downloads/fx_spot_daily_h10-e4291337.csv` (USD per unit for EUR GBP AUD NZD, JPY
inverted), 5,261 days 2005-2025. Forward discount: `/downloads/carry_rates_3m-f30d46ac.csv`
columns USD EUR GBP JPY AUD NZD, monthly, 12/12 months present for all six every year
2005-2025 except 2020 (11 months). FRED was not needed; no series was substituted.
Rule: six currencies, USD numeraire (USD return identically zero), long the top 2 and short
the bottom 2 of the trailing-return ranking, inverse-vol weighted inside each leg, 0.5 of
risk per leg, dollar-neutral. Cost 0.6bp round trip per leg (0.39bp commission + measured
major spread). Selection 2005-2014, scoring 2015-2025.

### Stage 1 — unconditional (8 cells, T315-T322)

| cell | ann % | vol % | Sharpe | t | worst day (sd) | maxDD | sel Sharpe | OOS Sharpe |
|---|---|---|---|---|---|---|---|---|
| 21d weekly | -0.34 | 5.01 | -0.067 | -0.31 | -9.90 | -24.4 | 0.103 | -0.290 |
| 21d monthly | -0.86 | 5.04 | -0.170 | -0.78 | -10.10 | -30.3 | 0.085 | -0.514 |
| 63d weekly | 0.44 | 5.17 | 0.084 | 0.39 | -9.59 | -20.4 | 0.349 | -0.271 |
| 63d monthly | 0.42 | 5.12 | 0.083 | 0.38 | -9.93 | -20.6 | 0.304 | -0.224 |
| 126d weekly | -0.07 | 5.11 | -0.014 | -0.06 | -9.71 | -26.0 | 0.175 | -0.272 |
| 126d monthly | -0.22 | 5.14 | -0.043 | -0.20 | -9.89 | -22.1 | 0.085 | -0.221 |
| 252d weekly | -0.56 | 5.03 | -0.111 | -0.51 | -9.88 | -24.3 | -0.245 | 0.051 |
| 252d monthly | 0.21 | 5.05 | 0.041 | 0.19 | -8.86 | -23.4 | -0.026 | 0.122 |

Median full-sample Sharpe -0.029 (pair-level cross-sectional momentum, S31, 16 cells:
+0.046). Median OOS -0.247. Two cells positive out of sample, both the 12-month lookback,
neither with t above 0.4. Every cell that looked positive in selection is negative out of
sample. Tail -8.9 to -10.1 sd, so no size inside the 3% daily rule reaches a return worth
having.

### Stage 2 — conditioning (base 63d weekly; 30 cells T323-T352, 4 combos T353-T356)

Thresholds are 2005-2014 quantiles of each condition, frozen, then scored on 2015-2025.
AFD = mean over EUR GBP JPY AUD NZD of (3m rate - USD 3m), used from the following month.
CSV = 21-day mean of the daily cross-sectional sd of the six returns, annualised.
DISP = cross-sectional sd of the six trailing 21-day returns.

| condition | cells | median OOS | best cell by selection | sel | OOS | in market (sel / OOS) |
|---|---|---|---|---|---|---|
| AFD | 10 | -0.271 | AFD q0.35 high (thr 1.14%) | 0.469 | 0.086 | 0.66 / 0.04 |
| CSV | 10 | -0.176 | CSV q0.65 low (thr 8.2%) | 0.420 | -0.275 | 0.65 / 1.00 |
| DISP | 10 | -0.177 | DISP q0.80 low (thr 2.9%) | 0.600 | -0.267 | 0.80 / 1.00 |
| AFD+CSV | 1 | - | frozen | 0.405 | 0.125 | 0.37 / 0.04 |
| AFD+DISP | 1 | - | frozen | 0.678 | 0.084 | 0.49 / 0.03 |
| CSV+DISP | 1 | - | frozen | 0.348 | -0.309 | 0.59 / 1.00 |
| AFD+CSV+DISP | 1 | - | frozen | 0.393 | 0.120 | 0.32 / 0.03 |

Whole grid: median OOS -0.262, 2 of 30 positive (AFD q0.2 high 0.138, AFD q0.35 high 0.086).
Three AFD-high cells (q0.5, q0.65, q0.8) have no out-of-sample measurement at all: their
threshold is never crossed after 2015, so the book is flat for the whole scoring period.
The AFD threshold fitted in a 4%-average-rate decade does not describe the ZIRP decade.
A 0.086 OOS Sharpe on the 4% of days the filter is on is a handful of months, not a sample.

### Stage 3 — tail, size, pass sim, correlation (T353-T356 area)

| book | ann % | vol % | Sharpe | t | OOS Sharpe | worst day (sd) | worst day % | worst month % | maxDD (sd) | size at 10% DD | size at 3% daily | corr ORB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| unconditional 63d w | 0.44 | 5.17 | 0.084 | 0.39 | -0.271 | -9.59 | -3.13 | -6.05 | 62.7 | 0.16%/sd | 0.31%/sd | 0.00 |
| AFD q0.35 high | 1.29 | 3.91 | 0.330 | 1.51 | 0.086 | -12.69 | -3.13 | -3.43 | 33.0 | 0.30%/sd | 0.24%/sd | 0.01 |
| AFD+DISP frozen | 1.15 | 2.45 | 0.469 | 2.14 | 0.084 | -10.31 | -1.59 | -2.51 | 33.8 | 0.30%/sd | 0.29%/sd | 0.01 |

Worst day is in the book's own sigma at 1x; worst day % is that day as a share of equity at
1x. The unconditional book already loses 3.13% of equity on its worst day at 1x, so it cannot
run at 1x at all. At the size that keeps the historical drawdown inside a 10% static floor,
the AFD+DISP book runs 4.70% vol and earns 2.17%/yr in sample; at its out-of-sample Sharpe of
0.084 the same size earns 0.39%/yr. Correlation to the ORB book is 0.00-0.05 on 2005-2024.

Pass simulation, block-21 bootstrap, 2,000 paths, phases sequenced, 3% daily, static -10%:

| book | weight on ccy | risk %/sd | P(pass) | P(static) | median days |
|---|---|---|---|---|---|
| AFD+DISP standalone | 100% | 0.20 | 94.8 | 2.4 | 2,512 |
| AFD+DISP standalone | 100% | 0.30 | 84.2 | 6.3 | 1,467 |
| ORB alone | 0% | 0.30 | 96.4 | 3.6 | 764 |
| joint, unconditional | 15% | 0.30 | 98.5 | 1.5 | 1,280 |
| joint, unconditional | 30% | 0.30 | 99.0 | 0.8 | 1,543 |
| joint, unconditional | 50% | 0.30 | 98.2 | 1.0 | 2,003 |
| joint, AFD q0.35 | 30% | 0.30 | 99.6 | 0.4 | 1,395 |
| joint, AFD q0.35 | 50% | 0.30 | 100.0 | 0.0 | 1,638 |
| ORB alone, risk-matched to the 30% joint | 0% | 0.21 | 99.2 | 0.8 | 1,164 |

The joint "improvement" is a dilution artefact: the currency book is low-vol and uncorrelated,
so adding it lowers the joint's variance, and a lower-variance positive-drift path reaches
+8% before -10% more often. Trading ORB 30% smaller does the same thing (99.2 against 99.0),
and that control needs no second book. The gain is inside the simulation's own noise
(2,000 paths, ~0.3pt standard error).

Sixty-day horizon: at every size inside the 3% daily rule, P(+8% before -10% within 60 days)
is 0.0-0.9% for the currency books, and 0.0% for the ORB book too. The +8%/-10% bar is not
reachable in 60 days at these risk levels by anything in the programme; the numbers above are
full-horizon bootstraps, the same harness used in every earlier order.

## Order 38 — ORB prior-day range regime decomposition (S38, 13 variants T357-T369)

Verdict: regime-dependent and stable. Net R per trade by prior-day range quintile (boundaries
frozen from 2005-2014): fit -0.215/-0.145/-0.045/+0.183/+0.511, validation
-0.221/-0.089/+0.156/+0.369/+0.624, scoring -0.201/-0.195/-0.031/+0.485/+0.560. Monotone in all
three periods. High+extreme = 29.4% of trades and 218% of net profit; low+normal = -136%.
Permutation max-statistic test family-wise over the ten pairwise comparisons: p < 0.0001 in every
window. Excluding the High bucket alone takes the 2015-2024 total from +347R to -20R.

At 0.50%/sd the original book's historical drawdown is -12.35% (breaching the 10% static floor,
consistent with its 11.8% static-failure rate); the high+extreme book is -4.91% with P(pass)
100% and a median 151 business days against 354.

Regime bars: Yahoo daily FX OHLC 2004-2024 (no local daily H/L existed); validated against
M15-rebuilt daily bars 2020-2024 (H -0.5bp, L +1.6bp, corr 0.998, same-day alignment). Fit-period
trades come from the rebuilt series' per-pair daily R, verified identical to the trade list on
2,572 overlapping pair-days. Full write-up: ORB_REGIME_REPORT.md in the same directory.

Order 38 follow-up (T370-T375). Size ladder, both books, full horizon and strict 60-day: the
filtered book reaches a 60-day median at 1.25%/sd (35 trading days, 51.0% pass, 1.0% static-
failure); at the static-safe 1.018%/sd the median is 38 days at 39.2% pass. The unfiltered book
has no usable 60-day point: its only medians come at sizes whose own history drew down 25-37%
and that fail the static floor 8-21% of the time. Yesterday's "nothing passes in 60 days" was
true of the 0.78-Sharpe book, not of this one. Rolling 5y/10y refits are worse at matched
breadth (Sharpe 3.4 against 4.1, DD -28.1R against -17.5R) and the boundary barely moves
(sd 0.008), so frozen stands. Single cut at R=1.0 with no fitted parameter reproduces the
gradient in all three periods.

## Order 39. Why Strategy A's edge decays from October to March (diagnostic, 2026-12-08)

Verdict: the decay is real and is not a small-sample artefact, but it is not a decay of the ORB edge.
The unfiltered ORB book has no winter deficit (winter +0.095R against summer +0.030R, 2005-2024).
What stops working from October to March is the prior-day-range filter: the slope of net R on prior_R
is +1.24R per unit in April-September and +0.01R in October-March. Mechanisms 1 (breakout frequency),
3 (session clock/DST) and 4 (calendar clustering) are refuted; mechanism 2 (follow-through) survives
and is the mechanism.

Reframe table (mean net R per pair-day):

| book | Oct-Mar | Apr-Sep | gap |
|---|---|---|---|
| unfiltered 2005-2024 | +0.095 (5160) | +0.030 (5215) | +0.064 winter better, CI [-0.001,+0.127] |
| unfiltered 2005-2014 | +0.115 (2602) | -0.000 (2614) | +0.116 |
| unfiltered 2015-2024 | +0.074 (2558) | +0.061 (2601) | +0.012 |
| filtered prior_R>0.9074, 2005-2024 | +0.156 (1810) | +0.671 (1786) | -0.515, CI [-0.668,-0.374] |
| filtered 2015-2024 | +0.157 (768) | +0.848 (751) | -0.691 |

Filter spread by season, 2015-2024: Oct-Mar above cut +0.157 (768) against below cut +0.038 (1790),
spread +0.120; Apr-Sep +0.848 (751) against -0.258 (1850), spread +1.106. Slopes: winter GBPUSD
-0.041, GBPJPY +0.013; summer +1.434 and +1.288. The filter is worth 0.12R in winter and 1.11R in summer.

Mechanism 2, the core test, trade-day excursion (2015-2024 filtered, Fridays excluded from both
seasons because the daily frame is missing summer Fridays, n=1130): MFE in R summer 2.819 (median
2.546) against winter 1.735 (1.234); P(MFE>=2R) 40.6% against 29.9%, >=3R 34.1% against 16.5%,
>=4R 27.4% against 10.3%. Close-to-entry signed in R: summer +0.605 (+14.1bp) against winter -0.528
(-14.0bp). By prior_R quintile, MFE summer 2.65/1.80/3.10/2.95/3.57 against winter
1.91/1.86/1.61/1.41/1.84, and close-to-entry summer +0.31/+0.01/+0.66/+0.75/+1.28 against winter
-0.31/-0.54/-0.56/-0.62/-0.64. Winter breakouts still extend, then retrace through the entry; the
wider the prior-day range, the more complete the retracement.

Refuted mechanisms. 1: share of pair-days producing a trade is 46.4%-50.8% in every month (Jan
0.464 low, Oct 0.508 high); trade counts 1810 against 1786 by season. 3: the window shifts as a
block (entry 08:08-08:10 Apr-Oct against 09:15-09:22 Nov-Mar, exit 15:00 against 16:00, winner hold
415 against 408 minutes), so no holding time is lost; the clock boundary sits at mid-August and
end-March and spans September (+1.145R) and December (-0.071R) alike; inside Oct-Mar the 08:00-clock
weeks earn +0.584 (n26) against +0.123 (n204); the natural experiment at each year's own shift gives
+0.829R (t 2.09) in autumn and +0.850R (t 3.51) in spring, both positive, i.e. the step tracks the
calendar months on either side, not the clock. The single piece of evidence for the clock is 2021,
which shifted on 1 November: Aug16-Oct31 2021 earned +1.060R (n35) against +0.270R (2022) and
+0.273R (2019) on the same weeks. 4: monthly means are Oct +0.488, Nov -0.035, Dec -0.071, Jan
+0.141, Feb +0.247, Mar +0.216, so the deficit is November-December, not the block; Dec15-Jan10
+0.041 (n290) against the rest of Oct-Mar +0.178 (n1520); dropping any single winter month leaves
the winter mean between +0.099 and +0.200.

Small-sample test: winter is below summer in 20 of 20 calendar years (sign test p=1e-6); the
year-block bootstrap gap is -0.515R with CI [-0.668,-0.374]; the interaction (slope difference) is
-0.915R with CI [-1.460,-0.544]. Not an artefact.

Monitoring protocol: E1 is blind through the winter. With the 3-consecutive-check rule on 10175
checks, the HALVE condition holds in 0.0% of October checks, 1.4% November, 1.7% December, 5.8%
January, then 26.1% February, 52.6% March, 38.4% April. STOP episodes begin in January (2),
February (7), March (12), April (4) and never in October-December. The trigger fires at the end of
the seasonal trough, so a HALVE it produces would de-risk into the strongest months.

Ledger: 23 component-study rows T376-T398, marked "component study, not a new rule". Files
orb_diag2.py, orb_diag3.py, orb_diag4.py, orb_diag_e1.csv, orb_diag_trades.csv, orb_winter_diag.csv.

Data caveats: the Yahoo daily frame is missing 749 bars for trade days, 620 of them Fridays and
almost all in April-October, so the excursion tables exclude Fridays from both seasons; MFE is
measured over the whole daily bar and therefore includes the period after the 15:00/16:00 exit; the
2005-2014 legs are per-pair daily R from the hist series with no intraday detail, so every geometry
figure is 2015-2024 only.

---

# Order 40 - exit optimisation on the prior-day-range-filtered ORB

Commissioned 8 Dec 2026 from three Telegram messages (78902004, 78902009, 78902014).
Design frozen by the owner before any run: V0 control, V1 partial 50% at 2R, V2 trail
(activate 1.5R, trail 1.0R), V3 time exit (take 0.5R if reached inside 60 minutes), plus a
seasonal-cut benchmark that drops November and December. Periods frozen: development
2005-2014, validation 2015-2019, frozen evaluation 2020-2024, independent confirmation 2025.
Filter unchanged at prior_R > 0.9074. Costs unchanged at his real all-in spread.

## Verdict

NO-GO on the objective. V1 is a real expectancy improvement (+0.117R dev, +0.088R val,
+0.073R frozen) that repairs November-December in the frozen block (-0.170R to +0.001R) and
improves drawdown and Sharpe, but the effect decays monotonically across the four periods and
is +0.005R (t 0.11) in the only untouched year. It does not move the 60-calendar-day challenge
probability: 11.6% against 11.6%. V2 and V3 are negative in every period including 2025 and
are rejected. The seasonal cut raises expectancy but not the challenge metric, and it would
have cost money in 2005-2019.

## Data

42 HistData ASCII M1 files, GBPUSD and GBPJPY, 2005-2025, 136MB, in `/downloads/data/hist/`.
2026 is not obtainable: the source serves the page but the download token is empty until the
year is issued. Deliberately not pulled: every other pair, M15, and years beyond the four
periods. Session days with at least 470 of 480 bars: GBPUSD 93.6%, GBPJPY 93.2%; no duplicate
bars; 2023 is 55.4% complete for both pairs (partial sessions from about 1 July), which removes
114 GBPUSD and 110 GBPJPY trade days from the frozen block. The removal is not neutral on
GBPJPY (kept +0.246R, dropped -0.247R), so the frozen block was re-run without 2023: V0 +0.482R,
V1 +0.554R, diff +0.072R against +0.073R with it. No conclusion depends on 2023.

## Pipeline validation

Rebuilt ORB against the live trade list on 4,922 matched pair-days: mean net R live +0.0733,
engine +0.0720, mad 0.0058R, p95 0.0179R, correlation 0.99988, 95.9% within 0.02R, 99.5%
within 0.10R. Direction, entry price, stop, entry minute, exit reason and exit minute agree at
100% in every pair-year except 2021 and 2022 (99.6-99.7%) and 2023. The London 08:00-16:00
window reproduces every entry minute, so the EST-to-UTC conversion is validated rather than
assumed.

## Era diagnostic (run before interpreting exit performance)

| era | n | mean R | MFE | median MFE | gave back | P(2R) | P(3R) | stop | clock | cost R | risk bp |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2005-2014 | 1,866 | +0.326 | 1.802 | 1.323 | 1.285 | 34.7% | 18.3% | 46.0% | 54.0% | 0.036 | 29.5 |
| 2015-2019 | 739 | +0.478 | 2.083 | 1.415 | 1.375 | 37.6% | 24.8% | 50.7% | 49.3% | 0.039 | 24.6 |
| 2020-2024 | 709 | +0.477 | 2.019 | 1.546 | 1.325 | 40.2% | 22.8% | 47.0% | 53.0% | 0.039 | 25.0 |
| 2025 | 221 | +0.158 | 1.562 | 1.057 | 1.207 | 24.4% | 13.1% | 46.6% | 53.4% | 0.044 | 20.9 |

The 2020-2024 block is the strongest of the three on mean, MFE, P(2R) and cost. There is no
instrument break (2020-2024 GBPJPY +0.535R, GBPUSD +0.420R; 2025 +0.087/+0.224), no direction
break (2020-2024 short +0.526R, long +0.424R), no stop/clock mix change (47.0/53.0 against
46.0/54.0 in 2005-2014), and costs are 3.6% of gross profit, up only because the stop is
narrower (25.0bp against 29.5bp). The prior_R gradient is intact in both eras
(2020-2024 quintiles +0.409/+0.290/+0.711/+0.414/+0.592; 2005-2014 +0.085/+0.147/+0.323/
+0.341/+0.690) and collapses in 2025 (+0.095/+0.102/+0.162/-0.097/+0.483). The give-back after
the peak is a constant of the strategy (1.285R to 1.375R in every era), not a recent defect.

November-December is where the deterioration lives and it has not stopped: +0.034R (n 308),
+0.067R (n 117), -0.170R (n 129), -0.298R (n 37) across the four eras. Six consecutive negative
years after fifteen flat-to-positive, but two of the six carry most of it and 2025's November
is a single month.

## Variant results

| period | n | V0 | V1 | V2 | V3 |
|---|---|---|---|---|---|
| dev 2005-2014 | 1,866 | +0.326 | +0.443 | +0.242 | +0.256 |
| val 2015-2019 | 739 | +0.478 | +0.566 | +0.286 | +0.398 |
| frozen 2020-2024 | 709 | +0.477 | +0.550 | +0.343 | +0.318 |
| independent 2025 | 221 | +0.158 | +0.163 | +0.096 | +0.115 |

Paired difference against V0: V1 +0.117 (t 5.37) dev, +0.088 (t 2.02) val, +0.073 (t 2.04)
frozen with year-block bootstrap CI [-0.018,+0.159], +0.005 (t 0.11) 2025. V2 -0.084/-0.192/
-0.134/-0.061, V3 -0.070/-0.080/-0.159/-0.043.

Frozen block metrics: V0 mean +0.477, total +338.2R, PF 1.93, win 45.8%, dd -13.9R, Sharpe
4.05. V1 +0.550, +389.7R, PF 2.29, win 55.3%, dd -11.3R, Sharpe 5.65. V2 +0.343, PF 1.77,
dd -13.6R, Sharpe 3.89. V3 +0.318, PF 1.76, dd -12.8R, Sharpe 3.09.

V1 repairs November in both the frozen block and 2025 and December in the frozen block only,
and costs April, July and September a little.

## Seasonal cut

Dropping Nov-Dec, 2015-2024: n 1,273 against 1,519, mean +0.606R against +0.499R, total
+771.7R against +757.7R, PF 2.17 against 1.94, drawdown -17.2R against -17.5R, 127 trades a
year against 152. It would have cost money in 2005-2019, where the skipped months paid +0.034R
and +0.067R per trade. On the challenge it changes nothing.

## Challenge simulation

One start per month per year, 21 years, 60 calendar days as 43 business days, 8% then 5%, 3%
daily against the day's starting equity, static -10%, one challenge per start.

| size | V0 | V1 | V2 | V3 | seasonal cut |
|---|---|---|---|---|---|
| 0.50%/sd | 1.2% | 0.4% | 0.0% | 0.8% | 1.2% |
| 0.75%/sd | 11.6% | 11.6% | 1.6% | 5.6% | 11.6% |

Year-bootstrap 95% CI at 0.75%: V0 7.3-15.9%, V1 7.3-15.5%. Median days to pass 36 (V0) and
34 (V1). Daily-loss and static-floor breach 0.0% for every variant at both sizes. 88.4% of
challenges are still alive and unfinished at day 60. By start month at 0.75%, V0: Jan 0%,
Feb 4.8%, Mar 0%, Apr 19.0%, May 9.5%, Jun 14.3%, Jul 28.6%, Aug 28.6%, Sep 33.3%, Oct 0%,
Nov 0%, Dec 0%. V1 differs by month but not in total.

The binding constraint is the size cap, not the exit rule. The filtered book's average return
in 43 business days needs about 2.5x the book's own scale to clear 13%, and at 0.75%/sd the
daily-loss rule is never the thing that kills a challenge - the clock is.

## Limits

2023 coverage and its GBPJPY selection bias (tested, no effect on the conclusion). Excursion
figures come from the actual minute path, but stop-and-target ordering inside a single minute
is resolved conservatively against the strategy, which understates V1 slightly and V2 more.
2025 is one year and 221 trades, so its zero is "not confirmed", not "disproved". The 2R,
1.5R/1.0R and 0.5R/60min thresholds were fixed before the runs but were informed by the same
data, so the frozen block is not blind and 2025 is the only blind evidence. 2026 does not
exist yet at the source.
