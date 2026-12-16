# Tropical-cyclone wind × Solar current — model v2.2/docs r1

> **Canonical coverage-complete screening release · 2026-12-16.** Model v2.2 changes one rule of model
> v2.1: what happens to demand above the approved range, x > 2. Every curve, parameter and value is
> unchanged, and so is every output at or below x = 2.

```text
qualified fixed/tracker array demand
                  +
qualified site-facility wind demand
                  +
named physical replacement-value profile
                  ↓
ten failure-unit screening DRs
                  ↓
plant physical replacement DR + loss per kWdc
                  ↓
Hazard-owned frequency, EAL and PML
```

## What changed from model v2.1

| Demand | Model v2.1 | Model v2.2 |
|---|---|---|
| 0 ≤ x ≤ 2 | curve value | the same curve value |
| x > 2, fixed-tilt array axis and site-facility axis | rejected; a consumer dropped the event | counted, charged the damage at x = 2 ("hold at DR(2)"), real x kept, flagged |
| x > 2, tracker axis | rejected | rejected (unchanged) |
| Perry compatibility route outside 17.4–39.1 m/s | rejected | rejected (unchanged) |

Each resistance scenario is held at its own DR(2). For a fixed-tilt plant with both axes held: lower-resistance
0.94, central 0.80, upper-resistance 0.58.

The flag is `ABOVE_APPROVED_RANGE_HELD_AT_DR2` ("above approved range, held at DR(2)"). Any result that
includes a held event also carries `LOWER_BOUND_UNDER_APPROVED_CURVE`: EAL, PML and TVaR that include such
events are a "lower bound under the approved curve". The curve never decreases, so the damage at the real x
is at least DR(2). It is a lower bound under our own curve, not a measured lower bound on real damage.

The rule is **interim** and is reviewed at the next model version. Row `TCWS2-P002` gives the reason and the
seven triggers that reopen it; [decision 8](DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md#decision-8--above-the-approved-range-count-the-event-and-hold-it-at-dr2)
gives the reasoning.

This is still a screening release, not a claims-calibrated or bankable model. Every curve parameter is a
Tier-4 placeholder; the central scenario is the headline, while the lower/upper resistance scenarios are a
nonprobabilistic epistemic envelope. Rain, debris, surge/flood and tornado are outside this wind-only cell.

## Package

- [curve artifact](tropical_cyclone_wind_solar__model_v2_2__docs_r1__curve_artifact.json)
- [capability declaration](tropical_cyclone_wind_solar__model_v2_2__docs_r1__capability.json)
- [known-answer tests](known_answer_tests_tropical_cyclone_wind_solar__model_v2_2__docs_r1.json)
- [full-plant curve table](FULL_PLANT_SCREENING_CURVE_TABLE_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
- [value crosswalk](VALUE_CROSSWALK_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
- [parameter tier table](PARAMETER_TIER_TABLE_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv) (row `TCWS2-P002`)
- [old-vs-new table](OLD_VS_NEW_COMPARISON_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
- [workbook](damage_curve_records_tropical_cyclone_wind_solar__model_v2_2__docs_r1.xlsx)
- [derivation dossier](tropical_cyclone_wind_solar_curve_derivation_dossier__model_v2_2__docs_r1.md)
- [metadata contract](tropical_cyclone_wind_solar_damage_code_metadata_spec__model_v2_2__docs_r1.md)
- [change classification](CHANGE_CLASSIFICATION_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [decision log](DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [validation report](VALIDATION_REPORT_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [release decision and release note](RELEASE_DECISION_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)

The prior release, model v2.1/docs r2, is archived unchanged in
[`archive/model_v2_1__docs_r2/`](../archive/model_v2_1__docs_r2/README.md). A consumer that has not adopted
model v2.2 keeps that pin and its behaviour. Consumers pin this artifact by model, docs revision, schema and
SHA; the portable library remains v2.5.
