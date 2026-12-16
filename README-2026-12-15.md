# No tradeable edge found: a preregistered search for one, and its negative result

Between 13 and 15 December 2026 a research programme asked a single question: can any mechanical
trading rule carry a $5,000 FundingPips 2-Step evaluation to its profit target inside 60 calendar
days, at the risk limit the firm's contract imposes?

**The answer is no.** No rule tested produced a tradeable edge. The one rule that ever cleared a
statistical bar failed when it was run on markets it had never seen. The 60-day objective is closed
by the firm's own 1 percent per-trade risk cap rather than by a shortage of searching.

**Nothing in this repository is a trading recommendation, financial advice, or a system to copy.**
There is no strategy here to follow. The programme's own conclusion is that the rules it tested do
not work, and a reader who treats any number in these files as a signal has misread all of them.

## What was tested

- 7 strategy families (candlesticks, levels, structure, order blocks, geometry, opening range, failed
  breakout) and 56 of 69 hand-written strategy definitions, each written as mechanical code.
- 13 instruments of one-minute HistData quotes, 2010 to 2025, resampled to H4 and M30 in London time.
- Two independent implementations of every rule, which had to agree trade by trade on count, entry
  price and exit type before any number counted.
- Parameter grids and decision thresholds declared before each run, with the significance bar derived
  from the number of configurations actually run (t 3.023 at 20 cells rising to 4.899 for a
  best-in-grid figure over 51,800 configurations).
- A cross-sectional holdout: five instruments for discovery, eight further instruments run once with
  the rules frozen. One of the eight, GRXEUR, is excluded from every pooled figure for a vendor data
  break, so seven are usable and seven is what the results below rest on.

## What was found

- Every family is negative or zero at its pooled median. His 56 tested definitions run between
  -0.21R and +0.0066R per trade on unseen instruments.
- The best result anywhere was the Donchian baseline, Nasdaq long: +0.1883R per trade, t 5.00, 974
  trades. On the seven usable unseen instruments it went to -0.0137R. That is the signature of a fitted
  sample, not an effect.
- The seven usable unseen instruments came out worse than the five originals on every cell tested.
- The arithmetic that decides the objective: the hurdle is 13R divided by the trades a rule can actually
  execute in 60 days, which is 0.325R per trade at exactly 40 trades and rises as the frequency falls.
  The best measured rule delivers 0.19R at about 10 trades per 60 days, which is 1.88R in the window, a
  factor of 6.8 short of its own 1.30R hurdle. The fastest rule that ever cleared a bar delivers 2.14R,
  a factor of 6.1 short of 0.317R at its 41 trades. Nothing came closer than a factor of six.
- The risk side closes it independently. At the contractual 1 percent risk cap the Nasdaq baseline
  passes eventually in 98.8 percent of simulated attempts but takes a median of 377 days, and 0.0
  percent of attempts finish inside 60 days. Gold passes 75.2 percent eventually at a median of 341
  days. The short-side controls breach in 59 to 84 percent of attempts at the smallest size.

The full negative result, including every definition that failed, the rules that produced no number
at all, and the data defect that produced one false positive, is in [FINDINGS.md](FINDINGS.md).

## The one thing that makes this readable

The programme's headline pass probability was revised downward three times on 14 December, each time
because a modelling error had been found, including the firm's own minimum-trading-days rule, which
had been left out of the first simulation. The revisions stay in the record rather than being tidied
into one final figure, because a research programme that shows only its last number is not evidence.
The current figure is not quoted here: it depends on assumptions set out in
docs/preregistration/SIMULATION-SPECIFICATION-v1.0.md, and the honest way to read it is with them.

## Where everything lives

| path | what it is |
|---|---|
| [FINDINGS.md](FINDINGS.md) | The result: what failed, at what depth, and what has no evidence either way |
| [docs/programme/](docs/programme/) | The nine-document programme, merged, plus its source file |
| [docs/register.md](docs/register.md) | Every one of his 69 strategy definitions and what happened to it |
| [docs/families.md](docs/families.md) | The seven families, their cells, their pooled and best results |
| [docs/preregistration/](docs/preregistration/) | The preregistration record, the S11 variant, the simulation specification, the risk table |
| [docs/coverage/](docs/coverage/) | What sources were searched, how far, and where the searching stopped |
| [docs/limits/](docs/limits/) | What cannot be reproduced, and what a reader must know before trying |
| [docs/ARTEFACT-MAP.md](docs/ARTEFACT-MAP.md) | Every file's original name and hash, so the copies here can be checked |
| [results/](results/) | The trade-level and ledger files the numbers come from |
| [code/](code/) | The engine and scripts, with [code/PROVENANCE.md](code/PROVENANCE.md) saying which are reconstructions |
| [data/](data/) | Where the price data comes from and how to rebuild it. The data itself is not in this repository |
| [MANIFEST.sha256](MANIFEST.sha256) | A hash per committed file |

## Read the provenance before the code

The originals of the result files and some of the engine were destroyed in a sandbox failure on 15
December 2026 and rebuilt the same day. What is here is what actually ran, and three files are
reconstructions. [code/PROVENANCE.md](code/PROVENANCE.md) names each one and says what evidence
shows it is faithful. Presenting a reconstruction as an original would be the one thing in this
repository that could genuinely mislead someone, so it has its own file rather than a footnote.

## Method, in one paragraph

Each rule is written as code twice, from the same written definition, by different code paths. Both
implementations must agree on the number of trades, on the entry price of every trade in order, and
on the exit type of every trade; agreement on the average is not agreement. Only then is a statistic
computed. Each statistic carries its trade count. The bar it must clear is derived from how many
configurations were run, so that a search cannot manufacture a result by trying enough things. Every
rule is then run once on instruments it was not developed on, and once on a held-back period.

## Data

The price data is public vendor data from HistData.com and is not redistributed here. [data/README.md](data/README.md)
says which instrument-years the programme used and how to rebuild the set.

## Status

All three approval gates are **not approved**. The current revision of the programme document marks gate A,
gate B and gate C withheld pending independent review, and nothing in this repository approves its own
work. Research is frozen at his instruction while the documents go through that review. Nothing here is
an active strategy, and no evaluation account was purchased.
