# The multi-day mechanism, and the arithmetic that makes it hard to use

## What the slice found

Two documented multi-day FX mechanisms, and neither is usable as it stands.

1. Post-extreme overreaction and underreaction. Anusakumar and Abdullah, "Overreaction and underreaction in the foreign exchange market", Journal of Multinational Financial Management 12(2), 2001, pages 153-177: after an extreme one-day currency move, emerging-market currencies overreact, meaning they reverse, while industrial-market currencies underreact, meaning they continue. The split is by market type, so our universe of majors and crosses sits on the continuation side. The evidence base ends in 2001, which puts it outside our window, and it is the only documented mechanism I found that fires on an instrument-specific trigger and persists for days. Under the window rule it cannot be used without a modern replication, and the direction it implies for our instruments is the opposite of the mean-reversion intuition most retail rules assume.

2. Seasonality. "Return seasonality in the foreign exchange market", Applied Economics Letters 25(1), 2018: G10 currency futures yield negative returns in January, sample 1973 to 2015. A real multi-week horizon, and unusable on count: one bet per instrument per year is 0.08 bets per 60 days.

## The arithmetic that makes multi-day mechanisms hard to use here

This is the part worth carrying forward, because it applies to every future candidate of this shape.

The gate requires 80 effective bets per 60 trading days. If each bet is held for H days, the number of positions that must be open at once is 80 x H / 60 = 1.33 x H.

- H = 1 day: 1.3 concurrent positions. A single-instrument rule can just about do this.
- H = 3 days: 4 concurrent positions.
- H = 5 days: 6.7 concurrent positions.
- H = 10 days: 13.3 concurrent positions.
- H = 20 days: 26.7 concurrent positions.

So a rule that holds one position at a time can only clear the count gate if its average hold is under about a day, which is the intraday band where the programme has already measured one basis point of edge against a one-to-two basis point round turn. Any mechanism whose information outlasts a session necessarily requires many concurrent positions, which means a portfolio across instruments rather than a single-instrument rule.

Two consequences follow, and both are structural rather than about any particular rule.

First, the new engine cannot represent such a candidate, since it handles one position at a time, so every multi-day candidate is a harness job rather than a same-day test.

Second, and worse, concurrency is exactly what the correlation ceiling taxes. A 10-day hold needs 13 concurrent positions; if those are spread across FX pairs they share the dollar factor that accounts for a large share of bilateral variation, so the effective count collapses the moment the concurrency is built.

Put plainly: the two requirements now held simultaneously, information lasting longer than a session and 80 effective bets per 60 days, can only be met together by a rule with many concurrent, low-correlation positions. That is not a rule, it is a portfolio, and the portfolio question is the one already pre-registered for the search loop.

## The narrowed structural sentence, restated

No mechanism with information lasting longer than a session appears in the sources read so far that is codable from retail price data on a retail venue and can clear the count gate alone. That is a statement about this literature pass and about the arithmetic above, not about the space, and it stays falsifiable in a specific way: a multi-day mechanism whose triggers are idiosyncratic enough to keep cross-sectional correlation near 0.01 would overturn it, and nothing in this pass found one.

## Provenance

Both papers are peer reviewed; the overreaction paper's sample ends in 2001 and the seasonality paper's in 2015. Neither is used as a performance claim. The concurrency arithmetic is mine and follows directly from the gate's definition.
