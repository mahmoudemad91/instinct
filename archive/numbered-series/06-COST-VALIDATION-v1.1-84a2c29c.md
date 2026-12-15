# Cost validation

Version 1.1, 13 December 2026. Companion to `04-AUDIT-FINDINGS-v1.3.md` (version 1.3). Supersedes version 1.0. Four defects fixed after a second reader: the gold effect table applied a flat 2.5 bp where the charge difference is 0.54 bp and so overstated the hit about threefold; cross-references were still partly on the original numbering; the relative value cross was still described as the surviving family with 8.82 bp of headroom, which is superseded; and the gold-cell conclusion was attributed to the wrong cause. Overwrites nothing; `02-COSTS.md` stands as written, with the corrections recorded here and in the withdrawn-claims register in `04-AUDIT-FINDINGS-v1.3.md` section 8.

## 0. How to read the status labels

Every cost figure in this document carries one of three labels, and they are not interchangeable.

| label | meaning | what would change it |
|---|---|---|
| **MEASURED** | read off the firm's platform or an invoice, with the sampling window stated | nothing; it is a reading |
| **MODELLED** | computed from an assumption about a mechanism, with the mechanism stated | a measurement of that mechanism |
| **ASSUMPTION** | a number with no measurement behind it at all | a measurement |

`02-COSTS.md` is to be credited for getting this distinction right in principle: "Nothing in this record was allowed to substitute a modelled cost for a measured one where a measurement existed." The problem is that three of the largest cost items had no measurement, and one of them, financing, was omitted from the charge entirely rather than being labelled as an assumption.

Nothing below is described as measured unless it was read off the platform.

---

## 1. Every cost item at a glance

| item | value used | status | source | finding |
|---|---|---|---|---|
| Commission, FX and metals, $5 per lot round turn | 0.394 to 0.758 bp depending on pair | ASSUMPTION (figure) / computed (conversion) | coordinating agent, not confirmed against an invoice | F18: applied as a flat 0.502 bp, which is wrong per pair |
| Commission, indices and energies | zero | ASSUMPTION | coordinating agent, 13 Dec | F20: requires no correction to the Nasdaq cell |
| Commission at $7 per lot | 0.703 bp flat | ASSUMPTION | coordinating agent, unconfirmed | retained as a sensitivity only |
| FX spread, 8 pairs | 0.0923 to 0.6237 bp | **MEASURED** | ledger row T1184, firm's platform, 7-11 Dec 2026 | best evidence in the programme |
| Gold spread | 0.70 bp | **MEASURED** | terminal, 0.55 London session, 0.72 weekly average | used as the base |
| Gold, firm's stated $0.2883 an ounce | 0.77 bp today, 1.34 bp over 2021-2025 | ASSUMPTION (charge) / computed (conversion) | firm's published schedule | F17: record's 1.44-1.60 bp used a stale price |
| NSXUSD spread | 1.1 bp | ASSUMPTION, declared conservative | live reading 0.38, weekly average 1.15 | F19: recorded cost implies 1.92 bp, not 1.1 |
| Crude spread, WTI and Brent | 5.8 to 6.3 bp | **MEASURED** | ledger row T1159 | stands |
| Era multiplier | 3.0 / 2.0 / 1.4 / 1.15 | MODELLED | not derived from broker data | F21: right direction, wrong instrument for gold |
| Slippage | zero everywhere | **not charged** | disclosed in `02-COSTS.md` s1 | F16: reclassifies five families |
| Overnight financing | zero everywhere | **not charged** | disclosed in `02-COSTS.md` s8 | section 6: 18-71 percent of the relative value edge |
| Swap rates | none measured | **no data** | none | section 8: exactly what to measure |

---

## 2. Commission

### 2.1 The figure

Five dollars per lot round turn on FX and metals, stated by the coordinating agent and not confirmed against an invoice. Retained as the primary assumption, as instructed. It is an ASSUMPTION, not a measurement.

### 2.2 The conversion to basis points is pair-specific, and the record applies one flat rate

`02-COSTS.md`: "commission, $5 per lot round turn | 0.502 basis points on a six-decimal pair". A lot is 100,000 units of the base currency, so the notional in dollars depends on the pair, and a fixed dollar fee is a different number of basis points on each:

```
commission_bp = 5 / (100,000 x base_currency_in_USD) x 10,000
```

| pair | base currency | notional at the stated rate | $5 in bp | $7 in bp |
|---|---|---|---|---|
| GBPUSD | GBP at 1.27 | $127,000 | 0.394 | 0.551 |
| GBPJPY | GBP at 1.27 | $127,000 | 0.394 | 0.551 |
| EURUSD | EUR at 1.10 | $110,000 | 0.455 | 0.636 |
| EURJPY | EUR at 1.10 | $110,000 | 0.455 | 0.636 |
| USDJPY | USD | $100,000 | 0.500 | 0.700 |
| USDCAD | USD | $100,000 | 0.500 | 0.700 |
| USDCHF | USD | $100,000 | 0.500 | 0.700 |
| AUDUSD | AUD at 0.66 | $66,000 | 0.758 | 1.061 |

Reproduction: `5/110000*10000 = 0.4545`; `5/66000*10000 = 0.7576`.

The flat 0.502 overstates the GBP pairs by 28 percent and understates AUDUSD by 34 percent. On a two-leg spread the bias is between 0.217 bp (both legs GBP) and 0.511 bp (both legs AUD) in the wrong direction, so it is not a rounding matter for the relative value cross, which uses all eight pairs. Direction: the cross is very slightly understated on the GBP legs and overstated on the AUD legs; net effect on the pooled mean is small and it changes no verdict.

Rates used are illustrative mid-2020s levels; the per-pair figures move with the exchange rate, since a fixed dollar fee is a smaller basis-point charge as the base currency strengthens. That is a second reason a flat rate is the wrong instrument.

### 2.3 Indices and energies carry no commission

Confirmed by the account-rules workstream. This requires **no correction to the Nasdaq cell**, contrary to the coordinating agent's reading on 13 December, because `02-COSTS.md` already describes the 1.1 bp as "declared, and deliberately conservative" against a 0.38 live reading, that is, as a spread estimate rather than spread plus commission. The 1.1 bp stands. The real problem with that cell is in section 5.2.

---

## 3. Spread

### 3.1 FX, MEASURED

Sampled on the firm's own platform between 7 and 11 December 2026, median spreads in basis points of price, ledger row T1184:

The record's own table in `02-COSTS.md` section 3 reproduces exactly, which is worth recording as a positive check: applied cost = spread x 1.15 + 0.502 for the 2021-2025 era.

| pair | median spread, bp | record's applied, $5 | reproduced: spread x 1.15 + 0.502 |
|---|---|---|---|
| EURUSD | 0.0923 | 0.608 | 0.608 |
| USDJPY | 0.1241 | 0.645 | 0.645 |
| USDCAD | 0.1394 | 0.662 | 0.662 |
| AUDUSD | 0.1533 | 0.678 | 0.678 |
| GBPUSD | 0.1535 | 0.679 | 0.679 |
| USDCHF | 0.2338 | 0.771 | 0.771 |
| EURJPY | 0.4015 | 0.964 | 0.964 |
| GBPJPY | 0.6237 | 1.219 | 1.219 |

So the arithmetic of that table is sound. Two things in it are not: the 1.15 era multiple is a MODELLED number applied to every pair (section 3.4), and the flat 0.502 commission is an ASSUMPTION applied where the pair-specific figure belongs. Recomputed with the pair-specific commission from section 2.2 and no era multiple, the spread-plus-commission cost is:

| pair | all-in at $5, no era multiple, bp | all-in at $7, no era multiple, bp |
|---|---|---|
| EURUSD | 0.547 | 0.637 |
| USDJPY | 0.624 | 0.724 |
| USDCAD | 0.639 | 0.739 |
| AUDUSD | 0.911 | 1.214 |
| GBPUSD | 0.548 | 0.705 |
| USDCHF | 0.734 | 0.934 |
| EURJPY | 0.857 | 1.038 |
| GBPJPY | 1.018 | 1.175 |

Either basis is defensible for the recent era. The measured spreads are the strongest evidence in the programme and should remain the primary basis. `02-COSTS.md` is right that the earlier audit's 1.143 bp retail estimate on GBPUSD was the outlier.

### 3.2 Gold, MEASURED base, ASSUMPTION charge

Measured base spread 0.70 bp: 0.55 bp in the London session and 0.72 bp on the weekly average. MEASURED.

The firm's published charge of $0.2883 an ounce is an ASSUMPTION as to what it represents (a spread-equivalent charge rather than a commission to be added on top of the spread). The record's conversion of it is wrong, and this is the correction:

```
1.44 bp implies 0.2883 / 0.000144 = $2,002 gold
1.60 bp implies 0.2883 / 0.000160 = $1,802 gold
```

so the record's range was computed against gold at roughly $1,800 to $2,000. Because the charge is a fixed number of dollars per ounce, its basis-point cost falls as gold rises:

| gold $/oz | $0.2883 in bp | record applied | difference |
|---|---|---|---|
| 1,200 (2010 average) | 2.40 | 2.10 | +0.30 |
| 1,500 | 1.92 | 1.40 | +0.52 |
| 1,400 (2016-2020 average) | 2.06 | 0.98 | +1.08 |
| 2,150 (2021-2025 average) | 1.34 | 0.81 | +0.54 |
| 3,725 (today) | 0.77 | 0.81 | -0.03 |

Reproduction: `0.2883/2150*10000 = 1.341`.

The record's era multiple scales the *spread* by 3.0, 2.0, 1.4, 1.15. A fixed dollar-per-ounce charge scales *inversely* with price. Those are not the same function, so the era multiple is the wrong instrument for this charge entirely: it should be recomputed at each date's gold price.

Effect on the three gold cells. The delta is `(applied charge - price-corrected charge) x cost_R / applied_bp`, and the charge difference is **0.54 bp** (0.805 applied against 1.34 price-corrected over 2021-2025), not the 2.5 bp version 1.0 applied. Version 1.0's table therefore overstated the hit by about threefold and is replaced:

| cell | net as published | cost R | charge difference | effect in R | net after the corrected charge | after 2.5 bp slippage | verdict |
|---|---|---|---|---|---|---|---|
| XAUUSD Asian range A2 | +0.0795 | 0.0266 | 0.54 bp | -0.0178 | +0.0617 | -0.0209 | dies on slippage, not on the charge |
| XAUUSD New York range A3 | +0.0334 | 0.0271 | 0.54 bp | -0.0182 | +0.0152 | -0.0672 | dies on slippage |
| XAUUSD prior-session B1 | +0.0384 | 0.0110 | 0.54 bp | -0.0074 | +0.0310 | -0.0032 | marginally negative |

Reproduction: `effect_R = 0.54 x cost_R / 0.805`, so `0.54 x 0.0266 / 0.805 = 0.0178` for the Asian cell. Slippage charge `= 2.5 x cost_R / 0.805`, so `2.5 x 0.0110 / 0.805 = 0.0342` for B1, and `0.0310 - 0.0342 = -0.0032`.

Three corrections follow, and version 1.0 got all three wrong.

**The corrected charge does not kill any gold cell on its own.** It takes about a fifth to a third of each cell's edge. Version 1.0 implied it finished them.

**The cells that die do so on slippage**, and section 4 is where that happens. Attributing their death to the gold charge was the wrong cause.

**B1 ends marginally negative, not at +0.0042R.** `04-AUDIT-FINDINGS-v1.3.md` F16 prints +0.0042R because it applied slippage to the published net without first applying the corrected gold charge. On both corrections B1 is between about -0.0005 and -0.0032 depending on whether the charge difference is taken at 1.30 or 1.34 bp. It does not survive either way, and the spread between those two figures is smaller than the uncertainty in the slippage assumption itself.

The 0.1 bp per night of overnight financing on gold in `02-COSTS.md` is an ASSUMPTION with no measurement behind it, and it is also not charged in any result. See section 6.

### 3.3 Index and crude

| instrument | cost used | status |
|---|---|---|
| NSXUSD | 1.1 bp | ASSUMPTION, declared conservative against a 0.38 live reading and a 1.15 weekly average |
| SPXUSD | about 0.83 bp | ASSUMPTION, quoted unconfirmed |
| US30 | 0.28 bp | ASSUMPTION, quoted |
| JPXJPY | 2.2 bp | ASSUMPTION; cell removed at the user's instruction |
| index families generally | 2.00 bp | ASSUMPTION |
| crude, WTI and Brent | 5.8 to 6.3 bp | **MEASURED** |

The crude figure is measured and is the reason those families died: 5.8 to 6.3 bp against risk distances of 75 to 107 bp is a measured ratio, not a modelled one. That death is sound.

---

## 4. Slippage

### 4.1 Status: MODELLED, and charged nowhere in the record

`02-COSTS.md` discloses that no figure includes slippage. That disclosure is correct and the omission is material.

### 4.2 The method

Cost in R is the all-in cost in basis points divided by the trade's risk distance in basis points, so one extra basis point of cost costs `cost_R / all_in_bp` in R:

```
extra_R = slippage_bp x cost_R / all_in_bp
```

That quantity is the reciprocal of the average risk distance, weighted by trade, so it is governed by the harmonic mean rather than the median. This is why the headroom figures below are smaller than dividing net R by the median risk distance would suggest.

### 4.3 Assumptions, by entry style

| entry style | families | assumption, bp round turn | why |
|---|---|---|---|
| stop entry with a trailing stop exit | FX London range A1, FX Asian range A2, NSXUSD NY range, all XAUUSD range cells | 1.0 FX and index, 2.5 gold | a stop order fills at the market once triggered, so the entry pays the spread plus adverse movement; the trailing exit pays it again. FX majors at 0.09 to 0.15 bp spread with 1.0 bp of total slippage is a conservative allowance, not a generous one. Gold at 0.7 bp spread with 2.5 bp total is about $0.93 an ounce at $3,725 |
| next-open market entry, one leg | month-end, options expiry week | 1.5 | market order at the open across 14 instruments including index CFDs, whose open is the widest spread of the day |
| next-open market entry, two legs | relative value 4-pair and 28-pair | 2.0 | two legs, each about 1.0 bp |

All MODELLED. No slippage was measured anywhere.

### 4.4 Result

| family | slippage bp | extra R | net before | net after | edge/cost before | after |
|---|---|---|---|---|---|---|
| FX London range A1 | 1.0 | 0.0637 | +0.0237 | **-0.0400** | 0.55 | -0.93 |
| FX Asian range A2 | 1.0 | 0.0439 | +0.0172 | **-0.0267** | 0.56 | -0.87 |
| XAUUSD Asian range A2 | 2.5 | 0.0826 | +0.0795 | **-0.0031** | 2.99 | -0.12 |
| XAUUSD New York range A3 | 2.5 | 0.0842 | +0.0334 | **-0.0508** | 1.23 | -1.87 |
| Month-end | 1.5 | 0.0173 | +0.0158 | **-0.0014** | 0.69 | -0.06 |
| XAUUSD prior-session B1 | 2.5 | 0.0342 | +0.0384 | +0.0042 | 3.49 | 0.39 |
| Options expiry week | 1.5 | 0.0165 | +0.0213 | +0.0048 | 0.97 | 0.22 |
| NSXUSD New York range A3 | 1.0 | 0.0473 | +0.2140 | +0.1667 | 4.12 | 3.21 |
| Relative value, 4-pair | 2.0 | 0.0328 | +0.2438 | +0.2110 | 11.45 | 9.91 |
| Relative value, 28-pair | 2.0 | 0.0385 | +0.1697 | +0.1312 | 6.79 | 5.25 |

Five of the ten families that carry full numbers go negative. Four of those five are classified in `03-TESTED.md` as having a real edge.

### 4.5 How much slippage each family could absorb

| family | total headroom, bp | charged | verdict |
|---|---|---|---|
| FX London range A1 | 0.37 | 1.0 | dies |
| FX Asian range A2 | 0.39 | 1.0 | dies |
| XAUUSD New York range A3 | 0.99 | 2.5 | dies |
| Month-end | 1.37 | 1.5 | dies |
| Options expiry week | 1.94 | 1.5 | survives, 0.44 bp left |
| XAUUSD Asian range A2 | 2.41 | 2.5 | dies |
| XAUUSD prior-session B1 | 2.81 | 2.5 | survives, 0.31 bp left |
| NSXUSD New York range A3 | 4.53 | 1.0 | survives, 3.53 bp left |
| Relative value, 28-pair | 8.82 | 2.0 | survives, 6.82 bp left |
| Relative value, 4-pair | 14.88 | 2.0 | survives, 12.88 bp left |

Only NSXUSD and the relative value cross have more than three basis points of headroom. Those are the two families the record already ranks highest.

---

## 5. The two cells that carry the most weight

### 5.1 Nasdaq New York range

The strongest single cell in the programme: ratio 0.444 over the decade and 0.628 over the recent five years, block-level t of 3.44 on both grids, the only family that clears the multiple-testing threshold on both anchors. It survives 1.0 bp of slippage with 3.53 bp of headroom left.

Two cautions. It rests on about 26 trades per 60 days, so its 60-day result is a thin sample. And its recorded cost of 0.0520R at a 37 bp median risk distance implies an all-in of 1.92 bp, not the 1.1 bp that `02-COSTS.md` states. If 1.1 is right, the net is 0.236R rather than 0.2140R, so the published figure is conservative. Either way the cell is understated, which helps it.

This is the family the audit would put first, and it is not the family the record put first.

### 5.2 Relative value cross: superseded, and void

Version 1.0 of this document described the relative value cross as "the only family with real headroom: 8.82 bp on the 28-pair cross and 14.88 bp on the four-pair subset, after a 2.0 bp two-leg slippage charge. It survives." **That is superseded and wrong.** The headroom arithmetic is correct on the published net edges, but the published net edges do not survive an honest fill: on minute data the FX cross nets -0.0036R and the index cross -0.0768R, so both are void on execution before any cost question arises. See F1 of `04-AUDIT-FINDINGS-v1.3.md`.

The consequence for this document is that the slippage and financing work in sections 4 and 6 now applies to a family that is already dead, and the surviving book cells are what the cost model should be pointed at. The headroom table in section 4.5 is retained because it is a correct statement about the published figures and it is the evidence for why they were fragile, but no family in it should be read as a candidate.

---

## 6. Overnight financing

### 6.1 Status: MODELLED, and charged nowhere

`02-COSTS.md` lists "overnight financing on FX | not charged" and notes that "any positive financing charge on multi-day holds makes the daily and relative value families worse". This document puts a number on it.

No swap rate was measured anywhere in the programme. The firm publishes swap rates per instrument and the user has a demo account, so this is a modelled item that could be measured cheaply. Section 8 says exactly what to read.

### 6.2 The mechanism, and why the markup does not net

The relative value trade is long one pair and short the other, so the *carry* is a spread: the difference between the two pairs' rate differentials. That part does net.

The broker's *markup* does not net. It is charged per leg on gross notional, in both directions, so a two-leg position pays it twice regardless of which way the spread points.

Two assumptions follow, and both matter:

- **Expected directional carry is zero.** Entry is a two-sigma mean-reversion signal on the spread, so which leg is long is not conditioned on the rate differential. Across trades the carry averages out and the markup does not. This is the assumption I would most want measured, and it is the assumption that finding F22 in `04-AUDIT-FINDINGS-v1.3.md` tests.
- **Hold of ten days with the Wednesday triple.** The family's maximum hold is ten days, and roughly half the trades span a weekend. The weekend is paid through the Wednesday triple, so ten days carry `10 x 1.143 = 11.43` swap days. The firm's own mechanics page confirms the triple applies to currency pairs on Wednesday and to indices on Friday.

### 6.3 The scenarios

Financing in basis points of notional, two legs, ten-day hold with the Wednesday triple:

| markup per leg per annum | hold 6 days | hold 10 days | hold 10 days with triple |
|---|---|---|---|
| 0.25 percent | 0.82 | 1.37 | 1.57 |
| 0.50 percent | 1.64 | 2.74 | 3.13 |
| 1.00 percent | 3.29 | 5.48 | 6.26 |
| 1.50 percent | 4.93 | 8.22 | 9.39 |

Reproduction: `markup x 2 / 365 x days x 1.143 x 10000`.

### 6.4 Effect on the relative value cross

Risk distance 52 bp, derived from the published cost of 0.0250R at an all-in of about 1.3 bp for a two-leg spread. Net edge +0.1697R.

| markup per leg | hold | financing R | share of edge | net R | 60-day ratio |
|---|---|---|---|---|---|
| 0.25 percent | 6 days | 0.018 | 10.6 percent | +0.1516 | 0.452 |
| 0.25 percent | 10 days | 0.030 | 17.7 percent | +0.1396 | 0.416 |
| 0.50 percent | 6 days | 0.036 | 21.3 percent | +0.1336 | 0.398 |
| **0.50 percent** | **10 days** | **0.060** | **35.5 percent** | **+0.1095** | **0.326** |
| 1.00 percent | 6 days | 0.072 | 42.6 percent | +0.0974 | 0.291 |
| 1.00 percent | 10 days | 0.120 | 71.0 percent | +0.0493 | 0.147 |

The four-pair subset does better because its edge is larger: 21 percent of the edge at 0.50 percent per leg and ten days, 42 percent at 1.00 percent.

### 6.5 What this does to the conclusion

Financing alone does not kill the relative value cross. It does mean the 0.506 ratio is not the number to build on. The defensible statement is that the cross survives financing at a ratio of roughly 0.15 to 0.45 depending on hold time and broker markup, with 0.33 as the central modelled case, and that nobody knows which because no swap rate was ever measured.

Two further effects that belong in the record rather than being left out:

- The hedge ratio comes from a rolling regression and is not exactly one, so the two legs are not equal notional and a residual slice of the carry does not net at all.
- Rate differentials are persistent, so the carry is a persistent drift on the spread and not merely a cost. That is the carry-as-edge risk, F22 in `04-AUDIT-FINDINGS-v1.3.md`, and it is untested.

---

## 7. Contract specifications

ASSUMPTION throughout this section: the firm's own contract specification sheet was not supplied. The values below are standard for a 100,000 unit FX lot and a 100 ounce gold lot and would be confirmed by that sheet. They are used only to convert between basis points, dollars and R.

| instrument | lot | notional at stated rate | 1 tick | tick value |
|---|---|---|---|---|
| EURUSD | 100,000 EUR | $110,000 | 0.0001 | $10.00 |
| GBPUSD | 100,000 GBP | $127,000 | 0.0001 | $10.00 |
| USDJPY | 100,000 USD | $100,000 | 0.01 | $6.45 |
| USDCAD | 100,000 USD | $100,000 | 0.0001 | $7.30 |
| AUDUSD | 100,000 AUD | $66,000 | 0.0001 | $10.00 |
| USDCHF | 100,000 USD | $100,000 | 0.0001 | $11.36 |
| EURJPY | 100,000 EUR | $110,000 | 0.01 | $7.10 |
| GBPJPY | 100,000 GBP | $127,000 | 0.01 | $8.19 |
| XAUUSD | 100 oz | $372,500 | 0.01 | $1.00 |

Tick value for a quote-currency pair is `lot x tick / rate`, so it moves with the rate. For USDJPY at 155: `100,000 x 0.01 / 155 = $6.45`. This matters for the risk-unit arithmetic: a 1R stop expressed in pips is a different number of dollars on USDJPY than on EURUSD, which is one reason a single flat cost in basis points is only an approximation across a multi-pair book.

The 0.25 percent risk unit used throughout is 0.25 percent of $5,000, which is $12.50 per trade.

---

## 8. What would convert the modelled items to measured

This is the precise ask. One screenshot per symbol settles the financing item.

**Where.** The firm's own mechanics page states: "In Match-Trader, select your asset, click Info, then Details" to see the exact swap rate. The user has a demo account on this platform.

**What.** For each of the eight pairs the 28 combinations are built from, the Details panel showing the swap fields for **both directions**:

EURUSD, GBPUSD, USDJPY, USDCAD, AUDUSD, USDCHF, EURJPY, GBPJPY.

**Why both directions.** The spread is long one leg and short the other, so the charge is the sum of one long swap and one short swap. A single direction is not enough.

**What the units must show.** Swap is quoted either in points or in account currency per lot per night, and the two are not interchangeable without the point value. The screenshot needs the unit visible, not just the number. If the panel shows points, the conversion is `points x tick value x 2` because a point is usually half a pip on a five-decimal pair, and that convention has to be read off the platform rather than assumed.

**Two confirmations to capture in the same screenshot or beside it:**

- the triple-swap day for FX, which the mechanics page states is Wednesday, and for indices Friday;
- whether the swap is charged per 1.0 lot or per 0.1 lot, since a factor-of-ten error here would swamp every other cost item in the programme.

**What it converts.** With those numbers, section 6.4 becomes a measurement rather than a scenario, and the relative value ratio stops having a range of 0.15 to 0.45 and gets a single defensible value. That range is currently wider than any finding in the programme, which is why it should not be left modelled.

**If the panel cannot be reached on the demo account**, the next best evidence is the firm's published swap table or a support answer quoting it, and the fallback is to keep section 6.4 as an explicitly modelled scenario with the range stated. What must not happen is the range being quoted as though it were a measurement.

---

## 9. Sensitivity of the relative value 28-pair ratio

Every cost item applied to the one family that survives the others. Base: net +0.1697R, cost 0.0250R, all-in 1.30 bp, ratio 0.506.

| change | change in net R | new net R | new ratio |
|---|---|---|---|
| base, as published | - | +0.1697 | 0.506 |
| slippage 1.0 bp round turn | -0.0192 | +0.1505 | 0.449 |
| slippage 2.0 bp round turn | -0.0385 | +0.1312 | 0.391 |
| commission at $7 not $5, two legs | -0.0077 | +0.1620 | 0.483 |
| financing 0.25 percent per leg, 10 days | -0.0300 | +0.1397 | 0.417 |
| financing 0.50 percent per leg, 10 days | -0.0600 | +0.1097 | 0.327 |
| financing 1.00 percent per leg, 10 days | -0.1200 | +0.0497 | 0.148 |
| slippage 2.0 bp plus financing 0.50 percent | -0.0985 | +0.0712 | 0.212 |
| slippage 2.0 bp plus financing 1.00 percent | -0.1585 | +0.0112 | 0.034 |
| worst case, adding commission at $7 | -0.1662 | +0.0035 | 0.011 |

The ratio is more sensitive to financing than to every other cost item combined. At the pessimistic end of the modelled range the edge is gone.

What this table does not include, and should not be read as excluding: the carry-as-edge risk in F22 of `04-AUDIT-FINDINGS-v1.3.md`, which if it bites would remove part of the edge rather than add a cost, and which cannot be tested without the trade file.

---

## 10. Summary

**Measured, and reliable:** FX spreads on eight pairs, gold base spread, crude spreads. These are the best evidence in the programme and should remain the primary basis.

**Measured but converted wrongly:** the firm's gold charge per ounce, which is a fixed dollar amount whose basis-point cost falls as gold rises. The record converted it at a stale price and then applied a spread multiplier to it, which is the wrong functional form.

**Modelled:** slippage, financing, the era multiplier. All three are disclosed as such or should be, and none is described as measured anywhere in this document.

**Assumption, with no measurement behind it:** the $5 and $7 commission figures, the gold per-night charge, the index spreads, and the contract specifications in section 7.

**Not charged at all in the published results:** slippage and financing. Together they remove between 21 percent and 71 percent of the edge of the only family that survives the other tests, and they remove the entire edge of five of the ten families that carry full numbers.

The one-sentence version: the programme measured the cheapest part of its cost structure very well, left the two most expensive parts uncharged, and the family it ranked second is the only one with enough headroom to survive them.
