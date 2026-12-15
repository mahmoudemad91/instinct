# Costs: every figure used, where it came from, and which are still assumptions

## 1. How cost was charged

Every net figure in this programme is a gross figure in R units minus a cost expressed in the same units:

```
all-in cost in basis points = commission + measured spread x era multiple
net_R = gross_R - (all-in / risk_distance_in_basis_points)
```

Three properties of that formula matter when reading any result:

- **The risk distance is the denominator.** A family with a 20 basis point risk distance pays ten times the cost per R of a family with a 200 basis point distance. This is why every table in `03-TESTED.md` carries the median risk distance in basis points.
- **Slippage is not charged anywhere.** No figure in this programme includes slippage, latency, rejection or partial fills. Every net number is therefore an upper bound.
- **The era multiple is a modelling choice, not a measurement.** Spreads were wider in 2005 than in 2025. The multiple approximates that; it is not derived from historical broker data, which does not exist for this period.

## 2. Commission

| item | value | status |
|---|---|---|
| commission, $5 per lot round turn | 0.502 basis points on a six-decimal pair | stated by the coordinating agent as the firm's schedule; not confirmed against an invoice |
| commission, $7 per lot round turn | 0.703 basis points | an alternative the coordinating agent raised; unconfirmed which applies |
| commission charged in the formula | 0.50 basis points | the $5 figure, rounded down by 0.002 |

Whether the account charges $5 or $7 a lot is still an assumption. The difference is small per trade and material in aggregate: the six-cell book's 60-day ratio is 0.412 at $5 and 0.303 at $7 over 30 blocks, and 0.302 against 0.206 over 60 blocks. It changes no verdict in this programme, because nothing clears at either figure, but it is the single cost assumption most likely to move a marginal result.

## 3. FX spreads, measured

Measured on the firm's own platform between 7 and 11 December 2026 as median spreads, in basis points of price:

| pair | median spread, bp | applied cost at $5 commission, bp | applied cost at $7, bp |
|---|---|---|---|
| EURUSD | 0.0923 | 0.608 | 0.809 |
| USDJPY | 0.1241 | 0.645 | 0.846 |
| USDCAD | 0.1394 | 0.662 | 0.863 |
| AUDUSD | 0.1533 | 0.678 | 0.879 |
| GBPUSD | 0.1535 | 0.679 | 0.880 |
| USDCHF | 0.2338 | 0.771 | 0.972 |
| EURJPY | 0.4015 | 0.964 | 1.165 |
| GBPJPY | 0.6237 | 1.219 | 1.420 |

The $7 column is the $5 column plus the 0.201 basis point commission difference. It is derived, not separately measured.

Source: ledger row T1184. These are the medians over the sampling window, on the account type being targeted, and they are the figures used in every FX result from that point on.

Three things about this table:

- The measured spreads sit within about 15 percent of the MT5 figures used earlier in the programme, which is why the earlier FX conclusions did not change when the measured numbers arrived.
- They are roughly seven times tighter than the retail estimate of 1.143 basis points on GBPUSD that the audit assumed. The audit's cost estimate was the outlier, not the build.
- The applied figures are the measured spread times the era multiple plus commission. For a 2021-2025 trade the multiple is 1.15, so GBPUSD costs 0.1535 x 1.15 + 0.50 = 0.677, close to the 0.679 shown.

**Retraction, recorded rather than overwritten.** An earlier derivation quoted 0.145 basis points as the GBPUSD all-in cost. That figure was wrong on every one of the eight pairs for two reasons: it subtracted 0.502 where the build uses 0.50, and it quoted the pre-multiple base rather than the applied figure. The correct applied 2021-2025 value is 0.169 before commission. Any table using 0.145 should be read as using a figure 0.024 basis points too low.

## 4. The era multiple

| period | multiple on the measured spread |
|---|---|
| 2005-2010 | 3.0 |
| 2011-2015 | 2.0 |
| 2016-2020 | 1.4 |
| 2021-2025 | 1.15 |

The multiple applies to the spread only. Commission is charged flat across all years, because it is a fee rather than a market condition. The 1.15 on the recent period is close to no adjustment at all; the 3.0 on 2005-2010 is a large one, and any result that depends on the 2005-2010 window should be read as depending on that choice.

**Retraction, recorded.** For ledger rows T1132 to T1148 the cost-basis column held a hard-coded constant reading "1.06bp round turn", left over from a retired declared-spread era. Those rows used a different basis in their analysis than the column claimed. The correction is row T1149; the affected rows were not re-quoted, and any figure drawn from them should be taken from the corrected restatement rather than the original row.

## 5. Gold

| item | value | status |
|---|---|---|
| base spread | 0.70 basis points | measured from the terminal: 0.55bp in the London session, 0.72bp on the weekly average |
| applied recent (2021-2025) | 0.805 basis points | 0.70 x 1.15 |
| applied 2010 | 2.10 basis points | 0.70 x 3.0 |
| overnight financing | 0.1 basis points per night held | an assumption, not measured |
| sensitivity used in one build | 2.00 basis points | a deliberately punitive figure, to test whether the gold cells survive a cost three times the measured one |
| the firm's stated charge of $0.2883 an ounce | 1.44 to 1.60 basis points | 2.0 to 2.9 times the measured spread |

The gap between the measured 0.70 and the firm's own published charge of $0.2883 an ounce is the largest unresolved cost question in the programme. If the real charge is 1.5 basis points rather than 0.70, every gold result in this record is roughly 0.4 basis points per trade worse than quoted, which matters most for the gold cells whose risk distances run 30 to 60 basis points.

## 6. Index CFDs

| instrument | cost used | status |
|---|---|---|
| NSXUSD (Nasdaq 100) | 1.1 basis points | declared, and deliberately conservative: the live reading was 0.38bp and the weekly average 1.15bp |
| SPXUSD | about 0.83 basis points | quoted, unconfirmed |
| US30 | 0.28 basis points | quoted |
| JPXJPY (Nikkei) | 2.2 basis points | declared; the cell was later removed from the book at the user's instruction |
| index families in general | 2.00 basis points round turn | used in the index weekday and seasonality work |

The Nasdaq figure is the only index cost that carries real weight in this record, because the Nasdaq cell is the strongest of the six that were carried in the book. It is charged at 1.1 basis points against a 0.38 live reading, so the Nasdaq results are, if anything, understated.

## 7. Crude

Measured spread on WTI and Brent was 5.8 to 6.3 basis points against risk distances of 75 to 107 basis points. The crude families died of that ratio, and it is a measured number rather than a declared one.

## 8. Which cost assumptions could still change the answer

| assumption | current value | effect if wrong |
|---|---|---|
| commission per lot | $5 round turn (0.50bp) | at $7 the six-cell ratio falls from 0.412 to 0.303. No verdict changes |
| slippage | not charged | any slippage at all makes every result worse. A 1 basis point slippage on a 50 basis point risk distance costs 0.02R a trade, which is larger than the net edge of most families tested |
| gold spread | 0.70bp measured | at the firm's stated 1.5bp the gold cells lose about 0.4bp a trade |
| era multiple | 3.0 / 2.0 / 1.4 / 1.15 | a modelling choice. Results weighted to 2005-2010 depend on it most |
| index spreads | declared 1.1bp Nasdaq | conservative; measured is tighter |
| overnight financing on FX | not charged | any positive financing charge on multi-day holds makes the daily and relative value families worse |

The honest summary: costs are the best-measured part of this programme on FX and the least-measured part on gold. Nothing in this record was allowed to substitute a modelled cost for a measured one where a measurement existed, and the places where no measurement existed are named above rather than buried.
