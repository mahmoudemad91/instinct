# Amendment 3: the R basis, the OnTester drawdown defect, and the spread-filter observation

**Type: amendment to the register.** It restates the R series against T525 on the basis the expert actually uses, records a metric defect in the tester's optimisation score, and places one observation against T525 with a fitted-parameter warning. No verdict is changed. No new cell is spent. No further pass over 2016-2025 was made: everything below is recomputed from the two reports already held plus the 0.5 percent report, and the code facts are as read by the programme lead from the expert's source.

**Sources verified from bytes:**

| File | SHA-256 | Trades | Net |
|---|---|---|---|
| ReportTester-gbpjpy-1ada2067.xlsx (0.2 percent, 2017-2025) | d82da60450f3469f76b0223869c8e3985aff09c1ad2082c6a5aac2d74284c52f | 1,553 | 759.21 |
| ReportTester-gbpusd-3644cefa.xlsx (0.2 percent, 2017-2025) | 2a0ef58fbeb3e9d9af842af6a756e96d8c56b3a6ef5e13c08b10655a96ec7959 | 2,229 | 522.55 |
| ReportTester-40000499625-af1ee8e0.xlsx (0.5 percent, 2021-2025) | 968d24bad998a1d4f3664ee40ff6d244a3ad6330caca02547fe3fa678363d5a5 | 945 | 1,095.37 |

---

## 1. The R basis is flat, and the series changes

The expert risks a fixed percentage of the **initial** balance, not the running balance. At a 5,000 deposit the nominal risk is therefore a constant 10 dollars on the 0.2 percent files and 25 dollars on the 0.5 percent file, whatever the account has grown to.

The running-balance basis used in the 9:17 report and in the R clause of note 08 divided by 0.2 percent of the balance at entry. Because the balance rose from 5,000 to 5,989 by the end of 2020 and to 6,725 by the peak in 2025, that basis inflated the divisor in exactly the years under examination and shrank the magnitude of both the 2021 recovery and the 2025 loss. The distortion is not random: it runs in the direction of making the recent period look closer to the old one. 2025 is -12.29R on the flat basis and -10.46R on the running basis, a 15 percent understatement of the loss. 2017 is 8.73R flat and 8.71R running, a rounding difference. The basis therefore biased the comparison toward "no change", and that bias is now removed.

**Corrected per-year R, GBPJPY, nominal risk 10 dollars a trade:**

| Year | Trades | Net, dollars | R |
|---|---|---|---|
| 2017 | 70 | +87.25 | 8.73 |
| 2018 | 141 | +26.14 | 2.61 |
| 2019 | 121 | +104.99 | 10.50 |
| 2020 | 225 | +269.81 | 26.98 |
| 2021 | 248 | +20.62 | 2.06 |
| 2022 | 175 | +185.61 | 18.56 |
| 2023 | 196 | +166.29 | 16.63 |
| 2024 | 164 | +21.40 | 2.14 |
| 2025 | 213 | -122.90 | -12.29 |
| **Total** | **1,553** | **+759.21** | **75.92** |

75.92R over nine years, 8.44R a year. 2021-2025: 27.10R over 996 trades, 5.42R a year. 2017-2023: 86.07R over 1,176 trades, 12.30R a year.

**GBPUSD, same basis:** 12.64, 29.98, 22.35, 5.51, -8.64, 0.17, 13.34, -14.42, -8.69. Total 52.25R over 2,229 trades, 5.81R a year. 2021-2025: -18.23R, -3.65R a year. 2017-2023: 75.36R, 10.77R a year.

**Corrected no-cut slopes** of mean R a trade on year, 2017-2025:

| Instrument | Slope | t | Previous (running basis) |
|---|---|---|---|
| GBPJPY | -0.01273 | -1.77 | -0.0126, t -1.93 |
| GBPUSD | -0.01616 | -2.88 | -0.0151, t -3.00 |

**The conclusion as it lands.** The earlier framing, a steady rate with a wide yearly swing, does not survive the correction. On the flat basis GBPJPY runs at 12.30R a year for 2017-2023 and 5.42R a year for 2021-2025; GBPUSD runs at 10.77R a year and then -3.65R a year. Both instruments are materially weaker in the recent window, and cable's recent window is negative outright.

What the correction does not do is make the decline statistically established. The cut-point series is dollar-based and unchanged by the basis, so its best t remains -1.90 at the 2024 cut, and the cut-free slopes are t -1.77 and -2.88. The defensible sentence is therefore: **the rate was high through 2023 and the last two years are negative; the gap is real arithmetic and the trend is not established at conventional levels.** The register should carry that sentence, not "a cell going quiet" and not "a steady rate".

---

## 2. Neither file gives a clean R series at this deposit

Nominal risk is flat, but realised risk is not, because the expert floors the lot size to the lot step rather than rounding it. Realised risk is therefore always at or below nominal, and by a variable amount that depends on the range width.

Measured on the stop-outs, which are the trades that actually pay the nominal risk:

| File | Stop-outs | Mean loss | Median | Nominal | Realised/nominal |
|---|---|---|---|---|---|
| GBPJPY 0.2 | 539 of 1,553 | 8.426 | 8.800 | 10.00 | 0.843 |
| GBPJPY 0.5 | 318 of 945 | 23.612 | 24.265 | 25.00 | 0.944 |
| GBPUSD 0.2 | 881 of 2,229 | 8.460 | 8.800 | 10.00 | 0.846 |

Stop distances average 37.6 pips on GBPJPY (median 35.6, widest 89.2) and 29.1 pips on cable (median 27.5, widest 72.9). At 10 dollars of nominal risk and roughly 5.9 dollars a pip a lot, that puts the 0.2 percent position at 0.03 to 0.05 lots, where a 0.01 lot step is a 20 to 33 percent granularity. At 25 dollars the position is around 0.10 lots and the same step is under 10 percent. That is the whole of the difference: **14.1 percent of the 0.2 percent GBPJPY trades sit at the 0.01 lot minimum, against 0.1 percent on the 0.5 percent file.**

Two consequences for the register.

First, a nominal-basis R understates the size of every trade by about 16 percent at 0.2 percent and about 6 percent at 0.5 percent. The series in section 1 is on the nominal basis because that is the expert's own convention, it is reproducible from the report with one division, and it does not depend on reconstructing stop distances. Any reader should know the scaling.

Second, no trade was skipped for falling below the minimum lot. A 10 dollar risk would need a stop wider than about 169 pips on GBPJPY to produce less than 0.01 lots, and the widest stop in the file is 89.2 pips; at 25 dollars the threshold is about 424 pips. On cable the threshold is 100 pips against a widest stop of 72.9. The flooring costs risk, it does not cost trades.

**The artefact's size.** The 858 trades common to the 0.2 and 0.5 percent runs score 33.02R at the smaller size and 34.09R at the larger, a 1.07R drift that is lot flooring and nothing else. The 4.40R drift quoted in the earlier report was the same phenomenon measured on the running-balance basis and is superseded by this figure. Any R total taken from the 0.2 percent file carries the drift, and the 0.5 percent file is the cleaner series on this deposit for that reason alone. At a deposit large enough for positions of one lot or more both bases converge.

---

## 3. The OnTester drawdown is not a drawdown

The tester's optimisation criterion divides net profit by a drawdown figure that only counts equity **below the initial deposit**. Above the initial deposit it is zero. So a run that makes money early and gives some of it back records almost no drawdown at all, however deep the peak-to-trough fall.

Confirmed arithmetically from all three files:

| File | OnTester result | Implied denominator | Equity DD absolute | Equity DD maximal | Understatement |
|---|---|---|---|---|---|
| GBPJPY 0.2 | 82.6126 | 9.19 | 9.30 (0.19%) | 236.61 (3.95%) | 25.7x |
| GBPJPY 0.5 | 23.2464 | 47.12 | 48.01 (0.96%) | 646.62 (9.59%) | 13.7x |
| GBPUSD 0.2 | 4.1476 | 126.0 | 126.03 (2.52%) | 359.79 (6.17%) | 2.9x |

Both of the GBPJPY scores are return over a drawdown under one percent, 0.19 and 0.96, while the real peak-to-trough was 3.95 and 9.59.

**Consequence.** This is a metric defect, not a result. Any optimisation run on this criterion selects for giving profits back, and it selects for it more strongly the more profitable the parameter set is, because the denominator only starts counting once equity falls below the initial deposit. It cannot rank parameter sets by risk at all. No OnTester figure from this expert may be quoted as a risk-adjusted result, and an optimisation pass on this criterion carries no information about drawdown. If the family is ever re-optimised, the criterion has to be replaced with one built on peak-to-trough equity, and the replacement has to be registered before the pass, not after.

One related code point with no effect on these results: the daily loss guard divides by the initial balance, so the cap is a fixed 150 dollars. It never bound. The worst day was -10.50 on the 0.2 percent run and -26.13 on the 0.5 percent run, against a cap of -150.

---

## 4. Observation against T525: the 1.5 pip spread ceiling

**Status: observation, with a fitted-parameter warning attached. Not an improvement. The gain it appears to show must not enter any expectancy estimate.**

The two runs differ in two parameters, the spread ceiling (2.0 to 1.5) and the risk setting (0.2 to 0.5), and they are not nested. 858 trades are common, 138 are taken only at 2.0, 87 only at 1.5. The trade count falls by 51, which is a net figure and hides a substitution.

**Mechanism.** 84 of the 87 replacement trades fall on a date that also carries a rejected trade, and in all 84 the replacement is later in the day than the trade it replaced. The ceiling rejects the first breakout of the day when the spread is wide, and the expert takes a later one. It changes which breakout is taken, not only whether one is. The remaining 3 are consistent with slot occupancy from the previous day's open position.

**Decomposition, flat basis.** 0.2 percent 2021-2025 is 27.10R; 0.5 percent 2021-2025 is 43.81R; change +16.71R.

| Component | R |
|---|---|
| Trades dropped (138, mean -0.043R) | +5.92 |
| Trades added (87, mean +0.112R) | +9.73 |
| Lot-flooring drift on the 858 shared trades | +1.07 |
| **Total** | **+16.71** |

By year:

| Year | Change | of which dropping | of which substitution | of which flooring |
|---|---|---|---|---|
| 2021 | -0.06 | +1.32 | -1.76 | +0.38 |
| 2022 | -0.64 | -0.56 | +0.57 | -0.65 |
| 2023 | -1.12 | +3.05 | -3.12 | -1.05 |
| 2024 | +11.82 | +1.64 | +9.37 | +0.82 |
| 2025 | +6.71 | +0.47 | +4.66 | +1.58 |

**2024 is the substitution, not the dropping.** Of the +11.82R in 2024, the 73 dropped trades contribute +1.64R, which is 14 percent. The 43 replacements contribute +9.37R, which is 79 percent. The ceiling did not avoid losses in 2024; it swapped into different trades and those trades paid.

**The whole gain is one year.** The 87 replacements total +9.73R over five years, of which +9.37R is 2024. Outside 2024 they are +0.36R over four years, with losses in 2021 and 2023 offset by 2025.

**Nothing here is distinguishable from zero.** Mean R of the replacements +0.1118 against mean R of the dropped trades -0.0429, difference +0.1547, standard error 0.1253, t 1.23. The 43 replacements in 2024 alone: mean +0.218R, t 1.76. Neither clears a two-sided 5 percent bar, and no multiplicity allowance has been applied to either.

**The level is fitted; the direction is not.** A spread ceiling is defensible on its own terms: a wide spread is a real cost and 1.5 is tighter than 2.0, so trades taken at 1.5 pay less to enter. That part needs no threshold. The level 1.5 was suggested as a stress, adopted, and the result improved on the same window that suggested it, with no independent justification for 1.5 as against 1.25 or 1.75. The dropped trades were near break-even at -0.043R, so the ceiling is not cutting a known-loser class; it is claiming that the replacement selection is informative, which is a stronger claim than cost avoidance and is the one the data does not support.

**FITTED PARAMETER WARNING.** The threshold is not established. The +9.73R must not be carried into any expectancy estimate for T525, and the 0.5 percent run must not be presented as an improved version of the cell.

**The test that would settle it.** Apply 2.0 against 1.5 to cable over 2021-2025. A different instrument is a new cell rather than a re-read of the reserved window, and a genuine spread rule should pay there too. If the substitution gain does not appear on cable, the level is dead and should be dropped rather than carried. This spends cells, so it is the programme lead's call and not a recommendation. The decisive test on the same instrument would be 2017-2020 at 1.5 against 2.0, which sits inside the reserved 2016-2025 window and cannot be run under the standing reservation.

---

## 5. What this amendment supersedes

- The per-year R series and the two no-cut slopes in the 9:17 report, and the R clause in note 08. Both are on the running-balance basis and are replaced by section 1.
- The 4.40R drift figure in the earlier report. Replaced by 1.07R on the flat basis.
- The spread-filter figures of -5.14R, +7.36R and +4.40R. Replaced by +5.92R, +9.73R and +1.07R on the flat basis. The substance is unchanged: the gain is the substitution, and the substitution is 2024.

## 6. What this amendment does not do

- It does not change the verdict on T525. The cell remains live and the observation sits under it.
- It does not claim the decline is established. It says the recent two years are weaker and negative on cable, and that the trend is not significant at conventional levels.
- It does not reopen the session alignment question, which was verified empirically across all 2,498 entries in the two files: earliest entry 11:31 broker in every month, latest 15:00, fixed two-hour offset correct year round.
- It does not touch the ledger, run a backtest, or inspect any window beyond the three reports named above.
