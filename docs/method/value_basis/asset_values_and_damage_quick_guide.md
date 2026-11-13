---
author: owner-directed (Divy) · agent-drafted
created: 2026-11-13
updated: 2026-11-13
status: draft
scope: Illustrated first-reader guide to the source of model TIV, its cost breakdown and its relationship to damage coverage.
change_class: DOCS_ONLY
---

# Where our TIV comes from

**Our model's TIV estimates equipment replacement and repair work.** An insurance policy's
*Total Insured Value* may differ.

## What could we use?

| Starting point | What it gives us |
|---|---|
| Site-specific replacement estimate | What it would cost to rebuild this particular plant. |
| Insurance schedule | What the policy declares; coverage may differ. |
| **Published cost benchmark — current choice** | A sourced default, scaled to the plant's size. |
| Original build cost, book value or sale value | Different bases; not direct replacement estimates. |

**Why this source?** NREL/NLR's cost breakdowns give us a consistent, traceable starting point when
site-specific replacement estimates are unavailable.

**Current calculation: plant capacity × reference replacement cost per MW = model TIV.**

![A 120 MWdc Solar reference: $134.4 million project cost less $29.1 million excluded costs gives $105.3 million physical replacement value, split into equipment, installation/site work and general repair support.](tiv_value_breakdown.svg)

*Example: 120 MW of panel-side Solar capacity. Rounded figures in 2024 USD, from the Q1-2025 cost benchmark.
Source: the stored Solar cost ledger; checked 13 November 2026.*

## How we divide the plant

A **subsystem** is a group of parts: the PV array, mounting, inverters, cables, substation or civil works.
We value each group and split into components where needed. Shared plant equipment is counted once.

## What is included in damage?

We count affected equipment and its assigned repair work. Designated development, financing and other
excluded project costs stay out. Lost revenue and business interruption are separate.

**Hail damage to modules is not applied to the whole plant.** A missing damage response means a coverage
gap, not zero damage.

## That “replacement support — 12.2%” row

It is **site management, equipment rental and inspection**: $12.8M of the $105.3M total, already included.
Roads and grading are a separate civil/site-work cost.

Support is the **cost of doing the repair**, so it has no damage curve of its own. The current Hail reference
ties it to module damage. If fully exposed modules suffer an illustrative 20% loss:

> **20% × ($34.95M modules + $12.82M support) = $9.55M repair loss.**
>
> This support allocation is a modeling assumption; other hazards can differ.

*Details: [Damage valuation](supporting_evaluation_guide.md) ·
[source workbook](solar_wind_value_breakdown.xlsx) ·
[Hazard cost breakdown](../../../../Hazard_modeling/docs/plans/_cross_cutting/canonical_asset_profile/06_settled_reference_design.md) ·
[model-gpr value distinctions](../../../../model-gpr/docs/layer_1/services/analysis/implementation/app_cash_flow_and_debt.md) ·
[platform valuation](../../../renewablesinfo_org/docs/modeling/contracts/asset_input.md#valuation-safety)*
