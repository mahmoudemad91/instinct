# Third-family sweep, batch 2: two clock-based premium families

Prepared 11 December 2026. All sources read on 11 December 2026. Both candidates are price-only, trade at most twice per instrument per day, and their signal is the clock, not the instrument's own price path. Numbers are the authors' own and are recorded, not adopted.

## Verdict first

One candidate is worth a pre-registered break test: the FX time-of-day segmentation pattern. Its mechanism is specific, its natural experiment is unusually clean, and its stated break-even cost is about ten times our measured spread. Its evidence window ends in August 2005 and I found no post-2005 replication, so it is a break test, not a live edge.

The other is dead: the turn-of-the-month effect. Its premium falls from about 12.7 basis points a day before 1987 to about 2.7 after 2001, and modern ten-year windows include zero. Do not spend a cell on it.

---

## A. FX time-of-day segmentation

Ranaldo, "Segmentation and time-of-day patterns in foreign exchange markets", Journal of Banking and Finance 33(12), 2009. Working version: Swiss National Bank Working Paper 2007-3, dated 21 December 2006, https://www.snb.ch/public/asset/en/www-snb-ch/publications/research/working-papers/2007/working_paper_2007_03/publications0_en/working_paper_2007_03.n.pdf . Publisher: https://doi.org/10.1016/j.jbankfin.2009.05.011

### The pattern

Verbatim: "Home currencies depreciate systematically during domestic working hours and appreciate during the working hours of the foreign counterpart country."

- Data: tick-by-tick Reuters FXFX midquotes, 5-minute intervals, converted to GMT with daylight saving handled. Five pairs: CHF/USD and JPY/USD from January 1993 to August 2005, EUR/USD and JPY/EUR from January 1999 to August 2005, DEM/USD 1993 to 1998. Together more than 52% of 2004 turnover by pair.
- Time brackets: 4-hour periods, with 00:00 to 04:00 GMT as Japan, 08:00 to 12:00 as Europe, and 16:00 to 20:00 as the US. He notes shorter intervals give a noisier picture of the same phenomenon.
- Direction per pair: the domestic currency is sold during domestic hours and bought during counterpart hours. For EUR/USD that is short euro in the European morning and long euro in the US afternoon.

### The mechanism, which is why this one is interesting

Verbatim: "The domestic-currency bias means that traders located in one specific country tend to hold assets denominated in the reference currency of that country... The domestic-time bias refers to the actual time when trading is done." And: "the combination of these two factors gives rise to a cyclical pattern: the home currency depreciates during domestic working hours and appreciates during foreign working hours."

That is an inventory-risk story: dealers absorb a one-sided clientele flow in a fixed window and are paid for carrying the inventory until the flow reverses. It predicts where the effect should be strongest, which is the property we want.

### The natural experiment

Verbatim, on non-overlapping national holidays: "On regular trading days (i.e. no bank holiday in Switzerland and in the US) the US dollar appreciates by an average of 7.2% during Swiss working hours. But when there is a holiday in Switzerland, the sell-pressure exerted by Swiss investors slackens... and thus the dollar depreciates by 4.6%."

Thirty-six non-overlapping holiday days for EUR/USD and one hundred for JPY/USD. The effect flips sign when one side's clientele is absent. That is the strongest evidence in this batch that the mechanism is real rather than a chart pattern.

### Specification to our standard

| Field | Value |
| --- | --- |
| Instrument set | the pairs in the paper: CHF/USD, JPY/USD, EUR/USD, JPY/EUR (DEM/USD pre-1999). For our data, the majors and crosses with a clear domestic and counterpart session |
| Timeframe | 5-minute data aggregated to 4-hour windows; signals evaluated at fixed GMT clock times |
| Session | 00:00 to 04:00 GMT for the yen legs, 08:00 to 12:00 for the European legs, 16:00 to 20:00 for the US legs; daylight saving handled in GMT |
| Entry | at the start of each 4-hour working-hours window, sell the currency whose domestic session is opening; at the start of the counterpart window, buy it |
| Exit | at the end of that 4-hour window, so the position is flat between windows |
| Stop | not specified in the paper. The position is time-bounded, and the natural risk unit is the 4-hour range or a multiple of it. This is the field we would have to choose |
| Both conditions true | cannot arise: the entry and exit are clock events, and the paper trades every window |
| Trades per instrument per day | two (one domestic window, one counterpart window) |
| Spread as a fraction of the stop | 0.44 pip against a typical 4-hour EUR/USD range of 15 to 25 pips is 2 to 3% of the risk unit |

### What the paper says about cost

Verbatim: "it appears that the EUR/USD pair, at least, provides lucrative speculation, even after adjusting for transaction costs. In these cases, time-of-day currency strategies can bear transaction costs as high as 4 pips before moving into a negative range." For day-of-week variants the break-even cost is "between 10 and 19 pips". He also notes that his Reuters indicative spreads overstate interdealer spreads.

So the per-trade edge on EUR/USD is at most about 4 pips and our measured round turn is 0.44 pip. That passes the cost filter with room, and the ratio of edge to cost is roughly nine to one at the break-even.

### The gap that matters

The sample ends in August 2005 and the paper was written in 2006. I found no replication of the time-of-day pattern after 2005 in this sweep. Twenty years is long enough for the same publication-and-arbitrage story that killed currency momentum, and the mechanism predicts the effect should survive only where the clientele remains segmented, which is a testable conditional: it should be stronger in pairs with a narrow domestic investor base and weaker in the most globally traded pair. That conditional, plus the holiday natural experiment as a control, is what makes a break test informative rather than a fishing trip.

---

## B. Turn of the month

McConnell and Xu, "Equity Returns at the Turn of the Month", Financial Analysts Journal 64(2), 2008, pages 49 to 64. https://business.purdue.edu/faculty/mcconnell/publications/Equity-Returns-at-the-Turn-of-the-Month.pdf

- Window, verbatim from their table notes: "Day -1 is the last trading day of the prior month. Days +1, +2, and +3 are the first three trading days of the month."
- Sample: 1926 to 2005, split at 1986, with a separate 1987 to 2005 period. In the 1987 to 2005 window the mean daily return over the four-day interval is 0.15%, against much smaller returns on other days, and the pattern is present in both value-weighted and equal-weighted series.
- The mechanism: the paper documents the regularity and its robustness. I did not find an identified cause stated in the text I read, so I am not attributing one to the authors. The commonly offered explanation, recurring month-end cash flows into equities from salaries, pension contributions and dividend receipts, is not something I verified in this source.

### The decay evidence

Herrera, "The Ghost of an Anomaly: Turn-of-the-Month Alpha Decay", published 18 August 2026, https://www.luiguiherrera.com/en/research/the-ghost-of-an-anomaly . A reproducible study, not peer reviewed, so treat the numbers as a practitioner replication that agrees with the direction of the peer-reviewed record rather than as authority.

- Pre-1987 premium in the S&P 500: 12.74 basis points per day.
- Between publication and decimalisation: 11.66 basis points per day.
- After 2001 and before T+2: 2.72 basis points per day.
- Modern ten-year rolling windows: the 95% interval includes zero.
- Their conclusion, verbatim: "The anomaly survived becoming well known. Its magnitude did not." They also note the collapse is not at publication but later.

A separate 2025 paper in Finance Research Letters is titled "The disappearing turn-of-month effect" (https://ideas.repec.org/a/eee/finlet/v71y2025ics1544612324014909.html); I did not obtain the full text, so I cite the title only and do not report its numbers.

### Specification and the two numbers, for the record

| Field | Value |
| --- | --- |
| Instrument | US equity index (S&P 500 in the decay study) |
| Timeframe | daily |
| Session | close of Day -1 through close of Day +3 |
| Entry | buy at the close of the last trading day of the month |
| Exit | sell at the close of the third trading day of the next month |
| Stop | none specified; a four-day hold with no stop |
| Both conditions true | cannot arise, the entry and exit are calendar events |
| Trades per instrument per day | about 0.05 (one round trip per month) |
| Spread as a fraction of the stop | no stop; against a four-day range of roughly 1.5% a 0.44 pip spread is about 0.03% of the risk unit |

It passes the cost filter trivially and the premium is gone. Same lesson as the currency momentum batch: this filter cannot see a dead edge.

Note also the data constraint: it needs a US equity index, which our price set does not include, so it was never available to us in the first place.

---

## What this batch says about the sweep

Two clock-based families, both cheap by our filter, one alive in a twenty-year-old sample and one dead. The difference is not cost and not construction. It is whether the clientele that pays the premium still exists in the same form: the fix family died when hedging behaviour changed, turn-of-month died gradually after decimalisation and faster trading, and the time-of-day segmentation effect depends on domestic investors still trading mainly in domestic hours, which is the one thing that globalised most over the same period. That is the question to ask of every remaining candidate: who is on the other side, and are they still there.
