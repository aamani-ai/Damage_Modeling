# Parameter tier table and derivation rationale

> **Contract** · called by [steps 4 and 5](../../../method/building_a_curve/step_contracts.md#step-4) of the current telling.
> **Enter when** a source or a number is about to be relied on. **Takes** the claim being made with it, not the paper as a whole. **Gives** a grade T1 to T4 for that claim, its reason and what would change it. **Stop when** every load-bearing number and rule has a grade, and a part's shape grade, and its cost grade, is its weakest load-bearing number. **No answer:** a T4 number is always shown as one. Whether a placeholder may be used, or the part is *withheld* until the owner rules, is [open](../../../method/building_a_curve/step_contracts.md#step-5).
>
> Three rulings of December 2026 bind this grade and are not yet written into the guide below: the four kinds of T4 (bounded, form only, placeholder, owner rule), the weakest-number rule, and grading a copied curve by its publisher's evidence ([evidence tier review §8](../../discussion/evidence_tier_review/README.md)).

Every load-bearing parameter should be auditable.

## Required parameter tier table

| parameter | curve_id | value | param_role | tier | source_ids | reasoning | update_trigger |
|---|---|---:|---|---|---|---|---|

## Parameter roles

```text
curve_fit_shape
boundary_or_cap
axis_bridge
selector_default
conditioner_adjustment
exposure_or_value
open_seam_placeholder
```

## Tier labels

```text
T1_claims_or_field_calibrated
T2_public_lab_standard_or_physics
T3_engineering_proxy_or_adjacent_empirical
T4_placeholder_or_expert_judgment
```

## Derivation rationale

A good rationale names:

```text
source spine
supporting sources
sources used only for mechanism
demoted/rejected sources
conflicts resolved
parameter tier mix
why the curve form was selected
why the adjustment forms were selected
open seams and update triggers
```

## The reviewer question

The cell is not reviewable until the reviewer can answer:

```text
Which source supports each load-bearing number, and what would cause us to update it?
```

The same requirement applies to non-numeric rules: disabled mitigation credits, missing-value behavior, selector eligibility, exposure defaults, cap rules, and withholding reasons. A T4 placeholder remains visibly non-calibrated and cannot silently become a runtime default.
