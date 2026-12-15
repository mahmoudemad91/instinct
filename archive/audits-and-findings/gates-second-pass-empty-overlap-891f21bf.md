# Second pass under the corrected gates: the overlap is empty

Prepared 12 December 2026. Nothing here is offered as evidence of an edge.

## The corrected count arithmetic, and what it does to candidate one

Counting non-overlapping decision points, as instructed: a rule with a holding period of h days gives 60/h decision points per instrument per 60 days. Effective bets are that raw count divided by 1 + 23 times the average pairwise correlation, for 24 instruments.

Required raw count to reach 80 effective: 80 times (1 + 23 rho).

| Average pairwise correlation | Raw non-overlapping bets needed | Per instrument per 60 days | Maximum holding period |
| --- | --- | --- | --- |
| 0.3 | 632 | 26 | 2.3 days |
| 0.5 | 1,000 | 42 | 1.4 days |
| 0.7 | 1,728 | 72 | 0.8 days, so intraday only |

Candidate one as I wrote it held five days. At a 0.5 correlation that is 12 decision points per instrument per 60 days, 288 raw, and 23 effective. It fails the gate by a factor of three and a half. My first pass counted 1,440 because I treated every day in market as a bet, which was wrong in exactly the way you described.

The general result: to clear 80 effective bets on 24 correlated instruments you need a new non-overlapping decision roughly every 1.4 days per instrument at a 0.5 correlation, or every 2.3 days if correlation is as low as 0.3. Nothing that holds a week survives, and nothing with a signal that changes monthly survives.

## The cost arithmetic with swap

Swap cost in R is 1.7 percent a year times days held, divided by the stop expressed as a fraction of notional.

- One day held, 65 pip stop on EURUSD (about 0.59 percent of notional): 0.008R.
- Five days held, same stop: 0.040R. That is swap alone, before the 1.28 pip round turn, and it already consumes four fifths of the 0.05R budget.
- Five days held, 120 pip stop (about 1.1 percent): 0.021R for swap plus 0.011R for the round turn, so 0.032R in total. Passes.

So swap converts the stop requirement into a holding-period requirement: at a one to two day hold a one-ATR stop is affordable, but at a five day hold the stop has to be about two ATR or wider before the total cost clears 0.05R.

## Answer to the first question: the reversal record in currencies

There is no published cross-sectional short-horizon reversal rule in currencies with a stated gross magnitude. What exists is three separate things, and the broadest of them points the other way.

1. Raza, Marshall and Visaltanachoti, "Is there momentum or reversal in weekly currency returns?", Journal of International Money and Finance 45 (2014), 63 developed and emerging currencies, horizons of one to four weeks. Verbatim from the abstract: "We find, based on a broad sample of 63 emerging and developed market currencies, evidence of momentum rather than reversal. Momentum returns are as large as 9% p.a." And: "Returns are larger in the earlier sub-period but still exist in the more recent period." So at exactly the horizon my candidate used, the cross-section shows continuation, not reversal, in the largest sample anyone has assembled.
2. Rentzler, Tandon and Yu, Journal of Futures Markets 26(11), 2006: intraday reversal patterns in seven CME currency futures, 1988 to 2003, after large one-day returns and opening gaps. Significant in five of seven contracts, but conditional on a large prior move, and the pattern changed with market structure: the introduction of GLOBEX in 1992 made the markets fairly efficient in the middle sub-period, and the euro's introduction in 1999 brought patterns back. That is an event-conditional, regime-dependent effect, not a standing cross-sectional rule.
3. The weekend-gap paper already rejected on count: also event-conditional, 2002 to 2014.

Magnitude, and the honest limits of converting it. The only figure anyone states is the 9% a year for weekly momentum. Taken at face value and spread across 52 weekly turns, that is about 17 basis points of notional per trade. Against a two-ATR stop of roughly 1.2 percent of notional, that is 0.14R per trade gross, which clears your 0.04R threshold several times over. I do not trust that conversion and neither should the register: the 9% is a portfolio return, it is not stated on what notional base, and dividing it by the number of turns assumes every leg contributes equally, which a dollar-neutral cross-section does not guarantee. What can be said is that the documented magnitude is not obviously below the threshold, and the reason the candidate still dies is count, not size.

## Answer to the second question: is there any published mechanism with daily refresh, wide stops and independent legs

No. Applying the corrected arithmetic, the surviving shape is a rule that makes a new decision on all 24 instruments every one to two days with a stop of at least one ATR. I could not find a published FX mechanism with that shape.

- Weekly cross-sectional momentum refreshes weekly, which fails count at a 0.5 correlation.
- Trend following refreshes its position when the signal flips, typically every few weeks, so its decision count is even lower than a fixed weekly hold, and it fails count by more.
- Intraday and session rules refresh daily but have stops of 10 to 35 pips, so they fail cost, and they are the family the programme already owns.
- The overnight and clock rules refresh daily and their stops are the overnight range, which is tighter still.

The pattern is not an accident of my searching. A rule that refreshes daily on 24 instruments has to decide something new every day, and the only daily-new information in a price series is a small move, which is why the stop that goes with it is tight. A wide stop is a claim about a large move, and large moves do not produce a new claim every day.

## Answer to the third question, in one line

Nothing in the published record states that this shape is empty in FX, but nothing in it occupies the shape either, and the two statements that come closest are Raza and co-authors showing the cross-section at one to four weeks is momentum with returns falling over time, and the 2026 paper on short-term trend showing the fast version broke after 2009 on the instruments where tick size binds. Read together with your two gates, the empty overlap is a consequence of the gates rather than a documented fact, and it should be recorded as our arithmetic, not as a finding in the literature.

## What I would put in the register

The overlap is empty for us, and the reason is arithmetic that we can state in three lines: 80 effective bets per 60 days on 24 correlated instruments requires a new decision every one to two days per instrument; a rule that decides that often is deciding about small moves; small moves require stops inside the 26 to 33 pip band where the round turn plus swap exceeds 0.05R. The only escape is a daily-refresh rule whose stop is set by volatility rather than by the signal, which is a construction we would have to invent rather than one we can import.
