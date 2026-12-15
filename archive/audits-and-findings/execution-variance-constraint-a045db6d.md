# Constraint for the record: execution variance versus edge

Status: field reports from practitioner comment threads, not measurements we took. Recorded next to the cost model because it constrains every rule we test, not one rule.

## The claim, in the words of the people reporting it

1. Same expert advisor, same day, two brokers, opposite outcomes: one account took the stop, the other took a trailing profit (commenter reporting VT and Vantage Markets on the Moondog EA, YouTube video -yQO5kb6wQw, 12 Dec 2026 read).
2. Slippage, not the rule, becomes the binding constraint as size grows: on a $2 stop loss, a $100k-plus account sees slippage large enough to make the result broker-determined (commenter on the same video).
3. Brokers are treated as the primary variable in EA selection by the reviewers themselves: "with this one the broker test is everything" (channel's own pinned comment, same video).

## Why it matters for our testing

A rule's edge per trade is denominated in R, where R is the distance to the stop. Execution variance is also denominated in the same units: spread widening, slippage, swap, and stop-hunting behaviour at a specific venue. If venue-level variance in R is of the same order as the edge in R, then:

- The rule is not testable as a rule. It is testable only as a rule plus a named venue, and the venue's behaviour can change without the rule changing.
- A backtest on mid prices is an upper bound that no single account will reproduce.
- Any edge smaller than roughly the spread-plus-slippage difference between two retail venues is unverifiable outside the venue that produced it.

## How it enters the arithmetic

The cost gate already charges $5 per lot round turn plus the average spread (1.04 pips cable, 0.78 EURUSD, 0.90 yen). What these reports add is that the spread is not the whole execution cost and that it is venue-specific: the slippage term on a tight stop can exceed the spread term. On a 30-pip stop the spread alone is 0.026R on EURUSD; a further 2 dollars of slippage per lot on the same stop adds 0.0067R, which sounds small until it is compared with a rule whose whole claimed edge is a few percent of R.

The practical rule for the pipeline: state the venue, add a slippage term to the round turn, and treat any candidate whose edge is within that combined execution band as untestable rather than as marginal.
