# Microstructure slice: why a price moves over hours, and whether the mechanism is usable

## What was looked at

Order flow and price impact persistence, conditional reversal by liquidity state, and intraday time-of-day patterns. Three searches, six papers opened, two read at abstract level with mechanism detail.

## The mechanism that answers "why a price moves over hours"

Breedon, "Intraday Patterns in FX Returns and Order Flow", Journal of Money, Credit and Banking, 2013: using high-frequency data across currencies and time zones, currencies have a significant tendency to depreciate during their local trading hours. The pattern is confirmed across a range of currencies and time zones, it shows up in order flow as well as in returns, and the author attributes it to market participants being net purchasers of foreign exchange during their own trading hours.

That is a real mechanism with a named driver (local-hours demand for foreign currency), a horizon of hours, and daily recurrence, so it passes the recurrence rule comfortably: it fires every day on every pair.

## Why it is still not a candidate

Three reasons, in order of weight.

1. It duplicates a closed family. Ranaldo, "Segmentation and Time-of-Day Patterns in Foreign Exchange Markets", Journal of Banking and Finance 33 (2009), is the same effect and it is the family already closed in this register as Ranaldo time-of-day. Breedon is a confirmation of the mechanism, not a new one.

2. Its trigger is a shared state variable. Time of day fires on every pair at once, so by the trigger-specificity screen it is a single bet in disguise: all positions would be the same hour of the same day across a correlated cross-section. That is the correlation ceiling arriving before the count is even measured.

3. Its size is in the band that has already failed. A tendency to depreciate over a few hours of local trading is a handful of basis points at most, and the programme's measured intraday edge of about one basis point against a one-to-two basis point round turn is exactly this shape.

## The related conditional evidence, and why it does not transfer either

- Mancini, Ranaldo and Wrampelmeyer: FX liquidity is systematic, with a single latent factor and about 89% of individual liquidity betas positive. A reversal conditional on illiquidity is therefore conditional on a shared factor, which is the same problem in a different state variable.
- Söderlind and Somogyi, "When does Liquidity Matter?" (2019 working paper): studies liquidity's role conditional on state in FX. Read at abstract level only; nothing in it suggests an instrument-specific conditional that would clear the trigger-specificity screen, but I have not read it in full and am not claiming it is empty.

## Verdict on this slice

Nothing clears. The mechanism that explains intraday FX moves over hours is local-hours demand, it is documented, it is frequent, and it is both already closed as a family and keyed to a shared state variable.

## The slice I propose next, since this one yielded nothing

The interaction result from the search loop, day filter alone worth nothing, direction alone worth nothing, together worth 0.07 to 0.11R, says the informative quantity in intraday markets is conditional. So the next slice should hunt specifically for documented evidence on instrument-specific conditioning states rather than for new signals: which state variables measured on one instrument at a time have been shown to change the payoff of a directional trigger in FX.

The concrete list to search: the instrument's own volatility percentile, its distance from the session open, its position within its recent range, the time elapsed since its last extreme move, and its own recent realised range. Every one of those is measurable from retail price data on a single instrument, so every one passes the trigger-specificity screen by construction, and each is a candidate for the conditioning half of a rule rather than for the entry.

That reframes the search from "find a signal" to "find a state variable", which is where the programme's own evidence points and which nothing in the literature pass has covered yet.
