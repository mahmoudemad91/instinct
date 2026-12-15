# Third-family sweep, batch 3: FX returns around the clock, evidence window 1999 to 2019

Prepared 11 December 2026. Source read 11 December 2026. Numbers are the authors' own and are recorded, not adopted. This is the first candidate in the sweep whose published evidence overlaps our data window: the sample runs to December 2019, and the paper reports a 2014 to 2019 subsample separately.

## Verdict first

Recent window, clean mechanism, and the authors themselves report that the trading strategy's profits mostly disappear once transaction costs are included. It therefore fails your cost gate on the authors' own statement, not on my arithmetic. The one version that might survive is the conditional the same paper identifies: the reversal returns are largest when dealer intermediation is constrained and when volatility is high, and they say this is predictable from the VIX. That conditional is constructible from price alone using realised volatility instead of the VIX.

It is also adjacent to the fix family you closed. It is a different rule and a different driver, and I set out the difference below so you can rule on it rather than have me assume.

---

## The paper

Krohn, Mueller and Whelan, "Foreign Exchange Fixings and Returns Around the Clock". Version read: Bank of Canada Staff Working Paper 2021-48, last updated 6 October 2021, https://www.bankofcanada.ca/wp-content/uploads/2021/10/swp2021-48.pdf . Published in the Journal of Finance, 2024: https://doi.org/10.1111/jofi.13306

- Sample: intraday returns for the G9 currencies from January 1999 to December 2019. Order flow, from a dealer platform and from CME futures, from 2006 to 2019. The pairs cover about 75% of daily spot turnover on the 2019 BIS survey.
- Windows, verbatim on the definition: returns are computed for five intraday windows, all in Eastern Time, being pre-Tokyo fix, post-Tokyo fix, pre-ECB fix, the window between the ECB and London fixes, and post-London fix. Fix times are 9:55 Tokyo, 2:15 pm CET for the ECB, and 4:00 pm London for the WM/Reuters fix.
- The pattern, verbatim: the dollar appreciates before each fix and depreciates after it, tracing what they call a W-shaped return pattern across the 24-hour day. For the dollar portfolio the intraday reversals imply roughly 2.5 basis points of appreciation and reversal per day, and they state the pattern is robust across pairs, across days of the week and months of the year, and present throughout the sample. The yen is the exception: it depreciates after the London fix.

### Subsample results, which is what matters under the new gate

Verbatim: the dollar reversal is "extremely significant between 1999 and 2014, averaging around 6.5% annualized on either side of the fix. In the 2014 to 2019 sample, the reversal around the Tokyo fix is notably smaller but remains statistically significant." The pre-ECB appreciation is large and significant in 1999 to 2009 and again in 2014 to 2019, averaging around 5.0% a year, while the post-London depreciation is large and significant in 1999 to 2014, also around 5.0% a year.

So the recent evidence is: the Tokyo-fix leg survives 2014 to 2019 at a smaller size, the pre-ECB leg survives 2014 to 2019, and the post-London leg is not reported as significant in the recent subsample. That last point is consistent with the fix family you closed, and it is the same direction of decay.

## Mechanism

Constrained intermediation. Verbatim: the authors conjecture an explanation based on "constrained intermediation by foreign exchange dealers who provide immediacy for segmented transaction demand around the clock", noting that a small set of firms intermediates most volume, so a few participants warehouse the inventory risk across time zones, and that unconditional dollar demand at the fix combined with pre-hedging by dealers is consistent with the V-shaped patterns.

The cross-sectional prediction: the return to supplying liquidity should rise when dealers are constrained and when volatility is high. They test this and report that reversal returns are high in times of high volatility and that, as in Nagel (2012) for equities, the returns to liquidity provision are predictable using the VIX.

That is the property you asked for: a mechanism that says where the effect should be strongest, testable independently of the backtest.

## Specification to our standard

| Field | Value |
| --- | --- |
| Instrument set | G9 currencies against the dollar: the paper's dollar portfolio plus the individual legs it reports (euro, pound, yen, and the crosses). For us, the majors and the liquid crosses |
| Timeframe | intraday, windows defined on the clock; the paper uses high-frequency data aggregated to the five windows |
| Session | Tokyo fix at 9:55 JST, ECB at 14:15 CET, London at 16:00 London; windows in ET as the paper defines them, daylight saving handled |
| Entry | long the dollar at the start of the pre-fix window; long the foreign currency at the start of the post-fix window |
| Exit | at the fix for the first leg, at the end of the post-fix window for the second |
| Stop | not specified. The position is time-bounded, and the natural risk unit is the window's range. This is the field we would have to choose |
| Both conditions true | cannot arise: entry and exit are clock events |
| Trades per instrument per day | two per fix traded, so two for the Tokyo leg alone and four if both Tokyo and the European legs are traded |
| Spread as a fraction of the stop | 0.44 pip against a 2 to 3 hour window range of roughly 10 to 20 pips is 2 to 4% of the risk unit |

## The cost arithmetic, and a discrepancy to record

The authors' own statement, verbatim: they find the strategy yields significant returns ignoring transaction costs, and then "it is not very surprising that most of the trading profits disappear when transaction costs are incorporated", because they argue the reversals are driven by inventory risk.

My arithmetic is less severe than their statement. At 2.5 basis points a day for the dollar portfolio and a 0.44 pip round turn, which is about 0.4 basis points on EUR/USD, two round turns a day are about 0.8 basis points against 2.5 basis points gross, or roughly a third. The gap is almost certainly the cost assumption: they are working with 1999 to 2019 quoted spreads on nine currencies including wide ones, and our measured 0.44 pip is a single modern figure on the most liquid pair. Record both, and do not resolve the difference in their favour or mine without checking their cost table.

Either way it fails your gate as an unconditional rule: the gross is 2.5 basis points a day, the cost is at least a third of it and probably more on the legs that matter, and the weakest leg is the one that also decayed.

## Why this is not the fix family you closed

The closed family was the month-end equity-hedging flow into the 16:00 London fix, with a monthly frequency and a direction taken from the month-to-date equity return. This is a daily, unconditional pattern around three different fixes, driven by dealer inventory and pre-hedging rather than by custodial rebalancing, and its recent strength is in Tokyo and the ECB window rather than London. The overlap is that both involve a benchmark and a pre-fix drift. Your call whether that is close enough to exclude it.

## The only version I would put in the queue

The conditional, pre-registered from the paper rather than fitted: trade the Tokyo and pre-ECB legs only when the dealer-constraint and volatility conditions the paper identifies are met, with realised volatility on the instrument standing in for the VIX because we do not hold index options. That turns the rule into a conditional exposure with fewer trades, which also fixes the cost problem in the direction the mechanism predicts.

Next in the queue, unread: Huang, Ranaldo, Schrimpf and Somogyi, "Constrained Liquidity Provision in Currency Markets", 2022 working version, https://acfr.aut.ac.nz/__data/assets/pdf_file/0005/691754/Huang_Ranaldo_Schrimpf_Somogyi_2021_CLP_v10082022.pdf . Title and date suggest a recent sample and the same mechanism, so it may either strengthen or kill the conditional above.
