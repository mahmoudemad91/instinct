# 2016-2025 sweep: raw output, reproduced

Reproduction of a count already made. No market data read, no window data inspected, no test run.

## Sources searched, exactly

| what | detail |
|---|---|
| file | `/downloads/systems/trial_ledger.csv`, 764 data rows, T001 to T764 |
| fields | `family`, `variant`, `free_params`, `note`, `status` (all five joined, lowercased) |
| fields NOT searched | `spec_id`, `source`, `instrument`, `cost_model`. There is no `decision` column in the ledger. |
| also not searched | the decision record / chat transcript, the METHOD_NOTES, the markdown reports, the cell-level files. This was a ledger keyword scan and nothing else. |
| method | substring match, case-insensitive, no stemming, no regex |

That last row is the important admission: my three figures are ledger-only. The prose report said "counted from
the ledger", which was true, but it did not say which fields, and it did not say that no other source was
searched.

## The script

```python
rows = list(csv.DictReader(open("/downloads/systems/trial_ledger.csv")))
FIELDS = ["family","variant","free_params","note","status"]
def scan(patterns, fields):
    out = []
    for r in rows:
        blob = " ".join((r[k] or "") for k in fields).lower()
        if any(p in blob for p in patterns):
            out.append(r["trial_id"])
    return out

w1 = scan(["2016-2025","2016 to 2025"], FIELDS)      # 84
w2 = scan(["held out","held-out","holdout"], FIELDS) # 61
w3 = scan(["validation 2016","val 2016"], FIELDS)    # 25
union = sorted(set(w1) | set(w2) | set(w3))          # 116
```

## The counts, and the reconciliation with your independent check

| measure | my pattern | my fields | my count | your count | explanation |
|---|---|---|---|---|---|
| rows naming the window | `2016-2025` or `2016 to 2025` | all five | **84** | 81 (bare `2016`, note+family) | reproduces as bare `2016` over note+family: 81. See the grid below. |
| rows saying held out | `held out`, `held-out`, `holdout` | all five | **61** | 19 | see the driver table |
| rows saying validation 2016 | `validation 2016`, `val 2016` | all five | **25** | 25 | **agrees** |
| union of the three | - | - | **116** | - | the figure in my report |

### Where the 84 and the 81 come from

| field set | my `2016-2025` pattern | bare `2016` |
|---|---|---|
| note only | 61 | 81 |
| note+family | 61 | 81 |
| note+family+variant | 83 | 101 |
| all five fields | 84 | 102 |

Bare `2016` over note+family is the closest reproduction of your 81. My 84 is `2016-2025` over five fields,
so it counts rows whose window is named in `variant` or `free_params` or `status` rather than in the note.
The two numbers measure different things and neither is wrong; mine was under-described.

### Where the 61 and the 19 come from: the spelling does it

| spelling searched | note only | note+family | all five fields |
|---|---|---|---|
| `held out` (space) | 32 | 33 | 48 |
| `held-out` (hyphen) | 17 | 17 | 19 |
| `holdout` (one word) | 10 | 10 | 11 |
| space + hyphen | 36 | 37 | 53 |
| all three | 44 | 45 | 61 |

**Your 19 reproduces exactly: the hyphenated form `held-out` across all five fields is 19 rows.** The space
form alone is 32 rows in the note, and the three spellings together are 61. So the gap is spelling, not data:
I counted `held out`, `held-out` and `holdout` together, and you counted the hyphenated form.

Fields that carried my match, a row counted once per field: `note` 44, `status` 14, `variant` 13, `family` 3.

### Every number in both of our checks, and the rule that produces it

| figure | rule that produces it exactly |
|---|---|
| your 81 | bare `2016`, fields note+family |
| your 19 | `held-out`, all five fields |
| your 25 | `validation 2016`, any field set tried |
| my 84 | `2016-2025`, all five fields |
| my 61 | `held out` + `held-out` + `holdout`, all five fields |
| my 25 | `validation 2016` + `val 2016`, all five fields |

Every figure on both sides is reproducible from the same 764-row file. None of them is a data dispute; all
of them are rule disputes, and the rule was not stated in my report. The honest form of my sentence should
have been: "84 rows name 2016-2025 somewhere in family, variant, free_params, note or status, of which 25
state a 2016 validation window explicitly".

## Every trial ID behind every count

### w1: rows naming the window by date (2016-2025): 84 rows

T515, T517, T525, T528, T530, T531, T532, T534, T535, T536, T541, T543, T547, T548, T551, T552, T553, T555, T556, T557, T558, T559, T561, T562, T563, T564, T566, T570, T573, T574, T601, T603, T604, T606, T607, T610, T625, T626, T627, T628, T629, T631, T632, T633, T634, T635, T636, T638, T643, T646, T647, T649, T650, T653, T654, T703, T715, T717, T718, T719, T720, T722, T726, T733, T734, T735, T736, T737, T740, T741, T742, T743, T744, T745, T746, T747, T748, T749, T750, T751, T752, T758, T760, T763

### w2: rows saying held out: 61 rows

T601, T603, T604, T606, T607, T612, T613, T620, T621, T622, T623, T624, T625, T626, T627, T628, T629, T630, T631, T632, T633, T635, T636, T639, T640, T641, T642, T643, T645, T646, T647, T649, T650, T651, T652, T698, T703, T705, T706, T707, T709, T710, T712, T713, T715, T718, T720, T722, T723, T724, T725, T726, T730, T738, T748, T754, T756, T760, T761, T762, T763

### w3: rows saying validation 2016: 25 rows

T515, T517, T525, T528, T530, T531, T535, T536, T541, T543, T551, T552, T553, T555, T556, T557, T558, T559, T561, T562, T563, T564, T566, T570, T634

### Union of the three: 116 rows

T515, T517, T525, T528, T530, T531, T532, T534, T535, T536, T541, T543, T547, T548, T551, T552, T553, T555, T556, T557, T558, T559, T561, T562, T563, T564, T566, T570, T573, T574, T601, T603, T604, T606, T607, T610, T612, T613, T620, T621, T622, T623, T624, T625, T626, T627, T628, T629, T630, T631, T632, T633, T634, T635, T636, T638, T639, T640, T641, T642, T643, T645, T646, T647, T649, T650, T651, T652, T653, T654, T698, T703, T705, T706, T707, T709, T710, T712, T713, T715, T717, T718, T719, T720, T722, T723, T724, T725, T726, T730, T733, T734, T735, T736, T737, T738, T740, T741, T742, T743, T744, T745, T746, T747, T748, T749, T750, T751, T752, T754, T756, T758, T760, T761, T762, T763

### Which fields each held-out row matched in

| trial | matched phrase | fields |
|---|---|---|
| T601 | held out,held-out | note |
| T603 | held out | note |
| T604 | held out | note |
| T606 | held out | note |
| T607 | held out | note |
| T612 | held out,held-out | note |
| T613 | held out,held-out | note |
| T620 | held out | note |
| T621 | held out,held-out | note |
| T622 | held out,held-out | note |
| T623 | held out | note |
| T624 | held out | note |
| T625 | held out | note |
| T626 | held out | note |
| T627 | holdout | variant, note |
| T628 | held out | note |
| T629 | holdout | variant, note |
| T630 | held-out | note |
| T631 | holdout | variant, note |
| T632 | holdout | variant, note |
| T633 | holdout | variant, note |
| T635 | held out,held-out,holdout | variant, note |
| T636 | held out,held-out | note |
| T639 | held out,held-out | note |
| T640 | held out,held-out | note |
| T641 | held out | note |
| T642 | held-out | variant, note |
| T643 | held out | note |
| T645 | held out | family, note |
| T646 | held out,held-out | variant, note |
| T647 | held out | note |
| T649 | held out | note |
| T650 | held out,held-out | note |
| T651 | held-out | note |
| T652 | held-out | note |
| T698 | held out | variant |
| T703 | held out | variant |
| T705 | held out | status |
| T706 | held out | status |
| T707 | held out | status |
| T709 | held out | status |
| T710 | held out | status |
| T712 | held-out | status |
| T713 | held out | status |
| T715 | held out | variant |
| T718 | held out,held-out | variant, status |
| T720 | held out | status |
| T722 | held out | family, status |
| T723 | held out | status |
| T724 | held out | status |
| T725 | held out | status |
| T726 | held out | variant, status |
| T730 | held out | note |
| T738 | held out,held-out | note |
| T748 | held out | note |
| T754 | holdout | note |
| T756 | holdout | note |
| T760 | held out,holdout | family, note |
| T761 | held out,held-out | note |
| T762 | held out,holdout | note |
| T763 | holdout | note |

## Your second question: does any ledger row fit on a window that includes 2013-2015

**Yes. 85 rows.** These are rows whose own text states a fit, selection or training window that
runs to 2014 or 2015, so 2013-2015 sits inside the window they were fitted or selected on. If the design
treats 2013-2015 as its validation block, it is inside the training window of every row below.

By phrase:

| window phrase | rows |
|---|---|
| `2005-2014` | 52 |
| `2005-2015` | 32 |
| `2005-2013` | 4 |
| `2010-2015` | 1 |
| union of the four | **85** |

One caveat that cuts the count: 24 of the 85 are annotation rows whose `family` begins
"flag on TNNN" - they restate another row's window rather than running a fit of their own. The count of
rows that state their own fit or selection window is therefore **61**, not 85.
Both readings answer the question the same way: yes, and not marginally.

The 52 rows on `2005-2014` and the 32 on `2005-2015` are the ones that matter for your question. Share of
each named family that states such a window:

| family | rows on 2005-2013/14/15 | rows in family |
|---|---|---|
| ORB regime conditioning | 15 | 23 |
| ORB exit logic | 8 | 24 |
| big-figure barrier | 4 | 8 |
| portfolio construction against the challenge target | 2 | 4 |

So it is most of the ORB families rather than all of them, and enough of each that a three-year 2013-2015
block would be a block those families were fitted and selected on.

| trial | matched window phrase | fields |
|---|---|---|
| T358 | 2005-2014 | free_params |
| T359 | 2005-2014 | free_params |
| T360 | 2005-2014 | free_params |
| T361 | 2005-2014 | free_params |
| T362 | 2005-2014 | free_params |
| T363 | 2005-2014 | free_params |
| T364 | 2005-2014 | free_params |
| T365 | 2005-2014 | free_params |
| T366 | 2005-2014 | free_params |
| T367 | 2005-2014 | free_params |
| T368 | 2005-2014 | free_params |
| T369 | 2005-2014 | free_params |
| T402 | 2005-2014 | note |
| T403 | 2005-2014 | note |
| T404 | 2005-2014 | note |
| T405 | 2005-2014 | note |
| T406 | 2005-2014 | note |
| T407 | 2005-2014 | note |
| T408 | 2005-2014 | note |
| T409 | 2005-2014 | free_params |
| T478 | 2005-2014 | note |
| T479 | 2005-2013 | note |
| T480 | 2005-2013 | note |
| T481 | 2005-2013 | note |
| T482 | 2005-2013 | note |
| T488 | 2005-2014 | free_params |
| T500 | 2005-2014 | free_params |
| T502 | 2005-2014 | variant |
| T515 | 2005-2015,train 2005 | note |
| T517 | 2005-2015,train 2005 | note |
| T530 | 2005-2015,train 2005 | note |
| T543 | 2005-2015,2010-2015,train 2005 | note |
| T551 | 2005-2015 | note |
| T553 | 2005-2015,training 2005 | variant, note |
| T556 | 2005-2015,2005-2014,training 2005 | note |
| T557 | 2005-2015,2005-2014,training 2005 | note |
| T558 | 2005-2015,train 2005 | note |
| T559 | 2005-2015,training 2005 | note |
| T562 | 2005-2015,training 2005 | note |
| T564 | 2005-2015,training 2005 | note |
| T566 | 2005-2015,training 2005 | note |
| T570 | 2005-2015,training 2005 | note |
| T573 | 2005-2015,training 2005 | free_params, note |
| T574 | 2005-2015 | note |
| T575 | 2005-2014 | note |
| T576 | 2005-2014 | note |
| T577 | 2005-2014 | note |
| T578 | 2005-2014 | note |
| T579 | 2005-2014 | note |
| T580 | 2005-2014 | note |
| T581 | 2005-2014 | note |
| T582 | 2005-2014 | note |
| T583 | 2005-2014 | note |
| T584 | 2005-2014 | note |
| T585 | 2005-2014 | note |
| T586 | 2005-2014 | note |
| T587 | 2005-2014 | note |
| T588 | 2005-2014 | note |
| T589 | 2005-2014 | note |
| T590 | 2005-2014 | note |
| T591 | 2005-2014 | note |
| T592 | 2005-2014 | note |
| T593 | 2005-2014 | note |
| T594 | 2005-2014 | note |
| T595 | 2005-2014 | note |
| T596 | 2005-2014 | note |
| T597 | 2005-2014 | note |
| T598 | 2005-2014 | note |
| T599 | 2005-2014 | note |
| T601 | 2005-2015,2005-2014,training 2005 | note |
| T604 | 2005-2015,training 2005 | note |
| T606 | 2005-2015,training 2005 | note |
| T628 | 2005-2015 | note |
| T634 | 2005-2015,train 2005 | note |
| T704 | 2005-2015 | status |
| T705 | 2005-2015,training 2005 | status |
| T710 | 2005-2015,training 2005 | family, status |
| T713 | 2005-2015 | status |
| T718 | 2005-2015,training 2005 | variant |
| T733 | 2005-2015 | family, note |
| T734 | 2005-2015 | family, note |
| T735 | 2005-2015 | note |
| T746 | 2005-2015 | note |
| T748 | 2005-2015,train 2005 | note |
| T761 | 2005-2015 | note |

IDs: T358, T359, T360, T361, T362, T363, T364, T365, T366, T367, T368, T369, T402, T403, T404, T405, T406, T407, T408, T409, T478, T479, T480, T481, T482, T488, T500, T502, T515, T517, T530, T543, T551, T553, T556, T557, T558, T559, T562, T564, T566, T570, T573, T574, T575, T576, T577, T578, T579, T580, T581, T582, T583, T584, T585, T586, T587, T588, T589, T590, T591, T592, T593, T594, T595, T596, T597, T598, T599, T601, T604, T606, T628, T634, T704, T705, T710, T713, T718, T733, T734, T735, T746, T748, T761

## What this reproduction does and does not establish

- It establishes exactly how the three figures in my report were produced, and that they came from the
  ledger alone.
- It establishes that the 25 for "validation 2016" reproduces on your fields and mine.
- It does not establish the true number of rows that used the window. A keyword count cannot: a row can
  report a 2016-2025 statistic without using the phrase, and a row can mention 2016 without reporting one.
  The three figures are a lower bound on usage and an over-count of nothing.
- It does not establish that a row fitted on 2005-2015 then validated on 2016-2025. 27 rows mention both
  phrases, but a row can name two windows without one being the fit and the other the validation.

What stands on the strongest evidence in the report is not any of these counts. It is the promotion gate:
`systems/backlog_prereg.md` defines it on 2016-2025 ("held-out mean above +0.0678R after cost on 2016-2025"),
and that is a quoted document, not a tally. The counts are context for it, not support for it.
