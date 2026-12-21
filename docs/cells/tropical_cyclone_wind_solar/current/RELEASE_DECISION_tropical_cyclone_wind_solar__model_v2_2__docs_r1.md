# Release decision and release note — tropical-cyclone wind × solar model v2.2 / docs r1

```yaml
decision_date: 2026-12-16
decision: release_minor_model_update_hold_at_dr2_above_approved_range
decided_by: JL (damage-curve owner)
change_class: MODEL_BEHAVIOR_CHANGE
prior_release: model v2.1 / docs r2 (archived unchanged)
runtime_schema: damage_curve_record_bundle.v3
portable_package: unchanged_at_library_v2.5
headline_scenario: central_screening
rule_status: interim, reviewed at the next model version
```

## Decision

Release model v2.2/docs r1 as the canonical screening release. It carries JL's decision 8: demand above the
approved range is counted and held at DR(2) with a flag, on the fixed-tilt array axis and the site-facility
axis. The reasoning is in the
[decision log](DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md); the checks are in the
[validation report](VALIDATION_REPORT_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md).

Curve records, parameters, value composition, scenario arithmetic and every output at or below x = 2 are
unchanged from model v2.1/docs r2. The release validator compares the two artifacts path by path and compares
their outputs across fixed, tracker and direct-unit requests.

This decision does not claim calibration, bankability, probabilistic uncertainty, rain/debris/surge coverage,
or a general hurricane-loss model. The Everglades M0→M4 experiment that supported model v2.1 was not rerun for
model v2.2; within 0 to 2 its inputs give the same outputs.

## Release note for consumers

**Who is affected.** Both of Hazard's hurricane × solar runs: the national grid and the Deep (per-site) run.

- *National grid.* SJ's 14 Dec note reports about 1,000 cells with withheld events in the release-5
  candidates (963 to 1,004).
- *Deep.* Deep uses the fixed-tilt curve at all solar sites, trackers included (as an "approved related
  component proxy"). Its M3 page says that outside the curve's domain "the headline must remain withheld";
  that rule must change when Deep adopts model v2.2.

**Until model v2.2 is adopted, Hazard keeps current behaviour** on the model v2.1/docs r2 pin. Those bytes are
archived unchanged; their SHA-256 is still
`2fbc34fbf8f91df408fe1b3c8d01d260d013119cbcba594b6a9a60044cd2113e`.

**To adopt model v2.2:**

1. Pin model v2.2/docs r1 by its exact SHA (in the artifact index and the validation report).
2. Above x = 2, stop removing the event. Charge DR(2) in each scenario and keep the event's real x and
   frequency.
3. Carry the flag `ABOVE_APPROVED_RANGE_HELD_AT_DR2` ("above approved range, held at DR(2)") on the event.
4. Label EAL, PML and TVaR that include such events "lower bound under the approved curve". PML needs it
   most: above the edge it equals DR(2) × value and stops growing with return period.
5. Run the model v2.2 known-answer tests, including the held values and the gust ratios 0.8 and 1.2.

**Requests to Hazard** (none blocks adoption): repeat the hold-at-DR(2) run for all three scenarios; report
per cell the share of loss from above-edge events; report a ceiling (total loss above 2) beside the floor.

**A question for SJ.** The note calls $38.3M (3.9%) the "upper bound of the withheld loss", and its section 2
describes the reported figure as rate × DR(2) × TIV. If the $38.3M is that figure, it uses the damage at
x = 2, not total loss, and is the least those events cost under the curve. Whether to rename it is SJ's call.

**Tracker plants.** The tracker curves still withhold above 2. No Hazard run evaluates them today; if one
starts to, the rule is reopened (trigger 6).

**Convective wind × solar.** The live curve (`strong_wind_solar` model v1.0) is unchanged. Its unused model
v2.0 draft carries a condition to adopt the same rule before promotion.

**Hurricane × battery storage.** Known leftover: the hurricane × battery storage artifact (`tropical_cyclone_wind_bess`), and its proposal copy, receipts and inventory, still name the old `current/` path for hurricane × solar v2.1/docs r2. The path resolves by SHA (`2fbc34fb…`) to the archived file in `archive/model_v2_1__docs_r2/`. Fix the string in the next battery docs revision; no bytes of that artifact are changed here.

## Rollback

Disable the model v2.2 pin and return to the archived model v2.1/docs r2 artifact, which withholds above 2.
Never mix the two rules inside one run.
