# Span parsing: rows whose stated date range overlaps 2016-2025

Rule tested as written: *a stated date range anywhere in the row that overlaps 2016-2025*, with the
stated intent that a row whose span runs 2009-2025 reports a statistic using 2016-2025 observations
without naming the phrase. This is span parsing, not a year-token match.

Read of the ledger only: `/downloads/systems/trial_ledger.csv`, 764 data rows, all ten columns unless
a row says otherwise. No market data, no series, no test, no window inspection, no cell added.

## The ladder

| layer | what is parsed | ten columns | nine, no `free_params` |
|---|---|---|---|
| L1 | year-precision ranges only | 316 | 299 |
| L2 | + month precision (2007-03..2025-12) | 319 | 302 |
| L3 | + open-ended (since/from/pre/before) | 322 | 305 |
| L4 | + full dates (2009-03-15 to 2025-12-31) | 336 | 319 |
| L5 | + "onwards"/"after" forms | 337 | 320 |

**299 reproduces exactly at L1 with `free_params` excluded.** That is the only rule I have found that
gives 299. As written, with every column parsed, the same rule gives 316, and adding the other stated
span forms gives 322 and then 337.

## The 17 rows that make 316 into 299

Rows whose only stated span lives in `free_params`:

| trial | `free_params` text |
|---|---|
| T296 | `4 seeds, block 21, 2005-2024` |
| T297 | `4 seeds, block 21, 2005-2024` |
| T298 | `4 seeds, block 21, 2005-2024` |
| T299 | `4 seeds, block 21, 2005-2024` |
| T300 | `3 seeds, block 21, 2005-2024` |
| T301 | `3 seeds, block 21, 2005-2024` |
| T302 | `3 seeds, block 21, 2005-2024` |
| T303 | `3 seeds, block 21, 2005-2024` |
| T304 | `3 seeds, block 21, 2005-2024` |
| T305 | `3 seeds, block 21, 2005-2024` |
| T306 | `3 seeds, block 21, 2005-2024` |
| T307 | `3 seeds, block 21, 2005-2024` |
| T308 | `3 seeds, block 21, 2005-2024` |
| T309 | `3 seeds, block 21, 2005-2024` |
| T399 | `HistData ASCII M1, GBPUSD+GBPJPY 2005-2025, 42 files` |
| T410 | `frozen rule, 2015-2019` |
| T411 | `frozen rule, 2020-2024` |
| | **17 rows** |

Fourteen of them are one block, T296 to T309, whose window 2005-2024 is written in `free_params` and
nowhere else in the row. The other three are T399, T410 and T411.

## The parsing choices you asked about

| choice | effect on the count |
|---|---|
| inclusive endpoints | 337 (this is the figure above) |
| exclusive endpoints (overlap must be a full year strictly inside) | 337 - no row states a span that touches the boundary only, so the choice does not move the count |
| a bare year treated as a one-year span | 363 at L5. This is the year-token reading, not span parsing, and it is what pulls in publication years such as "Turtle rules (2003)" |
| a bare year NOT treated as a span | 337 at L5 (the figure above) |
| open-ended span with no stated end | runs to 2030, so `since 2009` and `from 2016` count; without them L3 falls to the L1 figure |
| a range like 2009-2025 | counts once per row, not once per span. Rows are the unit, so a row stating three overlapping spans is one row |
| month-precision range inside a year-precision row | counted once, the row is the unit |

## Where the boundary cases sit

| span | rows stating it | overlaps 2016-2025 |
|---|---|---|
| `2005-2025` | 128 | yes |
| `2016-2025` | 94 | yes |
| `2015-2024` | 30 | yes |
| `2015-2025` | 25 | yes |
| `2005-2024` | 22 | yes |
| `2010-2016` | 4 | yes |
| `2009-2016` | 3 | yes |
| `2005-2015` | 33 | no |
| `2005-2014` | 54 | no |
| `2020-2026` | 1 | yes |
| `pre-2016` | 2 | no |

## The ID list at the rule as written (L5, ten columns, 337 rows)

T067, T071, T138, T193, T195, T200, T201, T202, T203, T204, T205, T206, T207, T208, T209, T210, T211, T212, T213, T214, T215, T216, T217, T218, T219, T220, T221, T222, T223, T224, T225, T226, T227, T228, T229, T231, T232, T235, T236, T237, T238, T239, T240, T241, T242, T243, T244, T245, T246, T247, T248, T249, T250, T255, T256, T257, T258, T259, T260, T261, T262, T263, T264, T265, T266, T271, T280, T281, T282, T283, T291, T296, T297, T298, T299, T300, T301, T302, T303, T304, T305, T306, T307, T308, T309, T310, T311, T312, T313, T314, T357, T358, T359, T360, T361, T362, T363, T364, T365, T366, T367, T368, T369, T372, T373, T374, T375, T376, T377, T392, T399, T400, T402, T403, T404, T405, T406, T407, T408, T410, T411, T415, T431, T432, T433, T434, T435, T436, T437, T438, T439, T440, T441, T442, T443, T444, T445, T446, T447, T448, T449, T450, T451, T452, T453, T454, T455, T456, T457, T458, T459, T460, T461, T462, T463, T464, T465, T466, T467, T468, T469, T470, T471, T472, T473, T474, T475, T476, T477, T483, T484, T485, T486, T487, T495, T500, T502, T503, T504, T505, T506, T507, T508, T509, T510, T511, T512, T513, T514, T515, T517, T518, T519, T520, T521, T522, T523, T524, T525, T528, T530, T531, T532, T534, T535, T536, T538, T539, T541, T543, T544, T546, T547, T548, T549, T551, T552, T553, T555, T556, T557, T558, T559, T561, T562, T563, T564, T566, T569, T570, T572, T573, T574, T575, T576, T577, T578, T579, T580, T581, T582, T583, T584, T585, T586, T587, T588, T589, T590, T591, T592, T593, T594, T595, T596, T597, T598, T599, T601, T603, T604, T606, T607, T610, T616, T623, T625, T626, T627, T628, T629, T631, T632, T633, T634, T635, T636, T638, T642, T643, T646, T647, T649, T650, T653, T654, T657, T685, T690, T692, T695, T698, T699, T700, T701, T703, T704, T705, T706, T709, T712, T715, T717, T718, T719, T720, T721, T722, T724, T726, T727, T729, T730, T731, T733, T734, T735, T736, T737, T740, T741, T742, T743, T744, T745, T746, T747, T748, T749, T750, T751, T752, T753, T757, T758, T760, T763

## The ID list at L1 with `free_params` excluded (the 299)

T193, T195, T200, T201, T202, T203, T204, T205, T206, T207, T208, T209, T210, T211, T212, T213, T214, T215, T216, T217, T218, T219, T220, T221, T222, T223, T224, T225, T226, T227, T228, T229, T231, T232, T235, T236, T237, T238, T239, T240, T241, T242, T243, T244, T245, T246, T247, T248, T249, T250, T255, T256, T257, T258, T259, T260, T261, T262, T263, T264, T265, T266, T271, T280, T281, T282, T283, T291, T310, T311, T312, T313, T314, T357, T358, T359, T360, T361, T362, T363, T364, T365, T366, T367, T368, T369, T372, T373, T374, T375, T376, T377, T392, T400, T402, T403, T404, T405, T406, T407, T408, T415, T431, T432, T433, T434, T435, T436, T437, T438, T439, T440, T441, T442, T443, T444, T445, T446, T447, T448, T449, T450, T451, T452, T453, T454, T455, T456, T457, T458, T459, T460, T461, T462, T463, T464, T465, T466, T467, T468, T469, T470, T471, T472, T473, T474, T475, T476, T477, T483, T484, T485, T486, T487, T495, T500, T502, T506, T507, T508, T513, T514, T515, T517, T518, T519, T520, T521, T522, T523, T524, T525, T528, T530, T531, T532, T534, T535, T536, T538, T539, T541, T543, T544, T546, T547, T548, T551, T552, T553, T555, T556, T557, T558, T559, T561, T562, T563, T564, T566, T569, T570, T573, T574, T575, T576, T577, T578, T579, T580, T581, T582, T583, T584, T585, T586, T587, T588, T589, T590, T591, T592, T593, T594, T595, T596, T597, T598, T599, T601, T603, T604, T606, T607, T610, T625, T626, T627, T628, T629, T631, T632, T633, T634, T635, T636, T638, T642, T643, T646, T647, T649, T650, T653, T654, T698, T699, T700, T701, T703, T704, T705, T706, T709, T712, T715, T717, T718, T719, T720, T721, T722, T724, T726, T729, T730, T731, T733, T734, T735, T736, T737, T740, T741, T742, T743, T744, T745, T746, T747, T748, T749, T750, T751, T752, T757, T758, T760, T763

## What this does and does not establish

- It establishes that 299 is reproducible, and names the exact rule that produces it: year-precision
  ranges, every column except `free_params`.
- It establishes that the rule as written, with every column parsed, is not 299: it is 316 at year
  precision, 322 with month precision and open-ended spans, 337 with full dates and the onwards forms.
- It does not establish that any of these rows actually used 2016-2025 observations. A stated span is a
  claim in a note, not a computation. The count is a description of what the rows say.
- The 17-row delta is the whole of the difference between 299 and 316, and it is enumerable, which is the
  useful part: the number is not mysterious, it is one column.
