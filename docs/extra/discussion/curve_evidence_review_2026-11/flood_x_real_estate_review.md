# Flood × real estate — evidence-completeness review

**Date:** 2026-11-30 · **Track:** late · **Proposal reviewed:** model v0.2 / docs r1, with v0.1 retained

## Verdict — yellow

The proposed model copies published Hazus and NACCS structure tables and has traceable selectors, but its field check cannot yet validate the proposed repair-cost ratio. The NFIP comparison divides `buildingDamageAmount` by `buildingReplacementCost`: the former is an **actual-cash-value damage** field, while the latter is reconstruction cost. It is also called “paid claims” although the pull selects positive damage rather than payment. Thus the apparent shallow-water underfit may be affected by depreciation and selection. The current v0.2 proposal has seven records (four Hazus point curves, retail NACCS point/min/max), is unreleased and is not a canonical runtime artifact. No raw NFIP pull was rerun in this review.

## Sources found versus used

| Source | Evidence and use |
|---|---|
| [FEMA Hazus 7.0 technical manual](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-fltm_06272025_0.pdf), Table 5-2 and coastal notes | Directly verifies the default IDs: one-storey no-basement RES1 = 129; COM2 warehouse = 341; COM4 office = 431; COM1 retail = 217. Only RES1 has distinct coastal defaults; the commercial same-table transfer still needs scope qualification. This source selects the tables, not each ordinate. |
| [USACE go-consequences source copy](https://github.com/USACE/go-consequences/blob/dff647cabbc1abae3f084e80b7f6a166651d05d8/structures/occtypes.json) and [FEMA 5.1 carrier](https://rdrr.io/cran/hazus/man/haz_fl_dept.html) | Repo source carriers for adopted ordinates. The repo documents exact commercial matches and 18/19 house matches; the original EGM for DF129 remains unchecked. |
| [USACE NACCS 2015 report](https://www.nad.usace.army.mil/Portals/40/docs/NACCS/10A_PhysicalDepthDmgFxSummary_26Jan2015.pdf), Table 25 | Retail coastal prototype 2 point and bounds. It is an expert/model-based coastal prototype, not measured retail claims. The older v0.1 house/warehouse NACCS transfers were removed in v0.2. |
| [OpenFEMA NFIP claims v3](https://www.fema.gov/api/open/v3/NfipClaims) and local pull manifest | Used as a check, not to fit the curves. The manifest records 2008–2026 losses, positive `buildingDamageAmount`, exterior depth and building replacement cost; claim-level cache was unavailable for this review. Field definitions and RCV/ACV distinction were checked against the [NFIP Claims Manual](https://agents.floodsmart.gov/sites/default/files/media/document/2025-08/FIMA%209.4%20fema_nfip_claims-manual_2021-Archive%20August%202025.pdf) and a [FEMA field dictionary mirror](https://learn.microsoft.com/en-us/connectors/fema/). |
| [2020 nationwide NFIP study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081335/) | Found blind, unused by this cell. Analyzes 2,085,015 NFIP claims, with 493,707 complete one-storey/no-basement residential losses, and finds large variation around single depth-damage lines. Its cohort and older depth field are not interchangeable with this cell's v3 pull. |
| [2022 commercial-building flood study](https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2022.875995/full) | Found blind, unused by this cell. Models 30 component-based archetypes using storeys, basement, area, construction and other attributes; useful office-height comparator. Its figure is a modeled fragility, not a directly comparable whole-building DR datum. |
| [Natural Resources Canada 2021 guidance](https://publications.gc.ca/collections/collection_2021/rncan-nrcan/M45-124-2021-eng.pdf) | Found blind, not used; separate Office/Retail and high-rise structure-loss treatment is a cross-market method check, not a US profile calibration. |

## Labels and source-role errors

1. `SOURCES_TO_CURVES.md` repeatedly calls the NFIP observations **paid claims**. The pull manifest filters `buildingDamageAmount > 0`, not `amountPaidOnBuildingClaim > 0`. The selected amount is an actual-cash-value damage field, not payment. The source role is an assessed-damage check, not a direct repair-cost/RCV anchor.
2. The proposed response uses repair cost divided by structure replacement cost new. The NFIP check uses ACV damage divided by replacement cost. The denominator is related, but the numerator can carry depreciation. The fit language should state that mismatch and rerun a compatible sensitivity before calling the gaps calibration evidence.
3. `SOURCES_TO_CURVES.md` says Hazard uses these curves for every mapped house, warehouse and office. The cell README and v0.2 return package call v0.2 a noncanonical, unreleased proposal. The consumer checkout was unavailable, so the usage claim needs an exact version and consumer proof.
4. The v0.2 artifact still points to `PARAMETER_TIER_TABLE_flood_real_estate__model_v0_1__docs_r1.csv`. That file says coastal house and warehouse route to NACCS and omits office DF431, contrary to the v0.2 records. `SOURCES_TO_CURVES.md` already flags this; it remains an unresolved provenance label.
5. The 0.25 ft nonresidential floor-height input is a three-county inventory default, not an observed height for every reference building. The repo mostly says this; any “measured” reading would be wrong.

## Fit and contradictions

The [data/fit table](flood_x_real_estate_review.csv) covers all 46 published NFIP comparison bands in the repo, including the 3+ floor business bands used to probe the office. The coordinator independently interpolated each v0.2 artifact curve at each band midpoint; those are **midpoint probes**, not averages of curve predictions on the same claims. Where the repo supplies same-claim curve means, the table carries them separately. The original claim-level data and formulas were not rerun.

- House freshwater: at 0–0.5 ft above the floor, repo mean ACV/RCV = 26.2% on 15,218 claims, and the recorded same-claim Hazus mean is 14.9% (−11.3 points). At 0.5–1 ft, 32.1% on 9,791 versus 19.9% (−12.2). Current v0.2 uses the same Hazus record for still coastal water; its 0–0.5 ft same-claim mean is 15.3% versus 27.6% (−12.3) on 3,871 claims.
- Warehouse freshwater: 0–0.5 ft has 8.6% on 122 claims versus 1.1% curve mean (−7.5); 0.5–1 ft has 9.0% on 118 versus 3.3% (−5.7). Coastal warehouse has only 25 claims in the manifest; no robust v0.2 same-claim band fit was available.
- Office: the 3+ floor **mixed-business** proxy gives 6.3% mean ACV/RCV over 228 freshwater claims versus 9.8% DF431 mean (+3.5); coastal gives 5.9% over 46 versus 10.6% (+4.7). This suggests a height bias; it is not an office-only calibration sample.
- Retail coastal: v0.2 retains NACCS prototype 2, which is above the commercial coastal claim means in most bands. The retail record has no Hazard profile binding, so these are a candidate-screening comparison.

These differences warrant investigation but are not a proven contradiction of a repair-cost curve while ACV/RCV, sample composition, floor heights and water-depth-unit outliers remain unresolved. No refit should be inferred from them.

## Field check

The NFIP pull is a substantial field check for a screening proposal, but it filters to insured claims with positive recorded damage and excludes unclaimed/no-loss exposures. The 2020 independent study supports the broader finding that individual-building losses vary widely at fixed depth; it does not validate this exact model. The 2022 commercial study is a stronger test of the office storey assumption but needs compatible extracted curves and value bases before comparison.

## Actions

**Quick documentation fixes:** correct “paid claims” and ACV/RCV wording; identify the actual Hazard consumer version/proof; update the v0.2 parameter tier table and source roles; mark 0.25 ft as inventory default.

**Refits possible now:** none responsibly justified from the current comparison. A rerun using a repair-cost-compatible numerator, actual payment as a separate diagnostic, payment status, floor-height sensitivity and depth-unit/outlier checks could change the conclusion.

**Research questions:** FEMA/NFIP data custodian can clarify `buildingDamageAmount`, `exteriorWaterDepth`, payment status and replacement-cost reporting in v3. THE TEAM with JL can decide whether an office-specific height adjustment is appropriate after a compatible claims check; Hazard can supply the exact consumer pin and budget basis.

## Pages and data still to check

- Raw NFIP cached JSON and pull code execution, including payment status, replacement-cost basis and unit/outlier sensitivity.
- Original USACE EGM behind DF129 and the 15 ft rounding difference.
- Full NACCS Table 25/figure images and 2022 commercial study low-rise office plot/data at a compatible denominator.
- Hazard runtime/map proof for v0.1 versus v0.2 and the consumer's full structure replacement budget.
- Official FEMA v3 field dictionary page (web access denied during review); the field dictionary mirror was read, but direct official metadata would close the value-label issue.

## Verification boundary

The coordinator checked the v0.2 artifact's seven records, the v0.1/v0.2 status documents, source and parameter tables, NFIP pull manifest, and all published repo band rows; independently interpolated the current artifact at band midpoints; and re-opened FEMA's Hazus manual, the 2020 study and the 2022 study. Researcher A verified the NFIP field/value mismatch and computed same-claim differences from the repository CSV. Neither researcher nor coordinator reran FEMA's claim-level pull. The consumer repository was unavailable.

## Follow-up, 2026-11-30

Three fresh blind Researcher B searches ran before the reports were opened: residential, industrial, and commercial (office plus low-rise). Coordinator check 4 found no omitted source that overturns the first review. It sharpened the denominator finding: Wing et al. use assessed building damage divided by building actual cash value, not replacement cost and not paid claim. The repository check uses buildingDamageAmount / buildingReplacementCost; FEMA also exposes amountPaidOnBuildingClaim. These three measures cannot be relabelled as one another.

| Building type | Confidence | Main issue |
|---|---|---|
| Residential (RE_RES_SFD_1S_SLAB) | yellow | DF129 is traceable, but shallow underfit is tested on incompatible ACV/RCV data; NFIP does not isolate both wood and slab. |
| Industrial (RE_IND_WAREHOUSE) | red | DF341 is near zero at shallow depth and has no warehouse claims calibration; NACCS prototype 3 is expert elicitation. |
| Commercial office (RE_COM_OFFICE_3S_SLAB) | red | DF431 is not height-specific; mixed-business claims and 2022 repair-dollar charts cannot validate a three-storey repair/RCN ratio. |
| Low-rise (RE_COM_LOWRISE) | yellow (unserved) | Correctly labelled retail/engineered commercial. Hazard chose the office and serves no retail profile. |

House v0.2 uses Hazus DF129 for freshwater and still coastal water, on depth above first floor and structure repair/replacement cost new. Blind evidence found NACCS 5A, an exact one-storey wood/slab archetype, at 0/0.5/1/2/3/5/7/10 ft = 1/10/18/28/33/42/55/65%; it is elicited, not claims. Wing's 493,707 one-storey/no-basement records give 11% median at 1 ft (4–30% IQR), on ACV/ACV and without joint wood-plus-slab selection.

Warehouse v0.2 uses DF341. NACCS prototype 3, a one-storey high-bay steel/light-metal slab archetype, gives 0/5/12/20/28/35/45/55/60% at -1/0/0.5/1/2/3/5/7/10 ft. Nine-expert elicitation is not a measured warehouse sample. NIBS Figure 5-6 is chart-only. Office DF431 is COM4 but Hazus uses one default across rise classes. Porter et al. 2022 confirms height matters but publishes repair dollars without a printed RCN denominator or numeric table.

The low-rise records are still legitimate continuity candidates only if kept unbound and labelled retail/low-rise. DD-RE4 chose the three-storey office and says retail must not be substituted; the live catalog contains only house, warehouse and office.

Hazard's flood probe pins FLOOD_REAL_ESTATE_HAZUS_NACCS_SCREENING_V0_1 while Damage proposes V0_2. This is a served/current gap, including coastal routing, compounded by v0.2's stale v0.1 tier table. Verified now: field meanings at documentation level, Wing's denominator, all new prototype points, the office/retail decision, and the v0.1 probe. Still open: a raw NFIP rerun separating assessed-damage/ACV, assessed-damage/RCV and paid/RCV; payment/depth cleaning; digitized NIBS/Porter figures; and an office-only repair/RCN sample. The 2020 and 2022 studies are heterogeneity/height evidence, not refit anchors.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/flood_real_estate/proposed/flood_real_estate__model_v0_2__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| House (RE_RES_SFD_1S_SLAB) | `FRE_RES_HAZUS_DF129` | 🟡 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🟡 | DF129 traceable; the shallow underfit (−11 to −12 points) is tested on ACV/RCV data that cannot calibrate repair/RCN (Fit; Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Warehouse (RE_IND_WAREHOUSE) | `FRE_IND_HAZUS_DF341` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | DF341 near zero at shallow depth (1.1% vs 8.6% on 122 claims at 0–0.5 ft) with no warehouse calibration; NACCS prototype 3 elicitation reads higher (Fit; Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Office (RE_COM_OFFICE_3S_SLAB) | `FRE_OFF_HAZUS_DF431` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | DF431 is not height-specific; 3+ floor mixed-business claims 6.3% vs 9.8% curve mean (~1.6× high) (Fit; Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Retail or low-rise (unserved) | `FRE_COM_FRESH_HAZUS_DF217; FRE_COM_COAST_NACCS_P2 (+min/max)` | 🟡 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🟡 | Correctly labelled retail; NACCS P2 above commercial coastal claim means in most bands; no Hazard profile (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| NFIP check divides ACV damage by RCN and calls it paid claims (Labels 1–2) | Fit cannot calibrate any type | all types |
| Hazard pins v0.1 while Damage proposes v0.2; v0.2 points at the stale v0.1 tier table (Labels 4; Follow-up) | Served version differs | all types |
| 0.25 ft nonresidential first-floor height is an inventory default (Labels 5) | Shifts x for commercial types | warehouse, office, retail |
| Contents, site works and BI excluded; $/area open | Coverage | value colours |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
