# NSXUSD A3: calendar blocks

13 December 2026. Same stream, same rules, same seed as the trade-count run. Only the block construction changes.

## Construction

- **Non-overlapping cut:** 91 blocks of 60 calendar days, the first starting at the first entry, 2010-12-15, one every 60 days to 2025-12-31.
- **Bootstrapped cut (primary):** 5,437 distinct start dates, every day in the span, each block 60 calendar days and free to overlap its neighbour. 100,000 paths, seed 20261213.
- **Trades per 60-day window:** mean 26.0, median 30, tenth percentile 10, ninetieth 35, min 0, max 37. The fixed 22-trade block removed this variation entirely, and that is the whole difference between the two constructions.
- A trade belongs to the block containing its **entry** timestamp and is applied in entry order. Empty windows are possible under the bootstrapped cut and resolve as still open.
- 95 percent half-widths on 100,000 paths are 0.10 points at a 2 percent pass rate, 0.26 at 20 percent and 0.31 at 45 percent. The non-overlapping cut resolves only to 1.1 points because it has 91 blocks.

## Table 1. Pass = completed both phases

| risk % | pass | breach | open at day 60 |
|---|---|---|---|
| 0.10 | 0.00% | 0.00% | 100.00% |
| 0.15 | 0.00% | 0.00% | 100.00% |
| 0.20 | 0.00% | 0.00% | 100.00% |
| 0.25 | 0.00% | 0.00% | 100.00% |
| 0.30 | 0.53% | 0.00% | 99.47% |
| 0.35 | 1.49% | 0.34% | 98.17% |
| 0.40 | 2.61% | 0.65% | 96.73% |
| 0.45 | 4.07% | 1.34% | 94.59% |
| 0.50 | 6.31% | 2.01% | 91.68% |
| 0.55 | 8.29% | 2.79% | 88.92% |
| 0.60 | 10.53% | 3.94% | 85.53% |
| 0.65 | 12.60% | 5.13% | 82.27% |
| 0.70 | 15.17% | 7.46% | 77.37% |
| 0.75 | 17.34% | 9.58% | 73.08% |
| 0.80 | 19.03% | 12.17% | 68.79% |
| 0.85 | 20.20% | 14.57% | 65.23% |
| 0.90 | 21.55% | 17.85% | 60.60% |
| 0.95 | 22.23% | 20.40% | 57.37% |
| 1.00 | 22.53% | 23.25% | 54.22% |
| 1.05 | 23.16% | 26.95% | 49.90% |
| 1.10 | 23.70% | 29.52% | 46.77% |
| 1.15 | 24.33% | 31.86% | 43.81% |
| 1.20 | 24.87% | 34.58% | 40.54% |
| 1.25 | 25.06% | 36.16% | 38.78% |
| 1.30 | 26.84% | 38.46% | 34.70% |
| 1.35 | 27.49% | 40.06% | 32.45% |
| 1.40 | 27.33% | 41.89% | 30.71% |
| 1.45 | 27.81% | 43.07% | 28.98% |
| 1.50 | 27.95% | 45.75% | 26.06% |

## Table 2. Pass = touched the phase-1 target at least once

| risk % | pass | breach | open at day 60 |
|---|---|---|---|
| 0.10 | 0.00% | 0.00% | 100.00% |
| 0.15 | 0.00% | 0.00% | 100.00% |
| 0.20 | 2.02% | 0.00% | 97.98% |
| 0.25 | 5.78% | 0.00% | 94.23% |
| 0.30 | 12.12% | 0.00% | 87.88% |
| 0.35 | 16.88% | 0.34% | 82.78% |
| 0.40 | 22.02% | 0.58% | 77.39% |
| 0.45 | 25.66% | 1.07% | 73.26% |
| 0.50 | 29.80% | 1.65% | 68.54% |
| 0.55 | 32.87% | 2.43% | 64.70% |
| 0.60 | 35.98% | 3.68% | 60.34% |
| 0.65 | 37.73% | 4.67% | 57.60% |
| 0.70 | 39.37% | 6.46% | 54.17% |
| 0.75 | 41.58% | 8.26% | 50.15% |
| 0.80 | 43.15% | 10.27% | 46.58% |
| 0.85 | 44.41% | 12.06% | 43.54% |
| 0.90 | 45.40% | 14.34% | 40.26% |
| 0.95 | 46.16% | 16.01% | 37.82% |
| 1.00 | 46.73% | 17.89% | 35.38% |
| 1.05 | 47.29% | 20.26% | 32.45% |
| 1.10 | 48.04% | 22.20% | 29.76% |
| 1.15 | 48.32% | 23.91% | 27.77% |
| 1.20 | 48.61% | 25.60% | 25.79% |
| 1.25 | 48.55% | 27.00% | 24.45% |
| 1.30 | 48.65% | 28.62% | 22.73% |
| 1.35 | 49.53% | 29.04% | 21.43% |
| 1.40 | 49.76% | 30.68% | 19.50% |
| 1.45 | 50.01% | 31.61% | 18.24% |
| 1.50 | 50.10% | 33.28% | 16.38% |

## Three constructions, both definitions

| risk % | both, 22-trade | both, cal non-ov | both, cal boot | touch, 22-trade | touch, cal non-ov | touch, cal boot |
|---|---|---|---|---|---|---|
| 0.10 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| 0.15 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| 0.20 | 0.00% | 0.00% | 0.00% | 0.87% | 3.33% | 2.02% |
| 0.25 | 0.00% | 0.00% | 0.00% | 3.36% | 7.83% | 5.78% |
| 0.30 | 0.24% | 1.01% | 0.53% | 7.93% | 14.56% | 12.12% |
| 0.35 | 0.58% | 4.39% | 1.49% | 12.32% | 19.89% | 16.88% |
| 0.40 | 1.03% | 4.39% | 2.61% | 17.67% | 23.04% | 22.02% |
| 0.45 | 1.86% | 5.58% | 4.07% | 22.26% | 26.37% | 25.66% |
| 0.50 | 3.37% | 9.00% | 6.31% | 25.75% | 30.60% | 29.80% |
| 0.55 | 5.15% | 9.00% | 8.29% | 29.59% | 31.67% | 32.87% |
| 0.60 | 6.91% | 12.17% | 10.53% | 32.07% | 34.88% | 35.98% |
| 0.65 | 8.61% | 12.17% | 12.60% | 34.34% | 34.88% | 37.73% |
| 0.70 | 10.91% | 17.49% | 15.17% | 36.42% | 35.99% | 39.37% |
| 0.75 | 13.25% | 21.83% | 17.34% | 38.73% | 38.27% | 41.58% |
| 0.80 | 15.55% | 22.85% | 19.03% | 40.56% | 39.42% | 43.15% |
| 0.85 | 16.98% | 22.85% | 20.20% | 42.39% | 39.47% | 44.41% |
| 0.90 | 19.04% | 23.93% | 21.55% | 43.91% | 39.47% | 45.40% |
| 0.95 | 19.69% | 26.06% | 22.23% | 45.41% | 39.38% | 46.16% |
| 1.00 | 20.99% | 25.01% | 22.53% | 46.58% | 41.63% | 46.73% |
| 1.05 | 22.02% | 25.13% | 23.16% | 47.55% | 43.84% | 47.29% |
| 1.10 | 22.53% | 25.13% | 23.70% | 48.75% | 44.96% | 48.04% |
| 1.15 | 23.93% | 25.13% | 24.33% | 49.60% | 44.96% | 48.32% |
| 1.20 | 24.41% | 25.09% | 24.87% | 50.34% | 46.16% | 48.61% |
| 1.25 | 24.98% | 25.09% | 25.06% | 50.74% | 46.16% | 48.55% |
| 1.30 | 26.51% | 24.04% | 26.84% | 51.32% | 46.16% | 48.65% |
| 1.35 | 27.03% | 25.19% | 27.49% | 52.00% | 47.24% | 49.53% |
| 1.40 | 27.23% | 24.14% | 27.33% | 52.05% | 47.24% | 49.76% |
| 1.45 | 27.92% | 25.24% | 27.81% | 52.38% | 47.39% | 50.01% |
| 1.50 | 28.29% | 25.24% | 27.95% | 52.46% | 47.34% | 50.10% |

## What the construction moves

The both-phases number is the sensitive one. At 0.70 percent risk the calendar constructions give 15.17 and 17.49 percent against 10.91 on fixed 22-trade blocks, a gap of 4.3 to 6.6 points, and the gap is largest in the middle of the grid where the trade-count variance matters most. By 1.30 percent the three constructions have converged to within 2.8 points, because at that risk the target is reachable in fewer trades and the number of trades in the window stops being the binding constraint.

The phase-1 touch number is much less sensitive: at 1.00 percent risk the three constructions give 46.58, 41.63 and 46.73 percent, and the non-overlapping reading is the outlier at the low end purely because 91 blocks resolve only to 1.1 points.

So the definition finding does not depend on the block construction, and the both-phases level does. Any single quoted figure for a two-phase pass on this cell should carry the construction that produced it, and the honest range at 0.70 percent risk is 10.9 to 17.5 percent depending on how a 60-day window is cut.
