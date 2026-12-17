# Hail × real estate — evidence-completeness review

**Verdict: yellow.** The unreleased v0.1/docs r1 proposal has six curves whose 1,230 artifact ordinates exactly match the governed table. The three roof curves use published material-damage thresholds, but convert those thresholds into a 5–95% *whole-roof replacement probability* by THE TEAM's judgment. Haag's shingle experiments measured damaged individual impacts (ten per hail size), not roofs replaced. The office and warehouse threshold image was visually confirmed, but it marks onset thresholds rather than whole-roof replacement probabilities; newer field work supports roof-age and substrate sensitivity but supplies no like-for-like repair-cost fit.

## Sources found versus used

- **Used:** [Haag 2002](https://ams.confex.com/ams/pdfpapers/45858.pdf) Table 2 has 11-year laminated-shingle impact damage 0/0/60/90/100% at 1/1.25/1.5/1.75/2.0 in, ten impacts per size; Table 3 reports a 1.25 in field onset. [Haag 2009 low-slope article](https://professionalroofing.net/articles/article/1506) supplies an image of material thresholds, cited for office TPO and warehouse steel. [IIBEC 2017](https://iibec.org/publication-post/ice-ball-impact-resistance-of-heat-aged-tpo-roofing-membranes/) reports 2 in ice-ball performance varies with fastener position and cover board. Hazus roof shares and THE TEAM's reference-profile geometry set value fractions; warehouse 12% roof share and all wall/window costs and thresholds are T4 assumptions.
- **Unused field work:** [IBHS 2025 Rock Hill event summary](https://ibhs.org/wp-content/uploads/RockHillHail-ExecSummary.pdf) reports hail up to 2.25 in with 80–90 mph winds, damage to roof, siding, and windows, and substantial roof-age dependence at low to moderate severity. The wind concurrence and lack of address-level repair ratios prevent a direct hail-only fit. A [2016 North Texas low-slope field investigation](https://epdmroofs.org/wp-content/uploads/2018/03/2016NorthTexasHailInvestigationReport.pdf) has indexed text reporting 27 single-ply roofs, seven severely damaged; two older unballasted thermoplastic roofs had fastener-edge damage around 1.25–1.5 in hail. Its seven metal-roof cases included three with severe dents and seam distortion at at least 2.5 in, but no panel punctures or fractures. Researcher A could not open the 28 MB original or verify Figure 4 visually, so these counts remain provisional. [IBHS 2025 impact protocol](https://ibhs.org/hail/ibhs-impact-resistance-test-protocol-for-asphalt-shingles/) reflects field-informed impact mechanics but was not used in the current curve.

## Labels and meaning

The source map correctly calls 5%/95%, warehouse 3.5 in full size, warehouse roof value share, and wall/window unit judgment. It should more prominently separate **material onset**, **fraction of lab impacts damaged**, **probability of replacing the entire roof**, and **structure repair-cost ratio**. Haag's lab uses hard freezer ice and perpendicular hits; the source itself says this is a worst-case mechanism. Its 2 in shingle result means ten of ten tested impacts damaged the material, not that every exposed roof required full replacement. Researcher A visually checked the original 2009 graphic: thermoplastic single-ply membranes are listed at 1–2 in and steel panels at 2.5 in, matching the package. The graphic calls these *smallest threshold sizes* under hard, perpendicular hail and average roof support; the office 2 in value is the upper edge of an onset range, not a published 95% replacement probability. The house's 10-year reference age is close to, but not identical to, Haag's 11-year samples. The optional walls/windows unit is withheld unless acknowledged; cosmetic steel denting is excluded.

## Fit and field check

The [CSV](hail_x_real_estate_review.csv) contains all 1,230 internal copy checks (zero difference) and the five Haag 2002 shingle lab points. At 1.5 in, the artifact's house roof-replacement probability is 35.6% versus 60% damaged lab impacts; at 1.75 in it is 76.0% versus 90%; at 2 in it is 95.0% versus 100%. These numerical gaps are **not fit residuals**, because the endpoints differ and the lab has only ten impacts per size. The [cell validation report](../../../cells/hail_real_estate/proposed/VALIDATION_REPORT_hail_real_estate__model_v0_1__docs_r1.md) says house and office annual roof losses were 64–73× FEMA NRI in the median grid cell, largely driven by Hazard's 39 mm MESH75 floor. This is an annual peril/exposure comparison, not a per-event curve fit. IIBEC's substrate and fastener results indicate a single TPO response can obscure material configuration; the Rock Hill event supports explicit roof-age sensitivity.

## Actions

**Quick documentation fixes:** label the y-axis as assumed whole-roof replacement probability and distinguish it from lab impact damage; display Haag sample count and hard/perpendicular test conditions beside the source sizes; label warehouse and wall/window values T4 wherever quoted; state that the 2009 graphic was visually checked and gives onset thresholds; show roof-age and assembly limits.

**Refits possible now:** no measured roof-replacement/structure-cost refit. The five Haag lab points can define a *separate material impact-damage* sensitivity, while current roof replacement remains an assumption. Test 5%/95% choices and the 39 mm Hazard floor against NRI and claims only as sensitivity, not calibration. TPO cover-board and fastener cases can be bracketed from IIBEC.

**Research/data needed:** JL/DP/SJ can obtain roof-level hail size distribution, roof age/type/assembly, repair versus replacement decision, roof area/cost, and structure RCN from claims; verify Hazard's MESH75-to-largest-stone interpretation and the 39 mm floor; resolve whether skylights and rooftop equipment belong in a future failure unit.

## Pages still to check

full 2016 North Texas field report figures and roof sample counts; full IBHS Rock Hill claims report and any chart values by size/age; FEMA Hazus roofing-cost tables as rendered PDF; Hazard hail pipeline and NRI source data. No changing yearly page or archive need identified.

## Verification boundary

Coordinator read Haag 2002 Tables 2 and 3 from the primary PDF, IIBEC's primary article, IBHS Rock Hill summary, the cell source map and validation report, and independently compared all 1,230 artifact points. Researcher A checked Haag and IIBEC and identified the North Texas field report. Researcher A visually verified the 2009 image; the North Texas report remains unverified. NRI and loader results are taken from the cell's validation report, not rerun.

## Follow-up, 2026-11-30

Fresh Researcher B attempts could not run because the subagent workspace was out of credits; the coordinator used the skill fallback and searched each roof system independently.

| Building type | Confidence | Main issue |
|---|---|---|
| Residential, asphalt shingle | yellow | Haag gives ten-impact material fractions and Rock Hill gives claims patterns, but neither measures whole-roof replacement probability. |
| Industrial, standing-seam steel | red | 2.5 in evidence is mainly dent/seam observation; 3.5 in full replacement and 12% roof share are assumptions. |
| Commercial, TPO membrane | red | The 1–2 in range is material onset; cover board, fasteners and aging dominate, without an office claims fit. |

The existing CSV includes every Haag point: 0/0/60/90/100% of ten individual impacts damaged at 1/1.25/1.5/1.75/2 in. The curve instead outputs an assumed whole-roof replacement chance and multiplies by a type-specific value share. IBHS Rock Hill verifies hail up to 2.25 in with 80–90 mph wind and says roof age dominates low/moderate severity, but its public executive report contains no address-level numeric claim figures.

The 28 MB North Texas report could not be opened by the web reader. Indexed text reports 27 single-ply roofs, seven severely damaged; seven metal roofs, three with severe dents/seam distortion at at least 2.5 in, without puncture/fracture. These remain provisional pending a human visual review. IIBEC confirms TPO response varies with fastener location and cover board.

Hazard serves one hail view per profile and divides partial roof/wall-window loss by full building value. The returned/current identity is HAIL_REAL_ESTATE_ROOF_THRESHOLD_SCREENING_V0_1, aligned by name, but Damage calls it unreleased and the consumer catalog omits the copied artifact hash. Open checks: full North Texas figures, nonpublic Rock Hill figures/data, FEMA cost tables, exact hash, and roof replacement/cost data by system.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/hail_real_estate/proposed/hail_real_estate__model_v0_1__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| House roof (laminated asphalt shingle) | `HRE_RES_ROOF_ASPHALT_SHINGLE_LAMINATED` | 🟡 | 0.0375 of structure RCN vs no shared part share (Hazus Table 8-5 × 1.25) | 🟡 | 🟡 | Haag's ten-impact material fractions (0/0/60/90/100%) and Rock Hill claims patterns exist, but neither measures whole-roof replacement probability (Fit; Follow-up table). Value: T3 derivation; not compared with roof cost data. |
| Warehouse roof (standing-seam steel) | `HRE_IND_ROOF_STANDING_SEAM_STEEL` | 🔴 | 0.12 of structure RCN vs no shared part share (judgment HRE-C022; 9–15% sensitivity) | 🟡 | 🔴 | 2.5 in evidence is dent/seam observation without puncture; 3.5 in full replacement is an assumption (Follow-up table). Value: T4 judgment. |
| Office roof (TPO membrane and insulation) | `HRE_OFF_ROOF_TPO_MEMBRANE_AND_INSULATION` | 🔴 | 0.027 of structure RCN vs no shared part share (Hazus 8-11 × 1.25 × 1.20; membrane only 0.0165) | 🟡 | 🔴 | 1–2 in is material onset, not 95% replacement; cover board, fasteners and ageing dominate (IIBEC) without an office claims fit (Follow-up table). Value: T3/T4 derivation. |
| House walls and windows (opt-in) | `HRE_RES_WALLS_WINDOWS_T4` | 🟡 | 0.0607 of structure RCN vs no shared part share (profile areas × T4 unit costs) | 🟡 | 🟡 | Untested T4 unit; needs acknowledgement code. Value: T4. |
| Warehouse windows (opt-in) | `HRE_IND_WINDOWS_T4` | 🟡 | 0.0057 of structure RCN vs no shared part share | 🟡 | 🟡 | Untested T4 unit. Value: T4; metal wall panels and doors excluded as cosmetic. |
| Office windows (opt-in) | `HRE_OFF_WINDOWS_T4` | 🟡 | 0.0534 of structure RCN vs no shared part share | 🟡 | 🟡 | Untested T4 unit. Value: T4; masonry veneer excluded. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Material thresholds converted to an assumed 5–95% whole-roof replacement probability | y-axis meaning | all three roofs |
| Hazard's 39 mm MESH75 floor drives annual roof losses 64–73× FEMA NRI in the median cell (validation report) | Annual results | all parts |
| Partial roof and wall/window losses divided by full building value; rest of structure not priced for hail | Building ratio | all parts |
| Roof age and assembly (shingle type, TPO attachment) fixed by assumption | Large swings (3-tab +42%; adhered TPO −72%) | roofs |
| Rooftop equipment (AC condenser, RTUs) withheld | Coverage | ⬜ row |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
