# NSXUSD A3: independent two-phase reproduction

13 December 2026. Stream `NSXUSD_A3_final.csv`, 2,374 trades, net R per trade, mean +0.2140R, sd 2.7453R, min -3.46R, max +25.97R. No date column and no excursion column in the file.

## Method

- **Blocks.** The file carries no timestamps, so blocks are cut by trade count, not by date. A block is 22 consecutive trades, which is 60 calendar days at this cell's 21.8 trades per 60 days (2,374 trades over 109 blocks).
- **Resampling.** Circular blocks drawn at a random start position from all 2,374 positions, so a block may wrap the end of the series. 100,000 bootstrap paths, seed 20261213. The empirical distribution only: whole blocks are resampled, nothing is fitted.
- **Why circular rather than a single non-overlapping cut.** A non-overlapping cut of 107 blocks resolves a probability only to 0.93 points, which would handicap rows of a 0.05-point risk grid by up to a point. The non-overlapping cut was run as a check and agrees within a few points at every risk level tested (0.25 to 1.50 percent).
- **Days.** With no timestamps each trade is treated as its own platform day, so the 5 percent daily limit is measured from the balance at the start of that trade. It binds almost nowhere: the daily-limit-only breach rate is 0.00 percent up to 1.35 percent risk, then 0.04, 0.21 and 0.34 percent at 1.40, 1.45 and 1.50. Minimum three trading days per phase is satisfied by three completed trades.
- **Limits.** The file stores no adverse excursion, so both the static floor and the daily limit are evaluated on closing balances only. An intraday touch that recovers before the close is invisible, which makes every pass rate here an upper bound.
- **Rules.** Phase 1 $5,000 to $5,400 with the floor at $4,500. Phase 2 opens fresh at $5,000 with its own floor at $4,500 and target $5,250. 60 calendar days across both phases. Breach means the static floor is touched. Risk per trade is a percentage of the phase's initial balance, so 1R is that percentage of $5,000.

## Table 1. Pass = completed both phases

| risk % | pass | 95% half-width | breach | open at day 60 |
|---|---|---|---|---|
| 0.10 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.15 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.20 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.25 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.30 | 0.24% | 0.03 | 0.00% | 99.76% |
| 0.35 | 0.58% | 0.05 | 0.00% | 99.42% |
| 0.40 | 1.03% | 0.06 | 0.00% | 98.97% |
| 0.45 | 1.86% | 0.08 | 0.00% | 98.14% |
| 0.50 | 3.37% | 0.11 | 0.95% | 95.67% |
| 0.55 | 5.15% | 0.14 | 1.14% | 93.72% |
| 0.60 | 6.91% | 0.16 | 1.74% | 91.36% |
| 0.65 | 8.61% | 0.17 | 2.45% | 88.94% |
| 0.70 | 10.91% | 0.19 | 3.46% | 85.62% |
| 0.75 | 13.25% | 0.21 | 5.31% | 81.44% |
| 0.80 | 15.55% | 0.22 | 7.70% | 76.74% |
| 0.85 | 16.98% | 0.23 | 10.02% | 73.00% |
| 0.90 | 19.04% | 0.24 | 13.15% | 67.82% |
| 0.95 | 19.69% | 0.25 | 16.39% | 63.92% |
| 1.00 | 20.99% | 0.25 | 19.66% | 59.35% |
| 1.05 | 22.02% | 0.26 | 22.66% | 55.32% |
| 1.10 | 22.53% | 0.26 | 25.98% | 51.49% |
| 1.15 | 23.93% | 0.26 | 28.36% | 47.72% |
| 1.20 | 24.41% | 0.27 | 31.87% | 43.72% |
| 1.25 | 24.98% | 0.27 | 34.73% | 40.28% |
| 1.30 | 26.51% | 0.27 | 37.53% | 35.96% |
| 1.35 | 27.03% | 0.28 | 40.47% | 32.50% |
| 1.40 | 27.23% | 0.28 | 43.09% | 29.64% |
| 1.45 | 27.92% | 0.28 | 44.75% | 27.11% |
| 1.50 | 28.29% | 0.28 | 46.97% | 24.40% |

## Table 2. Pass = touched the phase-1 target (+8.0 percent) at least once

A path counts as a pass here if its balance reached $5,400 at a trade close before touching the $4,500 floor. A later breach does not undo it.

| risk % | pass | 95% half-width | breach | open at day 60 |
|---|---|---|---|---|
| 0.10 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.15 | 0.00% | 0.00 | 0.00% | 100.00% |
| 0.20 | 0.87% | 0.06 | 0.00% | 99.13% |
| 0.25 | 3.36% | 0.11 | 0.00% | 96.65% |
| 0.30 | 7.93% | 0.17 | 0.00% | 92.07% |
| 0.35 | 12.32% | 0.20 | 0.00% | 87.68% |
| 0.40 | 17.67% | 0.24 | 0.00% | 82.33% |
| 0.45 | 22.26% | 0.26 | 0.00% | 77.74% |
| 0.50 | 25.75% | 0.27 | 0.95% | 73.30% |
| 0.55 | 29.59% | 0.28 | 1.14% | 69.28% |
| 0.60 | 32.07% | 0.29 | 1.74% | 66.19% |
| 0.65 | 34.34% | 0.29 | 2.38% | 63.29% |
| 0.70 | 36.42% | 0.30 | 3.26% | 60.32% |
| 0.75 | 38.73% | 0.30 | 4.86% | 56.41% |
| 0.80 | 40.56% | 0.30 | 6.95% | 52.49% |
| 0.85 | 42.39% | 0.31 | 8.95% | 48.65% |
| 0.90 | 43.91% | 0.31 | 11.55% | 44.54% |
| 0.95 | 45.41% | 0.31 | 14.14% | 40.45% |
| 1.00 | 46.58% | 0.31 | 16.57% | 36.86% |
| 1.05 | 47.55% | 0.31 | 18.78% | 33.67% |
| 1.10 | 48.75% | 0.31 | 21.36% | 29.89% |
| 1.15 | 49.60% | 0.31 | 23.18% | 27.22% |
| 1.20 | 50.34% | 0.31 | 25.30% | 24.36% |
| 1.25 | 50.74% | 0.31 | 27.42% | 21.84% |
| 1.30 | 51.32% | 0.31 | 29.58% | 19.10% |
| 1.35 | 52.00% | 0.31 | 31.08% | 16.93% |
| 1.40 | 52.05% | 0.31 | 33.03% | 14.88% |
| 1.45 | 52.38% | 0.31 | 34.02% | 13.38% |
| 1.50 | 52.46% | 0.31 | 35.50% | 11.70% |

## The distance between the two definitions

| risk % | both phases | phase-1 touch | gap, points |
|---|---|---|---|
| 0.10 | 0.00% | 0.00% | +0.00 |
| 0.15 | 0.00% | 0.00% | +0.00 |
| 0.20 | 0.00% | 0.87% | +0.87 |
| 0.25 | 0.00% | 3.36% | +3.36 |
| 0.30 | 0.24% | 7.93% | +7.69 |
| 0.35 | 0.58% | 12.32% | +11.74 |
| 0.40 | 1.03% | 17.67% | +16.64 |
| 0.45 | 1.86% | 22.26% | +20.39 |
| 0.50 | 3.37% | 25.75% | +22.37 |
| 0.55 | 5.15% | 29.59% | +24.44 |
| 0.60 | 6.91% | 32.07% | +25.17 |
| 0.65 | 8.61% | 34.34% | +25.73 |
| 0.70 | 10.91% | 36.42% | +25.51 |
| 0.75 | 13.25% | 38.73% | +25.48 |
| 0.80 | 15.55% | 40.56% | +25.01 |
| 0.85 | 16.98% | 42.39% | +25.42 |
| 0.90 | 19.04% | 43.91% | +24.88 |
| 0.95 | 19.69% | 45.41% | +25.72 |
| 1.00 | 20.99% | 46.58% | +25.59 |
| 1.05 | 22.02% | 47.55% | +25.53 |
| 1.10 | 22.53% | 48.75% | +26.22 |
| 1.15 | 23.93% | 49.60% | +25.67 |
| 1.20 | 24.41% | 50.34% | +25.93 |
| 1.25 | 24.98% | 50.74% | +25.76 |
| 1.30 | 26.51% | 51.32% | +24.81 |
| 1.35 | 27.03% | 52.00% | +24.97 |
| 1.40 | 27.23% | 52.05% | +24.82 |
| 1.45 | 27.92% | 52.38% | +24.46 |
| 1.50 | 28.29% | 52.46% | +24.17 |

## Model-free checks

On the non-overlapping 107-block cut, 44.86 percent of blocks ever reach a running peak of 8R and 34.58 percent ever reach 13R. At 1.00 percent risk this simulator returns 46.58 percent for the phase-1 touch and 20.99 percent for both phases, so the touch sits at the 8R ceiling and both phases sits below the 13R ceiling, as it must.
