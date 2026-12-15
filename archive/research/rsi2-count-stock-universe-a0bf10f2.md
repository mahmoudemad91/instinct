# RSI(2) on a stock universe: the count question, answered without a backtest

The question was whether a broad stock universe supplies enough independent events to clear 80 effective bets per 60 days. It does not, and the reason is structural rather than a matter of picking a bigger universe.

## Step 1: is the data obtainable

Partly, and the shortfall is the one that matters.

- Survivorship-free daily bars for a broad US universe are NOT obtainable with the tools I have. Yahoo's chart endpoint serves currently listed tickers only. Stooq sits behind a JavaScript proof-of-work browser check, which I did not work around; a block is a block.
- What I used instead: 65 current large-cap US stocks across sectors, deliberately including long-run losers (GE, INTC, F, T, VZ, PFE, MMM, WBA attempted, CMCSA), daily closes over 10 years to December 2026, 2,514 trading days, 8,027 signal events.

The bias runs in a known direction. Delisted names are the ones that crash hardest, so including them would add signals on the same crash days and raise the measured correlation, lowering the effective count further. A survivor-only universe therefore overstates the effective count, which makes the failure below conservative rather than convenient. For any return claim the universe would be disqualified; for a timing measurement it is usable with that caveat stated.

## Step 2: raw event count

RSI(2) below 10 with the close above the 200-day average, one event per instrument per day:

- 8,027 events over 2,514 trading days, which is 191.6 raw events per 60 trading days.
- Per instrument that is 123 events in ten years, about 2 per 60 days.
- Signals are spread over 1,715 of the 2,514 days, so 68% of days carry at least one signal. Median signals per signal-day is 3, maximum 38, and the ten busiest days hold only 3.9% of all events.

So the picture assumed in the brief, of everything firing on the same twelve days, is not what the data shows. The clustering is mild.

## Step 3: effective count, measured

Mean pairwise correlation of the daily event indicator across the 65 stocks, phi coefficient: 0.084.

Applied to the programme's own formula, N_eff = N / (1 + (N-1) rho), three readings:

| Reading | N | Result |
|---|---|---|
| Formula on the events in a 60-day window | 191.6 raw events | 11.3 effective bets per 60 trading days: 191.6 / (1 + 190.6 x 0.084) = 191.6 / 17.01 |
| Formula on the stock cross-section | 65 stocks | 10.2 effective instruments: 65 / (1 + 64 x 0.084) = 65 / 6.376 |
| Asymptote 1/rho | - | 11.9, which is the ceiling and not a measurement |
| Same-day convention: one market bet per signal day | 40.9 signal days | 40.9 |

A hybrid figure of 30.1 in an earlier version is withdrawn: it applied the instrument-level haircut to event counts, mixing two haircuts. It had no definition.

Every reading is below the 80 minimum, by a factor of 2 to 7. The stricter version, RSI(2) below 5, gives 3,777 events, rho 0.063, and N_eff of 15.7 on bets, so it is no better.

## The structural point, which is worth more than the verdict

A pairwise correlation that looks small is devastating at large N, and it puts a ceiling on the universe that does not move when the universe grows. As N goes to infinity, N_eff tends to 1/rho. At rho = 0.084 the asymptote is 1/0.084 = 11.9 effective bets per 60 days at any universe size. Adding stocks cannot fix this; only lowering rho can. Two thresholds, which are different numbers and are both quoted because both are used: for the asymptote to permit 80 at all, rho must be at or below 1/80 = 0.0125; at the measured event rate of 191.6 per 60 trading days, reaching 80 needs rho at or below 0.0073, since 191.6 / (1 + 190.6 x 0.0073) = 80.0.

That reframes the brief's premise in a useful way. The index argument was right that correlated instruments do not add independent bets, but the mechanism is milder than assumed: stocks do not all fire together, they fire with a small common component, and that small common component is enough. The count failure is not about a shortage of events; 192 raw events per 60 days is plenty. It is about the correlation haircut turning 192 into 12.

## Step 4: not reached

Gross per trade on the stock universe against a wider single-stock spread was not measured, because step 3 failed and the instruction was to stop at the first failure.

## What this means for RSI(2)

The rule stays the strongest thing the sweep has found on evidence and the weakest on frequency, and the two facts are now both measured rather than argued. It is not a 60-day challenge strategy on any universe we can reach. It would need either a venue where single-stock spreads are tight enough to run hundreds of names, or a horizon measured in years rather than 60 days, and the second of those is a different programme from the one this search serves.
