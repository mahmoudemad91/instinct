# Which FX mechanisms have information that outlasts a session

The brief for this pass: stop collecting rules that die on cost and signal life, and look for mechanisms that imply a horizon longer than one session. This is what the pass found, including the part where it found nothing.

## The positioning route, and why it fails on horizon rather than on cost

The obvious candidate was speculative positioning, since it is weekly, free, public, and its information is supposed to persist.

- Klitgaard and Weir, Federal Reserve Bank of New York, Economic Policy Review 10(1), 2004, six currencies over ten years: a strong contemporaneous relationship between weekly changes in speculators' net positions and exchange rate changes, strong enough that knowing what speculators did in a week gives a 75% chance of correctly guessing the direction of that week's exchange rate change.
- Bank of England Quarterly Bulletin, Spring 2006, Granger-causality tests across futures markets: for most contracts, no significant evidence that movements in speculative positions either lead or lag the spot rate.

Read together, the information is contemporaneous, and the Commitment of Traders report is published on Friday for positions held on Tuesday. A three-day publication lag on a signal whose information is same-week is not a small handicap; it is the whole information set gone before the data is available.

So the positioning family fails on information horizon, before cost is considered. That is the exact failure mode this pass was sent to look for, and it is worth recording that it was found in the first place we looked rather than concluding that no mechanism survives.

## What does have multi-day information in FX, and where each one stands

1. Order flow persistence. The microstructure literature finds price impact from order flow that persists for days, which is the one mechanism with a genuine multi-day information horizon. It requires customer or interbank order-flow data, which we do not have and cannot reconstruct from retail prices. Blocked on data, not on merit.
2. Scheduled-event drift. Borisenko and Pozdeev (2017) document a drift in exchange rates before monetary policy changes across major economies. That is a multi-day horizon tied to a known calendar. Our register already carries a pre-FOMC drift family, closed, and a scheduled-event family is the same object.
3. Slow-moving fundamentals. Carry, momentum and value all have month-to-year horizons and all are closed, carry on the swap table being a haircut on the numerator, momentum on decay and on our own negative gross, value on post-publication decay.
4. Liquidity provision and reversal. Multi-day at most, and the FX version loads on a single latent liquidity factor, so it inherits the correlation ceiling. Measured and closed in the previous pass.

## The one-line answer

Nothing in this pass clears the filter, and the reason is structural rather than a failure of search: the mechanisms in FX that carry information for longer than a session are order flow (data we do not have), scheduled-event drift (already closed), and slow-moving fundamentals (closed on cost or decay). What remains available to a price-only, retail-venue search is the intraday and one-to-three-day band, which is exactly where the programme has already measured one basis point of edge against a one-to-two basis point round turn.

## Provenance

NY Fed and Bank of England figures are from the published summaries at those sources; Borisenko and Pozdeev is a 2017 working paper read at abstract level. None is used as a performance claim.
