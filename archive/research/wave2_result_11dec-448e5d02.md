# Wave two, direction 2: conditioning on something outside the price series. Result

Register `REGISTER_wave2_conditioning.md`, SHA-256 `830db099102b5d31d2255d17b3c8e02c0c3bd3ea95a8032a8e052c1187772777`,
frozen 07:19 EET before any return in this wave was computed. In-sample table `wave2_insample.csv`,
SHA-256 `a2b196dcdac9e654786fb91e76c3e51f1a005442162adc9e575cef2848b7b1d6`. 24 cells. Bar 4.5.
Trial count 7,287 to 7,311.

## Headline

**Zero qualifiers. The best cell in the wave reaches Welch 0.92 against a bar of 4.5.**

| var | h | side | n | net | excess | Welch | holdout excess | holdout Welch |
|---|---|---|---|---|---|---|---|---|
| V1 VIX level | 5 | on | 559 | +20.73 | +20.80 | **0.92** | +0.01 | 0.00 |
| V1 VIX level | 21 | on | 163 | +83.33 | +35.34 | 0.46 | -3.83 | -0.05 |
| V2 curve | 5 | on | 970 | +1.93 | +2.08 | 0.13 | -2.66 | -0.14 |
| V2 curve | 5 | off | 109 | -34.38 | -34.23 | -0.68 | +8.33 | 0.28 |
| V3 credit spread | 5 | off | 610 | +5.47 | +5.25 | 0.32 | -4.97 | -0.27 |
| V4 variance premium | 5 | on | 1,069 | -0.26 | -0.20 | -0.01 | 0.00 | 0.00 |
| V5 10y change | 5 | off | 682 | +5.46 | +5.62 | 0.29 | +10.86 | 0.55 |
| V6 oil change | 5 | off | 509 | +13.74 | +12.27 | 0.54 | +9.43 | 0.43 |

No cell is above 1.0 in sample. Nothing needed the holdout test, so the holdout was read for the
record on all 24 and nothing turned on it.

## The one thing worth reading in the table

Four of the six variables show their mechanism's direction at the 5-session hold, and show it with the
sign the mechanism predicts:

- **VIX high** beats VIX low by 32bp a trade (+20.73 against -11.06), which is what a risk premium
  should look like.
- **Inverted curve** underperforms the positive curve by 36bp (-34.38 against +1.93), which is what a
  restrictive-policy signal should look like, on 109 trades.
- **Rising 10-year yield** underperforms falling by 10bp (-4.66 against +5.46).
- **Rising oil** underperforms falling by 16bp (-2.05 against +13.74).

Every one of those is inside one standard error of zero. The pattern is what a real but small set of
effects would look like through this much noise, and it is worth exactly as much as that sentence
says: nothing that can be traded, and a hint about where to look with better data.

## The V4 defect, stated plainly

V4 was defined as VIX minus 21-session realised volatility, positive versus negative. **VIX is quoted
in volatility points and the index's realised volatility is almost always below it**, so the state was
true on 8,031 of 8,051 sessions and the "off" side produced four trades. The variable had no
discriminating power by construction, and it failed for that reason rather than because the variance
risk premium does not predict anything.

The fix is to rank the premium against its own history rather than test its sign. That is a different
definition and the register forbids changing it after the fact, so it is recorded as a defect for the
next wave rather than quietly re-run.

## The F2 row, in the wording requested

`R-F2c | F2 long mean reversion, 18 cells (n 5/10/20 x k 1/1.5/2 x h 1/2), declared cluster |
NDX daily 1994-2025, holdout 2015-05-01 to 2025-12-31 | 16 of 18 positive on the holdout, 2 never
traded | median holdout excess +17.74bp against +27.58bp in sample, 64% of the size carried forward |
median holdout Welch 1.18, best single cell 1.97 | verdict: real but unresolvable. The sign and 64% of
the size persist out of sample and the significance does not. This is not a rejection as absent; it is
an effect too small to resolve on this tape and it becomes testable on a longer or cleaner one.`

## The holdout is now spent, and that is a fact about this wave

The window 2015-05-01 to 2025-12-31 has now been read 43 times: once for wave one's single qualifier,
18 times for the declared F2 cluster, and 24 times here. **A pass from this point is worth less than a
pass would have been this morning**, and any future result from this tape has to carry that sentence
with it. The correct repair is a fresh tape, not a fresh split of this one.

## Data defects

- Every cell is long-only on a price index, so every net figure is conservative by about 1.8% a year
  of omitted dividends.
- V6 (WTI) joins the index calendar on 7,360 sessions rather than 8,056, because the oil series has
  gaps; its sample is shorter than the others and its cells are not directly comparable in n.
- V1 and V3 lose their first 252 sessions to warm-up.

---
Files: `wave2_insample.csv` (all 24 rows), `wave2.py`, `REGISTER_wave2_conditioning.md` + `.sha256`.
