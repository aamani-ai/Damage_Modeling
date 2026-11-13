---
author: owner-directed (Divy) · agent-drafted
created: 2026-11-13
updated: 2026-11-13
status: draft
scope: Two-page first-reader guide to Solar/Wind valuation, insurance TIV, current replacement-value assumptions, subsystem values and damage coverage.
change_class: DOCS_ONLY
---

# What is a Solar or Wind project worth?

**One plant, several valid values.** A buyer, an accountant and an insurer ask different questions.

## 1. How can we value a project?

| Value | How you calculate it | What it answers |
|---|---|---|
| **Business / market value** | Discount future net cash flows to today; compare similar project sales. | What is the business worth? |
| **Build cost (CAPEX)** | Add equipment, construction, development and financing costs. | What does developing and building cost? |
| **Book value** | Recorded cost less accounting depreciation, with other adjustments. | What value sits in the accounts? |
| **Replacement cost value (RCV)** | Price equivalent equipment plus replacement work at the valuation date. | What would restoring the plant cost? |

Better contracts raise business value, not replacement cost. Enterprise value describes the business; equity value accounts for debt and cash. **Damage modeling uses replacement value.** [1]

## 2. Why insurance uses TIV

**TIV means Total Insurable Value** (also called Total Insured Value). Insurers use it to assess exposure and set coverage and pricing. It can include property, covered business income and other insured interests. **RCV is a way to value the property; TIV totals the agreed scope.** [2]

Some policies use depreciated **actual cash value (ACV)** instead of replacement cost. TIV differs from the premium, policy limit and claim payment. Payment depends on damage and policy terms. Our **“physical TIV”** covers equipment and replacement work; business interruption is separate. [2]

## 3. What are we assuming for TIV?

Possible sources are a **site-specific replacement estimate**, a checked **insurance schedule**, or a **published benchmark**. We use National Renewable Energy Laboratory (NREL) benchmarks: detailed cost rows give a traceable default where site costs are unavailable. Selecting replacement-related rows produces a **replacement-cost proxy**, not a site appraisal. [3]

**Plant capacity × included cost per MW = model physical TIV.**

| Current reference | Included cost per MW | Physical TIV |
|---|---:|---:|
| Solar: 120 MWdc, single-axis tracking | $0.878M / MWdc | **$105.34M** |
| Wind: 100 MW, land-based | $1.623M / MW | **$162.30M** |

![For the same plant capacity, subtract excluded benchmark rows from total build cost to obtain physical TIV: Solar $134.40M less $29.06M equals $105.34M; Wind $196.80M less $34.50M equals $162.30M.](tiv_value_breakdown.svg)

*Source: stored cost ledgers [3], checked 13 November 2026. Solar: Q1-2025 PV-only market-price benchmark, 2024 dollars. Wind: 2024 Cost of Wind Energy Review, 2023 dollars. These are dated prices; capacity scaling does not fully reprice each layout. Solar uses panel-side DC capacity, distinct from its 100 MW AC export rating. Calculations use unrounded rates.*

<!-- page-break -->

# Where those replacement dollars sit

**A subsystem groups related equipment:** Solar modules or mounting; Wind rotor, nacelle or tower. Shared electrical and civil works are counted once. Repair support is a cost allowance, not equipment.

## 4. The Solar and Wind breakdown

**Share = row value ÷ full physical TIV.** These are value shares, not damage probabilities or ratios. All rows enter the value base; each hazard may model only some. [3]

### Solar · 120 MWdc

| Subsystem / replacement cost | $M | Share |
|---|---:|---:|
| PV modules | 34.95 | 33.2% |
| Mounting / trackers, including labor | 18.39 | 17.5% |
| Foundations / pads | 3.73 | 3.5% |
| Inverters + combiner boxes | 4.70 | 4.5% |
| Electrical collection, including labor | 13.05 | 12.4% |
| Substation / transformer / switchgear | 12.78 | 12.1% |
| Grounding / lightning protection | 1.01 | 1.0% |
| Monitoring / controls | 0.16 | 0.1% |
| Civil / site preparation | 3.75 | 3.6% |
| General replacement support | 12.82 | 12.2% |
| **Total physical TIV** | **105.34** | **100%** |

### Wind · 100 MW

| Subsystem / replacement cost | $M | Share |
|---|---:|---:|
| Rotor: blades + hub | 32.40 | 20.0% |
| Blade pitch system | 1.30 | 0.8% |
| Nacelle: structure, drivetrain, yaw | 34.00 | 20.9% |
| Power electronics | 13.70 | 8.4% |
| Tower | 27.60 | 17.0% |
| Foundations | 12.00 | 7.4% |
| Civil / access / staging facilities | 4.70 | 2.9% |
| Electrical collection + substation | 7.20 | 4.4% |
| Assembly / installation | 10.00 | 6.2% |
| Turbine transport | 19.40 | 12.0% |
| **Total physical TIV** | **162.30** | **100%** |

*Source dollars grouped into subsystems; Wind's electrical row remains combined. Rounding can affect displayed sums. [3]*

## 5. What is in, what is out — and why?

**Included:** equipment, civil works and selected installation, transport and support—the work needed to replace damaged equipment.

**Excluded by our mapping:** Solar's $29.06M covers network upgrades, officework (including engineering/permits) and other project costs (including tax, contingency and developer margin). Wind's $34.50M covers engineering/development, project management, construction finance, contingency and warranty. These are left as project-creation or other costs rather than assigned repair costs. [3]

**Some “soft” costs are included.** Solar site management is in; Wind project management is out. These are benchmark choices, not universal insurance rules; excluded costs might recur. Business value, land and lost revenue are outside this physical base.

## 6. How the value becomes damage dollars

**Repair loss = damage ratio × matching exposed replacement value.** Each curve applies to its own equipment and assigned support. A missing curve is a coverage gap, not zero damage. [1, 3]

Solar's **12.2% support** is site management, equipment rental and inspection: **$12.82M ÷ $105.34M**. It is already inside TIV. Roads, grading and fencing sit in the separate civil row.

> **Current Hail example:** all general support follows module damage. With full exposure and an illustrative 20% damage ratio:
>
> **20% × ($34.95M modules + $12.82M support) = $9.55M repair loss.**
>
> Support has no separate curve: it follows the module response. This is an allocation assumption, not a 12.2% surcharge. Other hazards can differ. [4]

## Sources and deeper reading

**[1]** [Damage valuation fundamentals](supporting_evaluation_guide.md) · [model-gpr: business cash flow and asset values](../../../../model-gpr/docs/layer_1/services/analysis/implementation/app_cash_flow_and_debt.md). **[2]** [Reinsurance Association: TIV definition](https://reinsurance.org/RAA/RAA/About-the-RAA/Glossary/Glossary%20of%20Reinsurance%20Terms.aspx) · [Travelers: replacement cost and claim terms](https://www.travelers.com/claims/guides/understanding-your-property-estimate) · [IRMI: TIV scope](https://www.irmi.com/term/insurance-definitions/total-insurable-value). **[3]** [Source workbook](solar_wind_value_breakdown.xlsx) · [Hazard: settled reference design, §4–5](../../../../Hazard_modeling/docs/plans/_cross_cutting/canonical_asset_profile/06_settled_reference_design.md) · [platform: site valuation](../../../renewablesinfo_org/docs/modeling/contracts/asset_input.md#valuation-safety). **[4]** [Current Hail allocation](../../../../Hazard_modeling/drivers/conus_grid/src/conus_grid/hail/reference.py).
