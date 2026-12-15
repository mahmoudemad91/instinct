# RESULT - F3 range compression, its own wave

Register `f3/REGISTER_f3_compression.md` sha256 `85ac272a155101e28ad1667791faad7aa922aaaae3566fa76a7ed7843ad65fcf`, amended at 07:42 with the floor of 50 and the five conditions, and hashed before any return in this wave was computed.
In-sample table `f3/f3_insample.csv` sha256 `f26fb2c046f29a0f25a0723e07837085dbef5dcc9611353d3366d85426bdd891`, 36 cells, closed and printed before any holdout was considered.

## 1. What ran

Cut from the fifth percentile of the SPX search-segment ratio distribution, stated as numbers before the run: 0.6654 at n=21 and 0.7500 at n=63, applied unchanged to Nasdaq. Queued entry, so the condition is used at the rate it occurs without overlapping windows. 36 cells, all counted as trials; 8,274 trials in total; bar 4.53 under the round-up rule.

Fraction of search sessions the condition keeps, printed per cell: 4.82% on SPX at both settings, 6.19% on Nasdaq at n=21 and 8.18% at n=63. The Nasdaq rate is higher because the cut came from the SPX distribution, as registered.

## 2. Every cell the floor admits, named with its window count and its calendar span

The floor was set at 50 windows in this wave, after the distribution was measured and before the run, because the 200-window floor came from the walls table's truncated-tape convention and never applied to a return test. 9 of the 36 cells reach it.

| venue | n | hold | side | windows | years | long share | net | t net | control net | excess | t excess |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SPX | 21 | 5 | long | 63 | 12 | 1.00 | 12.78 | 0.51 | -4.60 | 17.38 | 0.67 |
| SPX | 21 | 5 | both | 73 | 12 | 0.80 | -37.46 | -1.48 | -28.72 | -8.74 | -0.34 |
| SPX | 63 | 5 | long | 59 | 7 | 1.00 | 22.16 | 0.77 | -4.60 | 26.76 | 0.90 |
| SPX | 63 | 5 | both | 69 | 9 | 0.84 | 43.65 | 1.57 | -28.72 | 72.37 | 2.57 |
| NDX | 21 | 5 | long | 62 | 8 | 1.00 | 46.47 | 0.91 | -9.47 | 55.94 | 1.08 |
| NDX | 21 | 5 | both | 97 | 9 | 0.59 | 32.05 | 0.75 | -39.59 | 71.64 | 1.66 |
| NDX | 63 | 5 | long | 74 | 6 | 1.00 | -8.53 | -0.20 | -9.47 | 0.93 | 0.02 |
| NDX | 63 | 5 | short | 50 | 5 | 0.00 | -114.95 | -1.30 | -69.71 | -45.25 | -0.51 |
| NDX | 63 | 5 | both | 114 | 6 | 0.60 | -39.51 | -0.86 | -39.59 | 0.08 | 0.00 |

## 3. Qualification

Zero qualifiers. The best admitted cell is SPX n=63 h=5 both at 2.57 excess t on 69 windows over 9 distinct calendar years. Next is NDX n=21 h=5 both at 1.66 on 97 windows over 9 years, then NDX n=21 h=5 long at 1.08 on 62 windows over 8 years. Nothing is within half the bar.

The h=5 cells are the only ones that could have qualified. Correction, 07:43: my first report said all four both-side h=5 cells were positive on excess and listed +72.37, +17.38, +71.64 and +0.08bp. That was wrong. +17.38 is the SPX n=21 h=5 long cell; the both cell at that setting is -8.74bp. The correct picture is three of four positive, at +72.37, +71.64 and +0.08bp, with one at -8.74.

## 3a. The control was not side-matched, and the shape does not survive it

The control pools long and short equally for a both-side cell, while the cells run 59% to 84% long in an index that rose many-fold. So the mix difference was inside the excess. Re-run as a measurement against a control matched to each cell's own long/short mix (f3/side_matched_control.csv, sha256 0c6a5b14b7a85439f1bc52b34301ffb190b7f36e52954cd607f8cf62a17220ce):

| cell | windows | years | long share | net | excess, 50/50 control | excess, mix-matched | t mix-matched |
|---|---|---|---|---|---|---|---|
| SPX n=21 h=5 both | 73 | 12 | 0.80 | -37.46 | -8.74 (t -0.34) | -22.95 | -0.90 |
| SPX n=63 h=5 both | 69 | 9 | 0.84 | +43.65 | +72.37 (t 2.57) | +55.94 | +1.99 |
| NDX n=21 h=5 both | 97 | 9 | 0.59 | +32.05 | +71.64 (t 1.66) | +66.36 | +1.55 |
| NDX n=63 h=5 both | 114 | 6 | 0.61 | -39.51 | +0.08 (t 0.00) | -6.26 | -0.14 |

Two positive and two negative under a side-matched control, best t 1.99. The 3-of-4 pattern was partly the mix and partly my mis-listing. There is no consistent shape here. The bar is 4.53 and the best measurement is 1.99.

## 4. The holdout stays shut

Nothing cleared, so neither holdout was opened. The SPX holdout remains the only virgin daily history in the programme and is unread.

## 5. What this sample cannot support

- Calendar span. The admitted cells cover 6 to 12 distinct entry years, not 69 to 114 independent years. One cell is a handful of episodes of a rare condition, and 12 years of a single market is one regime sample.
- The h=63 cells. Eight to eleven windows over five to nine years. Printed, not qualifiers, and not evidence either way.
- The short side. Long share is 0.73 to 1.00 on SPX and 0.59 to 1.00 on Nasdaq, so the condition is long-biased in a market that rose many-fold; the control handles the beta, but a short cell here is a thin sample of a rare event inside an uptrend.
- Cost. One spread per venue at 1.00 index point, per the register. The walls in wave six say a 5-session hold only clears at half a point, so every h=5 cell here is inside or at the edge of the cost wall at the spread used.

## 6. Full table, all 36 cells

| venue | n | hold | side | windows | years | keep | long share | gross | carry | cost | net | t net | control | excess | t excess | floor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPX | 21 | 5 | long | 63 | 12 | 0.0482 | 1.00 | 26.31 | 5.52 | 19.06 | 12.78 | 0.51 | -4.60 | 17.38 | 0.67 | above |
| SPX | 21 | 5 | short | 20 | 6 | 0.0482 | 0.00 | -78.18 | -8.73 | 18.55 | -105.46 | -1.48 | -52.84 | -52.61 | -0.73 | below |
| SPX | 21 | 5 | both | 73 | 12 | 0.0482 | 0.80 | -22.00 | 3.47 | 18.93 | -37.46 | -1.48 | -28.72 | -8.74 | -0.34 | above |
| SPX | 21 | 21 | long | 23 | 10 | 0.0482 | 1.00 | 176.57 | 26.63 | 21.39 | 181.80 | 2.49 | 73.64 | 108.16 | 1.40 | below |
| SPX | 21 | 21 | short | 12 | 6 | 0.0482 | 0.00 | -218.36 | -39.05 | 18.08 | -275.49 | -2.19 | -131.30 | -144.19 | -1.12 | below |
| SPX | 21 | 21 | both | 23 | 10 | 0.0482 | 0.83 | -35.59 | 16.82 | 21.49 | -40.26 | -0.46 | -28.83 | -11.42 | -0.13 | below |
| SPX | 21 | 63 | long | 15 | 9 | 0.0482 | 1.00 | 225.82 | 66.41 | 23.23 | 268.99 | 1.98 | 272.57 | -3.58 | -0.02 | below |
| SPX | 21 | 63 | short | 8 | 5 | 0.0482 | 0.00 | -301.07 | -90.33 | 17.81 | -409.21 | -1.39 | -331.01 | -78.20 | -0.26 | below |
| SPX | 21 | 63 | both | 15 | 9 | 0.0482 | 0.93 | 127.57 | 59.87 | 23.25 | 164.19 | 1.06 | -29.22 | 193.41 | 1.17 | below |
| SPX | 63 | 5 | long | 59 | 7 | 0.0482 | 1.00 | 34.63 | 5.35 | 17.82 | 22.16 | 0.77 | -4.60 | 26.76 | 0.90 | above |
| SPX | 63 | 5 | short | 16 | 6 | 0.0482 | 0.00 | 76.65 | -6.70 | 16.43 | 53.52 | 0.88 | -52.84 | 106.36 | 1.74 | below |
| SPX | 63 | 5 | both | 69 | 9 | 0.0482 | 0.84 | 57.82 | 3.50 | 17.67 | 43.65 | 1.57 | -28.72 | 72.37 | 2.57 | above |
| SPX | 63 | 21 | long | 17 | 6 | 0.0482 | 1.00 | 81.36 | 17.73 | 17.62 | 81.46 | 0.82 | 73.64 | 7.83 | 0.08 | below |
| SPX | 63 | 21 | short | 8 | 6 | 0.0482 | 0.00 | -168.81 | -42.10 | 17.21 | -228.13 | -0.93 | -131.30 | -96.82 | -0.39 | below |
| SPX | 63 | 21 | both | 21 | 8 | 0.0482 | 0.81 | 53.82 | -1.56 | 17.49 | 34.77 | 0.37 | -28.83 | 63.60 | 0.66 | below |
| SPX | 63 | 63 | long | 8 | 5 | 0.0482 | 1.00 | 286.99 | 48.77 | 17.80 | 317.96 | 1.30 | 272.57 | 45.38 | 0.18 | below |
| SPX | 63 | 63 | short | 7 | 6 | 0.0482 | 0.00 | -149.67 | -109.33 | 17.56 | -276.57 | -0.77 | -331.01 | 54.44 | 0.15 | below |
| SPX | 63 | 63 | both | 11 | 7 | 0.0482 | 0.73 | 238.36 | -29.25 | 17.45 | 191.65 | 0.88 | -29.22 | 220.87 | 0.98 | below |
| NDX | 21 | 5 | long | 62 | 8 | 0.0619 | 1.00 | 72.85 | 0.00 | 26.37 | 46.47 | 0.91 | -9.47 | 55.94 | 1.08 | above |
| NDX | 21 | 5 | short | 48 | 6 | 0.0619 | 0.00 | 11.53 | 0.00 | 26.89 | -15.36 | -0.20 | -69.71 | 54.34 | 0.69 | below |
| NDX | 21 | 5 | both | 97 | 9 | 0.0619 | 0.59 | 59.46 | 0.00 | 27.40 | 32.05 | 0.75 | -39.59 | 71.64 | 1.66 | above |
| NDX | 21 | 21 | long | 22 | 7 | 0.0619 | 1.00 | 81.14 | 0.00 | 26.26 | 54.88 | 0.29 | 86.22 | -31.34 | -0.16 | below |
| NDX | 21 | 21 | short | 19 | 6 | 0.0619 | 0.00 | 117.37 | 0.00 | 31.96 | 85.42 | 0.34 | -165.66 | 251.08 | 0.97 | below |
| NDX | 21 | 21 | both | 32 | 8 | 0.0619 | 0.50 | 245.95 | 0.00 | 30.28 | 215.67 | 1.36 | -39.72 | 255.39 | 1.58 | below |
| NDX | 21 | 63 | long | 12 | 6 | 0.0619 | 1.00 | 345.20 | 0.00 | 37.81 | 307.39 | 1.00 | 357.34 | -49.95 | -0.15 | below |
| NDX | 21 | 63 | short | 12 | 6 | 0.0619 | 0.00 | -237.96 | 0.00 | 35.28 | -273.24 | -0.53 | -438.09 | 164.85 | 0.31 | below |
| NDX | 21 | 63 | both | 16 | 8 | 0.0619 | 0.62 | 386.15 | 0.00 | 35.22 | 350.93 | 1.05 | -40.38 | 391.31 | 1.12 | below |
| NDX | 63 | 5 | long | 74 | 6 | 0.0818 | 1.00 | 21.14 | 0.00 | 29.67 | -8.53 | -0.20 | -9.47 | 0.93 | 0.02 | above |
| NDX | 63 | 5 | short | 50 | 5 | 0.0818 | 0.00 | -73.35 | 0.00 | 41.60 | -114.95 | -1.30 | -69.71 | -45.25 | -0.51 | above |
| NDX | 63 | 5 | both | 114 | 6 | 0.0818 | 0.60 | -6.56 | 0.00 | 32.95 | -39.51 | -0.86 | -39.59 | 0.08 | 0.00 | above |
| NDX | 63 | 21 | long | 22 | 6 | 0.0818 | 1.00 | 115.26 | 0.00 | 30.63 | 84.63 | 0.61 | 86.22 | -1.60 | -0.01 | below |
| NDX | 63 | 21 | short | 16 | 5 | 0.0818 | 0.00 | -337.29 | 0.00 | 38.88 | -376.17 | -1.07 | -165.66 | -210.50 | -0.60 | below |
| NDX | 63 | 21 | both | 29 | 6 | 0.0818 | 0.62 | 28.66 | 0.00 | 33.58 | -4.92 | -0.03 | -39.72 | 34.80 | 0.18 | below |
| NDX | 63 | 63 | long | 10 | 6 | 0.0818 | 1.00 | 211.05 | 0.00 | 42.76 | 168.29 | 0.36 | 357.34 | -189.05 | -0.39 | below |
| NDX | 63 | 63 | short | 8 | 5 | 0.0818 | 0.00 | -776.75 | 0.00 | 39.42 | -816.16 | -1.25 | -438.09 | -378.07 | -0.56 | below |
| NDX | 63 | 63 | both | 11 | 6 | 0.0818 | 0.64 | -396.61 | 0.00 | 40.40 | -437.01 | -0.84 | -40.38 | -396.63 | -0.75 | below |

## 7. Files

- `f3/REGISTER_f3_compression.md` 8fbf717e2b2fa3a0c515ee2865007d96afc386ffd7025e2fd8c4bdd3fe535a14
- `f3/f3_insample.csv` f26fb2c046f29a0f25a0723e07837085dbef5dcc9611353d3366d85426bdd891
- `f3/run_f3.py`, the run as executed
