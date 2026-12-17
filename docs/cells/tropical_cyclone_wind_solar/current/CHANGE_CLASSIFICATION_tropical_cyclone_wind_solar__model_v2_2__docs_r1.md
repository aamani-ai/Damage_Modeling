# Change classification — tropical-cyclone wind × solar model v2.2

```yaml
change_class: MODEL_BEHAVIOR_CHANGE
cell_id: tropical_cyclone_wind_solar
operating_mode: inside_repo
outputs_can_change_for_same_inputs: true
prior_current: model v2.1 / docs r2
new_release: model v2.2 / docs r1
primary_workflow: 01_workflows/UPDATE_EXISTING_CELL_WORKFLOW.md
schema_events:
  curve_bundle: damage_curve_record_bundle.v3 unchanged
  capability: capability_declaration.v3 unchanged
  damage_emit: damage_emit.v2 unchanged
  companion_assembly: physical_damage_assembly.v1 unchanged
version_impacts:
  package_release: unchanged_unreleased
  cell_model_version: minor_bump_model_v2_1_to_model_v2_2
  docs_revision: docs_r1_of_model_v2_2
  canonical_index: replace_model_v2_1_docs_r2_with_model_v2_2_docs_r1
required_gates:
  - old_vs_new_behavior_comparison
  - parity_with_model_v2_1_at_and_below_x_2
  - held_value_and_flag_known_answer_tests
  - unchanged_tracker_and_perry_rejection_tests
  - JSON_and_companion_schema_QA
  - exact_pin_verification
  - capability_declaration_review
  - owner_decision_recorded
explicit_non_changes:
  - all ten curve records, parameters and state costs
  - the value profile and the plant assembly rule
  - the approved range itself, still 0 to 2
  - every output at or below x = 2
  - the tracker axis and the Perry compatibility route
  - convective wind × solar (strong_wind_solar) model v1.0
```

## Why this class and this step

Standard 17's rule is: "If the same inputs can produce different damage-code outputs, bump the cell
damage-model version." The same input (for example a fixed-tilt request at x = 2.6) gave no number in
model v2.1 and gives 0.80 with a flag in model v2.2. That is a `MODEL_BEHAVIOR_CHANGE`.

The step is minor (v2.1 → v2.2). Standard 17 uses a minor step "when behavior changes but the model remains
compatible": no curve, axis meaning, schema or request field changes, and nothing inside 0 to 2 moves.

Precedent: hurricane × wind farm went from model v1.0 to model v1.1 as a minor step; that step added the rule
`cap_at_max_dr_with_explicit_flag` above its curve ceiling (absent from its model v1.0 artifact).

## Not a schema change

The flag travels in fields the schemas already have: `input_quality.limitation_flags`, each unit's
`metadata_flags`, the plant assembly's `limitation_flags`, and the free-form `hazard_input_used` object. A
consumer that pins model v2.1/docs r2 is not affected until it repins.
