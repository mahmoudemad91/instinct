# Mechanism note: short-horizon reversal as liquidity provision, and why it transfers badly to FX

The written-sources pass was re-pointed at mechanisms rather than results, because a mechanism can be re-derived on our data and a result cannot. This is the first mechanism that matters, because it is the one behind RSI(2), the only candidate in the register with a positive holdout.

## The mechanism in equities

Nagel, "Evaporating Liquidity", NBER working paper 17653, December 2011, full text checked. The Review of Financial Studies 25(7) 2012 version is the published one but its volume and issue are unconfirmed from the document, so the working paper is what is cited here: returns to short-term reversal strategies are a proxy for the returns from liquidity provision. Reversal strategies buy what has just been sold and sell what has just been bought, so their return is what the market pays someone to absorb order flow. Two consequences that matter for us: the return is compensation for taking on inventory risk rather than a forecasting skill, and it should rise when liquidity is scarce and expected volatility is high, which is what the paper finds using VIX as the conditioning variable.

That is a specific reason a widely published rule can keep working, which is what the decay prior demands, and it is why the RSI(2) holdout is credible rather than a survivor of a large search.

## The same mechanism in FX, and its problem

Mancini, Ranaldo and Wrampelmeyer, "Liquidity in the Foreign Exchange Market: Measurement, Commonality, and Risk Premiums", Swiss National Bank working paper 2010-03, full text checked. A Journal of Finance version exists but its volume, issue and sample are unconfirmed from the document, so only the working paper is cited: they build an FX liquidity measure from return reversal, the temporary price change that accompanies order flow, estimated on high-frequency EBS data. The reversal parameter is negative, which is what an illiquidity measure should be, and it deepens sharply after September 2008.

The finding that matters for our count arithmetic: FX liquidity is systematic. Liquidity co-moves across currency pairs, with about 89% of individual liquidity betas positive and 78% positive and significant, and a single latent factor explains the common variation across liquidity measures.

Put the two together and the implication is direct. A reversal-based signal in FX is a bet on the same latent liquidity factor in every pair, so it will show high pairwise correlation across pairs by construction. The correlation ceiling that killed RSI(2) on a stock cross-section applies to an FX reversal family at least as strongly, and probably more so, because in FX the common factor is the thing being traded rather than a side effect.

## What this changes

It removes the most obvious transfer of the only candidate with a positive holdout. RSI(2) on FX pairs is not an untested idea worth trying; it is an idea whose mechanism predicts it will fail the count gate, for the same structural reason it failed on stocks, with a higher correlation rather than a lower one.

It also sharpens the cross-family correlation question. If two closed families are both, underneath, liquidity-provision bets, their returns will be correlated through the same factor even when their entries look different. That is the specific form of the same-bet-in-different-hats worry, and it is testable: regress each family's daily return on a common reversal factor and see what survives.

## Provenance

Nagel 2012 is peer reviewed. Mancini, Ranaldo and Wrampelmeyer exists as an SNB working paper of November 2009 and as a Journal of Finance paper; the figures quoted here come from the working paper text, which is the version read. Neither is a trading rule; both are mechanism evidence and neither is used as a performance claim.
