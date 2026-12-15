# Order 20: the same structure at $5,000, and the $10,000 row at the live fee

Fee basis, read from the live checkout at app.fundingpips.com/checkout on
8 December 2026, 09:43 to 09:45 EET: 2 Step Standard, 5% daily config, USD.
$5,000 account $39.00, $10,000 account $72.00. Fee to size 0.78% and 0.72%.
The site code XMAS20 (20% off) is not applied by default and is not applied here.

Nothing in the model is size-dependent. Every rule is expressed as a fraction of
the purchased size, so the only thing that changes with the account is the fee
as a fraction of size. P(joint) is identical at both sizes to four decimals.

## 1. Per attempt, single challenge plus its Master run

At 25% challenge vol, 25% funded vol, zero edge, all rules on:

| size | fee | P(joint) | Master value | per attempt | per $1 of fee |
|---|---|---|---|---|---|
| $5,000 | $39 | 0.3435 | $394.00 | +$96.34 | 2.47x |
| $10,000 | $72 | 0.3435 | $787.99 | +$198.67 | 2.76x |

Master value is the funded-phase expected payout at zero edge: median $214 and
$429, and 33.9% of funded accounts never pay at all.

At the best point on the surface for this size (30% challenge, 30% funded),
taken from the ten-year loop:

| size | fee | $/yr | per attempt | per $1 of fee |
|---|---|---|---|---|
| $5,000 | $39 | $387 | +$75.00 | 1.92x |
| $10,000 | $72 | $805 | +$155.87 | 2.16x |

## 2. Ten years, 25% challenge / 25% funded

Buy the next challenge when the last one ends, 6,000 paths per row.

| | $5,000 / $39 | $10,000 / $72 |
|---|---|---|
| net per year | $315 | $651 |
| fees per year | $135 | $249 |
| multiple on fees | 2.33x | 2.61x |
| 5th percentile | $514 | $1,257 |
| median | $3,021 | $6,241 |
| 95th percentile | $6,249 | $12,679 |
| share of paths negative | 2.0% | 1.6% |
| challenges bought per year | 3.46 | 3.46 |
| peak cash out of pocket, median | $156 | $288 |
| peak cash out of pocket, 95th | $585 | $1,064 |
| peak cash out of pocket, worst path | $1,499 | $2,716 |
| median peak among the worst 5% of outcomes | $439 | $769 |
| median days from purchase to first payout | 67.5 | 67.5 |

At 30% challenge / 30% funded:

| | $5,000 / $39 | $10,000 / $72 |
|---|---|---|
| net per year | $387 | $805 |
| multiple on fees | 1.92x | 2.16x |
| 5th percentile | $715 | $1,759 |
| median | $3,714 | $7,737 |
| 95th percentile | $7,459 | $15,191 |
| share negative | 1.5% | 1.1% |
| challenges bought per year | 5.16 | 5.16 |
| peak, median / 95th / worst | $195 / $741 / $2,220 | $360 / $1,340 / $4,051 |
| median peak among the worst 5% | $537 | $922 |

## 3. Twenty-four months, 25% challenge / 25% funded

| | $5,000 / $39 | $10,000 / $72 |
|---|---|---|
| net per year | $270 | $561 |
| 5th percentile | -$359 | -$650 |
| median | $402 | $845 |
| 95th percentile | $1,924 | $3,876 |
| share negative | 28.2% | 27.2% |

At 30/30, $5,000: $358/yr, 5th percentile -$468, median $602, 95th $2,405,
24.4% negative.

The two-year window is where the structure looks worst and the ten-year window
is where it looks best. Both are the same process: about one run in four is
underwater at two years, one in fifty at ten.

## 4. Does the fee to size ratio move the optimum

No. Both sizes peak at the same point, and the only thing the ratio changes is
the level, by 8.3%.

Per-fee multiple, two-year grid, rows challenge vol, columns funded vol:

$5,000 at $39

| | 0.10 | 0.16 | 0.20 | 0.25 | 0.30 | 0.35 |
|---|---|---|---|---|---|---|
| 0.10 | 0.19 | 0.60 | 0.76 | 0.81 | 0.78 | 0.57 |
| 0.16 | 0.82 | 1.29 | 1.42 | 1.50 | 1.42 | 1.15 |
| 0.20 | 1.00 | 1.50 | 1.61 | 1.67 | 1.58 | 1.27 |
| 0.25 | 1.08 | 1.52 | 1.68 | 1.76 | 1.70 | 1.45 |
| 0.30 | 0.98 | 1.44 | 1.60 | 1.67 | 1.56 | 1.30 |
| 0.35 | 0.85 | 1.21 | 1.36 | 1.42 | 1.36 | 1.07 |

$10,000 at $72

| | 0.10 | 0.16 | 0.20 | 0.25 | 0.30 | 0.35 |
|---|---|---|---|---|---|---|
| 0.10 | 0.29 | 0.72 | 0.90 | 0.96 | 0.92 | 0.70 |
| 0.16 | 0.96 | 1.48 | 1.61 | 1.70 | 1.62 | 1.33 |
| 0.20 | 1.16 | 1.70 | 1.82 | 1.88 | 1.79 | 1.46 |
| 0.25 | 1.25 | 1.73 | 1.90 | 1.98 | 1.92 | 1.65 |
| 0.30 | 1.14 | 1.64 | 1.81 | 1.89 | 1.77 | 1.48 |
| 0.35 | 0.99 | 1.39 | 1.55 | 1.61 | 1.55 | 1.24 |

Same argmax at 0.25/0.25 in both, and every cell of the second table is the
first cell times 1.083, which is 0.0078/0.0072 exactly.

Dollars per year at $5,000 (two-year horizon):

| | 0.10 | 0.16 | 0.20 | 0.25 | 0.30 | 0.35 |
|---|---|---|---|---|---|---|
| 0.10 | 7 | 25 | 33 | 37 | 36 | 26 |
| 0.16 | 51 | 95 | 111 | 125 | 123 | 103 |
| 0.20 | 75 | 140 | 165 | 185 | 187 | 158 |
| 0.25 | 96 | 181 | 226 | 263 | 276 | 251 |
| 0.30 | 104 | 214 | 275 | 327 | 338 | 306 |
| 0.35 | 106 | 224 | 296 | 359 | 389 | 343 |

The per-year surface keeps rising past the per-fee peak. On the ten-year measure
at $5,000, 6,000 paths:

| challenge / funded | $/yr | multiple | 5th pct | share negative |
|---|---|---|---|---|
| 0.20 / 0.25 | $237 | 2.41x | $79 | 4.2% |
| 0.25 / 0.25 | $315 | 2.33x | $514 | 2.0% |
| 0.30 / 0.25 | $373 | 2.08x | $776 | 1.2% |
| 0.30 / 0.30 | $387 | 1.92x | $715 | 1.5% |
| 0.35 / 0.30 | $334 | 1.66x | $315 | 3.1% |

So the surface has two answers, and they have always had two answers. If the
measure is the multiple on the fee, the optimum is at or below 20% challenge vol.
If the measure is dollars per year, it is 30% challenge and 30% funded, worth
$387 a year against $315 at 25/25. Above 30% it falls: 35/30 is $334 and 40/30 is
$249 on the same paths.

Why the ratio does not move it: the fee is a fixed charge per attempt and the
floor outcome is 8% of size at every vol, so the shape of the surface is set by
P(pass) against attempts per year, both dimensionless. An 8% change in the fee
scales every multiple and leaves the ranking untouched.

## 5. Per dollar of float

Ten years, 25% challenge / 25% funded. Float is the peak of cumulative fees
minus payouts, which is what has to be on hand.

| book | $/yr | float p50 | $/yr per $ of p50 float | float p95 | $/yr per $ of p95 float |
|---|---|---|---|---|---|
| one $5,000 | $315 | $156 | 2.02 | $585 | 0.54 |
| one $10,000 | $651 | $288 | 2.26 | $1,064 | 0.61 |
| two $5,000, shared wallet | $630 | $195 | 3.23 | $663 | 0.95 |
| two $5,000, funded separately | $630 | $355 | 1.77 | $938 | 0.67 |

The two-account row assumes a payout from one account can pay the other's fees,
which is what a single wallet does. Funded as two separate piles of cash it is
the bottom row and it is worse than one $10,000 account.

## Deviations and caveats

- The two-year grid understates the per-year level by 15 to 20% against the
  ten-year loop, because a restart that happens late in the window never gets to
  earn. Levels come from the ten-year loop, shape from the grid.
- The fee row is now the live checkout price. The provisional label is dropped.
- XMAS20 at 20% off would take the multiple to 3.34x at $5,000 and 3.70x at
  $10,000 at 25/25. Not applied anywhere above.
- Minimum lot sizes and leverage are not modelled. At 30 to 35% vol on a $5,000
  account the positions get small enough that a 0.01 lot floor would bind on the
  metals and index legs, and this model does not see that.
