# Order 26: the crypto cell on BTC, ETH, SOL

## Windows

| market | first close | last close | rows |
|---|---|---|---|
| BTC | 2014-09-17 | 2026-12-08 | 3,158 |
| ETH | 2017-11-09 | 2026-12-08 | 2,345 |
| SOL | 2020-04-13 | 2026-12-08 | 1,722 |

Usable common three-name window: 2020-04-13 to 2026-12-08, 1,722 daily closes.
Every cell below is inside the post-2013 window by construction, so "full sample"
and "post-2013" are the same column for crypto. There is no pre-2013 crypto
sample and no 2004-2012 comparison to make. Halves are reported instead.

The constructions do not all start on the same date, because each has its own
history requirement and I did not shorten any of them:

| construction | earliest month | why |
|---|---|---|
| TSMOM 1/3/6/9/12m | 2022-04 | order23 construction needs 3+ instruments and a 24-month vol window; SOL is the binding name |
| XS momentum 12-1 | 2018-12 | needs 13 monthly closes and 2+ names, so BTC and ETH |
| RSI(2) S11 | 2018-07 | needs 2 concurrent positions and a 200-day filter |

Two structural consequences worth stating plainly:

- The registered TSMOM construction cannot run on one or two names. `run_arrays`
  skips any month with fewer than 3 instruments. So the crypto TSMOM evidence is
  55 months and nothing longer exists under the registered rules. I did not relax
  the rule to get a longer sample.
- The registered RSI(2) book also needs 2+ concurrent positions, so there is no
  BTC-only cell. The book is in the market on 286 days out of 2,171.

## Cost

Nothing in the store carries a crypto cost. xsec_daily_yahoo has closes only; the
bundle is FX and gold M15 with FX spreads; the COT files are positioning. The
registered S15 crypto cell in the ledger used 2.5bp per unit of notional traded,
which is an FX-like number and much too low for crypto.

Base case here: 10bp per side (20bp round turn), which is a mid-market CFD or
retail taker number for BTC and ETH and still generous for SOL. Sensitivity at 5
and 20bp per side. 2.5bp is carried only so the ledger's own figure can be
reproduced.

## Cells at base cost, 10bp per side, 10% vol scale

| cell | periods | start | gross Sharpe | vol | notional at 10% vol | gross per unit notional | net return | net Sharpe | break-even Sharpe |
|---|---|---|---|---|---|---|---|---|---|
| TSMOM 1m | 55 mo | 2022-04 | 0.399 | 8.5% | 0.216x | 18.4% | +3.2% | 0.320 | 0.047 |
| TSMOM 3m | 55 mo | 2022-04 | -0.132 | 8.6% | 0.197x | -6.7% | -1.9% | -0.192 | 0.043 |
| TSMOM 6m | 55 mo | 2022-04 | 0.040 | 9.4% | 0.213x | 1.9% | -0.2% | -0.019 | 0.046 |
| TSMOM 9m | 55 mo | 2022-04 | 0.195 | 8.7% | 0.211x | 9.2% | +1.4% | 0.138 | 0.046 |
| TSMOM 12m | 55 mo | 2022-04 | 0.212 | 8.8% | 0.197x | 10.8% | +1.6% | 0.161 | 0.043 |
| XS 12-1 tercile | 95 mo | 2018-12 | 0.268 | 41.1% | 0.243x | 11.0% | +2.1% | 0.209 | 0.053 |
| XS 12-1 1-vs-rest | 96 mo | 2018-11 | 0.261 | 34.1% | 0.293x | 8.9% | +1.9% | 0.188 | 0.064 |
| RSI(2) S11 | 2,171 d | 2018-07 | 0.351 | 4.1% | 0.055x | 64.2% | +3.0% | 0.298 | 0.012 |

The notional arithmetic does invert, exactly as the order says. Crypto is high
vol, so reaching 10% portfolio vol needs 0.20x gross notional for the monthly
books and 0.055x for RSI(2), against 1.2 to 1.6x on the equity and commodity
panel. The financing charge is 0.43% a year for TSMOM 12m and 0.12% for RSI(2),
so break-even Sharpe collapses to 0.01-0.06. Financing is not what kills crypto.
What kills it is that the Sharpe is 0.2 to 0.3 and the vol you would have to run
to make money is fatal to a daily loss limit.

## Cost sensitivity, net Sharpe

| cell | 2.5bp | 5bp | 10bp | 20bp |
|---|---|---|---|---|
| TSMOM 1m | - | 0.336 | 0.320 | 0.289 |
| TSMOM 3m | - | -0.183 | -0.192 | -0.210 |
| TSMOM 6m | - | -0.013 | -0.019 | -0.033 |
| TSMOM 9m | - | 0.144 | 0.138 | 0.127 |
| TSMOM 12m | - | 0.165 | 0.161 | 0.152 |
| XS 12-1 tercile | 0.214 | 0.212 | 0.209 | 0.202 |
| XS 12-1 1-vs-rest | 0.195 | 0.193 | 0.188 | 0.178 |
| RSI(2) S11 | - | 0.319 | 0.298 | 0.258 |

Cost is not decisive anywhere: quadrupling the spread from 5 to 20bp per side
costs RSI(2) 0.06 of Sharpe and the monthly books 0.01-0.05. The monthly books
turn over once a month, so their cost is a rounding error. That also means the
crypto cost question, which looked like the crux, is not the crux. The Sharpe is.

## Halves

First half and second half of each cell's own window, at 10bp per side.

| cell | net Sharpe | gross Sharpe | gross per unit notional |
|---|---|---|---|
| TSMOM 1m | 0.20 / 0.44 | 0.26 / 0.53 | 15.8% / 20.1% |
| TSMOM 3m | 0.79 / -1.08 | 0.85 / -1.01 | 45.5% / -46.7% |
| TSMOM 6m | 0.79 / -0.85 | 0.84 / -0.77 | 53.8% / -27.5% |
| TSMOM 9m | 0.55 / -0.25 | 0.59 / -0.17 | 37.6% / -6.7% |
| TSMOM 12m | 0.35 / -0.03 | 0.39 / 0.04 | 25.2% / 1.6% |
| XS 12-1 tercile | 0.42 / -0.09 | 0.47 / -0.01 | 22.7% / -0.4% |
| XS 12-1 1-vs-rest | 0.36 / -0.09 | 0.41 / 0.02 | 17.4% / 0.4% |
| RSI(2) S11 | 0.50 / 0.18 | 0.54 / 0.25 | 113.8% / 39.9% |

Seven of eight cells are worse in their second half, five of them negative.

## What a tercile split does with three names

The registered rule is long the top third, short the bottom third, equal weight
inside each leg. With n=3, k = max(1, 3//3) = 1, so each third holds exactly one
name: long the best, short the worst, and the middle name is never held. It does
not degenerate to no position, but it collapses to a single pair, which is a
one-name-versus-one-name bet with no diversification inside either leg. From
2018-11 to 2020-04 there were only two names, where the rule is long one and
short the other.

I ran both the registered tercile cell and a 1-versus-rest cell (long the best
name, short the equal-weight other two). They agree: gross Sharpe 0.268 and
0.261. The conclusion does not depend on which is used.

## The ledger's 0.27

It reproduces: 0.268 gross Sharpe here against 0.266 in the ledger, on the same
95 months, because that number already is the three-name book. The S15 crypto
class in the 35-market run was BTC, ETH and SOL with min_n=2, which is the same
universe as this order, so it is not a wider-panel artefact. Two things the
ledger's number does not include: it is net of only 2.5bp cost, and it is gross
of financing. At 10bp per side with financing it is 0.209.

## Prop-runnable vol, and the daily loss limit

Sharpe does not change with scale, so the vol choice does not rescue anything.
What changes is survival. P(day loss > 3%) uses a normal daily return at that
annualised vol, 252 days.

| cell | vol | gross notional | net return | net Sharpe | P(3% day) | P(any 3% day in a year) | P(5% day) |
|---|---|---|---|---|---|---|---|
| TSMOM 1m | 10% | 0.216x | +3.2% | 0.320 | 0.000% | 0.02% | 0.000% |
| TSMOM 1m | 15% | 0.325x | +4.8% | 0.320 | 0.075% | 17.2% | 0.000% |
| TSMOM 1m | 20% | 0.433x | +6.4% | 0.320 | 0.863% | 88.7% | 0.004% |
| XS 12-1 tercile | 10% | 0.243x | +2.1% | 0.209 | 0.000% | 0.02% | 0.000% |
| XS 12-1 tercile | 15% | 0.365x | +3.1% | 0.209 | 0.075% | 17.2% | 0.000% |
| XS 12-1 tercile | 20% | 0.486x | +4.2% | 0.209 | 0.863% | 88.7% | 0.004% |
| XS 12-1 tercile | 41% | 1.000x | +8.6% | 0.209 | 12.3% | 100% | 2.7% |
| RSI(2) S11 | 10% | 0.055x | +3.0% | 0.298 | 0.000% | 0.02% | 0.000% |
| RSI(2) S11 | 15% | 0.082x | +4.5% | 0.298 | 0.075% | 17.2% | 0.000% |
| RSI(2) S11 | 20% | 0.109x | +6.0% | 0.298 | 0.863% | 88.7% | 0.004% |

The vol at which a 3% daily loss has a 1% chance on any given day is 20.5%
annualised; at a 0.1% chance per day it is 15.4%. So the honest operating point is
15% vol or below, and at 15% vol the best cell earns 4.8% a year on capital.

The XS book as registered is a 100%-gross, 41%-vol book. At that scale it earns
8.6% a year and has a 12.3% chance of a 3% day, which is 100% over a year. That
is the inversion the order asked about: the notional economics are excellent and
the account would not survive the size.

One flag on the limit itself: the fee evidence in the file (FundingPips 2-Step
Standard, read at checkout on 8 Dec) says 5% daily and 10% maximum. If the 3% is
a different account type, the 15%-vol ceiling holds for 3% and rises to about 34%
for 5%, where P(5% day) = 1%.

## (a) Does anything clear 0.6 net

No. Best is TSMOM 1m at 0.320 net (55 months, t 0.69 on net monthly returns), then
RSI(2) at 0.298, then XS 12-1 at 0.209. Nothing is within 0.28 of the bar.

## (b) Is the 0.27 reproducible on these three names alone

Yes, and it was never anything else: 0.268 here against 0.266 in the ledger, same
universe, same rule. It is a 41%-vol book with a 2.5bp cost assumption and no
financing. At 10bp per side and with financing it is 0.209.

## Decomposition of the two cells that look alive

Both are carried by a handful of observations, so neither survives:

RSI(2) crypto: 286 active days in 78 episodes, 69 active months out of 102. The
top five days are 111% of the total net, and the worst day is -3.17%. Monthly
t-stat on the 69 active months is 1.06, monthly Sharpe 0.44 annualised. The 0.298
calendar-time Sharpe is real arithmetic on a book that is flat 87% of the time and
whose whole return comes from five days.

XS 12-1 crypto: monthly t 0.59 over 95 months, and the best three months are 162%
of the total net. Remove them and the cell is negative.

TSMOM 1m crypto: monthly t 0.69 over 55 months, best three months 136% of the
total.
