# Conditioning states: what prior tests exist, and the count grid before anything runs

## Prior tests of the five candidate conditioning states

Searched for each of the five: own volatility percentile, distance from the session open, position within the recent range, time since the last extreme, and own recent realised range.

1. Overnight return as a conditioning state for intraday returns. "Predicting Intraday Return Patterns based on Overnight Returns for the US Stock Market" (March 2020, working paper, Trade and Quote data): dependence between the overnight return and the first and last half-hour intraday returns for the S&P 500 ETF, 2003 to 2013, statistically and economically significant, with both half-hours offering trading opportunities. It cites Liu and Tse (2017) on the same dependence and Berkman et al. (2012) on positive overnight returns followed by negative intraday returns. This is the closest thing to a documented prior on distance-from-open conditioning, and it is on US equities, not FX. Useful as a mechanism (overnight information accumulates and is released in the first half hour), not as evidence for our instruments.

2. Run length and conditional continuation at tick level. "Random Walk or A Run: Market Microstructure Analysis of the Foreign Exchange Rate Movements based on Conditional Probability" (NBER working paper 14160): using tick data for dollar-yen and euro-dollar, tests whether runs of consecutive deals in one direction continue or reverse, using conditional probabilities. This is a prior test of time-since-extreme style conditioning in FX, and it lives at tick frequency, which is below the resolution a retail venue can trade and below the horizon our cost gate allows.

3. Extreme positioning or risk-reversal readings as events. "Foreign Exchange Speculation: An Event Study" (International Journal of Financial Studies 6(1), 2018): events defined as top or bottom 5th or 1st percentile of risk-reversal or speculative-position series. That is a documented test of extreme-state conditioning, and its trigger is a positioning or options variable we do not hold.

4. FX premia around the clock. Krohn, Mueller and Whelan: return dynamics decomposed across the 24-hour day. Time-of-day conditioning, which is the closed family.

Net: there is no clean prior test of these five states on FX at a horizon we can trade. What exists is either on equities, or at tick resolution, or keyed to data we do not hold. So the measurement is ours to make, which is exactly why the grid has to be set before it runs.

## The count grid, set before anything runs

Two designs, and the difference in cost is large enough that it decides the design.

Design A, one cell per state per instrument per threshold: 5 states x 30 instruments x 3 thresholds = 450 cells. At a 5% nominal level that is 22.5 expected false passes if the cells were independent. A Bonferroni correction over 450 two-sided tests puts the bar at z of about 3.86, close to the register's existing 4.53 for its 600 cells. Twenty-two false passes is a large enough number to manufacture a story from nothing.

Design B, one cell per state per threshold on the pooled cross-section: 5 x 3 = 15 cells. Expected false passes at 5% nominal is 0.75, and the Bonferroni bar is z of about 2.94. The cost is that pooling assumes the conditioning effect is the same across instruments, which is a real restriction and should be stated as one.

Recommendation: run Design B first, since it costs a fifteenth of the multiplicity and answers the question "does this state carry information at all". Only a state that clears Design B earns the right to a per-instrument Design A, and that second stage enters the count with its own cells rather than being treated as confirmation.

Either way, the grid is declared before the first number: 5 states, 3 thresholds, and the instrument count stated explicitly, with the expected false passes written next to the bar so a later reader can see what the search was entitled to find.

## What this pass adds and what it does not

It does not produce a candidate. It produces the prior tests that exist (none decisive for our instruments), and a grid that costs a fifteenth of what the obvious design would cost.

## Proposed next slice

A table of documented information half-lives in FX by horizon: for each documented effect, how long the information stays informative, and what the effect size is at each horizon. The purpose is not to find another rule but to see whether any horizon has a documented edge above a one-to-two basis point round turn. Everything the programme has measured so far sits at one basis point against that cost, and a literature table organised by horizon rather than by rule is the one view that has not been built. If no horizon shows an edge above cost in the published record, that is a statement about the search space worth more than another rejected candidate.

## Three constraints attached before the search loop runs it

1. The five states are derived, not cold. They were proposed after we had looked at an interaction result on our own cells, which makes this a derived family in the same sense the neutral-clock family was, and derived families take a higher bar than cold ones. The grid must state what a state has to clear in Design B to earn Design A, and that bar must be set above the z of about 2.94 that multiplicity alone would give. If the state cannot be given a bar a cold family would not get, it does not get to count.

2. The pooling assumption must be tested, not merely stated. Design B assumes the conditioning effect is the same across instruments. A pooled result driven by three instruments out of thirty is a finding about those three, not about the state, and it would go into Design A looking general. So report the sign and rough magnitude per instrument alongside the pooled figure, and if the pooled effect does not survive dropping the best few instruments, Design B is recorded as heterogeneous rather than as a pass.

3. Thresholds must be fixed quantiles. Three per state, declared as fixed percentiles of that instrument's own history rather than levels chosen because they split the sample well. If a threshold has to be moved to make the state show something, the state has shown nothing.
