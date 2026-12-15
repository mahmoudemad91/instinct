# What changed between the two decades: five declared states, none of them survives

Run 12 December 2026 under `prereg_period_effect_12dec.md`, sha256
32a9593c1862dae15176b9b606007c44e0db6ddfb1f48d1d3e724b759e9b42c9, hashed before any state was tested. Code
`period_effect.py`, second construction `period_effect_check.py`.

The fade family, specification's Leg A, all three pairs pooled, split by each state's own trailing 756-day
median using data up to the prior close only. Difference in net R per trade, high state minus low state.

| state | design 2005-2015 | evaluation 2016-2025 |
|---|---|---|
| S1 realised volatility | +0.0059, t +0.16 | +0.0012, t +0.03, permutation p 0.97 |
| S2 short-rate level | +0.0318, t +0.80 | -0.0716, t -2.05, p 0.038 |
| S3 trend strength | **-0.1204, t -3.31, p 0.0008** | -0.0008, t -0.02 |
| S4 dispersion | -0.0186, t -0.51 | -0.0050, t -0.14 |
| S5 volatility of volatility | -0.0234, t -0.64 | +0.0720, t +2.03, p 0.040 |

The second construction, a 4,000-draw permutation test on the same splits, agrees with the t values wherever it
was run: S3 design p 0.0008 against t -3.31, S5 evaluation p 0.040 against t +2.03, S2 evaluation p 0.038
against t -2.05, S1 evaluation p 0.97 against t +0.03.

## The protocol, which is the test

- **Chosen on the design half, carried to the evaluation half.** The largest design-half difference is S3 trend
  strength at -0.1204R and t -3.31, the only thing in the table that clears anything. Carried unchanged to
  2016-2025 it gives **-0.0008R at t -0.02**. Dead. The state that most cleanly separated the two decades
  separates nothing inside the second one.
- **Chosen on the evaluation half, carried to the design half.** The largest evaluation-half difference is S5
  volatility of volatility at +0.0720R and t +2.03, which does not clear the bar of 2.58 even in the window it
  was chosen on. Carried to 2005-2015 it gives -0.0234R at t -0.64, **with the sign flipped**.

## The answer

**The period effect is not explained by any of the five declared states.** Volatility level, the short-rate
level, trend strength, cross-sectional dispersion and volatility of volatility were each given a fair test as a
real-time conditioning variable, and not one carries the fade family's 2016-2025 earning into the other decade.

S3 is the instructive one and it is the trap the pre-registration named: fading a breakout fails when trends
persist, which is economically obvious, and it produces t -3.31 in the decade it was found in. Out of that
decade it produces -0.02. A state that separates two decades by construction was never evidence, and this is
what that looks like when it is measured.

So the fade family's 2016-2025 result stands as one decade of arrangement as far as these five states can tell.
That is the expected outcome, stated as such before the run, and it is a result rather than a failed test: five
declared conditioning variables, none survives out of window, and the lead that came out of the combining track
is now closed.

## What would still be open

A state that is not on this list, or one measured differently, could still explain it. Nothing here rules that
out. What it rules out is the five obvious candidates, at the cost of five declared tries, and it rules out the
practice of choosing a state because it separated the two decades.
