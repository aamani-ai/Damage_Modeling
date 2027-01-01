<!--
author: owner-directed (JL) · agent-drafted
created: 2026-12-31
updated: 2026-12-31
status: draft
scope: Proposed model v1.1 / docs r1 for convective wind × real estate. Raises what the office loses at damage step 6, and reviews step 5 with it (CWRE-12 in SJ's 2 Dec 2026 review). House and warehouse are unchanged. Not released: the current version stays v1.0, docs r2.
-->

# Office wind curve, proposed version 1.1

**Status: a proposal. Nothing uses it.** The released file (v1.0, docs r2) is untouched. DP and SJ review it before it
can become current.

**What changes.** The office curve prices seven damage steps from the EF scale. In v1.0, steps 5 and 6 both cost 50%
of the building, so breaking the outer walls (step 6) added nothing. SJ's review saw this as a flat stretch from 150
to 175 mph. Here:

| Step | What happens | Typical gust | v1.0 | v1.1 | Defensible range |
|---:|---|---:|---:|---:|---|
| 5 | The lightweight roof lifts | 133 mph | 50% | 50%, reviewed and kept | 40 to 57% |
| 6 | Outer walls and some inner walls badly damaged | 143 mph | 50% | **60%** | 55 to 70% |

Speeds, spread, the 96 mph start for storm wind and every other cost stay as released.

## What the office loses

Share of the office's replacement cost lost at each gust:

| Tornado | 100 mph | 120 | 150 | 160 | 175 | 188 |
|---|---:|---:|---:|---:|---:|---:|
| Released v1.0 (both 50%) | 5.7% | 15.3% | 46.1% | 51.2% | 61.3% | 75.0% |
| Roof 50%, walls 55% | 5.7% | 15.5% | 49.6% | 55.4% | 65.1% | 77.5% |
| **Roof 50%, walls 60% (proposed)** | 5.7% | 15.6% | 53.0% | 59.5% | 68.9% | 80.0% |
| Roof 50%, walls 65% | 5.7% | 15.8% | 56.4% | 63.7% | 72.6% | 82.5% |
| Roof 50%, walls 70% | 5.7% | 16.0% | 59.8% | 67.9% | 76.4% | 85.0% |
| Roof 40%, walls 60% | 5.7% | 14.5% | 51.0% | 58.6% | 68.7% | 80.0% |

| Storm wind | 100 mph | 120 | 150 | 160 | 175 | 188 |
|---|---:|---:|---:|---:|---:|---:|
| Released v1.0 (both 50%) | 1.3% | 11.3% | 43.6% | 48.9% | 59.5% | 73.8% |
| Roof 50%, walls 55% | 1.3% | 11.5% | 47.2% | 53.2% | 63.4% | 76.4% |
| **Roof 50%, walls 60% (proposed)** | 1.3% | 11.6% | 50.7% | 57.6% | 67.4% | 79.0% |
| Roof 50%, walls 65% | 1.3% | 11.8% | 54.3% | 62.0% | 71.3% | 81.6% |
| Roof 50%, walls 70% | 1.3% | 12.0% | 57.9% | 66.3% | 75.3% | 84.2% |
| Roof 40%, walls 60% | 1.3% | 10.5% | 48.6% | 56.7% | 67.2% | 79.0% |

## Why these numbers

**Roof, 50%.** This is FEMA's cost level for "Extensive" damage, the state that includes losing part of the roof deck.
Two checks were made on 31 Dec:

- *FEMA's own office model.* The Hazus hurricane tables give, for this building type, the chance of each damage state
  and the average loss. Solving for the cost of each state gives **52 to 57% for Extensive** and 81 to 88% for
  Complete across five terrains ([result](HAZUS_OFFICE_CHECK_convective_wind_real_estate__model_v1_1__docs_r1.csv)). It
  reproduces FEMA's loss within 1 point in open terrain and within 8 points elsewhere, so the open-terrain figure
  (55%) is the firmest.
- *Adding up parts.* FEMA's cost shares for a two-storey office (Hazus 5.1 Table 8-35, as read in the
  [Table 8-35 check](../../../../extra/discussion/curve_evidence_review_2026-11/CWRE-12_table_8-35_check.md)) give 39%
  if the roof, all cooling and the top floor are lost, 28% with half the cooling and 51% with two floors. The answer
  depends on which parts we assume are lost, so it is weaker than the first check.

The review folder's earlier note that 50% was "likely high (about 30–48%)" had no worked basis. The first check
points the other way.

**Walls, 60%.** FEMA's share for walls, doors and windows is 12.6%. All of it on top of 50% is 62.6%. Not every wall
fails and some windows are already broken at step 4, so 60% was chosen. It is on the careful side: set against FEMA's
hurricane curve for the same office in open terrain, 65% (tornado) to 70% (storm wind) comes closer between 120 and
190 mph. FEMA's loss also holds hours of hurricane rain and debris, which is a reason not to follow it all the way.

| Gust | FEMA hurricane curve, open terrain | Released v1.0, tornado | v1.1, tornado |
|---:|---:|---:|---:|
| 120 mph | 14.0% | 15.3% | 15.6% |
| 150 mph | 54.0% | 46.1% | 53.0% |
| 160 mph | 68.5% | 51.2% | 59.5% |
| 175 mph | 76.7% | 61.3% | 68.9% |

**The hurricane data are a check here, not a source.** Decision D-CWRE-03 keeps separate evidence for each hazard, and
no number in the curve is taken from them.

## What this does not settle

- Both costs are our judgment (T4). No repair bill, estimate or insurance claim for a comparable office was found.
- FEMA's numbers are a model too, not measured losses, so the check shows agreement between models.
- A priced repair scope for a three-storey steel office, or claims with photos, would settle more than further
  reading. It could move step 6 in particular.
- The yearly-loss check against the National Risk Index was not rerun. It covers the released costs.

## To try another value

Change `cost_ratio` in [OFFICE_STEP_COSTS](OFFICE_STEP_COSTS_convective_wind_real_estate__model_v1_1__docs_r1.csv), then run:

```bash
python scripts/reference_helpers/build_convective_wind_real_estate_v1_1_proposal.py
python scripts/reference_helpers/validate_convective_wind_real_estate_v1_1_proposal.py
```

All other files here follow from it. The tables on this page are typed by hand, so update them too.

## Files

| File | What it is |
|---|---|
| [Step costs](OFFICE_STEP_COSTS_convective_wind_real_estate__model_v1_1__docs_r1.csv) | The one input: steps 5 and 6, with ranges and reasons |
| [Options](OFFICE_STEP_COST_OPTIONS_convective_wind_real_estate__model_v1_1__docs_r1.csv) | The first two tables above |
| [Check against FEMA's office model](HAZUS_OFFICE_CHECK_convective_wind_real_estate__model_v1_1__docs_r1.csv) | Cost per damage state by terrain; made by `check_office_state_costs_against_hazus.py` |
| [Degree table](OFFICE_DEGREE_TABLE_convective_wind_real_estate__model_v1_1__docs_r1.csv) | All seven office steps, old and new cost |
| [Ordinates](OFFICE_CURVE_ORDINATES_convective_wind_real_estate__model_v1_1__docs_r1.csv) | Both office curves every 1 mph, old and new |
| [Curve file](convective_wind_real_estate__model_v1_1__docs_r1__curve_artifact.json) · [capability](convective_wind_real_estate__model_v1_1__docs_r1__capability.json) · [known answers](known_answer_tests_convective_wind_real_estate__model_v1_1__docs_r1.json) | The proposed package, marked as not released |

## Before it can become current

1. DP and SJ review the step 6 cost.
2. DP admits it as the current version, as was done for [v1.0](../../current/admission.md).
3. Hazard reruns the office rows on the new version.
