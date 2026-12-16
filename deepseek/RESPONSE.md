# Response to the external audit

This document answers the auditor's nine requests and every finding in their sections 1 to 5. Where a file settles a point it is named. Where nothing on this disk can settle it, that is said plainly rather than covered.

Two things to establish first, because most of the disagreement below turns on them.

**There are two codebases, and the audit is mostly about the older one.** The public repository documents the original programme: `engine5.py`, `book4_rebuilt_full.csv`, `blocks3.py`, the audit pack. That code and those files are not on the disk this response was assembled from. What is on this disk is the clean sweep: the seven family modules, the shape modules, the H4/M30 panel built from one-minute vendor data, and a separate engine written for that sweep. So for each finding the answer says which codebase it lands on. Where it lands on `engine5.py` it is tested against the copy in the repository, which is the copy the auditor read; where it lands on `book4_rebuilt_full.csv`, `blocks3.py` or the audit pack, nothing on this disk can test it, and saying so is better than pretending otherwise.

**Several findings are conceded outright.** The inference is not dependence-aware. The per-trade file cannot reproduce a single trade. The two-implementation gate cannot be re-run from the repository as it stands. The 1 percent cap is an assumption about which document governs. Those are not contested anywhere in this document.

---

## A. The nine requested items

| # | requested | status | where |
|---|---|---|---|
| 1 | Per-trade file with `entry_price`, `stop_price`, `exit_price`, `exit_timestamp`, `exit_kind` populated | **not available** | The engine never wrote `stop_price`, `target_price` or `gross_R`. `book4_rebuilt_full.csv` is not on this disk. A 857-row export with entry and exit timestamps and prices *is* supplied, but without the stop and target. Section C.1 and `trades/`. |
| 2 | Family modules and shape modules | **supplied** | `code/families/` (19 modules, f1_a through f7_b) and `code/shapes/` (10 modules, `spec.py`, `sr_a`, `sr_a2`, `sr_a3`, `sr_b`, `sr_b2`, `sr_b3`, `run_sr`, `run_sr2`, `run_sr3`). |
| 3 | The original `m1_lib` loader, or a diff | **partly** | The original is not on this disk. `code/loader/` holds `m1_lib_fixed.py` and a diff against the sweep's own loader, `lib.py`. Section B.3. |
| 4 | The audit pack the reproduction claim refers to | **not available** | Not on this disk. The four trade counts and four net figures quoted in `PROVENANCE.md` cannot be checked here. Section B.5. |
| 5 | Minute data, or a checksummed manifest and a small sample | **supplied as manifest and samples** | `data/DATA-MANIFEST.sha256` covers all 190 vendor files (11 one-minute CSVs, 179 yearly zips, 775 MB). `data/raw-m1-sample-XAUUSD-2010-03-15.csv` is the 240 minutes that make up the first H4 bar in `data/h4-sample-XAUUSD-2010-03-16.csv`. |
| 6 | A trade-level export with timestamps, prices optional | **supplied** | `trades/f1-xauusd-X1-trades.csv`, 857 rows, entry and exit timestamps to the hour, entry and exit prices, exit reason, net R. This is a different book from `book4_rebuilt_full.csv`; section B.2 says how they differ. |
| 7 | The code that applies the 1% risk cap | **supplied, and it is not what the wording implies** | `code/sizing/sim_sizing.py`, line 19, `bal *= (1.0 + risk*RS[i])`, with `risk` swept over 0.5, 1, 2, 3 and 5 percent at line 69. The cap is a sizing parameter, not an enforced constraint. Section D. |
| 8 | `MANIFEST.sha256` | **supplied, newly generated** | `MANIFEST.sha256` at the root of this folder covers every file in it. `data/DATA-MANIFEST.sha256` covers the vendor data. |
| 9 | `docs/coverage/...`, `docs/families.md`, `docs/register.md` in raw form | **not on this disk** | They live in the repository, not in the sweep environment. Nothing here can add to them. |

Three of the nine are fully satisfied, two partly, four not at all. That is the honest count.

---

## B. Their findings, section by section

### B.1 Data and preprocessing

**Minute data absent.** Conceded, and it is the root of the reproducibility problem: without 775 MB of vendor files nothing on the disk produces output. `data/DATA-MANIFEST.sha256` now gives a sha256 and a byte size for all 190 files, so the exact data set is identifiable even though it cannot be shipped. `data/raw-m1-sample-XAUUSD-2010-03-15.csv` is 235 one-minute rows taken from `data/hist/XAUUSD_2010.zip`, the file the loader actually reads, with the vendor stamp in New York local time and the converted London timestamp beside it. The stamps run from `20100315 200000` to `20100315 235900`. New York was on daylight time from 14 March 2010 and London not until 28 March, so that window is UTC-4 and converts to 00:00 through 03:59 London on 16 March, which is precisely the bin of the first H4 bar in `data/h4-sample-XAUUSD-2010-03-16.csv`. The check has been run: the 235 minutes aggregate to 1108.88 open, 1110.68 high, 1108.18 low, 1110.60 close, and the published bar is identical on all four. A reader can repeat it on 235 rows without the 775 MB.

**The GRXEUR break and the check that was run only on GRXEUR.** Conceded without qualification. A scale break moved the file from 3065 to 16429 in one bar, produced a +1.05R artefact, and the check that found it was run on GRXEUR only and only after the artefact appeared. The package states this in 1.3a and lists the per-instrument integrity check for every other instrument as missing evidence, M8. The auditor's inference is right: the same defect could be sitting undetected in any of the other twelve instruments. What would close it is a maximum single-bar log return, longest gap and count of bars outside five standard deviations, per instrument, run before anything else. That is documentary work and it has not been authorised. GRXEUR is excluded from every pooled figure in the current package, which limits the damage but does not repair the method.

**The 2023 thinning.** Conceded as to provenance. The counts in the package are labelled R, meaning repeated from a report and not verified against a surviving artefact: there is no saved integrity report, no vendor file identifier, no build version and no per-count source. The effect is real and the package records it, but a reader cannot check it from the package. With the manifest, he can now rebuild the bar counts per year from the same zips and check the February to July 2023 hole himself.

**The loader.** Conceded that the original cannot be confirmed, because the original is not on this disk. What is on this disk is two reimplementations written independently: `m1_lib_fixed.py` (18 lines, the repository's) and `lib.py` (the sweep's). `code/loader/loader-diff.txt` is a unified diff of the two. They perform the same three operations in the same order: parse the vendor stamp as naive, localise to `America/New_York`, convert to `Europe/London`, then sort by timestamp and drop duplicate timestamps. The differences are a path constant, a cache size, an `is_zipfile` guard, an empty-frame guard and the function name. That is as close to confirmation as two independent reimplementations can get, and it is not the same thing as confirming the original. The auditor's point stands.

### B.2 Look-ahead, entry timing and execution modelling

**The same-bar entry and stop.** This is the finding that would flatter every cell, so it gets the long answer in section C.1. In summary, and this is now settled against the code rather than conceded: in `engine5.py` the stop loop does begin at the entry bar, and for eight of the eleven family variants the entry price is that bar's open, which makes the test correct. For two of them, C2 and D3, the entry price is that bar's close, and there the defect the auditor describes is real. It does not flatter the result: because those two families have no target, a same-bar test can only manufacture losses, never wins.

**`exit_kind` is a constant.** Conceded for `book4_rebuilt_full.csv`, which this disk does not hold. The sweep's own per-trade dump does not have this problem: every row carries `stop` or `target` in the exit-reason field, and the golden sample and the 857-row export both show it. If a reimplementation is to be reconciled by exit type, it has to be reconciled against the sweep's dumps, not against the book.

**No time of day anywhere.** True of `book4_rebuilt_full.csv`, and it is why the daily-loss breach counts are approximate. Not true of the sweep: `trades/f1-xauusd-X1-trades.csv` carries entry and exit timestamps to the hour with the London offset attached, 857 rows. The daily-reset question can be asked of that file, though not answered by it, because it holds one family rather than the book.

**The gold intraday path.** Conceded for the book, where three of four cells are simulated on a trade-level approximation with one adverse excursion per trade. The sweep does not work that way: gold is traded on H4 bars aggregated from one-minute vendor data from 2010 onward, so there is an intrabar path at H4 granularity. What the sweep cannot do is order the path inside a bar, and it resolves that ambiguity against the strategy by testing the stop before the target. That is a pessimism, not an optimism, and it is stated in the package.

### B.3 Statistical inference and multiple testing

**Conceded in full, and it is the most serious finding in the audit.** The t-statistics are plain one-sample t on trades that overlap and cluster. There is no cluster-robust standard error and no block bootstrap anywhere in the results. The declared bars, 3.748 at 280 cells and 4.899 at 51,800 configurations, are computed under an independence assumption the data does not satisfy, so a Bonferroni bar sitting on top of a non-robust t does not deliver a valid family-wise error rate. The package ranks this first among its own methodological weaknesses and 7.6 proposes the max-statistic method that would address it. That method has never been implemented, its assumptions have never been checked and its coverage has never been verified, and the package says so at the top of the section rather than in a footnote.

One thing worth stating precisely, because it cuts against us and not for us. A dependence-aware method widens the interval. Wider intervals make |t| smaller, so fewer results clear their bars. The direction of this error is therefore that the programme's bars were too lenient, which means the negative result is, if anything, understated. That does not repair the protocol. A method that cannot establish what it claims is broken whether or not its error happens to point the convenient way.

**The arithmetic inconsistency.** Answered in section C.2. The auditor is right that the two documents cannot both be describing the same rule, and on the evidence here the specification's sentence is the wrong one.

### B.4 Risk model and the 1 percent cap

**Conceded, and it belongs in the findings rather than the appendix.** The negative conclusion rests on treating the 1 percent per-trade cap as binding. The firm's Trading Objectives page calls it a guideline and says so explicitly; the programme's position is that the contract language is imperative and that a breach is a conduct matter. That is a judgement about which document governs, not a fact. At 2 percent risk the Nasdaq long passes inside 60 days in 12.6 percent of attempts and at 5 percent in 40.2 percent, against 0.0 percent at 1 percent. A reader who does not accept the 1 percent reading gets a materially different answer, and the findings should say so in the findings, prominently, not only in a preregistration appendix.

**The code that applies the cap.** `code/sizing/sim_sizing.py`. The cap is not enforced as a constraint inside a trade generator. It is the `risk` parameter of the equity simulation, line 19, `bal *= (1.0 + risk*RS[i])`, applied once per trade to the running balance, with one position at a time and no lot quantisation. Line 69 sweeps it over 0.5, 1, 2, 3 and 5 percent. That is where the 2 percent and 5 percent rows come from, and it is also the honest answer to the auditor's question: there is no place in the engine where a trade is rejected for exceeding 1 percent. The 1 percent is an input to the sizing study, and the study was run at other inputs. The findings should not describe the cap as enforced.

### B.5 Reproducibility and provenance

**The reconstructions.** Conceded and unverifiable here. `engine5.py` is partly reconstructed and its last ten lines were written by a recovering agent; `blocks3.py` was written on 15 December. Neither file is on this disk, so nothing in this folder can confirm or deny how much of either is original. A file that is partly reconstructed should be labelled as such at the top of the file itself, not only in a provenance note, because a reader who opens the code will not read the note first.

**The two-implementation modules.** Supplied. `code/families/` holds all nineteen: f1_a, f1_b, f2_a, f2_b, f3_a, f3_b, f4_a, f4_b, f5_a, f5_b, f6_a, f6_a2, f6_b, f6_b2, f6_c, f6_d, f6_sess, f7_a, f7_b. `code/shapes/` holds `spec.py`, `sr_a`, `sr_a2`, `sr_a3`, `sr_b`, `sr_b2`, `sr_b3` and the three runners. The a2, a3, b2 and b3 pairs are there. The gate can be re-run on these, and `results/*_gate.csv` holds the recorded agreement counts for each family.

**The AUDJPY reproduction.** Not on this disk. Conceded: it cannot be supplied from here, and the gate cannot be completed for that instrument without it.

**The audit pack.** Not on this disk. Conceded: the reproduction claim of 3,153 / 2,951 / 3,012 / 2,374 trades and +0.0795 / +0.0334 / +0.0384 / +0.2140 net cannot be checked here, and a claim of exact reproduction is worth nothing if the thing reproduced is gone.

**The per-trade file.** Conceded, and answered as far as it can be in section C.1 and in `trades/`.

**Absolute paths.** Present in this folder too, as `/workspace/data/...`. They are inert outside the environment that ran the sweep, exactly as the auditor says of `/downloads/systems` and `/downloads/audit_pack`. Left verbatim, because editing quoted code makes it no longer the code that ran.

---

## C. The two answers asked for straight

### C.1 The same-bar entry and stop

The auditor's claim is that the emit function begins the stop-check loop at the entry bar index, so a stop-out can be recorded on the same bar as entry without proving the intrabar path reached the stop after entry. That is a correct description of a real defect **if the entry is taken at that bar's close**. It is not a defect if the entry is taken at that bar's open, because then every price in the bar follows the entry price and the whole bar's range is legitimately available to the trade.

In the sweep engine the entry is the open. `f1_a.py`, line 67:

```
        e=i+1; entry=o[e]; A=atr[i]
```

The signal is detected on the close of bar `i`; the entry is the open of bar `i+1`; and the exit loop at line 81 begins at `j=e`, which is the entry bar:

```
        for j in range(e,len(c)):
```

So on the entry bar the engine compares the stop and the target against that bar's `o`, `l` and `h`, having filled at that bar's `o`. The fill precedes every other price in the bar. There is no price in the entry bar that the trade could not have reached.

What the engine cannot know is the order of the high and the low inside a bar, and it resolves that by testing the stop first (lines 85 and 86 for a long, 90 and 91 for a short). When a single bar contains both levels, the trade is recorded as a loss. That is a pessimism.

**How often it happens in the sweep.** From the surviving per-trade dumps, F1 arm X1, theta 1.0, 1.5 ATR stop, 2.0 ATR target, trades whose entry bar index equals their exit bar index:

| instrument | trades | entered and exited on the same bar |
|---|---|---|
| EURUSD | 949 | 74 (7.8%) |
| GBPUSD | 918 | 97 (10.6%) |
| USDJPY | 934 | 72 (7.7%) |
| NSXUSD | 888 | 113 (12.7%) |
| XAUUSD | 857 | 86 (10.0%) |

Those are counts over existing dump files, not a re-run.

**The direction of any bias, stated precisely.** With entry at the open, none: the trade has the bar's whole range in front of it. If the entry had been at the close, the effect would depend on which level the bar touched: a target inside the bar would be recorded as a win the trade could not have taken, which is optimistic, and a stop inside the bar would be recorded as a loss taken before entry, which is wrong in the other direction. Since the engine enters at the open, neither case arises.

**Where the finding does land.** On `engine5.py`, and it lands. That file is not on this disk, but it is in the public repository at `code/engine/engine5.py`, 163 lines, which is the copy the auditor read. Read against its own loop bounds, the finding is right for two of the eleven family variants and wrong for the rest.

The exit loop, lines 45 to 48:

```
        for q in range(gi,len(gpos)):
            G=start[i]+gpos[q]
            if side=='up' and L[G]<=stop: fill=min(stop,O[G]); break
            if side=='dn' and H[G]>=stop: fill=max(stop,O[G]); break
```

It begins at `gi`, the index of the bar at which the entry is taken, and on that bar it tests the low, or the high for a short, against the stop. Whether that is correct depends entirely on what price was passed in as `entry` alongside `gi`.

For eight of the eleven variants the entry is that bar's open or a level that the bar has already crossed, so the test is sound: A1 and A3 use `max(o2[j], rh)` and `max(o2[j], nh)`, A4 uses `float(o2[0])` with `gi=0`, B1 uses `max(o5[j], sh[i-1])`, D1 uses `max(o2[j], sh[i-1])`, and C1 passes the close of the previous session's last bar with `gi=0`, which is a later bar entirely. A2, B2 and D2 enter at a level inside the bar, where the ordering of the level and the stop within one bar is genuinely unknown; that is a milder version of the same ambiguity and is not resolved by the code.

**Two variants enter at the close of the very bar whose range is then tested.** Lines 129 to 130 and 136 to 137:

```
                side='dn' if c2[j]>o8 else 'up'; e=float(c2[j])
                emit('C2',i,side,e,(e+mr if side=='dn' else e-mr),p2,j)
```

```
                side='dn' if c2[j]>o8 else 'up'; e=float(c2[j])
                emit('D3',i,side,e,(e+mr if side=='dn' else e-mr),p2,j)
```

`e` is the close of bar `j` and `gi` is `j`. The loop therefore begins on the bar whose close was the entry price and asks whether that bar's low reached the stop. If it did, the trade is booked as stopped on the same bar, and the fill is `min(stop, O[G])`, which for a long is at or below the stop and can even be the bar's open, a price that occurred before the entry. A trade can therefore be recorded as exiting before it entered. That is a defect, and it is a defect of exactly the kind the auditor named.

**Its direction, which is the part the auditor assumed rather than checked.** Both of these variants have a single exit, the stop. There is no target anywhere in `engine5.py`. A same-bar test can therefore only manufacture stop-outs, and every manufactured stop-out is a loss of at least one R. It cannot manufacture a win, because there is no win state to reach. The bias is pessimistic, so the effect of the bug is to make C2 and D3 look worse than they are, not better.

**One further point that matters for `book4`.** `engine5.py` writes two exit kinds, `intraday` and `trailed`, at lines 50 and 69. The auditor reports `exit_kind` as a constant `trailed` on every row of every cell in `book4_rebuilt_full.csv`. If the book kept only the trailed rows, then the intraday rows were dropped somewhere between this file and that one, and with them the C2 and D3 intraday exits. The trailed row for those two variants still begins at the same bar, so it still carries the defect, but the constant `exit_kind` is a separate discrepancy that the two files together reveal: this engine emits two kinds and the book carries one.

### C.2 The 0.19R against the 0.047R

Both documents quote the same window total, 1.88R per 60 days, and decompose it differently.

- `FINDINGS.md`: 0.19R per trade at about 10 trades per 60 days. 0.1883 × 10 = 1.883.
- The simulation specification: 1.88R per 60 days at 0.047R per trade, implying about 40 trades. 0.047 × 40 = 1.88.

Both products are exact, which is why the discrepancy is easy to miss: the total agrees and the factors do not. They cannot describe the same rule at the same frequency, so one of the two sentences is wrong.

**Which one the record supports.** The figure 0.1883R belongs to the Donchian Nasdaq long, t 5.00, which the current package names as the best cell measured anywhere in the programme. Its hurdle is 1.30R, and 1.30R is 13R divided by 10 trades, so the 10-trade frequency is the one attached to that cell in the record. The 0.19R-at-10-trades pair therefore reproduces both the window total and the hurdle exactly.

The 0.047R-at-40-trades pair does not correspond to any cell in the result files on this disk: the seven family grids and the Tokyo grid contain no cell whose mean R is near 0.047 with a 60-day total near 1.88.

**Conclusion.** The specification's sentence is the wrong one. Either it is quoting a different rule and calling it the best, or the frequency is wrong, and in either case the sentence has to be corrected against the rule it names. I have not changed any figure, and I have not corrected the specification: it is not in this environment, and a number changed by a second party without the original in front of them is how the first inconsistency was created. The correction is the owner's to make, in the document that holds the sentence.

---

## D. The 1 percent cap, as a stated assumption

The audit is right that this belongs in the findings and not only in a preregistration appendix. Proposed wording, for the owner to place or reject. It is not applied anywhere by me.

> **Assumption: the 1 percent per-trade risk limit is treated as binding.** The firm's Trading Objectives page describes the 1 percent limit as a guideline and states that a breach is not a hard breach, while the contract language reads as imperative. This programme treats the contract as governing and therefore models 1 percent as a hard cap on risk per trade idea. That is a judgement about which document controls, not a finding of fact. It matters: at 2 percent risk the Nasdaq long passes inside 60 days in 12.6 percent of simulated attempts and at 5 percent in 40.2 percent, against 0.0 percent at 1 percent. A reader who reads the guideline as governing should read every conclusion below about pass probability inside 60 days as conditional on an assumption this programme has adopted rather than established.

---

## E. What we concede, and what we do not

**Conceded without qualification.** The inference is not dependence-aware and the declared bars rest on an independence assumption the data violates. The per-trade file cannot reproduce a single trade, because the stop and target prices were never written. The GRXEUR integrity check was run on one instrument and only after the artefact appeared. The 2023 thinning counts have no surviving artefact behind them. The original loader is gone. The audit pack is gone. The AUDJPY reproduction is gone. `engine5.py` is partly reconstructed. The 1 percent cap is an assumption about which document governs. `book4` has a constant `exit_kind` and no time of day.

**Not conceded.** That the sweep engine records a stop on the entry bar without the trade having had the chance to reach it: the code shows the fill at the open and the loop beginning at that bar, and the rate is 8 to 13 percent, not a quarter to a half. That the sweep's records lack time of day: the 857-row export has it. That the sweep's exit reasons are constant: every row says `stop` or `target`. That the clean sweep's negative result depends on the same-bar question: it does not, because the entry is at the open.

**Cannot be assessed here.** Everything about `book4_rebuilt_full.csv`, `blocks3.py`, the audit pack and the AUDJPY reproduction. `engine5.py` is now assessed, from the copy in the public repository, and the finding is conceded for C2 and D3 (section C.1).

---

## F. What is still missing, in the order that would move the audit

1. **A per-trade export from the sweep engine with the stop and target written out.** One line: `f1_a.py` line 95 currently appends `(i, e, idx[e], entry, exit_i, str(idx[exit_i]), exit_p, etype, gross - cost)`. Appending `stop`, `tgt`, `gross`, `cost` and `risk` to that tuple and re-running one cell produces exactly the file the auditor asked for. It is a run, so it needs the owner's authorisation.
2. **`engine5.py` and `book4_rebuilt_full.csv` as they actually are**, from the environment that holds them, with the reconstructed portions marked inside the files.
3. **The AUDJPY reproduction**, without which the two-implementation gate cannot be completed on that instrument.
4. **The audit pack**, without which the exact-reproduction claim cannot be checked.
5. **The dependence-aware inference implemented and calibrated.** This is the only item on the list that could change a verdict rather than improve a record, and it is blocked on an owner decision rather than on a file.
