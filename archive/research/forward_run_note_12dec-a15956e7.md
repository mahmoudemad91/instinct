# Forward-run note: what the record is evidence about

12 December 2026. This note sits outside `frozen_usdjpy_orb_90_16_12dec.md` on purpose. That
specification is frozen at sha256 68c638af... and stays byte-identical; nothing here changes the rule,
the cost model, the data protocol, the row schema or the review schedule. This note records what the
frozen record will and will not be evidence about, which the random-entry benchmark settled.

## The finding that changes the interpretation

The random-entry benchmark (ledger T965, 2,433 sessions, 3,000 draws, seed 20261212) decomposed the
cell's gross edge into three parts:

| component | gross R per trade | how it was measured |
|---|---|---|
| the bare construction, random entry and random direction | +0.045 | variant A |
| the direction of the break | +0.084 | variant D against A |
| the moment of entry, at the range extreme | +0.012, t 0.51 | variant C against the cell |
| total, the cell | +0.151 | the registered cell |

Entering at an arbitrary minute in the break's direction captures 91 percent of the cell's gross. The
excess over a random entry is +0.105R at a paired t of 2.91, so the cell is not a random entry, but the
information is in which side the break takes, not in when the stop order fills.

## What follows for the record, stated plainly

- The record is testing **whether the direction of the first 90-minute range break carries information
  into the rest of the London session.** That is the hypothesis with evidence behind it, at t 2.4 to 2.9
  on development data and at t 0.7 to 1.1 on the ten months of 2026, where the sample has no power.
- The record is **not** testing whether a stop order at the range extreme earns anything. On the evidence
  available that part does no work: +0.012R at t 0.51, indistinguishable from entering at any other minute
  in the same direction.
- The stop order is still what the frozen specification executes, and it stays that way, because a
  specification that gets clarified after the fact is not frozen. The consequence is only that the forward
  record measures a slightly noisier version of the signal than the one that carries the evidence.

## What would make the record uninformative

If the direction effect is real and the entry moment is noise, then the record's power is set by the
direction call alone, and the stop order adds variance without adding signal. A forward record of the
frozen cell is therefore a slightly less efficient test of the same hypothesis than a record of the
direction call would be. It is still a valid test of the frozen rule, which is what was registered.

## The bar this record faces

The excess over a random entry is +0.105R at t 2.91 on development data. That clears a single-hypothesis
bar of about 2.0 and does not clear the 4.53 family bar the programme used to close fourteen families.
Both are stated in the record so the forward result cannot be read as more than it is: a confirmation of
a signal that was already at the edge of significance on data that had been searched.

## Comparability note, from T962

The index verdicts in this register rest on NSXUSD, the HistData CFD series, with a modelled cost of one
index point that T545 records as an upper bound at 1.8 times measured on NAS100 and 2.4 times on SPX500.
A grid run on the broker NDX100 parquets with measured spreads from mid-2023 is a different instrument
series, a different session and a different cost basis. The two must never be quoted in one sentence, and
where the NDX100 spread column is zero the cost is an assumption that carries the imputed label on the row.
