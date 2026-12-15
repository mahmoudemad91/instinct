# Candidate C — SPX500 opening range breakout: development result

Run 8 December 2026, 21:39 EET. Period: development only, 2018-01-01 to 2021-12-31.
Specification: 20_candidate_c_spec.md, run exactly as written, nothing struck, no rule changed after the result was seen.
**Verdict: the preregistered kill criterion fires on both limbs. The family closes here.**

---

## 1. Gate 0 — data

The 09:30-09:45 New York window holds 15 one-minute bars on 1,017 of the development dates; the 225 dates that fail are almost all Sundays, where the week's bars begin at 18:00 and no cash session exists. No date failed the stale-print test. 16 dates had no usable H1 filter candle. Nothing was repaired or interpolated.

## 2. Gate 1 — cost

Median opening range 8.00 points over the development trades. Mean cost per R **8.58%**, median 7.50%, at the 0.6-point baseline spread. The gate is 20%, so it passes.

## 3. The number that decides it

| | value |
|---|---|
| trades | 648 |
| gross expectancy | **+0.0349R** per trade (t 0.83) |
| net expectancy | **−0.0509R** per trade (t −1.20) |
| profit factor | 0.890 |
| win rate | 43.4% (average win +0.948R, average loss −0.816R) |
| Sharpe at the 0.75% ceiling | −0.60 (risk per trade 0.8713% of equity) |
| maximum drawdown | −41.29% |
| worst day | −1.22% |

**K2 fires on both limbs.** Net expectancy is below zero, and the t-statistic is nowhere near 2.0. Validation and out-of-sample were never opened, and the pass-probability comparison was not run, because K4 only runs if the family survives K2.

## 4. There is no gross edge to pay the cost with

At zero spread the strategy is +0.0349R per trade with a t of 0.83. That is indistinguishable from nothing over 648 trades. The cost of 8.6% of R then turns nothing into −0.05R.

This is not a repeat of candidate B's cost death. B had a real gross nothing and a 41% cost; C has a real gross nothing and an 8.6% cost. Cutting the cost to a third does not help, because there is no edge for the cost to eat.

## 5. Where the trades came from, and where they went

- 1,001 order-days produced 648 fills, a **64.7% fill rate**. A third of the days never reached the range extreme before the exit clock.
- Exit reasons: **clock 425, stop 219, stop on the filling bar 4.** Two thirds of all trades were cut by the 11:00 New York clock rather than by the stop.
- Long side: 408 trades, gross +0.0830R, net −0.0123R. Short side: 240 trades, gross −0.0468R, net −0.1165R. The gross edge, such as it is, sits on the long side and still does not survive the spread.

## 6. By year

| year | trades | gross | net | total net R |
|---|---|---|---|---|
| 2018 | 164 | −0.1199 | −0.2283 | −37.4 |
| 2019 | 160 | +0.0766 | −0.0272 | −4.4 |
| 2020 | 160 | +0.0174 | −0.0450 | −7.2 |
| 2021 | 164 | +0.1661 | +0.0977 | +16.0 |

Three of four years are negative net. One year, 2021, is positive net, and it is not enough to carry the rest.

## 7. Cost sensitivity

| spread, points | net per trade | t |
|---|---|---|
| 0.0 | +0.0349 | 0.83 |
| 0.3 | −0.0080 | −0.19 |
| 0.6 (baseline) | −0.0509 | −1.20 |
| 1.2 | −0.1366 | −3.21 |
| 2.0 | −0.2510 | −5.82 |

Even at a zero spread the strategy does not clear zero with any confidence. At a third of the baseline spread it is already negative.

## 8. The optimistic same-bar row

Letting the trade survive the filling bar, which is the generous reading of the same-minute rule, moves the gross from +0.0349R to +0.0368R and the net from −0.0509R to −0.0490R. Only four trades out of 648 were affected. The row changes nothing.

## 9. One defect in the specification, found by the run

Gate 0 has no holiday test, and 18 trades fell on dates when the United States cash market was shut or closed early — 15 January, 19 February, 28 May, 3 and 4 July, 3 September, 22 and 23 November and their equivalents in later years. The CFD keeps printing on those dates, so a 09:30 range exists and the rules traded it.

Reported both ways so it cannot be read as a rescue:

| sample | trades | gross | net |
|---|---|---|---|
| as frozen, holidays included | 648 | +0.0349 | −0.0509 |
| holidays removed | 630 | +0.0301 | −0.0529 |

Removing them makes the result slightly worse. A holiday gate belongs in any future specification in this family.

## 10. What was not done

- Validation (2022-2023) and out-of-sample (2024-2025) were not opened. Not one bar of either was counted.
- The FundingPips pass-probability comparison was not run: K4 is conditional on surviving K2, and K2 fired.
- The US-close exit variant (S1 in the specification) was **not tested**. Testing it now would be a different strategy chosen after seeing this one fail, which is the thing the preregistration exists to prevent. If it is wanted, it is a separate specification with its own kill criteria, run on its own development period.
- Nothing in Strategy A was touched, and C was not combined with it.

## 11. Provenance

Prices: HistData SPXUSD one-minute, corrected to New York time as specified in section 4 of the specification. Trades and metrics: /downloads/spx/dev_trades.pkl, dev_metrics.json, dev_metrics_nohol.json, reproducible from runC2.py, metrics2.py and opt.py on that panel. Cost baseline and commission: the programme's FundingPips cost model of 8 December 2026; index commission is nil on the Standard account.
