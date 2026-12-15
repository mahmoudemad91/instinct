# The 16:00 London fix: literature, attenuation, and a specification

Prepared 11 December 2026, in response to the priority request. All sources read on 11 December 2026. Performance numbers are the authors' own and are recorded, not adopted.

## Verdict in one line

The reversal around the fix is well documented, but only in the pre-reform regime: the one study that spans the February 2015 widening reports that short-term price reversals around the fix "disappear from 2015 onwards", and the practitioner who traded the month-end version live reports the hit rate falling below 45% from 2018. No published study shows a systematic rule surviving the reform. A cell spent now tests a documented break, not a live edge.

---

## 1. The literature, with samples, instruments and stated magnitudes

### Melvin and Prins (2015), the origin of the tradable version

Michael Melvin and John Prins, "Equity hedging and exchange rates at the London 4 p.m. fix", Journal of Financial Markets 22 (2015) 50-72. Working version read: https://www.ecb.europa.eu/events/pdf/conferences/131216/Third_FX_Workshop_MELVIN_PRINS_Equity%20hedging%20and%20exchange%20rates%20Nov%202013.pdf (November 2013). Publisher record: https://doi.org/10.1016/j.finmar.2014.11.001

- Sample: 2004 to 2012, 8.66 years. Ten developed currencies (USD, EUR, JPY, GBP, CAD, AUD, SEK, NOK, CHF, NZD). Intraday returns from 5-minute TWAPs. NBFI order flow data 2005 to 2010.
- The mechanism, verbatim: "The benchmark exchange rate is primarily used to value international portfolios and fund managers want to trade at this benchmark price in order to ensure that they track the relevant benchmark with minimal tracking error. Its significance for our purposes is that most international fund managers hedge the foreign exchange exposure of their international equity portfolios at this point in the day." And: "they usually do not adjust their hedges every day, but only on the last fix of the month."
- The signal, verbatim: "an equity market appreciation over the month predicts a statistically significant depreciation in the currency in the hour leading up to the end of month fix. The implied magnitude is that a 10% equity appreciation leads to 14 basis points of currency depreciation."
- The reversion, verbatim: "this reversion effect is two times larger on end-of-month days than other days"; and "this depreciation at least partially reverts in the day following the fix."
- Order flow magnitudes, verbatim: "a 1% increase or decrease in the domestic equity market over the month results in trading by financial institutions of $2.5bn more US dollars, and about $0.5bn more Euros and Yen, on the last day of the month"; month-end NBFI flows run at 1.39 to 2.36 times the same weekday a week earlier.

### Evans (2018), the price-pattern evidence across many currencies

Martin D. D. Evans, "Forex trading and the WMR Fix", Journal of Banking and Finance (2018). Working version September 2016: https://faculty.georgetown.edu/evansm1/wpapers_files/JBFrev1.pdf

- Sample: 21 currency pairs, one decade.
- Finding, verbatim: "The volatility in spot rates observed immediately before the Fix is highly unusual... The incidence of these atypically large pre-Fix rate changes is particularly high at the end of each month. They appear to be pervasive across all currency pairs and throughout the decade covered by the sample."
- Finding, verbatim: "The empirical correlation between pre- and post-Fix price changes is significantly negative for many currencies, particularly on the last trading day of each month, and are large enough to support economically attractive trading strategies." Elsewhere: significant negative serial correlation across 18 currencies, and "economically important enough to support attractive trading strategies for 15 of the currency pairs (inclusive of transactions costs)."
- His interpretation is manipulation, not a risk premium: the pattern is "more consistent with collusive manipulation than competitive trading", and the banks were fined more than $5.6 billion. That matters for us: a manipulation-based effect has no reason to survive enforcement, which is the opposite of a premium-bearing mechanism.

### The reform and the attenuation evidence

FCA Occasional Paper 46, "Fixing the Fix? Assessing the Effectiveness of the 4pm Fix", Martin Evans, Peter O'Neill, Dagfinn Rime and Jo Saakvitne, October 2018. https://www.fca.org.uk/publication/occasional-papers/occasional-paper-46.pdf

- Data: 2012 to 2017, trader-level data on the reference venue, so it spans the reform on both sides.
- The reform, verbatim: "Prior to 15 February 15 2015 this was a 1-minute window: 3:59:30 to 4:00:30. The fix window is now a 5-minute period from 3:57:30 to 4:02:30 London local time."
- The attenuation, verbatim: "We find that short-term price reversals in prices around the fix decrease steadily throughout our sample period, and disappear from 2015 onwards. This coincided with changes in trading behaviour of several types of market participants, dealer banks began doing relatively less trading before the fix and more during the fix, the total trading volume of dealers that were subsequently fined for rigging decreased by one fifth, and direct trading costs in the largest currencies in our sample decreased by 5 to 10% relative to other times of the day."
- Liquidity after the widening, verbatim: "After the lengthening of the fix window in 2015, quoted spreads and price impact rose, while orderbook depth decreased. These aggregate effects coincided with changes in the trading patterns of participants, particularly an increase in 'aggressive' or 'liquidity-taking' trading behaviour of high frequency traders (HFTs) around the fix window."
- Execution cost for users, verbatim: the widening "reduced attainability (or tracking error) by a magnitude of between 2 and 5 times for the largest currencies in our sample. This significantly increases the tracking error of market participants, and thus trading costs, for those participants that use the benchmark for rebalancing purposes."
- Magnitude context it quotes from ITG (2014): "average returns of 10 to 25 basis points around the window", described as an economically significant implementation shortfall for asset managers, and it notes Cochrane (2015) arguing this remains a concern after the 5-minute extension.
- Related work it cites: Ito and Yamada (2017) find volume did not fall after the extension and became more evenly distributed within the window; Marsh et al. (2017) find inter-dealer trades have no price impact on average during the fix and that order flow is less directional in the fix than in other intraday periods.

### The practitioner record, and its own post-mortem

Brent Donnelly, "RIP: Month End Models", Spectra Markets, Rabbit Hole #5, 28 July 2022. https://www.spectramarkets.com/wp-content/uploads/2022/07/AMFX-Rabbit-Hole-5-RIP-Month-End-Models-28JUL22.pdf

- He traded it from 2006, discretionary and systematic. His rule, verbatim: "a. If S&P 500 is up more than 2.5% on the month, sell USD at 7am NY and exit at 11am (WMR fix). b. If S&P 500 is down more than 2.5% on the month, buy USD at 7am NY and exit at 11am (WMR fix)." Most profitable currencies: GBP, AUD, EUR, CAD. USDJPY is inverted relative to the model.
- The decay, verbatim: "The hit rate of that model is 62% overall but is sub-45% since 2018." And on why: Canadian hedging stopped after CPP's 2013 decision, and post-COVID funds began "spreading out the flow over a few days or at least a few fixings", hedging dynamically, or using 24 to 48 hour VWAPs.
- His remaining exception, verbatim: "the only strategy that will work will be one where you enter the trade much later (30 minutes before the fix, for example)", because "large flows targeting the benchmark will still move the market in the last thirty minutes before the fix"; but he adds that at 30 minutes "because of transaction costs, the 30-minute strategy doesn't work as well and has lower capacity".
- His prediction, which is testable: the USDJPY leg should keep working because Japanese pension hedging behaviour has not changed.

QIC (Queensland Investment Corporation), "Trading at London 4pm and the illusory benefits of maximum liquidity", 2021. https://edge.sitecorecloud.io/giclimited1-qiccom-prod-94af/media/Project/QIC/QIC/Knowledge-Centre/Thought-Leadership_PDFs/Trading-at-London-4pm-and-the-illusory-benefits-of-maximum-liquidity.pdf

- A 2021 measurement, i.e. post-reform, from the hedger's side: the AUD fix tends to occur at a price extreme of the 3:46 to 4:03 window, and the cumulative gap between the fix and the window TWAP co-moves with the MSCI World index.
- The conditional that matters for us, verbatim: "during the period of extreme market volatility during the COVID-crisis, prior equity returns became a clear predictor of the daily trading patterns into the AUD 4pm fix."
- So the flow effect did not vanish; it became episodic, concentrated in periods of large rebalancing need.

### Not obtained

"To fix or not to fix, the Fix: Reassessing the effectiveness of the 4 pm Fix. A pre-registered study", Pacific-Basin Finance Journal, 2024, https://doi.org/10.1016/j.pacfin.2024.102652 . The publisher page returned no content and I have not read it. A pre-registered post-reform study is exactly the evidence that would settle this, so it is worth obtaining before any cell is spent. I have not read its findings and will not guess at them.

---

## 2. What happened, in order

1. The fix was sampled from a one-minute window around 16:00 London. Hedgers submitted orders to banks well before 16:00 for execution at the benchmark.
2. The pre-fix hour carried a one-sided flow (Melvin and Prins: 14bp of currency move per 10% month-to-date equity move; NBFI month-end flow 1.4 to 2.4 times normal), and the post-fix hour partly reversed it.
3. 2013: collusion allegations. Banks fined more than $5.6bn. Evans attributes the price pattern to that conduct.
4. 15 February 2015: window widened from one minute to five (15:57:30 to 16:02:30 London).
5. 2012 to 2017 FCA data: reversals fall steadily and are gone from 2015 on; dealers shift from trading before the fix to trading during it; fined dealers' volume down a fifth; direct costs down 5 to 10% relative to other times; after the widening, quoted spreads and price impact rise and depth falls, HFT liquidity-taking rises, and tracking error for benchmark users worsens 2 to 5 times.
6. 2018 onward: the practitioner version's hit rate falls below 45%.
7. 2020: in the COVID rebalancing waves the flow effect is visible again in AUD (QIC), which suggests a conditional rather than a dead effect.

---

## 3. Specification to our standard

Two versions exist in the sources. Only the first is complete enough to code, and even it needs one field closed by us.

### Version A: month-end rebalancing flow into the fix

Sourced fields are from Melvin and Prins (direction and window) and Donnelly (threshold and times).

| Field | Value | Source |
| --- | --- | --- |
| Instrument set | the ten developed currencies of Melvin and Prins (USD, EUR, JPY, GBP, CAD, AUD, SEK, NOK, CHF, NZD); Donnelly's profitable subset is GBP, AUD, EUR, CAD | Melvin and Prins; Donnelly |
| Day | last business day of the month | both |
| Direction | if the currency's equity market outperformed over the month to date, sell that currency into the fix; buy it if it underperformed. Melvin and Prins demean the equity returns cross-sectionally, which matters when the whole set moves together. Donnelly's single-currency version uses S&P 500 up more than 2.5% on the month means sell USD | Melvin and Prins; Donnelly |
| Open window | 12:00 London (07:00 New York), i.e. four hours before the fix | Donnelly. Melvin and Prins measure only the final hour, so their evidence covers a shorter hold |
| Close window | at the fix, 16:00 London. Melvin and Prins measure partial reversion continuing into the following day, so a variant exits at the next day's open | both |
| Size convention | equal risk per currency, risk defined by the stop distance below | ours, since neither source sizes |
| Stop | NOT SPECIFIED IN ANY SOURCE. Options: (a) time stop only, exit at the fix, which is what Donnelly does; (b) stop at the same distance as the trigger move; (c) stop at one daily ATR. Any of these is our choice, not the author's | gap |
| Absent move | flat if the month-to-date move is inside the threshold. Donnelly states this (2.5% on the S&P 500) and also says the threshold can be loosened or tightened, which is a fitted parameter, not a rule | Donnelly for the flat case |
| Reversed pre-fix move | NOT SPECIFIED. If the currency moves against the predicted direction during the open window, no source says whether to hold to the fix or stop. This is the field that most changes the result | gap |
| Trades per instrument per day | one per month, so 1/21 is about 0.05. With Donnelly's 2.5% threshold, roughly 5 to 7 events a year per currency, about 0.025 | derived |

### Version B: fade the move into the fix, any day

Evans reports negative pre/post-fix serial correlation across 18 currencies but publishes no rule. Turning it into a rule requires a threshold (how large a pre-fix move to fade), an entry point inside the window, and an exit after it, and every one of those would be our invention. It fails our standard as it stands. It is recorded here so the question does not get asked twice.

---

## 4. The two cost numbers

- Expected trades per instrument per day: 0.05 for the month-end version (one day in twenty-one), or about 0.025 with Donnelly's threshold. The intra-month fade version would be higher, roughly one per instrument per day, and that is a different arithmetic problem.
- Spread as a fraction of the stop distance: with a 0.44 pip spread (our measured figure) and a stop set at the size of the pre-fix hour move, which on a month-end EURUSD is roughly 10 to 20 pips, the one-way spread is 2 to 4% of the risk unit and the round turn 4 to 9%. With a one-ATR stop of about 60 pips it is 1.5% for the round turn. Either way this passes the filter comfortably: the family is not cost-limited.

Gross against cost, using the published magnitudes rather than a backtest: a 10% month-to-date equity move maps to 14bp of currency move in the final hour (Melvin and Prins). A more typical 3 to 5% month maps to roughly 4 to 7bp. One round turn at 0.44 pip on EURUSD is about 0.8bp. So the documented gross is 5 to 9 times the round-turn cost. The family fails or passes on the effect existing, not on the arithmetic.

---

## 5. What a clean break test would look like

The reform gives a dated, exogenous change: 15 February 2015, one-minute window to five-minute window. The FCA paper reports the reversal disappearing from that point using 2012 to 2017 data. So the pre-registered test is:

- Prior: pre-2015, the month-end flow direction predicts the move into the fix and partly reverses after it (Melvin and Prins; Evans).
- Break: post-15 February 2015, the same rule produces a gross edge indistinguishable from zero.
- Conditional that is still open: the effect should reappear in months of large rebalancing need (QIC's COVID observation) and in currencies whose domestic hedging behaviour has not changed (Donnelly's USDJPY prediction).

If the parent wants one cell, the informative one is not "does the fix rule work" but "does the fix rule work in high-rebalancing months after 2015", because the unconditional answer is already in the literature and it is no.
