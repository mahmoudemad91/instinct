# Documented FX and related effects by horizon, with size and cost basis

The question this table exists to answer: does any horizon in the published record carry an edge above a one-to-two basis point round turn? Organised by horizon rather than by rule, because the rule is cheap and the horizon is what decides whether cost can be beaten.

Effect sizes are per trade or per period as stated. The cost-basis column is the part that matters: a size measured gross of costs is the number that has been quietly failing this programme all day.

| Horizon | Effect | Documented size | Cost basis | Source and sample | Status for us |
|---|---|---|---|---|---|
| Minutes | Order flow price impact | Impact is real and persistent at tick level; not expressed as a return forecast | Gross, microstructure data | Evans and Lyons line; NBER 12682; EBS data | Not a rule; data we do not hold |
| Minutes to hours | Local-hours depreciation | Direction significant across currencies and time zones; size not quantified in the abstract | Gross | Breedon, JMCB 2013 | Closed family (Ranaldo time-of-day); shared-state trigger |
| Hours | Fix reversal | Reversal around the 4 p.m. fix documented pre-2015 and gone after the window widened | Gross, and cost-destroyed even before it vanished | Melvin and Prins, JFM 2015; Krohn, Mueller and Whelan | Closed: attenuation plus manipulation mechanism |
| Hours | Intraday directional patterns on our own cells | About 1 basis point of edge | Gross | Programme measurement, roughly 600 cells | The number every intraday family died on |
| 1 to 3 days | Short-horizon reversal as liquidity provision (RSI(2) implementation) | +61.6 bp net per trade after a 4 bp round trip, 257 trades, 75.9% winners | Net of costs | ripbacktest frozen specification, SPY 1994-2026; independent second test 1993-2026 | The only documented effect in this sweep with an edge above cost. Fails on count, not on cost |
| 1 to 3 days | Short-horizon reversal in FX | Not established as a tradable return; FX liquidity loads on one latent factor | - | Mancini, Ranaldo and Wrampelmeyer | Mechanism transfers badly: common factor |
| 1 week | Weekly currency momentum | About 9% a year gross, which is roughly 17 bp a week | Gross | Raza, Marshall and Visaltanachoti, JIMF 2014, 63 currencies | Momentum family closed on decay and on our own negative gross |
| 1 month | Cross-sectional currency momentum | 6 to 10% a year gross, roughly 50 to 83 bp a month | Gross | Menkhoff, Sarno, Schmeling and Schrimpf, BIS WP 366 | Closed; out-of-sample negative |
| 1 month | Carry | Accrual +28.55 bp a month, spot -5.91 bp, total +22.63 bp, t 0.95 | Gross of swap; swap is a haircut on the accrual | Programme measurement, 22 pairs, 2005-2025 | Closed: the gross is the accrual and the venue taxes it |
| 1 month and beyond | Value | Positive in the published record; out-of-sample Sharpe falls from +0.39 to -0.32 across carry, momentum and value after publication | Gross | Hutchinson et al., IRFA 2022 | Closed on post-publication decay |
| Multi-month | Trend following on a 26-market basket | -57.7% over 2020-2026 with a 75.6% drawdown | After costs | PO_4rIQtF1I replication, Exness tick data | Closed on replication |

## What the table shows

The cost gate and the count gate bind in opposite directions, and the table makes the shape explicit.

- At minutes to hours, documented effects are of the order of one to five basis points gross, which is at or below the round turn. Cost kills this band, and it is where every intraday family in this programme has died.
- At one to three days, one documented effect clears cost comfortably: RSI(2) on an equity index earns 61.6 bp net per trade after a 4 bp round trip. That is the only row in the table whose size survives its own costs. Its failure is count, and specifically the correlation ceiling, not cost.
- At one week and beyond, documented sizes are large relative to the fee, but they are gross of the swap and financing that a retail venue charges, and the published out-of-sample record for the month-and-beyond families is negative after publication.

So the answer to the question the table was built for is not "no horizon works". It is narrower and more useful: the only horizon at which a documented effect clears its own costs in a way we can verify is one to three days, and the binding constraint there is the count gate acting through cross-sectional correlation, not the fee. Everywhere else, either the fee is larger than the effect or the effect is no longer there out of sample.

That reframes the search one last time: the target is a one-to-three-day effect whose triggers are instrument-specific, because that is the only cell in the table that is both above cost and not already closed. Nothing found so far occupies it, and RSI(2) is the nearest thing to it, on the wrong instrument class.

## Caveats

Effect sizes are quoted as the source states them; where an abstract did not quantify a size, the row says so rather than filling it in. The RSI(2) row is net of a 4 bp round trip charged by its own tester, which is a different cost basis from our 1.7 bp round turn on FX, so the comparison is indicative rather than exact. The programme's own intraday measurement and the carry measurement are ours, not published.
