# Pre-registration round 21: does the pre-FOMC drift travel outside the US large-cap indices
Written 2026-12-06 before the test was run.

Same events (the 85 FOMC meetings), same construction as the verified trade: long for the 48 hours
ending at the 14:00 ET print, net of measured spread plus 1 bp commission, entry 48 hours earlier at
the same print. Only the instruments are new.

New instruments, Dukascopy H1 bid and ask, 2015-2026 (Russell 2000 from 2018-08, its history start):
ussc2000idxusd, gbridxgbp, fraidxeur, eusidxeur, jpnidxjpy, ausidxaud, cheidxchf.

Predictions, stated so the result can contradict them:
  P1 Russell 2000 shows the drift at least as strongly as the large-cap US indices (t >= 2.5), because
     the premium should not be a large-cap composition artifact.
  P2 The non-US indices are weaker than the US ones. If the effect is a US risk premium they should be
     near zero; if it is global risk appetite they should be positive but smaller.
  P3 The combined 14-instrument book has a higher per-event Sharpe than the 7-instrument book, because
     diversification lowers portfolio variance per event without adding events.
Falsifiers: if Russell 2000 fails at t < 2.5, the effect is not a broad US equity premium and I will
say the large-cap result looks compositional. If the non-US set averages zero, the book stays US-only.
If P3 fails, adding instruments buys nothing and the 7-instrument spec stands.
