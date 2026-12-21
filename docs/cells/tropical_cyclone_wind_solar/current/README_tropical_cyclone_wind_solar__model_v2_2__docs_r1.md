# Tropical-cyclone wind × solar — model v2.2 / docs r1

> **Outcome:** owner-decided minor model update of the canonical screening release. One rule changes:
> demand above the approved range is counted and held at DR(2), with a flag. The model remains explicitly
> Tier-4 where calibration is absent.

## What changed from v2.1

Model v2.1 withheld every event above x = 2. A consumer that adds events into yearly losses then dropped
them, although each one is a near-total loss under the curve. SJ's 14 Dec 2026 note measured the cost: national
Solar EAL about 4% low, up to 53% low in single cells, and results that jump when a wind threshold moves by
0.1 m/s.

Model v2.2 counts those events on the fixed-tilt array axis and on the site-facility axis:

- the damage is the curve's value at x = 2, in each resistance scenario ("hold at DR(2)");
- the event keeps its real x; `evaluated_axis_value` reports 2.0;
- the result carries `ABOVE_APPROVED_RANGE_HELD_AT_DR2` and `LOWER_BOUND_UNDER_APPROVED_CURVE`.

Nothing else changes: all ten curve records, all parameters, the value profile, and every output at or below
x = 2 are those of model v2.1. The tracker axis and the Perry compatibility route still withhold outside
their ranges.

## Use it

Start with the [request guide](../../../extra/guides/tropical_cyclone_wind_solar_v2_2_curve_request_guide.md).
Machine truth is the
[curve artifact](tropical_cyclone_wind_solar__model_v2_2__docs_r1__curve_artifact.json), accompanied by the
[capability declaration](tropical_cyclone_wind_solar__model_v2_2__docs_r1__capability.json),
[known-answer tests](known_answer_tests_tropical_cyclone_wind_solar__model_v2_2__docs_r1.json), and
[workbook](damage_curve_records_tropical_cyclone_wind_solar__model_v2_2__docs_r1.xlsx). The
[full-plant curve table](FULL_PLANT_SCREENING_CURVE_TABLE_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
gives all 246 fixed/tracker × resistance-scenario points from demand ratio 0.00 through 2.00; above 2.00 a
fixed-tilt plant keeps its 2.00 row.

## Governance

- [change classification](CHANGE_CLASSIFICATION_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [decision log](DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [derivation dossier](tropical_cyclone_wind_solar_curve_derivation_dossier__model_v2_2__docs_r1.md)
- [metadata contract](tropical_cyclone_wind_solar_damage_code_metadata_spec__model_v2_2__docs_r1.md)
- [old-vs-new table](OLD_VS_NEW_COMPARISON_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
- [validation report](VALIDATION_REPORT_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
- [release decision and release note](RELEASE_DECISION_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
