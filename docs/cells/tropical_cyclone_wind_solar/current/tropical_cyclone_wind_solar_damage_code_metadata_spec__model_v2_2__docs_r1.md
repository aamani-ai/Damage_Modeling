# Damage-code metadata spec — tropical-cyclone wind × solar model v2.2

## Exact identity

```yaml
cell_id: tropical_cyclone_wind_solar
model_version: model v2.2
documentation_revision: docs r1
artifact_schema: damage_curve_record_bundle.v3
failure_unit_emit_schema: damage_emit.v2
plant_assembly_schema: physical_damage_assembly.v1
pathway_id: tropical_cyclone_wind
```

Every CLI call must supply the exact cell/model/docs/schema/SHA pin.

## Component mode

Supply exactly one `failure_unit_id`.

- Array units require the fixed or tracker architecture payload defined by v2.0.
- Foundation, power/collection, GSU, SCADA, and civil units require
  `tc_site_event_to_design_wind_pressure_ratio` or the complete 10 m gust/design-gust proxy plus
  `site_facility_demand_bridge_id`.
- Replacement support has no intrinsic DR and is available only in full-plant assembly.

## Full-plant screening mode

Required additions:

```yaml
output_mode: full_plant_screening
value_profile_id: NLR_Q1_2025_UPV_PV_ONLY_2024_USD_PHYSICAL_V1
array_exposure_basis: representative_site_array_zone
site_facility_demand_bridge_id: <non-empty>
tc_site_event_to_design_wind_pressure_ratio: <0 or more; above 2 is held at DR(2) and flagged>
capacity_kwdc: <optional positive number>
```

The output wrapper contains a schema-valid `damage_emit.v2` with seven numeric direct/civil failure units and
a `physical_damage_assembly.v1` with central/lower/upper plant DR and loss.

## Above the approved range: the flag in the output

The approved range of both demand axes is 0 to 2. On the fixed-tilt array axis and the site-facility axis, a
request above 2 is answered, not rejected. The output says so in four places:

| Where | What it carries |
|---|---|
| `hazard_input_used` (the axis block) | `axis_value`: the real x · `evaluated_axis_value`: 2.0 · `above_approved_range`: true · `range_flag`: `ABOVE_APPROVED_RANGE_HELD_AT_DR2` · `range_flag_label`: "above approved range, held at DR(2)" |
| `input_quality.limitation_flags` | `ABOVE_APPROVED_RANGE_HELD_AT_DR2` and `LOWER_BOUND_UNDER_APPROVED_CURVE` |
| `failure_unit_results[].metadata_flags` | both flags, on each unit whose axis was held, and only on those |
| `physical_damage_assembly.limitation_flags` | both flags, when any unit of the plant was held |

Example, a site-facility unit at x = 2.1:

```json
{
  "axis_id": "site_facility_tropical_cyclone_wind_demand_ratio",
  "axis_value": 2.1,
  "evaluated_axis_value": 2.0,
  "above_approved_range": true,
  "range_flag": "ABOVE_APPROVED_RANGE_HELD_AT_DR2",
  "range_flag_label": "above approved range, held at DR(2)",
  "valid_range": [0.0, 2.0]
}
```

Rules for a consumer:

- Keep the event, with its real x and its frequency. Use the damage ratios returned; they are the values at
  x = 2 in each resistance scenario.
- Label EAL, PML and TVaR that include a flagged event "lower bound under the approved curve".
- With one axis above 2 and the other inside the range, only the units on the held axis are flagged.
- Still rejected: tracker demand above 2 (`AXIS_OUTSIDE_VALID_RANGE`), the Perry route outside 17.4–39.1 m/s
  (`AXIS_OUTSIDE_VALID_RANGE`), and negative demand (`AXIS_OUTSIDE_VALID_RANGE`,
  `SITE_AXIS_OUTSIDE_VALID_RANGE`).

The flags use fields the `damage_emit.v2` and `physical_damage_assembly.v1` schemas already have; no schema
changed. The rule is interim (row `TCWS2-P002`).

## Status semantics

`conditional` means a numeric screening proxy is emitted when the named input gates pass. It does not mean
the output is withheld. Calibration grade is carried through limitation flags.

Annual and tail metrics remain downstream-consumer objects because this cell has no hazard-frequency or
annual aggregation object.
