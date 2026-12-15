# Documented anomaly round: what survives, what fails, what we cannot test

Run 7 December 2026. Monthly data, 21 currencies, 1999-2026. All returns are long-short
excess returns in USD, gross of costs unless stated. Newey-West t-stats (6 lags).

---

## Bottom line

1. **Carry is the only documented effect that shows up, and it shows up properly.**
   3.99%/yr long-short, Sharpe 0.53, t = 2.80 over 345 months (1998-2026). The anatomy is
   the one the literature describes: +5.55%/yr from interest accrual, -1.74%/yr from spot
   (high yielders depreciate a little), skew -0.95, and the two crash months are Oct 2008
   (-12.8%) and Mar 2020 (-9.5%). A within-month permutation null puts p < 0.0005 on the
   ranking information.
2. **It is a replication, not a discovery, and it does not clear our multiple-testing bar.**
   39 tests tonight, Bonferroni threshold |t| > 3.22. Carry's 2.80 does not clear it.
   Deflated Sharpe 0.45 against an expected maximum of 0.55 across 39 trials.
3. **Momentum is dead in the last 25 years but was real before.** Time-series momentum on
   nine currencies: 3.42%/yr, t = 2.94 in 1976-1998; 1.44%/yr, t = 1.22 in 1999-2024.
   Cross-sectional currency momentum is flat over the full sample (0.14%/yr, t = 0.12).
4. **Value is weak, seasonality is nothing.** Value 2.63%/yr, t = 1.52. No month-of-year,
   turn-of-month or day-of-week effect survives 12/1/5 tests.
5. **None of this funds the challenge.** At the risk level the 10% max loss allows
   (4% annualised vol) carry earns 2.1%/yr. At 10% vol it earns 5.3%/yr with a -16.8% worst
   month. There is no version of a Sharpe-0.5 portfolio that produces +8% inside a month
   without breaking a 10% drawdown.

---

## 1. Data: what we actually had

The 8-pair daily and M1 files from earlier rounds are **not in this workspace**. Each task
agent gets its own `/downloads`; mine was empty. So this round does not use them, and every
number below comes from a panel I rebuilt from source:

| Input | Source | Coverage | Notes |
|---|---|---|---|
| Spot FX, daily | FRED H.10 (noon buying rates) | 21 currencies, 1999-01-04 to 2026-11-23, 3.9% of days missing (holidays) | USD per unit of foreign currency throughout |
| 3-month interbank rates | FRED OECD `IR3TIB01…M156N` | 14 currencies + USD, monthly to 2026-10 | carry signal |
| Policy rates | FRED OECD `IRSTCI01…M156N` | adds BRL, INR (16 total) | robustness variant only |
| CPI | FRED OECD `CPALTT01…M659N` | 13 currencies + USD | 5-year real exchange rate for value |

Universe: EUR GBP JPY AUD NZD CAD CHF SEK NOK DKK MXN ZAR KRW CNY (14, carry) plus BRL INR
(16, carry robustness); all 21 for momentum. That is narrower than the literature (Lustig et
al. 35, Menkhoff et al. 48) and it matters: the carry return lives in the high-yielders, and
we have four of them (MXN ZAR KRW CNY) plus BRL/INR in the policy variant.

**What we do not have:** forward points. Carry here is an interest-rate-differential proxy,
not the forward discount the papers use. Direction and ranking are preserved; the level of
the premium is not exact. Everything else in this report is price or CPI based.

## 2. Method

Monthly, month-end signals, held one month, no lookahead. Portfolio sorts into thirds,
equal weight, long top / short bottom, benchmarked against the universe itself (equal-weight
basket long vs USD) rather than a synthetic random walk. Newey-West t-stats. Variants counted
and reported. Costs: name turnover is ~3%/month, so at 3bp round-trip the drag is ~0.01%/yr,
i.e. irrelevant at this horizon; the binding constraint is risk, not cost.

## 3. Results

### 3.1 Carry (14 currencies, thirds, monthly)

| Period | %/yr | Vol | Sharpe | t | Max DD |
|---|---|---|---|---|---|
| 1998-02 to 2026-10 | 3.99 | 7.6 | 0.53 | 2.80 | -31.7 |
| 1999-2024 | 3.70 | 7.6 | 0.49 | 2.42 | -31.7 |
| 2015-2024 (our ten years) | 3.01 | 6.9 | 0.44 | 1.43 | -16.0 |
| 1999-2003 | 7.68 | 7.2 | 1.06 | 2.82 | -7.4 |
| 2004-2007 | 5.23 | 7.4 | 0.71 | 1.66 | -10.4 |
| 2008-2011 | -1.92 | 10.5 | -0.18 | -0.32 | -29.3 |
| 2012-2015 | 2.23 | 6.9 | 0.32 | 0.71 | -10.7 |
| 2016-2019 | 4.76 | 6.3 | 0.76 | 2.17 | -4.0 |
| 2020-2024 | 3.32 | 6.7 | 0.49 | 0.93 | -15.1 |
| 2020-2026 | 4.53 | 6.1 | 0.74 | 1.65 | -15.1 |

Decomposition: interest leg +5.55%/yr (t = 22.7), spot leg -1.74%/yr (t = -1.22).

Variants: G10 only 2.34%/yr, Sharpe 0.33, t = 1.74 (the effect needs EM). 16-currency
policy-rate version 4.54%/yr, t = 2.95. Signal lagged one extra month 4.38%/yr, t = 3.23
(so the OECD publication lag is not creating the result). Extreme 2-of-14 sort 4.89%/yr,
t = 2.44. Inverse-vol weights 3.78%/yr, Sharpe 0.54. Vol-targeted to 8% 4.55%/yr, Sharpe
0.54. Removing the best five months leaves 3.08%/yr, t = 2.08.

**On the five USD legs that make up the 8-pair set (EUR GBP CHF AUD CAD): 0.35%/yr, t = 0.30.**
Carry does not exist in his instrument list. It exists in the crosses he does not trade.

### 3.2 Cross-sectional momentum (currency version)

| Variant | %/yr | Sharpe | t |
|---|---|---|---|
| 12-1, 21 ccy, full | 0.14 | 0.02 | 0.12 |
| 12-1, 21 ccy, 2015-2024 | -0.41 | -0.07 | -0.23 |
| 6-1, 21 ccy, full | 0.77 | 0.12 | 0.77 |
| 6-1, 21 ccy, 2015-2024 | 0.01 | 0.00 | 0.01 |
| 12-1, 14 ccy, full | 0.30 | 0.04 | 0.24 |
| 6-1, 14 ccy, full | -0.08 | -0.01 | -0.07 |

Failed. Not underpowered: 300+ monthly observations, and the same construction found the
effect in the pre-1999 sample (below).

### 3.3 Time-series momentum (replication of Moskowitz-Ooi-Pedersen)

| Sample | 12-month | 6-month |
|---|---|---|
| 9 ccy, 1976-1998 | 3.24%/yr, t = 2.74 | 3.42%/yr, t = 2.94 |
| 9 ccy, 1999-2024 | 0.28%/yr, t = 0.21 | 1.44%/yr, t = 1.22 |
| 21 ccy, 1999-2026 | 0.69%/yr, t = 0.69 | 1.08%/yr, t = 1.31 |
| 21 ccy, 2015-2024 | -0.07%/yr, t = -0.06 | 0.07%/yr, t = 0.07 |

This is the most useful failure in the round. The documented effect is in our data where the
literature found it and gone in the last 25 years. It is the same family as the MA rules that
died at the null gate, and it now has a reason rather than just a verdict.

### 3.4 Value (5-year real exchange rate, 13 currencies)

2.63%/yr, Sharpe 0.38, t = 1.52, 245 months (2003-2025). 2015-2024: 2.79%/yr, t = 1.19.
Right sign, no significance.

### 3.5 Carry + value (documented combination)

50/50 on z-scores, 13 currencies, 2003-2026: **3.85%/yr, Sharpe 0.56, t = 2.53, max DD -20.1**.
Carry alone on the same universe and window: 2.74%/yr, Sharpe 0.34, t = 1.62. Correlation
between the two legs 0.81. Sub-periods: 2003-2010 3.51%/yr, 2011-2018 2.43%/yr,
2019-2026 5.66%/yr. It beats carry on the same universe (Sharpe 0.56 vs 0.34) and cuts the
drawdown in half, but it is a post-hoc combination of two signals chosen after seeing both,
and its t = 2.53 does not clear the bar either. Treat it as a hypothesis to test forward.

### 3.6 Seasonality

Month-of-year on the equal-weight 21-currency basket (bp per month, 28-29 observations each):
December +70 (t = 2.59), April +54 (t = 1.79), August -54 (t = -2.07), May -62 (t = -1.47).
Twelve tests, so the threshold is ~3.1. Nothing survives.

Sell-in-May (Nov-Apr vs May-Oct): 1.42%/yr vs -2.72%/yr, difference 4.15%/yr, t = 1.75.
Turn-of-month (last business day plus first three): 1.83bp/day, t = 1.66, against -0.77bp/day
for the rest of the month. Day-of-week: Monday -1.50bp, t = -1.64, everything else under 0.4bp.

All of it is noise at this sample size.

### 3.7 Benchmark

Equal-weight 21-currency basket long vs USD: 0.69%/yr, Sharpe 0.11, t = 0.56 (1998-2026);
-1.76%/yr, t = -1.03 in 2015-2024. The universe itself is a coin flip, which is the right
benchmark for these tests.

## 4. Multiple-testing ledger

39 tests run tonight: 9 carry variants, 8 cross-sectional momentum, 8 time-series momentum,
4 long-sample momentum, 1 value, 1 combination, 12 month dummies, 1 turn-of-month, 5
day-of-week (the last three reported as families). Bonferroni threshold at 5%: **|t| > 3.22**.

| Test | t | Verdict |
|---|---|---|
| Carry 14 ccy | 2.80 | below bar |
| Carry, 16 ccy policy proxy | 2.95 | below bar |
| Carry, signal lagged a month | 3.23 | at the bar |
| Carry + value | 2.53 | below bar, post-hoc |
| Everything else | < 2.5 | fails |

Deflated Sharpe (Bailey / Lopez de Prado), using the dispersion of the 39 trial Sharpes
(sd 0.25): carry 0.45, combination 0.52, against an expected maximum of 0.55 under the null
across 39 trials. In plain terms: our best result is about what the luckiest of 39 random
strategies would have produced. The reason to keep carry is not tonight's t-stat, it is that
decades of independent published evidence predicted its sign, its magnitude, its interest/spot
split and its crash profile, and we found all four.

## 5. What we could not test, and why

| Effect | Status | Why | What would unlock it |
|---|---|---|---|
| Carry with true forward points | **Proxy only** | no forward/swap data | forward points or swap rates (Refinitiv, Bloomberg, or a broker's historical swap table) |
| Equity momentum, value, low-vol | **Not tested** | no survivorship-free equity universe; a handful of index series cannot support cross-sectional sorts | Ken French library (free, monthly, 1926+, reachable), CRSP/Compustat for a proper universe |
| Currency carry on a 35-48 currency universe | **Partial** | FRED H.10 covers 21; no PLN CZK HUF ILS CLP COP IDR PHP | BIS or IMF IFS spot rates, or a paid FX history |
| Intraday anything | **Not tested** | M1 files from earlier rounds are not in this workspace | the 8-pair M1 archive transferred into a task workspace |
| Carry on the user's 8 pairs | **Tested and failed** | 0.35%/yr on the five USD legs | not a data problem: the effect is not in G10 crosses |

## 6. What this means for the challenge

Carry at different risk targets, full sample:

| Target vol | Leverage | Mean | Worst month | Worst 12m | P(-10% DD inside a year) |
|---|---|---|---|---|---|
| 4% | 0.53x | 2.10%/yr | -6.7% | -13.0% | 4% |
| 6% | 0.79x | 3.16%/yr | -10.1% | -19.1% | 6% |
| 8% | 1.05x | 4.21%/yr | -13.5% | -24.9% | 9% |
| 10% | 1.32x | 5.26%/yr | -16.8% | -30.6% | 12% |
| 12% | 1.58x | 6.31%/yr | -20.2% | -35.9% | 17% |

I also built a daily carry return series (monthly weights held through the month, daily spot
plus daily accrual, 1999-2026, 8.3% annual vol, 3.97%/yr) and ran the challenge rules on it:
phase 1 +8%, phase 2 +5%, static 10% max loss from phase start with floating included, 3%
daily loss, leverage fixed at entry, 2,000 random start dates, close-to-close daily data, no
costs. Indicative, not a replacement for the existing simulator.

| Horizon | Vol | Pass P1 | Pass both | Breach |
|---|---|---|---|---|
| 45 days (his goal) | 10% | 1.9% | 0.0% | 4.5% |
| 45 days | 12% | 8.5% | 0.2% | 7.3% |
| 45 days | 15% | 17.2% | 0.8% | 20.2% |
| 90 days | 12% | 28.2% | 3.3% | 16.2% |
| 1 year | 10% | 56.0% | 23.5% | 25.3% |
| 1 year | 12% | 62.4% | 32.1% | 35.4% |
| 1 year | 15% | 62.0% | 34.9% | 55.8% |

Read plainly: carry can pass both phases if it is given a year, at roughly 1-in-4 odds of
breaching on the way. It cannot pass them in 45 days at any leverage that survives the daily
loss limit. The 45-day clock is his own goal, not the firm's, and this is the number that says
whether that goal is compatible with a Sharpe-0.5 edge.

## 7. Files

- `monthly_returns.csv`: monthly log returns for carry, carry+value, value, momentum, basket
  (1998-02 to 2026-11). Feed these into the existing challenge simulator.
- `anomalies.png`: cumulative curves for the same series.
- `carry_daily_returns.csv`: daily long-short carry returns, 1999-2026, for the challenge simulator.

---

# Addendum: the tradeable subset (G10 only)

FundingPips 2 Step Standard carries no EM at all, so the 14-currency carry universe is not
tradeable. Re-run on the seven currencies that can be built from the 7 majors and 21 G10
crosses (EUR GBP JPY AUD NZD CAD CHF): thirds of seven, two long and two short, monthly,
equal weight. Value uses the same seven with CPI (euro-area HICP, Australian and NZ quarterly
CPI interpolated).

## Monthly results

| Strategy | Sample | %/yr | Vol | Sharpe | t | Max DD |
|---|---|---|---|---|---|---|
| G10 carry | 1999-08 to 2026-05 | 2.94 | 9.0 | 0.33 | 1.66 | -45.2 |
| G10 value | 2003-11 to 2025-02 | 1.25 | 7.2 | 0.17 | 0.69 | -24.7 |
| G10 carry + value | 1999-08 to 2026-05 | 3.39 | 7.6 | 0.45 | 2.35 | -26.3 |

G10 carry by era: 7.62%/yr, t = 2.74 (1999-2007); -0.85%/yr, t = -0.19 (2008-2015);
2.08%/yr, t = 1.31 (2016-2026). Worst month Oct 2008 -12.6%. Combination by era: 5.03
(t = 1.97), 1.67 (0.52), 3.39 (1.87); worst month Jan 2015 -7.9%, the SNB depeg.

So the tradeable version is a third weaker than the EM-inclusive one and its drawdown is
half as large again: -45% against -32%.

## Challenge simulation, 2,000 random starts, daily returns

| Strategy | Vol | Window | Daily limit | Pass P1 | Pass both | Breach |
|---|---|---|---|---|---|---|
| G10 carry | 10% | 45d | 3% | 2.1% | 0.1% | 7.4% |
| G10 carry | 10% | 45d | 5% | 2.2% | 0.1% | 2.5% |
| G10 carry | 12% | 45d | 3% | 4.9% | 0.5% | 13.2% |
| G10 carry | 12% | 45d | 5% | 5.2% | 0.5% | 5.8% |
| G10 carry | 15% | 45d | 3% | 11.6% | 1.0% | 18.0% |
| G10 carry | 15% | 45d | 5% | 12.4% | 1.3% | 10.1% |
| G10 carry | 10% | 1y | 3% | 34.4% | 11.6% | 25.5% |
| G10 carry | 10% | 1y | 5% | 36.8% | 12.6% | 14.2% |
| G10 carry | 12% | 1y | 3% | 39.3% | 18.3% | 42.6% |
| G10 carry | 12% | 1y | 5% | 43.3% | 20.0% | 26.5% |
| G10 carry | 15% | 1y | 3% | 45.7% | 25.6% | 49.8% |
| G10 carry | 15% | 1y | 5% | 50.9% | 27.8% | 37.1% |
| G10 value | 10% | 45d | 3% | 5.3% | 0.0% | 4.8% |
| G10 value | 10% | 45d | 5% | 5.4% | 1.5% | 1.2% |
| G10 value | 12% | 45d | 3% | 6.9% | 0.4% | 6.3% |
| G10 value | 12% | 45d | 5% | 8.4% | 1.7% | 2.9% |
| G10 value | 15% | 45d | 3% | 13.7% | 1.5% | 12.9% |
| G10 value | 15% | 45d | 5% | 14.4% | 2.9% | 6.4% |
| G10 value | 10% | 1y | 3% | 45.7% | 8.8% | 22.0% |
| G10 value | 10% | 1y | 5% | 46.0% | 12.1% | 18.5% |
| G10 value | 12% | 1y | 3% | 54.2% | 13.0% | 34.1% |
| G10 value | 12% | 1y | 5% | 57.6% | 19.0% | 27.9% |
| G10 value | 15% | 1y | 3% | 61.8% | 31.0% | 43.9% |
| G10 value | 15% | 1y | 5% | 63.0% | 35.1% | 38.2% |
| G10 carry+value | 10% | 45d | 3% | 3.2% | 0.1% | 8.3% |
| G10 carry+value | 10% | 45d | 5% | 3.2% | 0.1% | 2.9% |
| G10 carry+value | 12% | 45d | 3% | 7.4% | 0.5% | 11.9% |
| G10 carry+value | 12% | 45d | 5% | 7.5% | 0.5% | 5.1% |
| G10 carry+value | 15% | 45d | 3% | 13.6% | 1.5% | 18.7% |
| G10 carry+value | 15% | 45d | 5% | 14.7% | 1.5% | 8.9% |
| G10 carry+value | 10% | 1y | 3% | 41.0% | 17.3% | 32.3% |
| G10 carry+value | 10% | 1y | 5% | 44.9% | 19.3% | 20.0% |
| G10 carry+value | 12% | 1y | 3% | 47.6% | 24.5% | 41.6% |
| G10 carry+value | 12% | 1y | 5% | 51.8% | 27.4% | 29.6% |
| G10 carry+value | 15% | 1y | 3% | 54.8% | 29.9% | 50.7% |
| G10 carry+value | 15% | 1y | 5% | 58.8% | 33.1% | 42.1% |

## The direct answer

**No. There is no configuration on the tradeable universe where clearing both phases is
materially above the breach rate.** Breach is at or above the both-phases rate in 35 of the
36 cells. The single exception is value at 10% vol over 45 days with a 5% daily limit, where
both is 1.5% against a 1.2% breach: a 0.3-point edge on a 1.5% base, well inside sampling
error at 2,000 draws (se about 0.3 points), and not a configuration anyone would run.

The best serious cell is carry + value at 10% vol with a 5% daily limit: 19.3% both against
20.0% breach, a ratio of 0.96. Most cells are far worse: at 15% vol with a 3% daily limit the
combination passes both 29.9% of the time and breaches 50.7% of the time.

The 5% daily limit does help, and it helps exactly where you said the 3% was binding: it
halves breaches in the low-vol rows (carry at 10% vol, 1 year: 25.5% to 14.2%). It does not
move the pass side at all, so it improves the ratio without ever inverting it.

The 45-day goal is not reachable in any cell. The best 45-day both-phases figure anywhere in
the table is 2.9% (value at 15% vol, 5% daily), against a 6.4% breach.

Swing add-on: the evaluation phases are unaffected, so everything above stands for P1 and P2.
On the funded account, carry and value are both multi-week holds and would need the add-on;
the doubled commission is immaterial at this turnover (about 0.4 position changes per year
across eight names), and 1:30 leverage does not bind a 10%-vol carry book, which runs around
1.3x notional. The add-on is not the obstacle. The pass-to-breach ratio is.
