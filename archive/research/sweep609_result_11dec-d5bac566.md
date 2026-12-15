# Exhaustive sweep, 609 cells, frozen holdout: result

Register `REGISTER_sweep_609.md`, SHA-256 `b102442692ba050d54860cc13003650ea93491013e405e23aabd4ed4c57d026e`,
frozen 07:16 EET before any return in the sweep was computed. In-sample table
`sweep609_insample.csv`, SHA-256 `27b7616a9f34cb89eb4c0fdec2a32387ccee7e48bf584d6379560c33409bd099`,
written and hashed before the holdout was opened. Trial count 6,678 to 7,287.

## Headline

**One cell cleared the 4.0 in-sample bar. It died on the holdout. Zero survivors.**

| | in sample | holdout |
|---|---|---|
| Cell | `F6_n21|1|rev` | same |
| Window | 1994-01-03 to 2015-04-30 | 2015-05-01 to 2025-12-31 |
| Trades | 5,348 | 2,684 |
| Net per trade | -26.10bp | -8.09bp |
| Control | -30.01bp | -8.11bp |
| Excess | +3.92bp | +0.02bp |
| Welch t on the excess | **4.38** | **0.05** |

## What that cell actually is, because it matters

It is the **reversed** NDX/NASDAQ-Composite relative-strength spread held for a single session,
market-neutral. It loses 26bp per trade and its control loses 30bp per trade. The excess of +3.9bp
does not mean it makes money; it means that among ways to lose money on a one-day spread paying four
fills of spread, this one loses slightly less than random. At 1.00 point a fill on both legs, the
spread pair costs 29.7bp a round trip on average across the sample, and the one-day return of the
ratio has nothing like that to give.

This is the wall again, wearing a hat. A grid of 609 cells will always contain something that clears
a bar against a control that is itself catastrophic. The holdout test is what caught it: the excess
collapsed from 3.9bp to 0.02bp the moment the window changed.

## The rest of the grid

- **609 cells, 0 empty.** All of them traded.
- **0 cells** reached t_net >= 4.0. The best plain net t anywhere in the grid is 2.77.
- 152 cells have a positive net mean. 311 have a positive excess.
- Best excess t by family: F1 trend 1.35, F2 mean reversion 3.48, F3 volatility state 0.91,
  F4a compression 0.74, F4b breakout 1.04, F5 seasonality 1.36, F6 relative strength 4.38 (the
  artifact above).
- The closest thing to a real candidate is **F2 long mean reversion**: buying when the close is more
  than 1.5 standard deviations below its 10-day mean and holding one session gives +21.11bp net at
  t_net 1.97 and an excess of +33.36bp at Welch 3.03 on 526 trades. It is **one point short of the
  bar**, and the bar does not move for a near miss. Three neighbouring F2 long cells land between
  2.4 and 3.0 on the excess, which is what a family looks like when it is picking up something real
  but too weak to clear a 609-cell threshold.

## Data defects, per side as required

- The tape is a **price index**, so it understates the long side by about 1.8% a year in dividends.
  Every long-only cell is therefore **conservative**: its true return is higher than shown. Every
  short-only cell is **optimistic**: its true return is lower than shown. The F2 result above is a
  long-only result and is the conservative direction.
- Compression and breakout (F4) use close-to-close ranges, not true daily ranges. This is a weaker
  construction than the high-low version and it is why F4 sits near the bottom of the family list.
- FRED republishes the official close; the 1994-1999 portion was not independently reconciled.
- No intraday cells were run. The wall is measured and that region is dead for arithmetic reasons.

## What the sweep can and cannot support

**Can support:** across six families, seven holding periods and three side modes, on 21 years of
in-sample data and 11 years held back, nothing in this index tape clears a threshold adjusted for the
number of cells tested. The beta explanation survives; the edge does not appear.

**Cannot:** it does not prove there is no edge in the index. A 4.0 bar on 609 cells has almost no
power against a genuine 3bp-per-trade effect; the F2 family is the place to look next and it would
need either a longer tape or a cleaner instrument, not a lower bar.

**Holdout:** this one is real. The split was frozen before the run, the in-sample table was hashed
before the holdout was opened, and the single qualifier's holdout number is reported as it came.

---
Files: `sweep609_insample.csv` (all 609 rows), `sweep609_holdout.csv`, `sweep609.py`,
`REGISTER_sweep_609.md` + `.sha256`.
