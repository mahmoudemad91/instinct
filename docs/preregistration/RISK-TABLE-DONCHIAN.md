# Risk table: Donchian baseline, k=10, 1.5 ATR stop, 2.0 ATR target

$5,000, FundingPips 2-Step Standard. Phase 1 +8%, phase 2 +5%, 10% drawdown budget, 3 minimum trading days. Each instrument's own trades in their own order, 1,000 circular paths per row. Cost already in the R figures: 0.0143R per trade on Nasdaq long, 0.0129R Nasdaq short, 0.0154R gold long, 0.0147R gold short, at 1.06bp round turn.

## Nasdaq, long, 974 trades

One budget across both phases:

| risk | pass to eventual | pass inside 60 days | breach | median days |
|---|---|---|---|---|
| 0.5% | 100.0% | 0.0% | 0.0% | 676 |
| 1.0% | 98.8% | 0.0% | 1.2% | 377 |
| 2.0% | 83.1% | 12.6% | 16.9% | 135 |
| 3.0% | 73.2% | 28.4% | 26.8% | 75 |
| 5.0% | 60.4% | 40.2% | 39.6% | 46 |

Each phase with its own 10% from its own starting balance:

| risk | pass to eventual | pass inside 60 days | breach | median days |
|---|---|---|---|---|
| 0.5% | 100.0% | 0.0% | 0.0% | 676 |
| 1.0% | 93.9% | 0.0% | 6.1% | 368 |
| 2.0% | 74.9% | 12.6% | 25.1% | 119 |
| 3.0% | 62.1% | 28.3% | 37.9% | 64 |
| 5.0% | 51.3% | 39.3% | 48.7% | 42 |

Short side, same rule and parameters, 829 trades, one budget: 0.5% pass 41.0% breach 59.0%; 1% 39.0/61.0; 2% 40.0/60.0; 3% 34.5/65.5; 5% 32.2/67.8. Nothing inside 60 days above 18.9%.

## Gold, long, 959 trades

One budget across both phases:

| risk | pass to eventual | pass inside 60 days | breach | median days |
|---|---|---|---|---|
| 0.5% | 88.7% | 0.0% | 11.3% | 987 |
| 1.0% | 75.2% | 0.0% | 24.8% | 341 |
| 2.0% | 62.8% | 13.8% | 37.2% | 118 |
| 3.0% | 56.1% | 23.1% | 43.9% | 74 |
| 5.0% | 49.0% | 32.2% | 51.0% | 48 |

Each phase with its own 10%:

| risk | pass to eventual | pass inside 60 days | breach | median days |
|---|---|---|---|---|
| 0.5% | 83.9% | 0.0% | 16.1% | 941 |
| 1.0% | 66.6% | 0.0% | 33.4% | 298 |
| 2.0% | 58.9% | 13.8% | 41.1% | 116 |
| 3.0% | 49.6% | 22.9% | 50.4% | 66 |
| 5.0% | 41.5% | 30.7% | 58.5% | 40 |

Short side, 820 trades, one budget: 0.5% pass 16.5% breach 83.5%; 1% 22.4/77.6; 2% 38.9/61.1; 3% 35.8/64.2; 5% 32.8/67.2.

## The line that decides it

Nasdaq long is the only row set where a risk level inside the 10% budget also passes at all: 0.5% never breaches and passes 100% of the time, in 676 days. Nothing inside the budget finishes inside 60 days on either instrument, and the short-side controls breach at 59% to 84% at the lowest size, which is what the same rule earns when the market's drift is removed.
