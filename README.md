# Instinct research programme: 70 per cent in 60 days on a FundingPips evaluation

## What this programme set out to do

Test whether a systematic trading programme could raise the probability of passing a FundingPips 2-Step Standard
evaluation (8 per cent then 5 per cent against a static 10 per cent floor, no time limit) toward 70 per cent, at a
self-imposed 1 per cent risk per trade and without loosening what counts as evidence.

## What it found

**The intraday rule families do not work.** Six families of entry and exit rules across 3,240 configurations on five
instruments produce a gross return indistinguishable from a coin flip: the median cell is exactly zero gross, half
the cells are positive, and the mean gross of 0.0030 R does not survive the mean cost of 0.0253 R. After measured
spreads every family loses.

**The best cell is the maximum of a noise search.** The best of those 3,240 cells shows a t statistic of 3.617. A
redone search of the same design beats it three times in four, and the selection-corrected probability of seeing a
maximum at least that large is 0.75. It is not a finding.

**The published premia were tested and returned zero.** Time-series trend (net Sharpe -0.09), Donchian trend (-0.08),
cross-sectional momentum (+0.01) and their combination (-0.06) are all indistinguishable from zero and sit inside
their block-bootstrapped nulls. Carry could not be measured at all: it needs an interest-rate differential and the
panel is price bars only, so no carry number is reported rather than a proxy.

**The conditional entry and the trailing exit both failed their pre-registered criteria.** The conditional
compression-then-retest entry gave a gross expectancy of +0.0275 R with a bootstrap interval of -0.0082 to +0.0617 and
a corrected p of 1.0; its positive mean came from the top 1 per cent of trades. The trailing exit gave +0.1234 R with
an interval of -0.0040 to +0.2483, a median trade of -1.0000 R and 77.3 per cent of net profit in the top 1 per cent
of trades: a coin-flip signal in a convex payoff, which is not tradeable at a 1 per cent risk cap.

**The tested universe shows a negative edge after cost, not merely the absence of one.** Ten sleeves combined at
equal risk, with the real barrier rules, give a pass probability of 0.0 per cent and a breach probability of 82.2 per
cent, on an aggregate drift of about -1.3 per cent a year at the risk cap. Every component's incremental contribution
to the pass probability is zero or negative. The same portfolio with its own mean removed passes 50.5 per cent, so the
zero comes from the drift rather than from the machinery.

## What would be needed

A genuine per-component net Sharpe of about 0.8 would pass the evaluation with a six-month median and roughly 94 per
cent eventual probability at a 1 per cent risk cap, with four components at realistic correlation. Lower risk raises
the eventual probability further and lengthens the median. Nothing tested here comes close: the best measured sleeve
is 0.43, and it does not survive its own interval.

## Layout

- `ranking/` family ranking, per-cell statistics with gross and cost, gate files
- `audit/` routing verification, certification notes, provenance, inert factors, the nineteen-pass derived-value audit
- `stats/` power and dependence corrections
- `simulation/` account mechanics, the realistic band, the risk frontier, multiple-attempt arithmetic
- `nodeadline/` the no-deadline grid, the volatility inversion, the risk sweep, edge decay
- `premia/` trend, cross-sectional momentum, the combination
- `entryexit/` the pre-registered entry and exit experiments with their verdict
- `daily/` the same families at daily frequency, including the pre-specified carry-overs
- `leadlag/` cross-asset lead-lag
- `portfolio/` portfolio-contribution test with leave-one-out pass probabilities
- `mechanics/` the frozen two-phase simulator and the frozen rule text
- `impl/` the instrumented family implementations that produce the trade books
- `review/` correspondence with outside reviewers that informed the conclusions; these are conversations, not results
- `MANIFEST.md` every file with a description and the date it was produced
- `STATE.md` what is closed, what is open, and the ambiguities the simulator takes conservatively

## A note on what this repository is

Every specification was written down before its run, every implementation fault was reported rather than tuned away,
and every negative result is quoted at its negative number. Nothing in this repository is a trading recommendation.
