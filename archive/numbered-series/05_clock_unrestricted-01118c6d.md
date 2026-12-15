# Challenge arithmetic without a clock

Terms as given: P1 +8%, P2 +5%, static 10% max loss including floating, 3% daily
loss limit, 30-day completed-trade inactivity. No time limit to pass.

Engines: `clock_unrestricted.py` (closed form, expectation, Monte Carlo),
`clock_report.py`, `clock_report2.py`, `clock_empirical.py` (real-path walk).
Results: `clock_books.csv`.

## 1. The closed form, and the check on your arithmetic

For X_t = mu t + sigma W_t from 0 with barriers +a and -b, gamma = 2 mu / sigma^2:

    P(hit +a before -b) = (1 - e^(gamma b)) / (e^(-gamma a) - e^(gamma b))

Confirmed against your hand calculation:

| Sharpe | vol | your figure | closed form |
|---|---|---|---|
| 0.40 | 7.4% | 0.77 | 0.771 |
| 0.40 | 4.5% | 0.87 | 0.866 |

Expected time from optional stopping, mu E[tau] = a p - b (1-p):

| Sharpe | vol | P(pass) | E[tau] |
|---|---|---|---|
| 0.40 | 7.4% | 0.771 | 15.7 months |
| 0.40 | 4.5% | 0.866 | 37.3 months |

## 2. Unrestricted first passage, no horizon

| book | Sharpe | vol | lev | P(pass) | P(blow) | E[months] | median months |
|---|---|---|---|---|---|---|---|
| carry | 0.39 | 4.5% | 1x | 86.1% | 13.9% | 37.6 | 28.6 |
| carry | 0.39 | 4.5% | 2x | 73.4% | 26.6% | 11.0 | 8.8 |
| 6m trend | 0.50 | 7.4% | 1x | 81.2% | 18.8% | 15.0 | 11.9 |
| 6m trend | 0.50 | 7.4% | 2x | 69.8% | 30.2% | 4.2 | 3.6 |
| honest 0.35 | 0.35 | 7.4% | 1x | 74.8% | 25.2% | 16.0 | 12.8 |
| honest 0.35 | 0.35 | 7.4% | 2x | 65.7% | 34.3% | 4.3 | 3.6 |
| panel EW, my measurement | 0.52 | 13.1% | 1x | 72.1% | 27.9% | 5.2 | 4.3 |
| panel EW, my measurement | 0.52 | 13.1% | 2x | 64.2% | 35.8% | 1.4 | 1.3 |
| panel EW, your figure | 0.78 | 12.8% | 1x | 79.3% | 20.7% | 5.1 | 4.2 |
| panel EW, your figure | 0.78 | 12.8% | 2x | 68.5% | 31.5% | 1.4 | 1.3 |
| panel EW 2015, your figure | 0.98 | 12.8% | 1x | 83.7% | 16.3% | 4.8 | 4.0 |
| panel EW 2015, your figure | 0.98 | 12.8% | 2x | 71.5% | 28.5% | 1.4 | 1.2 |

Monte Carlo (20,000 paths, daily steps) agrees with the closed form to within
1.2 points everywhere.

## 3. The baseline that matters

A book with no edge at all, Sharpe 0, passes 55.6% of the time: b/(a+b) =
10/18. The challenge geometry is already tilted toward passing because the up
barrier is nearer than the down barrier. So the question is never "can it pass",
it is "how far above 55.6% does the edge move it".

| Sharpe | P(pass) at 4.5% vol | E[months] |
|---|---|---|
| 0.00 | 55.6% | 47.4 |
| 0.10 | 65.2% | 46.1 |
| 0.20 | 73.8% | 43.8 |
| 0.30 | 81.0% | 40.7 |
| 0.39 | 86.1% | 37.6 |
| 0.50 | 90.8% | 33.9 |
| 0.60 | 93.8% | 30.6 |

Carry's Sharpe is 0.39 with a standard error of 0.19 over 327 months. At the
bottom of that error bar, 0.20, P(pass) is still 73.8%.

## 4. Empirical cross-check on the real daily paths

Gaussian arithmetic assumes normal days. Walking the actual path from every
start day, no horizon, with the 3% daily limit:

| book | lev | no daily limit P(pass) | P(blow) | with 3% limit P(pass) | P(blow) | median |
|---|---|---|---|---|---|---|
| carry 1999-2026 | 1x | 87.1% | 8.0% | 87.1% | 8.0% | 33.4 mo |
| carry | 2x | 70.2% | 27.4% | 64.2% | 33.4% | 8.5 mo |
| carry | 3x | 74.0% | 24.0% | 57.3% | 40.7% | 4.0 mo |
| panel EW 2003-2026 | 1x | 66.5% | 31.6% | 59.4% | 38.6% | 4.2 mo |
| panel EW | 2x | 65.5% | 34.3% | 48.8% | 51.1% | 1.4 mo |

Carry's real path matches its Gaussian figure at 1x (87.1 against 86.1). The
panel book's real path is 6 to 13 points worse than its Gaussian figure,
because it lived through 2020-03 and 2008, and a Gaussian does not.

The carry 3x line is non-monotonic against 2x, which is a small-sample artifact:
327 months of daily data contains only about eleven independent multi-year
windows, so the empirical columns at high leverage carry wide error bars. The
Gaussian column is the more stable estimate there.

## 5. What the 3% daily limit costs

| book | vol | daily vol | lev | P(pass) no limit | P(pass) with limit | cost |
|---|---|---|---|---|---|---|
| carry | 4.5% | 0.28% | 1x | 86.0% | 86.6% | 0 |
| carry | 4.5% | 0.28% | 2x | 74.0% | 74.0% | 0 |
| carry | 4.5% | 0.28% | 3x | 69.0% | 67.5% | 1.5 |
| carry | 4.5% | 0.28% | 4x | 65.2% | 55.5% | 9.7 |
| trend | 7.4% | 0.47% | 1x | 81.6% | 82.2% | 0 |
| trend | 7.4% | 0.47% | 2x | 71.1% | 68.3% | 2.8 |
| trend | 7.4% | 0.47% | 3x | 65.9% | 45.4% | 20.5 |
| trend | 7.4% | 0.47% | 4x | 63.1% | 33.1% | 30.0 |
| panel EW | 12.8% | 0.81% | 1x | 80.8% | 79.7% | 1.1 |
| panel EW | 12.8% | 0.81% | 2x | 69.4% | 41.3% | 28.1 |

The limit becomes the binding killer when a 3% day is roughly a 2.5-sigma event,
which is leverage times daily vol about 1.2%, so:

| book | leverage where the daily limit takes over |
|---|---|
| carry, 4.5% vol | 4x |
| trend, 7.4% vol | 3x |
| panel, 12.8% vol | 2x |

Below that, leverage costs P(pass) through the static rule alone (each doubling
halves gamma and drags P(pass) toward 55.6%). Above it, the daily limit takes
more than the static rule does.

## 6. Two-step, both readings of the 10% floor

Reading A, each phase starts with a fresh 10% buffer: P2 is +5% against -10%.
Reading B, the floor stays static at 0.90 of the original deposit, so entering
P2 at 1.08 the race is +4.63% (to 1.13) against -16.67% (to 0.90).

| book | P1 | P2 fresh | joint | P2 static | joint | E[months] |
|---|---|---|---|---|---|---|
| carry | 86.1% | 88.9% | 76.6% | 96.9% | 83.4% | 60.5 |
| 6m trend | 81.2% | 85.4% | 69.3% | 94.8% | 77.0% | 24.1 |
| honest 0.35 | 74.8% | 80.7% | 60.4% | 91.5% | 68.5% | 25.8 |
| panel EW (mine) | 72.1% | 78.7% | 56.7% | 90.0% | 64.8% | 8.4 |
| panel EW (yours) | 79.3% | 83.9% | 66.5% | 93.9% | 74.4% | 8.2 |

Phase 2 is easier than phase 1 under either reading, because the 10% floor is
further away in percentage terms once you are up 8%, and the P2 target is
smaller.

## 7. Volatility, and where the interior optimum is

For a Sharpe 0.40 book at 1x, P(pass) falls monotonically with vol, so there is
no interior optimum for the probability alone: the maximum is at the lowest vol
you can run. The optimum appears as soon as you price time.

| vol | P(pass, ever) | P(pass in 12 mo) | P(pass in 24 mo) | E[months] | median |
|---|---|---|---|---|---|
| 2.0% | 98.2% | 0.0% | 2.3% | 115.3 | 88.8 |
| 3.0% | 93.8% | 2.2% | 16.0% | 68.9 | 53.1 |
| 4.5% | 86.6% | 14.7% | 39.0% | 37.3 | 28.6 |
| 6.0% | 81.0% | 29.3% | 53.5% | 22.9 | 18.0 |
| 7.4% | 77.1% | 40.3% | 62.3% | 15.7 | 12.5 |
| 10.0% | 72.2% | 53.6% | 68.2% | 9.0 | 7.3 |
| 12.8% | 68.8% | 60.6% | 67.5% | 5.6 | 4.6 |
| 16.0% | 66.3% | 59.7% | 61.4% | 3.6 | 2.8 |
| 20.0% | 64.2% | 49.5% | 49.5% | 2.3 | 1.5 |
| 25.0% | 62.5% | 38.4% | | 1.5 | 0.8 |
| 30.0% | 61.4% | 32.8% | | 1.1 | 0.4 |

The interior optimum you expected exists and it sits where the two effects
cross: about 12.8% vol if you want it inside a year (60.6%), about 10% vol if
you want it inside two years (68.2%). Above 16% the daily limit eats the gain,
below 7% the clock runs away.

## 8. The correction to what I told you

You are right and I was wrong. The Sharpe 1.6 to 2.0 requirement was an artifact
of the 30- and 60-day clock I imposed. Unrestricted, a Sharpe 0.39 book passes
86% of the time in an expected 38 months, and a Sharpe 0.50 book passes 81% in
an expected 15 months. The honest answer changes from "not winnable" to
"winnable slowly, at one times leverage, with a book that has a real edge".

Three caveats that belong next to that number:

1. Everything here is conditional on the book delivering its measured Sharpe.
   Carry's is 0.39 with a 0.19 standard error; at 0.20 the answer is 74%, still
   far above the 55.6% floor.
2. Carry's return is interest. A 1%/yr swap markup on notional costs 1%/yr
   against a 1.8%/yr gross, which drops the Sharpe to about 0.18 and P(pass) to
   72% with an expected 3.7 years. At 2%/yr the book has no edge and P(pass)
   falls below the 55.6% floor. The arithmetic is favourable only if the swap
   can be had near interbank.
3. The Gaussian numbers are optimistic for fat-tailed books. On the real path
   the panel book loses 6 to 13 points, the carry book loses about 0.
