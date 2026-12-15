# The one-to-three-day band in FX: does anything document an instrument-specific trigger there

The question, kept narrow: does anything document an instrument-specific trigger, with information lasting one to three days, in FX, measurable from retail price data.

## The rows

| Trigger | Horizon | Effect size | Gross or net | Out-of-sample result | Source and sample |
|---|---|---|---|---|---|
| A country-specific macro announcement, transmitted through induced order flow | Days. "Induced changes in trading remain significant for days. Induced trades also have persistent effects on prices." | Not quantified in basis points in the text read; the paper's evidence is impulse responses and variance decompositions, not a per-trade return | Gross | Not reported as out-of-sample; the design is an in-sample VAR on announcement days | Evans and Lyons, "Do Currency Markets Absorb News Quickly?", NBER working paper 11041, January 2005, later Journal of International Money and Finance. End-user trade data, dollar-euro. ATTRIBUTION CORRECTED: an earlier version of this file credited this paper to Andersen, Bollerslev, Diebold and Vega. That was wrong; the finding quoted is Evans and Lyons' |
| An extreme one-day move in a currency, followed by reversal or continuation | 1 to 3 days | Overreaction in emerging currencies, underreaction in industrial currencies | Gross | Not reported | Anusakumar and Abdullah, Journal of Multinational Financial Management 12(2), 2001, sample ending 2001 |
| An extreme one-day move in a currency, post-event cumulative abnormal returns | 1 to 3 days | Support found for overreaction, underreaction and uncertain-information hypotheses; on aggregate the currency market tends to overreact; emerging currencies do NOT overreact more than developed, and the magnitude effect is not supported | Gross | Not reported; sample ends December 2007, so no evidence after the crisis | Anusakumar and Abdullah, Asian Journal of Business and Accounting 7(2), 2014, 21 currencies, January 2000 to December 2007 |
| The sign of the difference between sequence and reversal probabilities in the recent return string | Next day | Not quantified in the abstract | Gross | Reported out-of-sample, per the abstract | "Overreaction and underreaction to new information and the directional forecast of exchange rates", International Review of Financial Analysis, 2024 |
| Average idiosyncratic stock volatility | Months | Forecasts bilateral dollar rates | Gross | Reported in and out of sample | Journal of Banking and Finance, 2008 |
| Contrarian entry after overreaction, euro base | Days | Asymmetric responses, weak for sterling | Gross | Not reported | Research in International Business and Finance 22(3), 2008 |

## What the rows have in common, and it is the problem

Three of the five triggers are country-level rather than instrument-level. A US announcement moves every dollar pair at once; a German announcement moves every euro pair. So the trigger is specific to a currency, not to an instrument, and half our universe shares the dollar leg. By the trigger-specificity screen that is a partially shared state variable: better than a pure state variable like volatility, worse than something that happens to one pair alone.

The fourth row's trigger is a US equity state variable, which is shared by construction. The fifth is instrument-level in principle but the evidence is on a euro cross-section with no out-of-sample test reported.

## Effect size, which is the number that decides

Only one row has a documented mechanism with a multi-day horizon in FX, and it does not report a per-trade return. That is not a defect in the paper, which is asking whether markets absorb news quickly rather than whether a rule makes money, but it means the cost gate cannot be evaluated from it. The tradable size of post-announcement drift in FX is not established by anything read here.

## The decision

The band is not empty. One row satisfies the shape: post-announcement drift in FX, where induced order flow persists for days and price effects persist with it, on a trigger that is at least partly instrument-specific and measurable from price data if the surprise is proxied by the announcement-day return.

It goes to the search loop with a pre-registration, with two conditions stated in it.

1. The trigger is country-level, not instrument-level, so the correlation haircut applies across every pair sharing that currency. The pre-registration must measure that correlation rather than assume the bets are independent, and the count must be computed on distinct currency-announcement events rather than on pairs.

2. The published evidence reports no per-trade return and no out-of-sample test. So the candidate enters with the cost gate unevaluated, which means the first thing the search loop reports is the gross per trade against a 1.7 bp round turn, and if that is below 3.4 bp the candidate is dead on the first line rather than after a full run.

If both conditions are met it is the first candidate since RSI(2) with the right shape: above cost in principle, in an open family, on our instruments. If the first condition fails, the band is empty for us after all and the structural statement closes on measured correlation rather than on absence of literature.

## Rows deliberately marked as not evidence

The 2024 out-of-sample directional forecast is reported at abstract level only and is not used to support the decision. The 2014 study's result has now been extracted and is listed above, but it is marked weak rather than strong: the sample ends in December 2007, the paper reports simultaneous support for overreaction, underreaction and uncertain information, and it contradicts the 2001 study on the emerging-versus-developed split. It adds a second row to the band without strengthening the decision, and it is a lead rather than a candidate. Beyond the sample period, there is a cleaner reason to discount it: a paper that finds overreaction, underreaction and uncertain information simultaneously in the same data is close to unfalsifiable, because almost any post-event path can be assigned to one of the three. That reason generalises to any future row of this kind.
