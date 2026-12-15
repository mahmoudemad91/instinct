# Order 16: S3 ma5 decomposed, the mechanism, error bars, money

8 Dec 2026.

## 1. S3 ma5 on the challenge objective, 5% vol target

By third of the sample:

| segment | vol | k | P(P1) | P(-10% first) | P(joint) | baseline | baseline sd | median days | share truncated |
| third 1, 2018-03..2020-11 | 12.38 | 0.40 | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | - | - |
| third 2, 2020-11..2023-07 | 23.33 | 0.21 | 39.66 | 0.00 | 30.03 | 7.66 | 14.46 | 437 | 24% |
| third 3, 2023-07..2026-03 | 27.64 | 0.18 | 57.41 | 0.00 | 12.37 | 4.88 | 13.40 | 470 | 78% |

The 79.4 of the full sample is not present in any third. It is an artefact of
measuring from every start date across the whole path: starts in the middle of the
sample get the full eight years to travel 13.4%, and the path does that once.

Concentration:

| measure | value |
| trades | 176 |
| total P&L | 19.6 risk units |
| ten largest trades, share of total | 115.5% |
| five largest | 67.8% |
| top 1% (2 trades) | 29.3% |

Removing the largest trades, 5% vol target:

| case | trades | per notional %/yr | vol | k | P(P1) | P(-10%) | P(joint) | baseline | median days |
| all trades | 176 | 10.29 | 22.07 | 0.23 | 89.08 | 0.00 | 81.31 | 17.88 | 777 |
| top 1% removed (2 trades) | 166 | 7.20 | 21.13 | 0.24 | 80.93 | 0.00 | 59.80 | 16.49 | 877 |
| top 5% removed (9 trades) | 145 | -2.57 | 21.08 | 0.24 | 42.55 | 1.68 | 11.21 | 20.55 | 521 |

Nine trades out of 176 carry the entire result. Remove them and the book earns
-2.57%/yr per notional and its P(joint) falls to 11.2, below its own zero-edge
baseline of 20.6.

That is a concentration fact, not by itself a disqualification: a positive-skew
strategy is supposed to earn its money in the right tail, and removing the tail
tests the wrong thing. What it does mean is that 79.4 is an estimate conditional
on nine trades recurring, and the nine trades are the whole book.

## 2. Mechanism: same entries, different exit

| exit | trades | median hold | mean hold | share of days in market | vol | k at 5% | avg gross notional | per notional %/yr | stop exits | trail | 5-SMA | median win | median loss | skew |
| chandelier 2N | 176 | 2.17d | 5.63d | 33.9% | 12.25 | 0.41 | 52.0% | -0.76 | 71.0% | 29.0% | 0 | 2.25R | -1.07R | 3.96 |
| first close beyond 5-SMA | 176 | 1.30d | 1.93d | 11.6% | 22.07 | 0.23 | 18.6% | 10.29 | 59.7% | 0 | 40.3% | 2.08R | -1.08R | 1.11 |

The mechanism is drift at equal risk, not exposure to the barrier.

- The 5-SMA exit holds for a third as long (1.9 days against 5.6) and is in the
  market 11.6% of the time against 33.9%.
- Because per-notional return divides by time-weighted notional, the shorter hold
  puts the same per-trade P&L over a smaller denominator: 18.6% average notional
  against 52.0%. That is why its per-notional volatility is nearly double.
- Vol targeting then scales it down harder, 0.23x against 0.41x, so both books
  enter the challenge at the same 5% vol.
- At that common vol the drift is what separates them: 0.23 x 10.29 = +2.37%/yr
  for the 5-SMA book against 0.41 x -0.76 = -0.31%/yr for the chandelier book.
- A 2.7-point drift difference at the same risk is the whole of the 79.4 against
  4.5. It is not that one exit avoids the -10% barrier; neither book breaches it
  in sample. One drifts up for eight years and the other drifts down.

## 3. Error bars

Bootstrap sd of P(joint) is 18 to 25 points on every book with a real sample. The
edge against the zero-edge baseline, in units of that sd:

| book | P(joint) | baseline | sd | edge | edge in sd |
| carry 2018+ | 56.84 | 24.92 | 25.22 | +31.93 | 1.27 |
| pair inverse-vol | 48.29 | 14.42 | 19.19 | +33.87 | 1.76 |
| S3 ma5 | 79.40 | 20.17 | 22.40 | +59.23 | 2.64 |
| IBS | 17.04 | 12.13 | 17.71 | +4.91 | 0.28 |
| carry full | 29.88 | 25.53 | 18.31 | +4.35 | 0.24 |
| trend 6m 1x | 15.02 | 21.02 | 21.47 | -5.99 | -0.28 |
| S11 rsi2 | 0.00 | 5.08 | 9.79 | -5.08 | -0.52 |
| S3 chandelier | 4.46 | 16.50 | 21.69 | -12.04 | -0.56 |
| S13 tsmom | 0.00 | 10.27 | 15.02 | -10.27 | -0.68 |
| S1 turtle20_10 | 0.00 | 20.76 | 24.17 | -20.76 | -0.86 |
| S2 turtle55_20 | 0.00 | 19.40 | 21.79 | -19.40 | -0.89 |

Three books clear one standard deviation above their own baseline: S3 ma5 at 2.64,
the pair at 1.76 and carry 2018+ at 1.27. Everything else, including every
negative, is inside one sd.

Pairwise, the differences that matter are all inside one sd. Carry 2018+ against
the pair is 8.5 points on an sd near 20: indistinguishable. S3 ma5 against the
pair is 31 points, about 1.4 sd: marginal, and section 1 says it rests on nine
trades. IBS against the pair is 31 points the other way, also about 1.5 sd.

So the Order 15 ranking is real only at its top: the pair and carry 2018+ sit
above their baselines, S3 ma5 sits further above but on nine trades, and the rest
of the table cannot be separated from noise or from zero.

## 4. Money, on the lifecycle mechanic

Challenge at 16% vol, funded at 6% vol, $10k, one fee of $100 per attempt, 80%
split, first payout at 10 business days then every 10, static floor at 90%.

| book | book vol | net $ 24m | fees paid 24m | attempts | net $ 48m | fees 48m | fee per pass |
| carry 2018+ | 4.0 | 1018 | 611 | 6.0 | 2118 | 931 | 176 |
| pair inverse-vol | 5.0 | 1181 | 557 | 6.0 | 2361 | 786 | 207 |
| trend 6m 1x | 6.0 | 831 | 682 | 7.0 | 1174 | 836 | - |
| IBS | 11.0 | 581 | 358 | 4.0 | 1227 | 492 | 587 |
| carry full | 5.0 | 462 | 557 | 6.0 | 1080 | 870 | 176 |
| S2 turtle55_20 | 5.0 | 259 | 353 | 4.0 | 434 | 561 | - |
| S3 ma5 | 22.0 | 263 | 175 | 2.0 | 633 | 191 | 126 |
| S3 chandelier | 12.0 | 134 | 278 | 3.0 | 312 | 426 | - |
| S11 rsi2 | 25.0 | 95 | 214 | 2.0 | 210 | 214 | - |
| S13 tsmom | 283 | 1 | 331 | 3.0 | 6 | 389 | - |
| S1 turtle20_10 | 6.0 | 3 | 747 | 7.0 | 4 | 1088 | - |

The pair at $1,181 and carry 2018+ at $1,018 bracket the $893 the lifecycle book
produced, on the same mechanic. Fees consume a third to a half of gross payouts.

The caveat that matters: this money column is not an edge measure. Trend earns
$831 at 24 months on a book whose per-notional return is negative, because the
challenge is passable on volatility alone at 16% vol and the funded account keeps
80% of any profit before it is stopped at 90%. The mechanic pays for variance.
Read against section 3, the only books that are above their own zero-edge baseline
by more than one standard deviation are the pair, carry 2018+ and S3 ma5.
