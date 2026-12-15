# Everything tested, and the number that killed it

13 closed, 2 survived. Figures from runs completed on 8 December 2026.

Every family and candidate put through the programme, with the figure that closed it. If a new idea belongs to one of these rows, read the number before spending a week on it.

## 1. What survived

### The London opening-range breakout book

GBPUSD and GBPJPY, M1 data, 2005-2025.

- Net per trade: +0.0608R
- Gross / cost: +0.1021R / 0.0413R
- Daily Sharpe: 0.73
- t statistic: 3.40, day-clustered
- 2005-2014: +0.0582R at Sharpe 0.72
- 2015-2025: +0.0632R at Sharpe 0.74

2008 was its best year: +73.3R, Sharpe 1.82, worst day -2.12R. The worst day in 21 years was -5.625R on 5 August 2014, when both legs stopped.

### The buffer sizing rule

Sizing daily risk against the static 10% floor.

The 10% maximum loss is a static floor, so the room below grows as the account gets ahead. Size daily risk in proportion to the square root of the remaining buffer to the floor, capped at 2x. At a matched 10% death budget that raises the 60-day pass rate from 13.5% to 24.6%. Calibrated on 2005-2014 and scored on 2015-2025 without re-fitting.

- Pass rate, matched budget: 13.5% constant, 24.6% buffered
- Out of sample: 16.6% constant, 25.1% buffered
- Exponent: 0.5, inside both fitted plateaus
- Cap: 2x

It is a barbell: the worst 1% of outcomes improves from 86.5 to 90.0 and the 95th percentile from 107.5 to 116.8, but the median ends lower at 96.6 against 99.4. It does not change the Sharpe the book needs.

## 2. The target, and why it is out of reach

A 70% pass in 60 days needs a daily Sharpe of 2.9; 50% needs 2.25. The book is 0.73.

- For a 70% pass: daily Sharpe 2.9
- For a 50% pass: daily Sharpe 2.25
- The book: daily Sharpe 0.73

Both available levers, halving cost or lifting gross 20%, are the same lever and each gives 1.34x, which moves the pass from 10.2% to 13.2%. What holds it down is structural: the challenge asks for 13% in 60 days against a 10% floor, which is 1.3 times the entire risk budget in 60 days. Searching harder does not change that.

## 3. The closed list

One row each, with the number that closed it. The rows are numbered so you can name one in conversation.

1. **Time-series trend, 42 markets, 2005-2025.** Killed by **0.21 Sharpe out of sample**.
   Best of ten cells 0.39 in sample and 0.21 out of sample. Six of ten cells negative out of sample, median 0.02. Correlation to the opening-range book is -0.001, but adding 15% weight moves the median pass from 595 to 720 days.

2. **Cross-sectional momentum, same 42 markets, 16 cells.** Killed by **0.046 median out-of-sample Sharpe**.
   Half the cells negative out of sample, and the walk-forward selection winner scored -0.305 out of sample.

3. **52-week-high proximity, 27 markets.** Killed by **491 days, no signal at all**.
   Walk-forward winner 0.364 in sample and 0.495 out of sample at t 1.67, and it did improve the joint pass from 600 to 487 days. Closed anyway: a random nine-name control with no signal matched it at 491 days, plain equal-weight beta matched it at 493, and a single long S&P position beat it at 385. The ranking was decoration on a beta position.

4. **Overnight drift on US indices.** Killed by **7.4% drift against a 2.167% swap**.
   The S&P earned 7.4% a year overnight over 2015-2025 at t 3.72, and the 2.167% annual swap charge is the same size as the drift. At 1x it nets +5.2% at Sharpe 0.74, at 2x it is -0.42, at 4x it is -4.99. The whole net edge is 2015-2019 and flat since.

5. **Six intraday mechanisms: opening-range fade, first-hour reversal, session-close drift, volatility expansion, index opens, crypto range.** Killed by **all negative after cost**.
   Session-close drift is dead by arithmetic: the last hour's range is about 15bp against a 1.5 to 2bp round turn, so a one-bar hold cannot pay for itself whatever the signal says.

6. **Crypto opening range, BTC and ETH.** Killed by **-0.006R out of sample at t -0.23**.
   Positive in sample, negative out of sample, and no cell of the grid held up.

7. **Cross-sectional reversal across 18 equity indices.** Killed by **two thirds gone at the next open**.
   Pooled Sharpe 1.54, but a timezone artefact. Every block whose markets close within a couple of hours of each other is negative, and entering at the next open instead of the signal close removes two thirds of it.

8. **Entry filters on the opening-range book, 40 cells.** Killed by **1 of 40, by +0.0008R a day**.
   Fitted on 2005-2014 and frozen before scoring 2015-2025. One of 40 beat the unfiltered book, by +0.0008R per day.

9. **The 588-cell intraday grid, 33 instruments by 6 windows by 4 mechanisms, all flat by the close.** Killed by **median cell negative before costs**.
   Twenty cells survived at t above 1.5 against about eight expected by chance. Honest out-of-sample portfolio Sharpe 1.32 at cell level and 0.78 at instrument level.

10. **The 4pm London fix reversal.** Killed by **0.24bp gross, 1.16 to 1.40bp cost**.
    The pre-fix pressure is flat at t 0.74 and the post-fix drift decayed to nothing after 2020. The tradeable version grosses 0.24bp against 1.16 to 1.40bp of honest cost at that hour.

11. **Tokyo fix reversal, Krohn, Mueller and Whelan, Journal of Finance 2024.** Killed by **-0.22bp at t -1.07, wrong sign**.
    Not present in 2015-2024, and the sign is against the paper. USDJPY into the fix is -0.22bp at t -1.07 where the paper needs appreciation. Their own trade compounds one dollar into 0.93 in this sample against their reported 12.

12. **JPY London breakout, USDJPY and EURJPY, M5 and M15.** Killed by **t -0.19 to +0.11 in 2015-2019**.
    It died in 2015-2019 at t -0.19 to +0.11, and the reported 2024-2025 half is zero at t 0.03 to 0.26. Buy-and-hold beat every cell per unit of drawdown: USDJPY at +44.3% with a 15.7% maximum drawdown against their +43.0% at 40.5%. The gross edge of 1.3 to 2.0bp is smaller than the 1.0 to 2.1bp realistic entry cost.

13. **The GitHub USDJPY swing strategy.** Killed by **-0.11R at t -1.45, honestly entered**.
    A lookahead bug. The signal is built on the H1 bar's open timestamp but its conditions use that bar's close, high and RSI, and the engine enters at the first tick after the timestamp, an hour before the signal exists. Entered honestly it loses -0.11R per trade in 2022-2025 at t -1.45 and -0.08R over 2005-2019 at t -2.63, before any cost.

## 4. Why they failed, and what generalises

- **Holding period decides the tail, not the signal.** Flat-by-close books run worst days of 1.2 to 3.2 sigma; books that hold overnight run 6 to 10. The static 10% floor sizes a book by its tail, so an overnight book gets cut before its correlation is allowed to matter.

- **Adding uncorrelated books does not rescue the pass rate.** Portfolio Sharpe saturates at the single-book Sharpe divided by the square root of the average pairwise correlation: 1.74 at correlation 0.1, 1.23 at 0.2. Reaching 2.9 at any number of books needs average pairwise correlation below 0.036. Measured is 0.1 to 0.2.

- **The 3% daily rule does not bind for one book.** It binds hard once several flat-by-close books are stacked, because they all stop out on the same day. At 28 books the portfolio Sharpe reaches 2.9 and the pass rate is 34.6%, not the 72% the single-book curve implies.

- **Cost is tied to range width, so it does not mark the bad trades.** Correlation between cost per trade and net per trade is -0.011.

- **The economics.** At a 13.5% pass rate on the $10,000 two-step, expected fee spend per funded account is about $467 counting resets, against an industry-reported average payout of 4% of plan size, which is $400. Industry data: about 14% of challenge accounts get funded and roughly 7% ever take a payout.

## 5. The method

Your checklist, written on 8 December 2026, with three additions that came out of the failures.

### Your checklist

- Signal timing: no information available after the decision timestamp.
- Entry at the first executable price after the signal.
- Stops with an explicit, unambiguous interpretation.
- Data from an independent source.
- History across multiple distinct market regimes.
- Selection bias corrected for every tested configuration.
- Costs from actual bid/ask, commission, slippage and swaps.
- A benchmark against buy-and-hold and exposure-matched alternatives.
- The prop firm's intraday equity drawdown and aggregate risk.

### The three additions

- **The ambiguity grid.** Test the plausible readings of every ambiguous rule against each other before testing the strategy. The GitHub candidate swung a full R per trade between two reasonable readings of its stop: -0.365R with the stop above the signal candle high, +0.518R with the stop at the close plus 1.2 ATR.

- **Benchmark per unit of drawdown.** Not per unit of return. The JPY breakout looked like a system on return and was a worse way to own the same move.

- **The artefact tell.** An edge that strengthens as the sample lengthens, or as the information per bar increases, is an artefact. A real effect holds its size or decays. The lookahead version of the GitHub strategy rose from +0.388R in 2005-2009 to +0.600R in 2015-2019.

---

Every figure here comes from a run completed on 8 December 2026. Nothing on this page has been forward-tested or traded.
