# Fixings family: per-currency cost arithmetic at our spreads

Prepared 11 December 2026. Source of every gross figure: Krohn, Mueller and Whelan, "Foreign Exchange Fixings and Returns Around the Clock", Bank of Canada Staff Working Paper 2021-48, Table I, printed page 39 of the PDF, sample January 1999 to December 2019. Table IX of the same paper, printed page 46, is the authors' own cost bridge and is quoted where it matters.

## Method

Table I reports annualised average returns for each currency in each window, where the sign is the foreign currency's return against the dollar. The pre-fix legs are traded long the dollar, so the sign flips. Every gross figure below is therefore the tradable direction, converted to basis points per day by dividing the annualised percentage by 252 and multiplying by 100. Two hundred and fifty-two trading days is my choice of divisor; the paper reports annualised figures and does not state the divisor it used.

Cost: a round turn crosses the spread twice, so the cost per leg is two one-way spreads.

Spread inputs: only EUR/USD is measured, at 0.44 pip, which is about 0.4 basis points at 1.10. The other eight are my assumptions of typical one-way quoted spreads, not measurements, and the parent should substitute our own figures where they exist. They are labelled as assumptions in the table.

## The arithmetic

Gross in basis points per day, break-even one-way spread, assumed one-way spread, and net.

| Ccy | pre-Tokyo | post-Tokyo | pre-ECB | ECB-London | post-London | assumed one-way spread (bp) |
| --- | --- | --- | --- | --- | --- | --- |
| EUR | 1.80 / net +1.00 | 2.34 / +1.54 | 3.52 / +2.72 | 0.63 / -0.17 | 2.73 / +1.93 | 0.4 (measured) |
| GBP | 1.88 / +0.68 | 1.27 / +0.07 | 2.29 / +1.09 | 0.42 / -0.78 | 2.65 / +1.45 | 0.6 |
| JPY | 1.61 / +0.61 | 3.15 / +2.15 | 1.04 / +0.04 | 0.62 / -0.38 | -1.16 / -2.16 | 0.5 |
| CHF | 1.24 / -0.36 | 1.25 / -0.35 | 2.55 / +0.95 | 1.26 / -0.34 | 2.24 / +0.64 | 0.8 |
| CAD | 1.52 / -0.28 | 1.50 / -0.30 | 0.76 / -1.04 | -0.41 / -2.21 | 1.54 / -0.26 | 0.9 |
| AUD | 2.84 / +1.04 | 1.85 / +0.05 | 0.41 / -1.39 | -0.05 / -1.85 | 1.93 / +0.13 | 0.9 |
| NZD | 3.38 / +0.38 | 2.29 / -0.71 | 0.34 / -2.66 | 0.56 / -2.44 | 1.81 / -1.19 | 1.5 |
| NOK | 1.94 / -4.06 | 2.95 / -3.05 | 1.39 / -4.61 | -2.02 / -8.02 | 2.14 / -3.86 | 3.0 |
| SEK | 1.80 / -4.20 | 2.16 / -3.84 | 3.07 / -2.93 | -0.06 / -6.06 | -2.60 / -3.40 | 3.0 |

Break-even one-way spreads, which is the number that matters if our measured spreads differ from my assumptions: EUR 0.90, 1.17, 1.76, 0.31 and 1.36 basis points across the five windows; GBP 0.94, 0.63, 1.15, 0.21, 1.32; JPY 0.81, 1.58, 0.52, 0.31, negative on the post-London leg; CHF 0.62, 0.62, 1.28, 0.63, 1.12; CAD 0.76, 0.75, 0.38, negative, 0.77; AUD 1.42, 0.92, 0.20, negative, 0.96; NZD 1.69, 1.14, 0.17, 0.28, 0.90; NOK 0.97, 1.48, 0.70, negative, 1.07; SEK 0.90, 1.08, 1.53, negative, 1.30.

## What the table says

1. Only EUR clears with margin on every leg that the W-shape asks you to trade. EUR/USD is also the only currency where our spread is measured rather than assumed, which is the one honest reason to single it out.
2. GBP is positive but thin on the Tokyo legs, at 7 hundredths of a basis point on the post-Tokyo leg. JPY is positive on three legs and strongly negative on the post-London leg, where the yen appreciates instead of depreciating.
3. The three least liquid members of the G9, NOK, SEK and NZD, are negative on nearly every leg at plausible spreads. NOK and SEK alone subtract about 8 basis points a day per leg at a 3 basis point spread.
4. Summed across all nine currencies the family is negative on every leg, minus 5.2 basis points a day on pre-Tokyo, minus 4.4 on post-Tokyo, minus 7.8 on pre-ECB, minus 6.7 on post-London. Restricted to the six majors it is still negative on the Tokyo legs.
5. The trade count breaks the programme rule independently of the arithmetic. The W-shape requires four round turns per currency per day, pre-Tokyo, post-Tokyo, pre-ECB and post-London. The rule allows one or two.

## The authors' own cost bridge

Table IX, printed page 46, for the euro, pound and yen only, annualised, with transaction costs at 100, 50 and 0 percent of the quoted bid-ask spread:

- Tokyo combined, EUR: minus 5.14% at full quoted spread, plus 2.65% at half, plus 10.44% at zero.
- Tokyo combined, GBP: minus 6.92% at full, plus 0.51% at half, plus 7.94% at zero.
- Tokyo combined, JPY: minus 6.54% at full, plus 2.73% at half, plus 12.00% at zero.
- Europe combined, EUR: plus 1.52% at full, plus 8.64% at half, plus 15.75% at zero.

Read against my table, their half-spread case implies roughly 1.7 basis points of one-way cost on EUR, against our measured 0.4. That is the whole of the gap between their pessimistic conclusion and my optimistic arithmetic, and it is why the spread is the question rather than the drift.

## The threshold question

There is no external source for a volatility threshold. The paper estimates a panel regression with lagged VIX as a continuous regressor and reports that reversal returns rise with it; it never defines a cutoff, and neither does Nagel (2012), which it cites for the analogy. Any threshold we imposed would be a number we chose, even if we chose it as a fixed quantile before looking at returns. On the parent's rule that the threshold must come from outside our own design, the conditional is unfittable and should be dropped.
