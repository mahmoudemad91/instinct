# Two tables: the bar in Sharpe units, and the adverse excursion inside a five-hour hold

12 December 2026, 04:40. Arithmetic and measurement only. No family implemented, no backtest run.

## Table one: the evidence bar stated as an annualised Sharpe

t = Sharpe x root(years), so the same t demands less Sharpe the longer the sample.

| bar | 3 years | 5 years | 10 years | 20 years |
|---|---|---|---|---|
| **4.53**, the family-wide bar at 6,654 cells | 2.62 | 2.03 | **1.43** | 1.01 |
| 3.00 | 1.73 | 1.34 | 0.95 | 0.67 |
| 2.00, a single frozen hypothesis | 1.15 | 0.89 | 0.63 | 0.45 |

**The two best cells this programme has measured, in the same units:**

| cell | mean net R | n | t | implied sd | annualised Sharpe |
|---|---|---|---|---|---|
| ORB USDJPY 90m/16h, the registered cell, 2016-2025 | +0.1130 | 2,433 | 3.78 | 1.47R | **1.20** |
| the same cell on the recorder build, T854 | +0.0826 | 2,553 | 2.78 | 1.50R | **0.88** |
| a 0.027R FX cell at the power basis of 1.2R sd, 250 trades a year | +0.0270 | 250/yr | - | 1.20R | **0.36** |
| the same at 500 trades a year | +0.0270 | 500/yr | - | 1.20R | **0.50** |

The best measured cell in the whole programme reaches a Sharpe of 1.20 against the 1.43 the bar demands over
ten years, which is 84 percent of the way. Its own reconciliation build reaches 0.88, which is 61 percent.

## What the bar actually demanded, and why almost nothing could reach it

Restate the same arithmetic as an edge per bet, at the power calculation's 1.2R standard deviation:

| effective bets per 60 days | bets a year | edge per bet needed for Sharpe 1.43 |
|---|---|---|
| 80, the floor | 487 | **+0.0778R** |
| 160 | 974 | +0.0550R |
| 320 | 1,948 | +0.0389R |

**The measured gross band across fourteen families is 0.00R to 0.05R per bet.** So a family sitting at the
count floor needed an edge of 0.078R per bet, which is above the top of the band by 56 percent. A family with
four times the floor count needed 0.039R, which is inside the band, and no family ever had four times the
floor count with a positive edge at the same time.

That is the answer to the third question, and it should be written down: **no family this programme has run
could have reached 4.53 on ten years of data even if its measured edge had been real, unless it had both an
edge at the top of the measured band and a count at two to four times the floor.** The bar was not impossible
in the abstract. It was impossible for anything the programme actually produced, because the two requirements
were never met together.

So the closures were driven by the bar as much as by the families, and that is a statement about the design of
the test rather than about the market.

## The forward route, in months

A single frozen construction tested forward faces a multiplicity of one, so the bar is about 2.0. Months of
forward record needed to reach t = 2.0:

| annualised Sharpe of the rule | months of forward record |
|---|---|
| 1.20, the best measured cell | **33** |
| 1.00 | **48** |
| 0.88, the reconciled ORB cell | **62** |
| 0.70 | **98** |
| 0.50 | **192** |

At the best measured Sharpe in the programme, the forward record needed is two years and nine months. At a
realistic 0.7 it is eight years. **That is the cost of the only remaining path, in months, and it is the
number that matters before anything is proposed.**

## Table two: the adverse excursion inside a five-hour hold

Training window 2005-2015, 60-minute bars, the worst excursion against the position over the next five hourly
bars, in pips, for a long and for a short. 68,400 bars per pair, every hour of the day.

Break-even stop at the settled basis, which is the stop at which the round turn is 0.05R: EURUSD 25.6 pips,
cable 30.8, the yen crosses 33.0.

**The whole day, all entry hours:**

| pair | median adverse, long | median adverse, short | 75th pct, long | share of holds beyond the break-even stop |
|---|---|---|---|---|
| EURUSD | 17.0 | 17.3 | 35.0 | 35.7% long, 35.9% short |
| GBPUSD | 20.0 | 20.2 | 41.0 | 35.0%, 34.8% |
| USDJPY | 14.0 | 14.0 | 28.0 | 19.7%, 18.2% |
| USDCHF | 15.0 | 15.0 | 29.3 | - |
| USDCAD | 14.0 | 14.0 | 28.0 | - |
| AUDUSD | 16.0 | 16.0 | 31.0 | - |
| EURJPY | 21.0 | 21.9 | 43.0 | 33.7%, 33.0% |
| GBPJPY | 28.0 | 28.0 | 54.7 | 43.4%, 43.3% |
| AUDJPY | 18.0 | 18.9 | 36.0 | 27.6%, 26.7% |

**By entry hour, which is where it bites.** The median adverse excursion by hour of entry:

| entry hour, UTC | EURUSD | GBPUSD | USDJPY | GBPJPY | EURJPY |
|---|---|---|---|---|---|
| 00:00 | 10.0 | 12.0 | 13.2 | 23.0 | 17.8 |
| 08:00 | 26.0 | 30.0 | 15.8 | 33.0 | 27.0 |
| 09:00 | 28.0 | 31.0 | 17.0 | 34.7 | 28.7 |
| 10:00 | 28.2 | 31.0 | 18.5 | 36.0 | 28.0 |
| 11:00 | 28.0 | 31.0 | 19.1 | 35.0 | 28.0 |
| 12:00 | 26.0 | 29.6 | 18.0 | 34.0 | 26.0 |
| 16:00 | 13.0 | 15.0 | 11.0 | 20.6 | 15.0 |
| break-even stop | 25.6 | 30.8 | 33.0 | 33.0 | 33.0 |

**The finding, and it is reusable beyond this rule.** On the majors, a five-hour hold entered between 08:00 and
12:00 UTC has a median adverse excursion at or above the break-even stop: EURUSD 28.0 against 25.6, cable 31.0
against 30.8, GBPJPY 34.7 against 33.0. Entered between 16:00 and 00:00 the same hold is at half that: EURUSD
10 to 13 pips against a 25.6-pip break-even.

So the London morning is exactly the window in which an intraday hold of this length cannot pay for its own
stop on the majors, and the late New York and Asian hours are the window where it can. The published rule
enters at 09:00 GMT, which is the worst of the hours tested on every pair in the table.

That does not make the opposite hours a strategy. It says the time-of-day shape has a real structure, that the
published version sits on the wrong side of it, and that any intraday family of this shape entered in the
London morning is closed at his cost for good.

## What I have not done

No rule implemented, no backtest run, no cell registered. The two tables are the whole deliverable.
