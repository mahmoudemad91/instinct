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
