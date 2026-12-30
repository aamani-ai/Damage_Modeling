# Version registry — portable package v2.5 + repository-current contracts

This registry separates **package release labels** from **semantic damage-model versions**.

The latest portable package remains the v2.5 implementation-hardening release. Repository-current runtime
state has advanced to `2026-10-26.real-estate-hail-screening-v1` in the
[artifact index](../contracts/machine_readable_artifact_index.json), which holds 18 cells. The table below lists all 18;
where the two ever disagree, the index is right.

On 2026-12-31 this registry was brought back in line with the artifact index (documentation only, no curve or pin
changed): `hail_solar` now shows model v1.1/docs r10, current since 2026-11-24; the four real estate rows that sat loose
at the end of the file are in the table; and the three battery cells, which had no row, are added.

On 2026-11-24 hail × solar advanced from model v1.0/docs r8 (runtime docs r7) to **model v1.1/docs r10**, a
`MODEL_BEHAVIOR_CHANGE` minor step: the default 3.2 mm glass-on-backsheet curve is refit as a smooth logistic
(D50 51.5653 mm, k 0.303422 per mm). The fragile and hardened curves are unchanged. Model v1.0/docs r7 stays published
for the consumers that still pin it.

On 2026-12-16 tropical-cyclone wind × solar advanced from model v2.1/docs r2 to **model v2.2/docs r1**, a
`MODEL_BEHAVIOR_CHANGE` minor step decided by the damage-curve owner (JL). One rule changes: demand above the
approved range (x > 2) on the fixed-tilt array axis and the site-facility axis is counted and held at DR(2)
with the flag `ABOVE_APPROVED_RANGE_HELD_AT_DR2`; model v2.1 withheld it. Results that include held events are
a "lower bound under the approved curve". Every curve, parameter, value and every output at or below x = 2 is
unchanged; the tracker and Perry routes are unchanged; the rule is interim (row `TCWS2-P002`). Model v2.1/docs
r2 is archived unchanged and stays the pin of any Hazard run that has not adopted v2.2: for a while both
versions can be in use. See
[`tropical_cyclone_wind_solar/current/`](tropical_cyclone_wind_solar/current/README.md).

On 2026-08-30 tropical-cyclone wind × solar model v2.1 moved into `current/` after the exact proposal passed
the Everglades Hazard M0→M4 experiment and proposal-to-current numerical parity. Docs r2 is current: it fixes
forward docs r1's inherited `NONCANONICAL_MODEL_V2_1` KAT label without changing any curve, value or numerical
output. Ten failure-unit curves and the named physical-value assembly remain canonical at screening grade.
Tier-4 response assumptions, the nonprobabilistic scenario envelope and wind-only exclusions remain explicit;
annual/tail metrics remain Hazard-owned.

On 2026-08-09 tropical-cyclone wind × wind moved from its pressure-tested v1 proposal into `current/` without
broadening the science. It contributes three exact Jaimes selectors for one quarantined source-native
turbine/tower atom. Generic turbine transfer, remaining wind-farm units, value binding, whole-farm loss, and
annual/tail metrics remain withheld.

On 2026-08-08 the two wind missing pieces moved from review proposals into `current/`. Flood contributes one
legacy FEMA whole-substation source atom; wildfire contributes two Tier-4 electrical units. All unsupported
units remain withheld, same-unit value/exposure is mandatory for scenario dollars, and annual/tail metrics
remain consumer-owned.

On 2026-07-20, all five cells gained the complete cell-owned basics set. Human documentation advanced to
hail r8, flood r5, wind/tornado r5, strong-wind solar r4, and wildfire r4. No runtime artifact or contract was
published for these docs-only changes; consumers remain pinned to the artifact-index versions below.

On 2026-07-29, `tropical_cyclone_wind_solar` advanced from the partial model-v2.0 proposal to a noncanonical
model-v2.1/docs-r1 coverage-complete screening proposal. It preserves the five v2.0 records, adds five
site-facility Tier-4 records, and publishes a fully reconciled named-value plant physical DR/scenario-loss
view. Annual/tail metrics remain consumer-owned. Model v0.1, v1.0, and v2.0 remain preserved; `current/`, the
artifact index, the cell changelog, package releases, and Hazard runtime remain unchanged.

> Some source dossiers and workbooks still carry earlier labels (`v1_3`, `v1_0`, or `docs_r1`) for continuity.
> The artifact index is the authoritative repository-current runtime pointer. Package v2.5 remains the portable
> baseline and must not be used by itself as a cell-runtime pin.


---

## Current cells

| Cell folder | Current semantic damage-model version | Human / runtime docs revision | Current status | Repository-current contract note |
|---|---:|---:|---|---|
| `flood_real_estate` | **model v1.1** | docs r1 | Current three-profile still-water screening | Exact DF341/DF431/DF129; floors 0.25/0.25/0.75 ft and building RCN $11M/$10.8M/$405k; DD-RE9 source wet/dry semantics. Published warehouse retains immutable 1.0 pin; retail unadmitted. |
| `convective_wind_real_estate` | **model v1.0** | docs r2 | Current three-building screening (2026-10-26) | Unchanged source EF/Hazus-cost records; separate straight-line and tornado pathways; explicit value bindings; annual gates consumer-owned. |
| `hail_real_estate` | **model v1.0** | docs r1 | Current three-building screening (2026-10-26) | Roof, and walls and windows, each on its own unit share; conditional annual consumer gates. |
| `tropical_cyclone_wind_real_estate` | **model v1.0** | docs r1 | Current three-building screening (2026-10-26) | Unchanged Hazus building tables; three explicit terrain conditions; annual gates conditional. |
| `wildfire_real_estate` | **model v1.0** | docs r1 | Current three-building screening (2026-10-26) | Unchanged class tables; explicit potential-structure proxy, not observed exposure. |
| `flood_bess` | **model v1.0** | docs r1 | Current partial-property screening (2026-10-18) | Battery enclosure and separate PCS only; the rest of the plant has no curve. Annual use needs the declared frequency, coupling, cap and coverage checks. |
| `tropical_cyclone_wind_bess` | **model v1.0** | docs r1 | Current partial-property screening (2026-10-19) | Battery enclosure and separate PCS only; Tier-4 states carried over from hurricane × solar. |
| `wildfire_bess` | **model v1.0** | docs r1 | Current partial-property screening (2026-10-19) | Battery enclosure and separate PCS only; Tier-4 class tables carried over from wildfire × solar. |
| `flood_substation` | **model v1.0** | human docs r2 (2026-12-16); runtime docs r1 | Current standalone depth-only screening | Exact inherited assembly response; explicit Coastal T4 transfer; conditional consumer annual metrics, full same-station value cap and unavailable-depth tags. Human docs r2 states that the artifact still withholds above 10 ft (unknown, not $0), records the decided floor (15% or more, flagged as a lower bound) that applies once Hazard's siting fix is in and a model v1.1 is released, and adds two comparison sources and the price year; the runtime artifact and its SHA are unchanged. |
| `hail_solar` | **model v1.1** | docs r10 | Current; source docs retain `v1_3` labels | Default 3.2 mm curve refit on 2026-11-24 (D50 51.5653 mm, k 0.303422 per mm); fragile and hardened curves, selectors, stow conditioner and value linkage unchanged. Model v1.0/docs r7 stays active for consumers that still pin it, until their own versioned rerun. Docs r9 was never published. |
| `flood_solar` | **model v1.0** | human docs r5; runtime docs r4 | Current | Docs r5 adds the three-file flood/elevation basics set; runtime docs r4 remain canonical. |
| `wind_tornado_wind` | **model v1.0** | human docs r5; runtime docs r4 | Current | Docs r5 adds the three-file basics set and keeps the noncanonical v2 proposal separate; runtime docs r4 remain canonical. |
| `strong_wind_solar` | **model v1.0** | human docs r4; runtime docs r3 | Current derived cell | Docs r4 adds the three-file basics set and documents validation gaps/proposal boundaries; runtime docs r3 remain canonical. |
| `wildfire_solar` | **model v1.0** | human docs r4; runtime docs r3 | Current screening engineering proxy | Docs r4 adds the three-file basics set; runtime docs r3 retain exact FSim-class tables, value linkage, KATs, and screening flags. |
| `flood_wind` | **model v1.0** | docs r1 | Current partial screening | One exact FEMA Hazus-MH 2.1 facility-substation atom; all component/wind units withheld; bundle v3 pin and KATs. |
| `wildfire_wind` | **model v1.0** | docs r1 | Current Tier-4 partial screening | Two exact FSim-state electrical-unit curves; all other units withheld; bundle v3 pin and KATs. |
| `tropical_cyclone_wind_wind` | **model v1.2** | docs r2 | Current owner-approved tower-only screening | Jaimes parameters and source selectors reproduce; the canonical-5-MW proxy covers tower value only (16% of TIV); remaining 84% withheld; old 63% route superseded. |
| `tropical_cyclone_wind_solar` | **model v2.2** | docs r1 | Current owner-approved coverage-complete screening | Model v2.2 (2026-12-16) keeps model v2.1's ten failure-unit curves and named physical replacement-value assembly and changes one rule: demand above x = 2 on the fixed-tilt and site-facility axes is counted, held at DR(2) and flagged (interim); tracker demand above 2 stays withheld. Model v2.1/docs r2 is archived and still pinned by Hazard until it adopts v2.2. Tier-4 assumptions and wind-only scope remain explicit. |

---

## Active noncanonical proposals

| Cell folder | Proposed semantic model | Proposed documentation | Status | Current-runtime effect |
|---|---:|---:|---|---|
| `wind_tornado_wind` | model v2.0 | docs r1 | Pressure-tested pathway-aware screening proposal; promotion gates remain blocked | None. Model v1.0/docs r4 remains canonical and is still the artifact-index pin. |
| `strong_wind_solar` | model v2.0 | docs r1 | Convective pathway/architecture-aware screening proposal; T4 numerical envelopes and promotion gates remain blocked | None. Model v1.0/docs r3 remains canonical and is still the artifact-index pin. |
| `hail_wind` | model v0.1 | docs r2 | Independently deep-curated, zero-curve research scaffold; seven-source and nine-claim evidence addenda strengthen mechanism, field-observation, inspection, migration, and acquisition controls, but the strict model-v1 gate remains NO-GO | None. The docs-r1 machine-shaped scaffold is unchanged; no canonical cell, artifact-index entry, package release, schema change, or consumer cutover exists. |

The wind proposal introduces separate `straight_line_convective` and `tornado_direct_hit` pathways, proposed
bundle v3 / emit v2 / capability v3 contracts, an equipment-only ordered-state curve, and explicit withheld
external units. It is not a portable package release, current changelog event, or hurricane curve. See
[`wind_tornado_wind/proposed/README_wind_tornado_wind__model_v2_0__docs_r1.md`](wind_tornado_wind/proposed/README_wind_tornado_wind__model_v2_0__docs_r1.md).

The solar-wind proposal routes one `straight_line_convective` pathway through separate rigid fixed-tilt
pressure and qualified-tracker instability axes; it adds dependency-controlled module/structure records and
explicitly excludes hurricane, tornado and nonconvective wind. See
[`strong_wind_solar/proposed/README_strong_wind_solar__model_v2_0__docs_r1.md`](strong_wind_solar/proposed/README_strong_wind_solar__model_v2_0__docs_r1.md).

The tropical-cyclone wind release reuses the wind-asset anatomy while keeping TC wind distinct. Model v1.2
preserves the source-derived Jaimes curves and binds the named canonical proxy only to
`WT_JAIMES_TURBINE_TOWER_EXPOSURE_UNIT` and 16% tower value. Standard equipment assembly, foundation,
electrical/GSU/control, civil, support, and the other 84% remain withheld. See
[`tropical_cyclone_wind_wind/current/`](tropical_cyclone_wind_wind/current/README.md).

The flood-wind release keeps the hazard × asset release unit and the asset-neutral flood-electrical method
substrate. Model v1.0 uses the exact legacy FEMA Hazus-MH 2.1 whole-substation response as one quarantined,
mutually exclusive screening atom; component-local disposition/cost remains unsupported, and current Hazus
7.0 disables electric-power loss results. See [`flood_wind/current/`](flood_wind/current/README.md).

The tropical-cyclone wind × solar current release reuses solar anatomy and TC event/pathway semantics while
keeping every parameter decision cell-owned. Model v2.1/docs r2 preserves v2.0's Perry and four array records,
adds five site-facility screening records, and assembles all 877.7957023626668 USD/kWdc of the named physical
replacement profile. The result includes plant physical DR, installed-capex physical loss fraction, loss per
kWdc, and optional scenario dollars. Replacement support is allocated once. The additional records remain
explicit Tier-4 assumptions; annual/tail and BI outputs remain outside the damage layer. Model v0.1 remains
the strict fail-closed alternative, v1.0 the narrow source-derived alternative, and v2.0 the preserved partial
baseline. The immutable proposal remains the rollback and parity reference. See
[`tropical_cyclone_wind_solar/`](tropical_cyclone_wind_solar/README.md) and the
[`current package`](tropical_cyclone_wind_solar/current/README.md), now model v2.2/docs r1.

The hail × wind proposal separates observed/radar hail descriptors from the future blade-contact demand
bridge and keeps blades, exposed nacelle subjects, towers, turbine-pad electrical, collection, GSU, controls,
civil subjects, and support at their own physical/spatial grains. Public coupon, simulation, degradation, and
repair-cost evidence does not close an occurrence demand → inspected disposition → same-unit cost chain, so
every candidate remains audit-only. Docs r2 also records the developing ISO test route, FM post-hail
inspection workflow, bounded field non-damage observation, active wrong-asset legacy mappings, and exact
consumer migration guardrails. See [`hail_wind/`](hail_wind/README.md).

The wildfire × wind release preserves FSim as source-native screening context without calling it unit heat
flux or firebrand dose. Two explicitly Tier-4 BOP/GSU electrical curves are current; all other units remain
withheld. See [`wildfire_wind/current/`](wildfire_wind/current/README.md).

---

## Package release history summary

| Package release | Main change | Cell model changes? |
|---|---|---:|
| v1.3 | Hail × solar derivation audit package | Hail model already at v1.0 behavior; docs improved. |
| v1.6 | Flood × solar v1.0 derived cell | Yes: flood_solar model v1.0 introduced. |
| v2.0 | Wind/tornado × wind v1.0 derived cell | Yes: wind_tornado_wind model v1.0 introduced. |
| v2.1 | Evidence-ingestion and versioning governance | No. |
| v2.2 | Legacy evidence co-curation ingestion; validation/caveat/model-change distinction added to standard 16 | No. |
| v2.3 | Hazard-pathway scope splitting standard + strong_wind_solar v0.1 scaffold | New scaffold only; no DR curve parameters. |
| v2.4 | Strong wind × solar model v1.0 derived curve package | Yes: strong_wind_solar model v1.0 introduced. |
| v2.5 | Implementation hardening: JSON runtime artifacts, capability declarations, cap-binding gates, field-name alignment, handoff notes | No semantic DR changes. |

Post-package repository contract history is pollable from each cell's `CHANGELOG.json` and the v2 artifact
index. It is not assigned a new package number until a portable release is deliberately assembled.

---

## Repository-current cells outside portable package v2.5

| Cell folder | Semantic model version | Documentation revision | Lifecycle / promotion / review state | Canonical runtime artifact? |
|---|---:|---:|---|---:|
| `wildfire_solar` | model v1.0 | human docs r4; runtime docs r3 | released repository-current screening proxy; model v0.1 scaffold retained as research/rejection audit | Yes, repository-current |
| `flood_wind` | model v1.0 | docs r1 | released repository-current partial screening; legacy FEMA source and all limits retained | Yes, repository-current |
| `wildfire_wind` | model v1.0 | docs r1 | released repository-current Tier-4 partial screening; v0.1 strict scaffold retained | Yes, repository-current |
| `tropical_cyclone_wind_wind` | model v1.2 | docs r2 | released repository-current canonical-Wind-Farm tower-only screening; v1.1 and v1.0 exact archives retained | Yes, repository-current |

The portable v2.5 package does not contain these four later repository-current cells. The artifact index does.
Model v1.0 is deliberately a Tier 4 absolute engineering proxy constrained by Tier 2/3 evidence; it uses exact
source-native categorical states and does not claim a physical FSim-to-heat-flux converter. A future
site-calibrated model remains dependent on local-attack, inspected-disposition, cost, and coverage evidence.

Package v2.5 also lacks `tropical_cyclone_wind_solar`, `flood_substation`, the five real estate cells and the three
battery cells. They are in the "Current cells" table above and in the artifact index.

---

## Practical rule

```text
Package version changed ≠ damage curve changed.
Cell damage-model version changed = damage-code behavior changed.
Documentation revision changed = proof trail / contract / implementation wrapper changed, but same inputs produce the same DRs.
v0.1 scaffold = structure accepted but runtime DR not yet parameterized.
v1.0 = first derived runtime curve package for the cell.
```
