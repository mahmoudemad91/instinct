# Candidate B, development result. The kill criterion fires.

Run 8 December 2026, 21:26 EET. Development period only, 2009-03-01 to 2016-12-31. Nothing was
struck from the frozen specification, so the table ran exactly as written.

Code: `engine.py` and `run_all.py` in `/downloads/candB/`, reading `/downloads/xau_hist/xau_m5_hist.parquet`
(1,247,531 M5 bars, 2009-03-15 to 2026-11-13, built by `build4.py`). Specification revision 21:21 EET.

**Validation and out-of-sample were not opened, not even to count bars.** The preregistered kill
criterion fires on development, so the family closes here. That is the whole point of writing it
down first.

---

## The three numbers that decide it

**Gate 0, the per-year break-hour check.** Passed in substance, with the residue stated rather than
tidied. Across 798 weekday dates in March and July of 2009 to 2026, the daily break resumes at 23:00
UTC on US-winter dates and 22:00 UTC on US-summer dates: 546 dates exact, 19 within fifteen minutes,
3 one-hour anomalies, and 230 dates with no usable break window at all. The three anomalies are 13,
21 and 29 March 2023, inside the archive already flagged as degraded. **No year shows a systematic
one-hour shift, and no date anywhere sits between fifteen and forty-five minutes off**, which is the
signature a wrong conversion would leave. Two independent checks agree: the last bar of the week and
the first bar of the week land at 16:55 and 18:00 New York in every one of the eighteen years, in
both seasons, with a handful of 2023 readings off for the same degraded-archive reason, and the
2020-2025 overlap with the independent M15 file is identical to the cent in every month. The break itself is irrelevant to the strategy: the session is 08:00 to 17:00 New York
and never touches it.

**Cost per R.** Median **41.2%**, mean 41.7%, interquartile 26.8% to 56.8%. Median stop distance
$0.51 an ounce. The prior in section 9 said the family would need an unusually large gross edge to
survive above about 20%; it landed at twice that.

**Expectancy.** 1,770 trades, net **-0.393R** per trade, gross **+0.0245R**, day-clustered t
**-3.355**. The gross edge is statistically nothing (t +0.21). The kill criterion fires on both
limbs: negative net expectancy, and t far below 2.

So the answer is not that the rules are wrong or that the sample is small. It is that this candidate
has no gross edge to begin with, and then pays 41% of R to enter. The cost sentence in the
specification was arithmetic on an estimate. This is the measurement, and it came out worse than the
estimate, not better.

---

## 1. Trade count and session coverage

| | |
|---|---|
| Trades | 1,770 |
| Sessions in the period | 2,019 |
| Sessions excluded by the 80% coverage rule | 66 |
| Trades per session | 0.88 |
| Share of sessions with a trade | 79.4% |
| Orders placed | 2,171 |
| Fill rate | 81.5% |
| Orders expired unfilled at 16:45 | 386 |
| Orders cancelled by an H1 filter flip | 8 |
| Orders cancelled by invalidation | 0 |

Above the 200-trade minimum, so this is a finding and not an insufficient sample.

## 2. Expectancy

| | net | gross |
|---|---|---|
| Mean per trade, R | **-0.393** | **+0.0245** |
| Day-clustered t | **-3.355** | +0.21 |
| Naive t | -3.359 | +0.21 |
| Profit factor | 0.704 | 1.026 |
| Win rate | 8.7% | 9.1% |
| Total, R | -695.1 | +43.4 |

The win rate is 8.7% because the stop is tight and there is no target: 90.8% of trades end at the
stop (804 of them on the entry bar itself), and 9.2% run to the session close. The distribution is
badly skewed, with a 95th percentile of +6.18R gross and a 5th of -1.12R.

## 3. Sharpe, drawdown, and the daily distribution

| | |
|---|---|
| Sharpe on daily R, annualised | -1.33 |
| Peak-to-trough drawdown | 711.2R |
| Daily mean | -0.433R |
| Daily sd | 5.185R |
| Daily 1st percentile | -3.29R |
| Daily 5th percentile | -2.84R |
| Daily skew | +6.93 |
| Worst day | -3.51R |
| Best day | +69.97R |

At the capped size one R is 0.75% / 5.185 = **0.145% of equity**, so the worst day is -0.51% of
equity and the pointwise ceiling holds by construction. The best day is +10.1% of equity, which is
what a 6.9 skew looks like in money.

## 4. Performance by year

| year | trades | net expectancy, R | gross expectancy, R | median cost per R | win rate |
|---|---|---|---|---|---|
| 2009 | 175 | +0.007 | +0.433 | 43.0% | 11.4% |
| 2010 | 237 | -0.664 | -0.247 | 39.3% | 6.8% |
| 2011 | 234 | -0.608 | -0.245 | 33.5% | 5.1% |
| 2012 | 237 | -0.276 | +0.108 | 37.1% | 8.9% |
| 2013 | 228 | -0.962 | -0.568 | 38.7% | 4.4% |
| 2014 | 219 | -0.122 | +0.330 | 47.2% | 13.2% |
| 2015 | 207 | -0.115 | +0.337 | 45.7% | 11.6% |
| 2016 | 233 | -0.263 | +0.194 | 45.7% | 9.4% |

Not one year is positive net of cost. Four of eight are positive gross, four negative, which is the
same nothing the t statistic reports.

## 5. Execution sensitivity

Every row is a full re-run of the frozen rules with one assumption moved. None rescues the candidate.

| variant | trades | net R | gross R | day-clustered t | median cost per R |
|---|---|---|---|---|---|
| Base, $21.00 round turn | 1,770 | -0.393 | +0.025 | -3.355 | 41.2% |
| Cost $27.20, week average | 1,770 | -0.516 | +0.025 | -4.406 | 53.3% |
| Cost $33.10, Asian live | 1,770 | -0.633 | +0.025 | -5.405 | 64.9% |
| Fill on two ticks of penetration | 1,768 | -0.407 | +0.010 | -3.494 | 41.2% |
| Fill only on a close through the level | 1,628 | -1.136 | -0.716 | -18.930 | 41.2% |
| Entry at the near edge, first touch | 1,879 | -0.320 | -0.063 | -3.713 | 24.1% |
| Entry at the far edge, full fill | 320 | -0.884 | -0.129 | -2.025 | 79.7% |
| Stop at a flat 1 x ATR20 | 1,770 | -0.135 | +0.048 | -1.844 | 17.1% |
| Same-bar fill and stop, trade survives the bar | 1,770 | -0.497 | -0.080 | -3.597 | 41.2% |
| Prices rounded to the tick | 1,770 | -0.415 | +0.003 | -3.603 | 41.2% |

Two rows are worth a sentence each. The pessimistic same-bar reading is not what kills the result:
letting the trade survive that bar makes it **worse**, at -0.497R. And the only row that comes near
break-even, the flat 1 x ATR stop, gets there by cutting cost per R to 17.1% while its gross edge
stays at +0.048R with t -1.84, which is still nothing.

## 6. Inactivity

The longest gap between trading days is 7 calendar days. No 30-day gap occurs in development, so the
firm's inactivity breach is not a live risk for this candidate at this trade frequency.

## 7. Two things the run found in the specification itself

**The invalidation rule never fires.** Rule 4.7(3) cancels an order when a bar closes beyond the far
edge of the zone. Under the fill test in 4.10, any bar that closes beyond the far edge must first
have traded through the limit, and it fills on that bar before the close is examined. Across 2,171
orders the invalidation clause cancelled exactly zero. It is not a bug in the code, it is what the
two rules say when read together, and it is worth knowing that the clause is inert.

**The mid-zone limit is not always a tradeable price.** The midpoint of two prices quoted in cents
can land on a half cent. The base run takes it as written; the rounded variant above shows the
effect, -0.415R against -0.393R. It does not move the verdict.

## 8. What was not run

Validation, 2017 to 2021. Out of sample, 2022 to the last complete month. The bootstrap, the
challenge simulation, the pass-probability comparison against A, and the platform-day bucketing in
section 8 of the specification. The kill criterion in parameter 27 closes the family on development,
so none of those open.

## 9. Reproducing it

`/downloads/candB/engine.py` is the rule implementation and `/downloads/candB/run_all.py` produced
every number above. Trade-level output is `/downloads/candB/dev_trades_base.csv`, one row per trade
with the formation time, entry, stop, R, exit, exit reason and both R figures. The gate 0 script is
`/downloads/candB/gate0_final.py` and the conversion proof is `/downloads/candB/weekanchor.py`.
