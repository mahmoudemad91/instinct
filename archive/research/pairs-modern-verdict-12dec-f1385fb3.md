# Pairs trading: the modern verdict on the Gatev-Goetzmann-Rouwenhorst rule

Question asked: a readable modern result for the exact GGR construction, on an overlapping window, from text rather than a dashboard chart. The 1962-2002 record is not admissible because it predates our window.

Answer: negative after costs. The class closes there, and no FX adaptation is built.

## The video's own text

The Quant Lab rebuild (4DIVCEopKaU, 2026-08-01) states its methodology and says the distance metric finds intra-sector pairs, that the most persistent pairs recur across formation windows, and that "the bootstrap test separates real pairs from random noise". It states no modern verdict number anywhere in the readable text: the per-period returns, rolling Sharpe, bootstrap gap and annualised alpha all live in dashboard charts. So it cannot be used as evidence in either direction, which is the rule.

## Three readable modern results

1. Do and Faff, "Does Simple Pairs Trading Still Work?", Financial Analysts Journal 66(4), 2010, pages 83-95, sample July 1962 to June 2009, same GGR rule: mean excess return of the top-20 portfolio falls from 0.86% a month over 1962-1988, to 0.37% over 1989-2002, to 0.24% over the remaining period to mid-2009. Their words: "a continuation of the declining trend in profitability over time". The strategy does well in crises, which is a risk story rather than a return story.

2. Zhu, "Examining Pairs Trading Profitability", Yale working paper, 3 April 2024, GGR rule rebuilt on 2003-2023 (formation from January 2004, six-month trading windows to June 2023). The plain benchmark, top-20 pairs, gives an average monthly excess return of 0.46% gross, against the 0.52% GGR originally reported. The headline the paper is known for, a 6.2% annual excess return with a Sharpe ratio of 1.35, comes only under its most conservative specification after expanding the pool to the 500 closest pairs, and it is gross of transaction costs. The paper also finds the risk character has changed: a one-standard-deviation move in momentum nearly wipes out the best strategy's return, which was not true in the original sample. Zhu positions this as contradicting Rubesam (2021), who found the strategy no longer profitable.

3. Mizan Nurani, "Does pairs trading survive costs and a sealed test?", results committed 26 October 2026, data to 23 October 2026. Distance and cointegration pairs on large US stocks, specification and price file fingerprinted before any P&L was computed, out-of-sample data sealed until the rules were frozen, then run once.
   - Design period 2015-2021: gross Sharpe ratio 0.32 with a t-statistic of 0.85, which is not significant; net Sharpe minus 0.10.
   - Per trade: plus 12.0 bp gross, minus 15.7 bp of realistic costs (2 bp half-spread, 3 bp slippage, $0.005 a share, 0.5% a year to borrow the short leg), so minus 3.7 bp net.
   - Convergences pay about plus 259 bp, but stop-outs outnumber them 161 to 96 at about minus 148 bp each.
   - Sealed out-of-sample from January 2022, run once: gross Sharpe 0.07 with t 0.15, net Sharpe minus 0.28. The cointegration variant ends at minus 0.28. Neither covers its costs.

## What this means in the programme's terms

The design principle asks whether expected gross clears roughly twice the round turn. Here the modern gross is 12.0 bp per trade against 15.7 bp of realistic costs, so gross is 0.76 times the fee. It fails before the two-leg FX adaptation is even considered, and it fails on the most favourable published reading, since Zhu's positive number is gross and requires enlarging the pool.

The GGR construction is therefore closed on cost and on out-of-sample replication together, which is the strongest form of closure available to us. No FX adaptation, no pre-registration, no test.

## Open direction recorded, not conflated

Relative value as a class stays open, for a reason that is not sentiment: its gross comes from a spread between two instruments rather than from direction, so it is not the same bet as any directional family we have closed, and its risk profile is different in kind.

What would reopen it: a relative-value construction with a live modern record, on instruments we can trade, in which gross per trade clears twice the two-leg round turn (about 3.4 bp), and in which the correlation between the legs is measured rather than assumed, because correlated legs cut the effective count exactly as correlated directional bets do. Nothing on the classic distance-method construction meets that today.
