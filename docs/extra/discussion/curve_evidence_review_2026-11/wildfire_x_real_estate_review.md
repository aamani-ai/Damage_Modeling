# Wildfire × real estate — evidence-completeness review

**Verdict: yellow.** The unreleased v0.1/docs r1 proposal has three exact-class curves, and all 21 artifact ordinates equal its governed table. The house values are US Forest Service *assumed relative consequence* at 30 m shrub pixels, transferred to structure repair-cost ratios on Hazard's 270 m FSim classes. The warehouse and office multipliers are estimates derived from coarse CAL FIRE inspection bands, not measured dollar-loss ratios, and no damage record is paired with a flame class. The generic Hazard loader has two behavior gaps for this proposal that need a consumer guard before any promotion.

## Sources found versus used

- **Used:** [USFS Wildfire Risk to Communities metadata](https://www.fs.usda.gov/rds/archive/products/RDS-2020-0016-2/_metadata_RDS-2020-0016-2.html), process step 5, gives shrub 20/35/50/65/80/95 for six flame-length classes as an assumption for potential houses, with tree 25/40/55/70/85/100 and grass 10/25/40/55/70/85 available as sensitivities. [USFS 270 m FSim metadata](https://www.fs.usda.gov/rds/archive/products/RDS-2016-0034-3/_metadata_RDS-2016-0034-3.html) confirms the same six class boundaries; matching boundaries do not prove matching physical exposure at a building. The cell uses CAL FIRE's pinned October 2026 DINS extract to derive relative building factors.
- **CAL FIRE's actual unit:** the [official DINS catalog](https://data.ca.gov/@cal-fire/cal-fire-damage-inspection-dins-data) records visual bands: affected >0–10%, minor 10–25%, major 25–50%, destroyed 50–100%, plus no damage and inaccessible. The cell maps these to 0.05/0.175/0.375/**1.0** (with 0.75 sensitivity for destroyed) and computes same-fire ratios. The warehouse-like factor is 0.7938 (258 buildings, 38 fires, 90% range 0.6097–0.9863); office-like is 0.9295 (204 buildings, 17 fires, range 0.6588–1.3776). Those numbers come from the repository's pinned summary, not from measured repair costs.
- **Unused evidence:** [NIST's WUI exposure guidance](https://www.nist.gov/el/fire/resources/hazard-mitigation-methodology-hmm/why-implement-hmm-your-community/exposures) emphasizes embers as well as flame. A [2026 Tubbs Fire fragility study](https://connectsci.au/wf/article/35/6/WF25146/272540/A-methodology-for-quantifying-structure-fragility) fits destruction probability using simulated flame and ember exposure plus building/code/separation variables. Its endpoint and simulation are unlike this repair-cost ratio, so it informs future model structure, not an immediate fit.

## Labels and version issues

The [source map](../../../cells/wildfire_real_estate/SOURCES_TO_CURVES.md) says CAL FIRE supplies “measured dots” and that commercial buildings “lost 0.79 times as much of their value.” The inspections supply *category labels*; THE TEAM assigns numeric band values, then derives ratios across buildings inside the same fire. No structure replacement value, repair invoice, or flame length is recorded. Relabel the factors as band-scored, same-fire *estimates*. The USFS values are agency assumptions for relative consequence, not field-observed damage ratios. Their use as repair-cost shares and the shrub default everywhere are THE TEAM choices. The source map claims Hazard uses a newer model v1.0 branch, while this cell's README says v0.1 is unreleased and unpinned; the exact consumer version was not verified. The DINS catalog now shows a 26 November 2026 update; findings remain tied to the receipt's October extract.

## Fit and field check

The [CSV](wildfire_x_real_estate_review.csv) confirms 21/21 artifact points equal the governed values and lists the DINS pooled and same-fire summaries. That is an internal derivation check, not empirical flame-class fit. For a 4–6 ft class, the curves output house 50%, warehouse 40%, and office 45%; no DINS row identifies a corresponding flame length, so there is no per-class residual. The inspected-house mean spans roughly 29–65% under the cell's band scoring depending on fire subset, but DINS covers structures within or near a fire perimeter and can miss structures due to access. It is not a random sample of all exposed houses. The NRI check in the [cell validation report](../../../cells/wildfire_real_estate/proposed/VALIDATION_REPORT_wildfire_real_estate__model_v0_1__docs_r1.md) is 2.0×/1.6×/1.8× NRI nationally for house/warehouse/office with rank correlation 0.88; it checks annual arithmetic and ranking, not these per-class responses.

The validation report's generic-loader probe agrees on 30/44 calls but identifies two real behavior differences: fractional class 2.5 is interpolated to 0.425 for the house instead of rejected, and a damage call containing `burn_probability` is silently priced instead of rejected. The report says Hazard's wildfire-specific consumer guards both. A full consumer run was not verified here.

## Actions

**Quick documentation fixes:** relabel DINS ratios and house levels as band-scored estimates; state the destroyed-band 100% choice beside every ratio; distinguish 30 m relative consequence from 270 m building repair-cost DR; pin the October DINS extract date and explain the newer catalog version; replace “measured dots” wording; verify and name the actual Hazard release. Preserve the 90% office-factor range above 1.

**Refits possible now:** no flame-class/repair-cost refit. Recompute DINS factors under alternative destroyed-band values and fire inclusion rules, with per-fire weights and uncertainty. Compare shrub/tree/grass alternatives as scenario sensitivities. Those do not validate the USFS absolute levels.

**Research/data needed:** JL/DP/SJ can seek geocoded post-fire inspection/claim records with site-level fire/ember exposure, building type, repair invoices, and replacement cost; verify wildfire-specific consumer guards and M2–M4 output; evaluate whether local FSim class is sufficient when ember and structure-to-structure spread dominate.

## Pages still to check

Pinned October 2026 raw DINS extract and receipt hashes versus current 26 November catalog; official DINS data dictionary and inaccessible-record handling; full 2026 Tubbs Fire figures/data; Hazard model v1.0 branch and consumer pin; actual wildfire-specific consumer execution; USFS methods supplement for 30 m response use. No changing yearly page or web-archive need identified.

## Verification boundary

Coordinator opened both USFS metadata pages, CAL FIRE's official catalog, NIST guidance, and the 2026 Tubbs Fire paper; independently recomputed all 21 artifact/ordinate comparisons. The DINS counts, ratios, confidence bands, loader and NRI checks were read from the pinned repo summary and validation report; the raw DINS CSV and Hazard consumer were not rerun. Researcher A independently confirmed the source labels and found the unused NIST and Tubbs material.

## Follow-up, 2026-11-30

Fresh Researcher B attempts could not run because the subagent workspace was out of credits; the coordinator used the skill fallback and checked official USFS and DINS definitions by type.

| Building type | Confidence | Main issue |
|---|---|---|
| Residential (RE_RES_SFD_1S_SLAB) | red | USFS supplies an assumed relative-consequence response at 30 m; the cell treats it as repair/RCN at 270 m. |
| Industrial (RE_IND_WAREHOUSE) | red | The x0.8 factor is a rounded ratio of band scores for broad DINS categories, applied to every flame class. |
| Commercial (RE_COM_OFFICE_3S_SLAB) | red | The x0.9 factor has the same limitation; DINS nonresidential commercial is not a three-storey office sample. |

The pinned DINS comparison is checked against the official dictionary. DINS records Affected 0–10%, Minor 10–25%, Major 25–50%, Destroyed 50–100%, plus No Damage/Inaccessible. It records neither repair cost, replacement value nor flame length. STRUCTURECATEGORY groups nonresidential commercial broadly. Thus 0.7938 warehouse-like and 0.9295 office-like are ratios of assumed band-midpoint scores, not measured DRs. Rounding to 0.8/0.9 and applying at every class is THE TEAM judgment. The pinned October extract is the evidence object; the live catalog's later row count does not supersede it.

The existing CSV has all 21 class points and both ratios. Residential observations are more numerous, but remain inspection bands selected inside/near perimeters, not an intensity-response sample. The 30 m to 270 m transfer remains unverified.

Hazard serves one potential_structure_shrub view per profile through a Hazard-side v1.0 screening release described as the same response; Damage proposes WILDFIRE_REAL_ESTATE_WRC_FSIM_SCREENING_V0_1. Numerical response appears the same, but identities/hashes do not align. Open checks: exact crosswalk hash, pinned raw-extract rerun, USFS methods supplement, and building flame/ember plus repair/RCN pairs.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/wildfire_real_estate/proposed/wildfire_real_estate__model_v0_1__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| House (shrub) | `WFRE_RES_WRC_SHRUB` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | USFS gives an assumed relative-consequence response at 30 m; the cell treats it as repair/RCN at 270 m (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Warehouse (× 0.8) | `WFRE_IND_WRC_SHRUB_X0_8` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | ×0.8 is a rounded ratio of DINS band-midpoint scores (0.7938) for broad categories, applied at every class (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Office (× 0.9) | `WFRE_OFF_WRC_SHRUB_X0_9` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | ×0.9 has the same limitation; DINS commercial is not a three-storey office sample (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| 30 m to 270 m transfer of the USFS response unverified | Every type | all types |
| Vegetation fixed at shrub; no flame/ember plus repair/RCN pairs | Conditioner missing | all types |
| Hazard serves a v1.0 identity; Damage proposes v0.1 (hash not aligned) | Identity gap | all types |
| Generic loader fractional-class and frequency-field gaps | Runtime | all types |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
