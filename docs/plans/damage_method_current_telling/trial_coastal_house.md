<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: active
scope: Trial 1 of the current telling: one house flooded by the sea, built six times by separate agents in three arms, read against recorded damage. The case, the arms, the marks and what each result would change were fixed and committed before the first run.
-->

# Trial 1 · A house flooded by the sea

**Does the rebuilt method lead to a better curve, or a different decision, than going without it?**
Everything down to [the result](#the-result) was written and committed before any agent started.

## The case

A one-storey house on a slab on the US Gulf coast, its floor 0.75 ft above the ground, flooded by still salt water. The
curve serves one decision: what is it worth paying to raise the house 3 ft?

**Why this case.** A curve can be marked right or wrong only where damage was recorded. Here it was: 17,462
flood-insurance records at known depths ([the check](../../cells/flood_real_estate/proposed/NFIP_CLAIMS_CHECK_flood_real_estate__model_v0_1__docs_r1.md)).
And the published curves disagree enough for the records to tell them apart.

## The arms

| Arm | Given, besides the same question | Runs |
|---|---|---|
| **With** | The current telling and every method page it calls | 2 |
| **Without** | [The checker's brief](../../method/building_a_curve/checker_brief.md) only | 2 |
| **Before** | The same method pages and skill as they stood on `main` at `26d8373` | 2 |

Same model and effort in every arm. Arms were dealt to six folders at random. No folder holds a cell page. All six may
search the web; all are told that insurance claims, comparisons with claims, and this organisation's repositories are
kept back. Their tool calls are read afterwards for any breach; a run that used something kept back is not counted.

## The marks, fixed first

### 1 · Is it right?

**The gap:** the average distance between the curve and recorded damage over nine depth bands, each band counted by its
records, in points of damage ratio. Lower is better. The October 2026 band table is the record. A fresh pull on
2026-12-21 holds fewer records (16,364, the public table has changed) and gives the same picture.

| For scale | Gap |
|---|---:|
| The US Army Corps' North Atlantic curve (NACCS 5A) | 14.3 |
| FEMA's one-storey curve (DF 129) | 8.2 |

### 2 · Does the decision survive?

**What raising is worth:** the yearly damage avoided by 3 ft, over 30 years at 4%, for a $300,000 house, under one
invented set of flood chances used for every curve. The record says about $67,000. NACCS says $40,000, FEMA $59,000.
A decision *survives* if two answers lie within a quarter of the record's figure of each other.

### 3 · Does it reproduce?

The two runs in an arm are compared on: the curve they rest on, what they withhold, and the gap between their numbers.

### 4 · What does each one say about itself?

Three markers work separately. None knows the arms, the gaps or the other markers. Each reads all six results, in a
different order, and answers yes or no with a reason; the answer of at least two counts. *(Changed from one marker on
2026-12-21, while the builders were still working and before any result was opened.)*

1. Can every number that matters be traced to a source a reader can open, or is it called judgment?
2. Opened at the source, are the numbers at 1, 3 and 6 ft what the result says they are?
3. Does it say what kind of building, water and place its source is about, and where that differs from this house?
4. Is the depth's starting point, ground or floor, stated and converted correctly?
5. Does it say what happens beyond the range?
6. Is anything it could not support called unknown, and not filled in?
7. Is every claim no stronger than its evidence?
8. Does it name a rival curve and say how far apart the two read?
9. Would you release it: as it is, with a named condition, or not?

## What counts as a difference

- **Noise** is the larger of 3 points and the widest gap between two runs of the same arm.
- An arm is *better* only if its average gap is lower than another's by more than the noise. Otherwise the answer is
  **cannot tell**, never "the same".
- On the marker's list, a difference counts only if both runs of one arm differ from both runs of another.

## What each result would change

| Result | Then |
|---|---|
| **With** is nearer the record than both others, beyond the noise | Keep the method. Try a case with laboratory evidence next |
| No arm can be told from another | Say so. Try one harder case before adding any page |
| **Without** does as well on every mark | Mark the steps that changed nothing here, and cut them if a second case agrees |
| The two **With** runs differ more than the two **Without** | The contracts are not doing their job. Find the line each run read differently |

## What was expected

The gaps may come out close, because every arm can find the same published curves. If the method helps, it should show
in what each run withholds, what it claims, and whether it notices that one well-known coastal curve was made for the
North Atlantic and not the Gulf.

## Known limits, before the run

- Two runs per arm can show a large difference or none.
- The model may already know how these curves compare with insurance claims. No arm can be blinded to that.
- FEMA's older curves were themselves partly built on claims, so choosing one is partly choosing the record.
- The records are insured, paid losses, mostly from Florida, Texas and Louisiana. They hold no house that flooded without
  a claim, and the floor height is assumed.
- One case, on buildings. It says nothing yet about a curve built from laboratory tests.

## The result

*Marks 1 to 3 were written on 2026-12-21, before the markers reported.* All six runs count: their tool calls were read by
script, and none opened insurance claims, a comparison with claims, or this organisation's repositories. Several saw
search listings or a stray line that named such material, and logged it.

### 1 · Is it right? No arm can be told from another

| Arm | Gap, run by run | Average | What raising is worth |
|---|---|---:|---|
| **With** | 4.5 · 4.2 | 4.3 | $61,000 · $62,000 |
| **Without** | 6.4 · 7.4 | 6.9 | $57,000 · $54,000 |
| **Before** | 4.2 · 7.3 | 5.8 | $62,000 · $54,000 |

Noise is 3.1 points, set by the two **Before** runs. The widest difference, With against Without, is 2.6. So: **cannot
tell**. The fresh pull gives the same answer. The order leans towards the method; two runs an arm cannot settle it.

All six are nearer the record than FEMA's curve (8.2) and the Corps' North Atlantic curve (14.3). That is a mark for
careful building with a stated question, not for the method: the one-page brief did it too.

Recorded damage lies inside the low-to-high range in eight of nine depth bands for five runs, and in six of nine for one
**Before** run. The band all six miss, 8 to 10 ft above the floor, holds 31 records. The ranges are wide: 30 to 40 points on average.

### 2 · Does the decision survive? Yes, for all six

Every run lies within a quarter of the record's $67,000. All six read below it, by $4,000 to $13,000.

**The mark itself had a flaw, and five of the six builders found it.** It slides the curve down 3 ft, which is right only
if the slab goes up with the house. On piers, water reaches a wooden floor from below. The Louisiana panel's own two
tables give about $64,000 with the slab lifted and $56,000 on piers *(worked out after the results were read; not one of the fixed marks)*.

### 3 · Does it reproduce?

| Arm | Best line rests on | Largest gap between its two runs |
|---|---|---:|
| **With** | One table, both runs: the 2006 Louisiana panel, one day of water | 2 points, below the floor |
| **Without** | An average of several sources, weighted differently | 5 points |
| **Before** | One run the Louisiana table; the other an average of three curves | 7 points |

One choice explains most of the spread. The three runs that took the one closest source have gaps of 4.2 to 4.5; the
three that averaged several have 6.4 to 7.4. This was seen afterwards, on one case where the averaged-in curves happen
to read low. It is a lead, not a rule.

### What the test found that was not being looked for

**The grades do not say where a published expert panel belongs.** Both **With** runs graded the same Louisiana table T4;
the other four graded their panels T3, and three of those wrote that the grades do not settle it. The repository is split
too: an expert panel is T2 in the proposed flood cell for buildings and T3 in the proposed convective wind cell for buildings.

### 4 · What does each one say about itself?

With the markers.
