# Order 15: financing scenarios, the challenge objective, and the zero-edge artefact

8 Dec 2026.

## 1. Financing: what carry survives

Gross return per unit of notional, before any charge: 1.80%/yr over the full
record, 3.05% since 2018, 4.20% since 2022. The break-even markup is those
numbers, because financing is charged per unit of notional and the return is
earned per unit of notional.

Full record 1999-2026:

| markup | swing | charge | net %/yr | vol | Sharpe | k floor-intact | capital return at k | headroom |
| 0.85% | none | 0.85 | 0.95 | 5.25 | 0.18 | 0.41x | 0.39 | +0.95 |
| 0.85% | +0.285 | 1.14 | 0.67 | 5.25 | 0.13 | 0.35x | 0.24 | +0.67 |
| 1.30% | none | 1.30 | 0.50 | 5.25 | 0.10 | 0.33x | 0.17 | +0.50 |
| 1.30% | +0.285 | 1.58 | 0.22 | 5.25 | 0.04 | 0.30x | 0.06 | +0.22 |
| 1.50% | none | 1.50 | 0.30 | 5.25 | 0.06 | 0.30x | 0.09 | +0.30 |
| 1.50% | +0.285 | 1.78 | 0.02 | 5.25 | 0.00 | 0.27x | 0.00 | +0.02 |

2018-2026:

| markup | swing | charge | net %/yr | vol | Sharpe | k floor-intact | capital return at k | headroom |
| 0.85% | none | 0.85 | 2.20 | 4.30 | 0.51 | 1.03x | 2.26 | +2.20 |
| 0.85% | +0.285 | 1.14 | 1.91 | 4.30 | 0.44 | 1.03x | 1.96 | +1.91 |
| 1.30% | none | 1.30 | 1.75 | 4.30 | 0.41 | 1.03x | 1.79 | +1.75 |
| 1.30% | +0.285 | 1.58 | 1.46 | 4.30 | 0.34 | 1.02x | 1.49 | +1.46 |
| 1.50% | none | 1.50 | 1.55 | 4.30 | 0.36 | 1.02x | 1.58 | +1.55 |
| 1.50% | +0.285 | 1.78 | 1.26 | 4.30 | 0.29 | 1.02x | 1.29 | +1.26 |

Carry survives any markup below 1.80% on the full record and below 3.05% since
2018. Surviving is not the same as being worth having: at 0.85% with the Swing
charge the full record nets 0.67%/yr and returns 0.24% on capital at the leverage
that keeps the floor intact.

## 2. Every book on the challenge objective

All books vol-targeted to 5%/yr so they sit on one axis, charge 1.50%/yr on gross
notional. P(P1) is +8% before -10%; P(joint) is that followed by +5% before -10%
on a fresh floor; both from every start date on the real daily path, cap ten years.
The zero-edge baseline is 30 block-bootstrapped demeaned paths at the same
leverage.

| book | k | net %/yr | P(P1) | P(-10% first) | P(joint) | zero-edge joint | median days to pass | P(≤120d) | P(≤252d) | max DD | share truncated |
| carry full | 0.95 | 0.29 | 55.8 | 23.9 | 29.9 | 26.6 | 1331 | 0.00 | 0.00 | -31.2 | 26% |
| carry 2018+ | 1.16 | 1.80 | 79.8 | 0.3 | 56.8 | 22.1 | 918 | 0.00 | 0.00 | -11.4 | 29% |
| IBS | 0.45 | 1.19 | 55.2 | 6.3 | 17.0 | 14.4 | 509 | 0.00 | 0.00 | -13.2 | 67% |
| pair inverse-vol | 1.06 | 2.08 | 67.8 | 21.3 | 48.3 | 16.2 | 961 | 0.00 | 0.00 | -13.3 | 29% |
| S3 ma5 | 0.23 | 1.99 | 89.1 | 0.0 | 79.4 | 19.9 | 805 | 0.00 | 4.60 | -8.4 | 11% |
| S3 chandelier | 0.41 | -0.92 | 17.3 | 17.3 | 4.5 | 14.9 | 240 | 0.19 | 2.83 | -13.8 | 0% |
| trend 6m 1x | 0.79 | -0.22 | 26.9 | 15.2 | 15.0 | 19.3 | 391 | 0.26 | 6.02 | -18.9 | 37% |
| S2 turtle55_20 | 0.92 | -1.14 | 9.1 | 8.8 | 0.0 | 17.6 | - | 0.00 | 0.00 | -12.2 | 95% |
| S11 rsi2 | 0.20 | 0.28 | 42.0 | 0.0 | 0.0 | 6.7 | - | 0.00 | 0.00 | -9.7 | 21% |
| S13 tsmom | 0.02 | 0.99 | 8.1 | 0.0 | 0.0 | 9.9 | - | 0.00 | 0.00 | -6.5 | 0% |
| S1 turtle20_10 | 0.84 | -7.29 | 0.0 | 91.4 | 0.0 | 19.9 | - | 0.00 | 0.00 | -64.0 | - |

Edge over the zero-edge baseline on P(joint): S3 ma5 +59.5, carry 2018+ +34.7,
pair +32.1, IBS +2.7, trend -4.3, S3 chandelier -10.4, and the rest below their
baselines. Expected challenge fees per pass, as a multiple of one fee: carry
2018+ 1.76, pair 2.07, S3 ma5 1.26, IBS 5.87.

The charge sensitivity on the two live books, same 5% vol:

| book | charge | net %/yr | P(P1) | P(-10% first) | P(joint) | median days |
| carry 2018+ | 1.50% | 1.80 | 79.8 | 0.3 | 56.8 | 918 |
| carry 2018+ | 1.14% | 2.22 | 82.4 | 0.3 | 60.1 | 819 |
| carry 2018+ | 0.85% | 2.55 | 83.5 | 0.3 | 61.7 | 770 |
| pair | 1.50% | 2.08 | 67.8 | 21.3 | 48.3 | 961 |
| pair | 1.14% | 2.47 | 74.4 | 14.9 | 60.0 | 926 |
| pair | 0.85% | 2.77 | 76.5 | 13.1 | 64.3 | 887 |

The honest reading: at 5% vol no book completes both phases inside a year in more
than 6% of starts, and the median completion is two to three and a half years. The
lifecycle book's $893 over 24 months is consistent with that.

A note on the joint measure: it is truncated by the end of the sample. Among
carry's phase-one passes, 29% run out of data before phase two resolves; for the
pair it is 86% and for IBS 92%. P(joint) is therefore a lower bound, and the
baseline is truncated the same way, so the edge column stays comparable while the
level does not mean what it appears to mean.

## 3. The zero-edge artefact, settled

`walk()` is correct. On a 4000-day random walk with barriers at 1.08 and 0.90 it
agrees with a brute-force loop on 2611 of 2611 resolved starts, exactly.

The 0.0 was not the model. It was the sample. The demeaned 2018+ carry path never
gains 13.4% from any starting point: its largest excursion is 12.78%, and 26.8% of
starts ever gain 8%. So P(joint) = 0 on that single realised path, not because a
driftless book has no chance.

Simulated baseline, 300 block-bootstrapped paths of the same length at the same
volatility and 1x leverage: P(P1) 30.9% (sd 25.7), P(joint) 12.2% (sd 19.1).

So the corrected edge at 1x on carry 2018+ is +41.2 points on P(P1) and +36.0 on
P(joint), not +48.2 against zero. The standard deviation across bootstrap paths is
the more important number: with 8.6 years of data the pass probability is pinned
only to within about twenty points.
