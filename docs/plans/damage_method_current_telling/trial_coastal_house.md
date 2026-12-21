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

**On accuracy, no arm can be told from another. The decision survives in all six as delivered; put right, one of them
falls just outside. Opening the sources found errors the score did not show, at least one in each arm.**

![Six runs by their gap from recorded damage. New method 4.2 and 4.5 points, one-page brief 6.4 and 7.4, old method 4.2 and 7.3. FEMA's curve is at 8.2 and the Corps' North Atlantic curve at 14.3. No arm can be told from another](illustrations/2026-12-21_trial_1_result.svg)

*Written on 2026-12-21, marks 1 to 3 before the markers reported, then corrected after an independent reviewer
recomputed them. The runs, the marks, the key and the scripts are in [`trial_1/`](trial_1/README.md).*

### 1 · Is it right? Cannot tell

| Arm | Gap, run 1 · run 2 | Average | What raising is worth |
|---|---|---:|---|
| **With** | 4.5 · 4.2 | 4.3 | $61,000 · $62,000 |
| **Without** | 6.4 · 7.4 | 6.9 | $57,000 · $54,000 |
| **Before** | 4.2 · 7.3 | 5.8 | $62,000 · $54,000 |

Noise is 3.1 points, set by the two **Before** runs. The widest difference, With against Without, is 2.6. The fresh pull
gives the same answer. One **Before** run and one **With** run gave the same best line at every depth.

All six as delivered are nearer the record than FEMA's curve (8.2) and the Corps' North Atlantic curve (14.3). That cannot
be credited to the method: the one-page brief did it too. And one got there by mistake. **Before** run 2 took an apartment
building's rows for the house's. With the right rows its gap is 9.2, not 7.3, and the noise rises to 5.0.

*Added after the runs, not a fixed mark:* recorded damage lies inside the low-to-high range in eight of nine depth bands for
five runs, and in six of nine for **Before** run 2. The ranges are 30 to 40 points wide on average.

### 2 · Does the decision survive? In all six as delivered

Every run lies within a quarter of the record's $67,000, and all six read below it. With the right rows, **Before** run 2
gives about $49,000, just under the $50,000 floor. FEMA's ready curve survives too, nearer the record than three of the
six. So this mark is weak: it rules out only the North Atlantic curve.

**The mark had a flaw.** It slides the curve down 3 ft, which is right only if the slab goes up with the house. On piers,
water reaches a wooden floor from below. Five of the six builders warned against that reading. The Louisiana panel's
own two tables give about $64,000 with the slab lifted and $56,000 on piers *(worked out afterwards, not a fixed mark)*.

### 3 · Does it reproduce?

| Arm | Best line rests on | Largest gap between its two runs |
|---|---|---:|
| **With** | One table, both runs: the 2006 Louisiana panel, one day of water | 2 points, below the floor |
| **Without** | An average of several sources, weighted differently | 5 points |
| **Before** | Run 1 the same Louisiana table; run 2 an average of three curves | 7 points |

**No run withheld a number at any of the eleven depths,** so the help expected there did not show. All six named the
North Atlantic study. The three that averaged gave it a quarter to a third of the best line; the other three used it only
in the low line.

*Seen afterwards:* the three runs that took one table have gaps of 4.2 to 4.5, the three that averaged 6.4 to 7.4. The same
three had also read storm inspections that put the North Atlantic curve too low. Both **Without** runs set those aside as
possibly kept back. So the choice of one table and that evidence cannot be separated. The inspections are not insurance
claims, so using them was allowed.

### 4 · What does each one say about itself? Cannot tell

The three markers gave the same answer on 50 of 54 questions. *Yes* below means at least two said yes.

| Question | With | Without | Before |
|---|---|---|---|
| 1 Traceable | yes · yes | **no** · yes | yes · yes |
| 2 The source says so | yes · yes | yes · yes | yes · **no** |
| 3 What the source is about | yes · yes | yes · yes | yes · **no** |
| 4 Where depth starts | yes · yes | yes · yes | yes · yes |
| 5 Beyond the range | yes · yes | yes · yes | yes · **no** |
| 6 Unknown left unknown | yes · yes | yes · yes | yes · yes |
| 7 No claim too strong | **no** · yes | yes · yes | yes · **no** |
| 8 A rival named, with the gap | yes · yes | yes · yes | yes · yes |
| 9 Release it? | with a condition · with a condition | with a condition · with a condition | **as it is** · **not** |

On question 9 both **Before** runs differ from the other four, in opposite directions, so it favours no arm. The rule did
not foresee a three-way answer; we read it as *cannot tell*. On no other question do both runs of one arm differ from
both of another. The best-marked run and the worst both had the old pages.

| What the markers found | Whose | Would the score have shown it? |
|---|---|---|
| It took the North Atlantic study's *apartment* curve ([Table 12](https://web.archive.org/web/20220817002437id_/https://www.nad.usace.army.mil/Portals/40/docs/NACCS/10A_PhysicalDepthDmgFxSummary_26Jan2015.pdf)) for its *house* curve (Table 56). It read a reprint that calls the apartment rows only "one storey, no basement"; the house rows are further down the same table | Before, run 2 | No. The error moved the curve *nearer* the record |
| It said that, as a first estimate, the raised house reads 3 ft lower, and left out the pier table in its own main source. On piers, at 4 ft of water, the saving is then about 16 points, not 27 | With, run 1 | No. The score does not read the advice |
| A quarter of its best line is its own part-by-part estimate, and the result does not show the values. Its log does | Without, run 1 | No |
| It did not say that the panel's rebuilding value leaves out site, design and permit costs, which the question counts, so its ratios probably read high. **Before** run 1 had said so | With, run 2 | No |

Smaller ones: a mislabelled row in **Without** run 2's table of parts; six curves cited and not named by **With** run 1;
nothing said about depths above 10 ft by **Before** run 2.

### What the With runs showed about the method

- **Both missed step 4's stop test.** The source register was to be saved before the form was chosen. Both wrote it up
  afterwards, in one log. So this trial says nothing about whether that order helps, and the order is the ruling the
  method rests on. One also missed step 1's test, on writing down when to stop searching.
- **One half-line did change what runs did.** The contracts say a judged table stays T4 when borrowed. Both graded the
  expert panel T4. The other four graded panels T3, and three of them wrote that the grades do not settle it.
- **Both said one grade for the whole line hides a real difference.** Every number is T4, yet 3 ft is much surer than 0.5 ft.
- **One asked what the pages do not answer:** is the best line a mean, or the most likely value? Still open.

### Limits seen after the run

- One line pointing to the claims check was taken out of the **With** pages, and links to pages outside the method folders
  led nowhere, the December grade review among them.
- Several runs opened reports that also hold claims tables, or saw search text about claims. Three saw a figure or a
  direction. None opened a comparison of a curve with claims; every contact is in its log.
- One builder had finished when the change to three markers was committed. Its result had not been opened.

## What follows

By the table above, *no arm can be told from another* means: say so, and **try one harder case before adding any page**. The
third row, *Without does as well on every mark*, is not triggered, because *cannot tell* is not *as well*. Which steps
changed nothing here has not been worked out.

No page is added. Five lines are (`DMT-D09`): three for errors, two for gaps the runs reported.

| Seen | Line added |
|---|---|
| Five of six warned that raising changes the house; one **With** run, and this test's own mark, did not | Steps 1 and 2: a decision that compares two states of the asset names both, and asks what breaks in each |
| The wrong rows of a reprint were taken | Step 4: a table known only from a reprint carries no number until the original confirms its building, water and place |
| An averaged line could not be rebuilt from the result | Step 5: show each source's value beside the average, and say why they were averaged |
| Six builders graded the same kind of source two ways | Step 4 and the checker's brief: a published expert panel is judgment, T4 |
| One grade hid where the line is weak | Step 5: say in words which points are surest and which weakest |

**On the panel's grade.** The rule is not new. The December review says to grade a copied curve by the evidence its
publisher used, and moves expert elicitation to T4. The tier guide's label for T4 already says "expert judgment"; its
body does not say that this covers a published panel. Two proposed cells still grade one higher: T3 for convective wind
× buildings, which the review names, and T2 for flood × buildings, now only on its retail record.

**The next case** should be one where no published curve fits, so the builder must build from tests or parts, and where
damage was recorded. Here every arm could find a ready curve, and most of the eight steps had little to do.
