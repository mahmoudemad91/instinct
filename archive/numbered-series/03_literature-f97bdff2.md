# Literature: the four families that matter, and the replication status of each

Prepared 10 December 2026, Cairo. Stage three of the discovery programme.

**Method.** One search pass per family, then I read the abstract of every source I cite. Where an
abstract did not state a sample period I say so rather than filling it in. Where the only sources are
practitioner or vendor material I label them that way. Nothing here is presented as independently
verified: a published backtest is somebody's backtest, and the point of this table is to say what has
been claimed, by whom, on what data, and whether anyone independent has reproduced it.

---

## 1. Cross-market transmission: equity and energy moves into spot FX

| Source | Hypothesis and mechanism | Asset class | Sample | Reported effect | Limitations | Replication status |
|---|---|---|---|---|---|---|
| Hau and Rey (2006), "Exchange Rates, Equity Prices, and Capital Flows", *Review of Financial Studies* 19(1). https://doi.org/10.1093/rfs/hhj008 | Incomplete FX hedging by global funds makes equity returns, capital flows and exchange rates jointly determined. Higher home equity returns go with home currency depreciation; net equity flows into the foreign market go with foreign currency appreciation | Equities and major currencies | Not stated in the abstract | A theoretical model with the documented incomplete-hedging behaviour of US global mutual funds, plus the price and flow dynamics it implies | Theory-led. The empirical content is the hedging behaviour, not a trading rule. No transaction costs, no out-of-sample test | Widely cited as the mechanism reference. I found no independent out-of-sample trading test in this pass |
| Chen and Hsu, "Do Stock Markets Have Predictive Content for Exchange Rate Movements?", *Journal of Forecasting*. https://doi.org/10.1002/for.2592 (working version https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3098610) | Stock return differentials predict nominal exchange rates one day ahead, in the uncovered equity parity direction | Equities and currencies | Not stated in the abstract | In-sample and out-of-sample predictive power at the one-day horizon, from daily data | Daily horizon, one-day-ahead prediction. No cost model in the abstract, so nothing on whether the edge survives a round turn | No independent replication found in this pass |
| Francis, Hunter and Hasan, "Dynamic Relations between International Equity and Currency Markets: The Role of Currency Order Flow". https://papers.ssrn.com/sol3/papers.cfm?abstract_id=586528 | Equity and currency markets are linked through order flow rather than through prices alone | Equities and currencies | Not stated in the abstract | Order flow carries the transmission | Needs order flow data, which this project does not have | No independent replication found in this pass |

What this says for N101 to N105. The mechanism has a peer-reviewed foundation and at least one paper
claiming daily-horizon out-of-sample predictability. It has no cost-adjusted trading test that I could
find. That is exactly the gap the reconciliation says is open, and it is why the family is worth one
cycle rather than a programme.

**The sign conflict is real and it is not a detail.** Uncovered equity parity says higher domestic
equity returns predict domestic currency depreciation. The risk-appetite story says a risk-on day is
dollar-negative and yen-negative. For EURUSD the two agree. For USDJPY they disagree, because the
funding-currency channel predicts the opposite of the parity channel. A design that fits the sign on
training would be choosing between them with the data, which is a parameter search. So N101, N102 and
N103 pre-register both signs as separate cells and the count pays for it.

---

## 2. Scheduled-event windows

| Source | Hypothesis and mechanism | Asset class | Sample | Reported effect | Limitations | Replication status |
|---|---|---|---|---|---|---|
| Andersen, Bollerslev, Diebold and Vega (2003), "Micro Effects of Macro Announcements: Real-Time Price Discovery in Foreign Exchange", *American Economic Review* 93(1). https://doi.org/10.1257/000282803321455151 | Announcement surprises move exchange rates at high frequency because information is priced on release | Spot FX (DEM, JPY against USD) | Six years of real-time quotations | Announcement surprises produce conditional mean jumps; the linkage includes timing and sign effects | Seconds-to-minutes horizon. The effect is documented, not shown to be tradeable after cost. The sample predates electronic retail execution | The foundational paper in this literature. Not a trading test |
| Faust, Rogers, Wang and Wright, "The high-frequency response of exchange rates and interest rates to macroeconomic announcements", *Journal of Monetary Economics*. https://doi.org/10.1016/j.jmoneco.2006.05.015 | The same question with a wider announcement set and interest rates jointly | Spot FX and rates | Not stated in the abstract | High-frequency response of exchange rates and interest rates to announcements | Same horizon limitation. Requires an announcement calendar and consensus | Confirms the announcement effect. Not a trading test |
| "Jumps and Post-FOMC Announcement Returns in Currency Markets", *Review of Asset Pricing Studies*, 2025. https://doi.org/10.1093/rapstu/raaf003 | Post-announcement returns are negative enough to cancel most of the pre-announcement drift | Currency futures | High-frequency data, period not stated in the abstract | Post-FOMC returns are significantly low, cancelling about 65 percent of the positive pre-FOMC drift, mostly realised 12 to 24 hours after the announcement, driven by resolution of uncertainty and negative jump volatility | Recent, and it directly undercuts the naive version of the trade | This is the contradictory finding. It is the most important row in this table |
| Borisenko and Pozdeev, "Monetary Policy and Currency Returns", working paper, University of St Gallen, October 2017. https://ux-tauri.unisg.ch/RePEc/usg/sfwpfi/WPF-1708.pdf | Currencies drift before policy changes, and the drift is forecastable from fixed income prices | Currencies | Not stated in the abstract | Currencies depreciate about 0.8 percent over the ten days before cuts and appreciate about 0.5 percent before hikes; a strategy built on it earns statistically significant returns | Working paper, not a journal article as far as I can establish. Pre-drift only, and the 2025 paper above says the post-announcement part reverses | Not replicated independently in this pass |

What this says for N601. The event effect is real at the release and the drift is real before it. The
reversal afterwards is documented and recent. A window trade has to survive the reversal, which means
the design has to be the pre-drift or the post-reversal, not a generic "trade the event". And the
whole family is data-blocked for this project anyway: no calendar, no consensus series.

---

## 3. Stop clusters, round numbers and retail crowding

| Source | Hypothesis and mechanism | Asset class | Sample | Reported effect | Limitations | Replication status |
|---|---|---|---|---|---|---|
| Osler (2003), "Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis", *Journal of Finance* 58(5). https://doi.org/10.1111/1540-6261.00588 | Stop-loss and take-profit orders cluster at predictable prices, which explains reversal at support and acceleration through it | Spot FX, order book of a large dealing bank | Order-level data, period not stated in the abstract | Take-profit orders cluster strongly at round numbers; stop-loss orders cluster strongly just beyond round numbers | The data are one bank's order book, so it is a sample of one dealer's customers. Nothing on whether a retail trader can trade it after spread | Foundational. Widely cited. No independent out-of-sample trading test found in this pass |
| Osler, "Stop-Loss Orders and Price Cascades in Currency Markets", Federal Reserve Bank of New York Staff Report 150. https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr150.html | Stop-loss orders generate positive-feedback trading and rapid self-reinforcing moves | Spot FX, high frequency | Staff report, period not stated in the abstract | Rates trend rapidly on average after crossing round numbers; the mean move after a round number exceeds the mean move in general | High-frequency horizon, and the execution assumption is the whole question at that horizon | A staff report, not a journal article. Consistent with Osler (2003) |
| "Retail Order Flow: An Untapped Source of Alpha", SSRN working paper. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6911898 | Retail order flow carries information | Multi-asset | Not stated | Claims alpha from retail flow | Industry working paper. I could not establish the data source, and retail flow data is proprietary | No independent replication found |
| Vendor material: fxssi.com sentiment pages, forexsentimentdata.com blog including "We Tested Our Own Contrarian Thesis. It Failed.", fxeresearch.substack.com research notes | Retail positioning extremes predict reversal, or do not | Retail FX | Vendor samples | The vendors disagree with each other, and one of them reports that its own contrarian thesis failed | Marketing material and self-reported tests. Not evidence | Not applicable. Treated as claims, not as evidence |

What this says for the crowding family. The microstructure evidence that stop clusters exist is strong
and old. The step from "clusters exist" to "a retail trader profits by fading them" is where every
source in the table stops, and the one vendor that tested its own thesis reports failure. This project
also cannot test it: there is no point-in-time retail positioning series, and the mechanical proxy it
did test, a poke through a round level that closes back inside, was dead on 0 of 6 cells at the 5-pip
band (T613). So the family stays out of this cycle for a data reason, not a belief reason.

---

## 4. The benchmarks: what an edge is supposed to look like in this asset class

| Source | Hypothesis | Asset class | Sample | Reported effect | Limitations | Replication status |
|---|---|---|---|---|---|---|
| Menkhoff, Sarno, Schmeling and Schrimpf (2012), "Currency Momentum Strategies", *Journal of Financial Economics*. https://doi.org/10.1016/j.jfineco.2012.06.009 | Cross-sectional currency momentum | Currencies | Not stated in the abstract | A significant cross-sectional spread of up to 10 percent a year between past winners and losers, not explained by traditional risk factors, partially explained by transaction costs, consistent with under and overreaction | The spread is gross of some costs and the abstract says costs explain part of it. It is also a cross-section across many currencies, not a pair | The reference result for currency momentum. This project's cross-sectional momentum is dead (T236, T080, T722), which is a direct conflict worth naming rather than hiding |
| Lustig, Roussanov and Verdelhan (2011), "Common Risk Factors in Currency Markets", *Review of Financial Studies* 24(11). https://academic.oup.com/rfs/article-abstract/24/11/3731/1589752 | A slope factor prices the carry cross-section | Currencies | Not stated in the abstract | Low interest rate currencies earn 4.8 percent a year less than high interest rate currencies after transaction costs; one return-based factor explains most of the cross-sectional variation | Portfolio-level, not a pair trade. Rebalancing and cost assumptions matter | The reference result for carry. This project's carry family is preregistered and never closed out (T067-T070), so it has no verdict at all |
| Huang, Li, Wang and Zhou (2020), "Time-Series Momentum: Is It There?", *Journal of Financial Economics* 135, 774-794. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3165284 | Time-series momentum, the Moskowitz, Ooi and Pedersen result | Multi-asset futures | Not stated in the abstract | Asset-by-asset regressions show little evidence in or out of sample; the pooled t is not reliable against parametric and nonparametric bootstraps; the strategy is profitable but performs the same as a strategy based on the historical sample mean that needs no predictability | A published contradiction of a famous result | This is the replication that matters, and it lands on the side this project's own record lands on (T540, T099-T127) |
| Della Corte, Ramadorai and Sarno (2016), "Volatility Risk Premia and Exchange Rate Predictability", *Journal of Financial Economics*. https://doi.org/10.1016/j.jfineco.2016.02.015 | Currency volatility risk premia predict currency returns | Currencies and FX options | Not stated in the abstract | Sell high insurance-cost currencies and buy low insurance-cost currencies; returns come mainly from spot moves rather than interest differentials; not explained by traditional risk factors | Requires model-free implied volatility, so options data | No independent replication found in this pass. Untestable here: no options data on disk |

The conflict is worth stating plainly. The literature says currency momentum and carry are real at the
portfolio level after costs. This project tested momentum in three forms and found it dead, and never
closed out carry. Either the record's constructions differ from the published ones in ways that
matter, or the published results do not survive in this data. Both possibilities are live, and the
register should carry the conflict rather than resolve it by preferring the record.

---

## 5. Publication bias and multiple testing, which is what decides the bar

| Source | What it establishes | Why it binds here |
|---|---|---|
| Harvey, Liu and Zhu (2016), "... and the Cross-Section of Expected Returns", *Review of Financial Studies* 29(1). https://doi.org/10.1093/rfs/hhv059 | Cataloguing the factors proposed since 1967 and applying a multiple-testing framework, a new factor needs a t-ratio above 3.0, and most claimed findings in financial economics are likely false | The project's 4.3 bar is stricter than this hurdle, which is the right direction. The paper's point is that the hurdle rises with the number of tests, which is exactly the calibration question now open |
| Bailey and Lopez de Prado (2014), "The Deflated Sharpe Ratio", *Journal of Portfolio Management* 40(5). https://doi.org/10.3905/jpm.2014.40.5.094 | A Sharpe ratio must be deflated for the number of trials, the non-normality of returns and the length of the backtest before it means anything | The same arithmetic as the 4.3 bar, in Sharpe units. It also says the trial count is a first-class input, which is what the calibration audit found missing |
| Huang, Li, Wang and Zhou (2020), as above | A pooled t that looks large can fail its own bootstrap critical value | Directly relevant to how this project pools cells. Pooling raises n and lowers the bar per cell, and it does not create independence |

---

## 6. What I did not find, and what that does and does not mean

- No peer-reviewed paper that tests cross-market transmission as a cost-adjusted daily trading rule
  on spot FX. The mechanism is established; the trade is not.
- No peer-reviewed paper on retail positioning crowding in FX at retail cost. The only material is
  vendor and industry.
- No independent replication of the Della Corte, Ramadorai and Sarno volatility risk premium result
  in this pass.
- No paper I read states the cost model in enough detail to compare with this project's measured
  spreads, which is why every "survives cost" claim above is my reading and not the authors'.

One search pass per family is not a systematic review. "No replication found in this pass" means
exactly that, and a second pass with citation chaining would be the way to upgrade any of these rows
before a decision rests on one.

---

## 7. The three things this literature pass changes

1. **The sign map in N1 is not a formality.** Two published channels predict opposite things for
   USDJPY, so the design has to pre-register both and pay for both in the count. Fitting the sign
   would be a parameter search.
2. **The event family is worse than it looked, not better.** The recent evidence is that the
   post-announcement return reverses about 65 percent of the pre-announcement drift. A generic event
   window trade is the version the literature has already undercut.
3. **The record and the literature disagree about momentum and carry.** The record says momentum is
   dead in three forms; the literature says the cross-sectional spread is up to 10 percent a year and
   partly survives costs; carry has no verdict in the record at all. That disagreement is a finding
   in its own right, and closing the five unclosed families (R903) is the cheapest way to find out
   which side is wrong.
