# Tropical-cyclone wind × real estate — evidence-completeness review

**Verdict: yellow.** The current v0.2/docs r1 proposal copies 20 FEMA Hazus 6.1 building-loss curves faithfully: all 820 published ordinates in the governed extract equal the artifact. This is a strong transcription check, but not a field fit. The artifact still points to a stale v0.1 parameter-tier table that names the old warehouse variant and lacks the office. The page's Hurricane Charley comparison mixes claim-conditioned dollars with an exposed-building mean curve and an assumed rebuild-cost conversion. Additional field studies expose code and roof-shape sensitivity but cannot be turned into residuals without property gust and structure-value linkage.

## Sources found versus used

- **Used:** [Hazus 6.1 wind-function extract](https://os-climate-physical-risk.s3.amazonaws.com/vulnerability/HazusWindDamFunctions_Hazus61.xlsx), independently compared by the cell with [SimCenter's Hazus 5.1 copy](https://github.com/NHERI-SimCenter/DamageAndLossModelLibrary/blob/869423b9ad21a8bfe5c40eee8db9eee13e4f61b9/src/dlml/data/hurricane/building/portfolio/Hazus%20v5.1%20original/loss_repair.csv), plus [FEMA Hazus 7 technical manual](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-hutm_06272025_0.pdf) for scope and building settings. The 20 records cover house, warehouse, office, and unbound retail across five terrain classes. The house's roof connection setting, warehouse age/size classification, and office defaults are selection judgments or profile bridges, not measured site properties.
- **Unused field evidence:** [Hurricane Michael Citizens claims study, Table 7](https://www.mdpi.com/2225-1154/11/12/237) reports 1,467 damaged non-mobile homes; pre-1995 mean claim loss 22.8294% of total coverage (n=1,054) versus post-1995 14.9184% (n=413), with Bay County 27.3005% (n=668) versus 16.576% (n=234). These are claim/coverage ratios for a selected damaged group, not structure repair/replacement-cost ratios or property-level gust pairs. Table 6 also shows roof-shape sensitivity (other roofs 22.3259%, n=1,172; hip 13.7542%, n=295). [IBHS Hurricane Ian field survey](https://ibhs.org/wind/building-performance-in-sw-florida-during-hurricane-ian-2022-part2-performance-of-modern-florida-building-code/) found no structural wind damage among 455 modern-code single-family homes, though roof cover and other components were damaged; its structural-damage endpoint is narrower than this curve's total physical repair cost.
- **Promising chart-only comparator:** [Florida OIR 2024 wind-loss study](https://floir.gov/docs-sf/default-source/property-and-casualty/other-property-casualty-reports/005480_fl_oir_report_final_240628.pdf) charts paid insurance loss against estimated open-terrain 3-second gust. The study covers multiple storms and, as summarized by Researcher A, 143,731 single-family claims among 1,174,304 exposed policies. Figure 3-7 uses A+C+D coverages and therefore includes more than structure repair. The chart and denominator need a full visual/data extraction before any numeric comparison.

## Label and version issues

The [cell source map](../../../cells/tropical_cyclone_wind_real_estate/SOURCES_TO_CURVES.md) explicitly flags that v0.2's parameter-tier table remains v0.1: warehouse wbID 1729, old roof deck, and no office, despite v0.2 using wbID 1730 and office wbID 1840. This should be corrected before promotion. Its phrase that EF speeds are speeds “at which real houses, warehouses and offices were seen to reach” damage states is too strong: [NWS says EF gusts are damage-inferred estimates](https://www.weather.gov/oun/efscale), not measured building-site gusts. The map's statement that no source gives a measured storm loss is imprecise because its own Charley insurance example is observed claims, though not a compatible structure repair ratio. The map says Hazard already uses a newer model v1.0 branch; the repo's v0.2 README says unreleased and not pinned. The consumer release and exact equality to v0.2 were not verified here.

## Fit and field check

The [data CSV](tropical_cyclone_wind_x_real_estate_review.csv) compares every artifact point to the governed Hazus extract (820/820 exact) and lists the Michael claims with no calculated residual. The source map's Charley example compares approximately $24/ft² for pre-1996 and $14/ft² for later homes with 43–78% open-terrain Hazus DR at estimated 125–140 mph. Researcher A opened the [original IBHS Charley report](https://ibhs.org/wp-content/uploads/member_docs/Hurricane-Charley-Natures-Force-vs-Structural-Strength-Executive-Summary_IBHS.pdf), pp. 2–3: 2,102 of 5,636 policies filed claims (37%). The dollar averages are claim severity conditional on a filed claim and known area, available for 84% of claim filers. Figure 2 shows claim frequency 42% for older versus 17% for newer homes. The source map also converts those dollars to 13–30% with an assumed rebuild $/ft². This cannot establish a Hazus overprediction factor. The Michael study and IBHS Ian survey show that age/code and roof type deserve explicit sensitivity; neither gives matched repair-cost DR and gust for a fit.

## Actions

**Quick documentation fixes:** update the v0.2 parameter-tier table and pin its source IDs; revise EF and Charley comparison wording and denominators; distinguish observed claims, modeled Hazus ratios, and component-only structural observations; specify which release Hazard actually uses; keep the proposal marked unreleased until the promotion gate is met.

**Refits possible now:** no defensible claims-calibrated refit from the extracted aggregate data. The existing code-built house and warehouse-deck variants support transparent sensitivity maps. A comparison using the OIR binned gust/claims chart could be made only after extracting its figures and aligning coverage, exposed population, terrain, and value basis.

**Research/data needed:** JL/DP/SJ can verify the Hazard consumer version, terrain selector, 10-minute-to-3-second gust conversion, and structure budgets; seek property-level gust, construction, insured repair scope, and replacement-cost data; review the original IBHS Charley report and OIR chart files; resolve wind-plus-flood capping for one event.

## Pages still to check

IBHS Charley Figure 5 component chart visual and Figure 6 scope; Florida OIR 2024 Figures 3-1 and 3-7 as rendered charts and underlying bin data; full FEMA Hazus manual figures/tables; Hazard model v1.0 branch and consumer pin; Michael article's Table 6/7 visual rendering and coverage definition. No changing yearly page or web-archive need was identified.

## Verification boundary

Coordinator independently checked 820 artifact-to-governed-CSV values, read the local source map and validation report, and opened the Michael original article, IBHS Ian field page, and NWS EF explanation. Researcher A opened the original IBHS Charley report and confirmed the denominator. The OIR chart remains unextracted. The cell's reported independent SimCenter comparison and 954 validator tests were read from its validation report, not rerun for this review.

## Follow-up, 2026-11-30

Fresh Researcher B attempts were blocked by exhausted subagent credits; the coordinator used the skill fallback and ran blind searches by type. The 820-point transcription remains exact.

| Building type | Confidence | Main issue |
|---|---|---|
| Residential (RE_RES_SFD_1S_SLAB) | yellow | WSF1 is traceable and house evidence exists, but Charley/OIR/Michael endpoints are claims or coverage ratios, not exposed-building structure repair/RCN. |
| Industrial (RE_IND_WAREHOUSE) | red | SPMBL/new-deck is plausible but has almost no independent warehouse loss evidence; overhead doors are absent. |
| Commercial office (RE_COM_OFFICE_3S_SLAB) | red | SECBM settings have no office-specific field fit. |
| Low-rise (RE_COM_LOWRISE) | red (unserved) | SECBL uses national defaults and no Hazard profile; it must not be called the selected office. |

Residential has much more evidence: Charley frequency/severity, Michael damaged-policy coverage ratios, IBHS Ian observations and Florida OIR charts. None supplies property gust plus structure repair/RCN for all exposed buildings. Warehouse and office evidence is almost entirely Hazus. The existing CSV has every Hazus point and Michael value.

The five terrain variants are correctly labelled. DD-RE11 selected exactly open, suburban and trees, and the live release exposes those three. Light-suburban and light-trees remain Damage-only variants. RE_COM_LOWRISE is not served; the catalog contains only the accepted three profiles.

The v0.2 artifact still points at a stale v0.1 tier table. Hazard serves a Hazard-side v1.0 release described by the source map as the same curves, while Damage proposes TROPICAL_CYCLONE_WIND_REAL_ESTATE_HAZUS_SCREENING_V0_2. Numerical equivalence is supported, but identities and exact hashes are not aligned. Still open: OIR Figure 3-7 and coverage separation, property-level gust linkage, warehouse/office data, the exact v1.0-to-v0.2 hash, and the tier-table correction.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/tropical_cyclone_wind_real_estate/proposed/tropical_cyclone_wind_real_estate__model_v0_2__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| House (WSF1, 5 terrains) | `TCRE_RES_HAZUS_WSF1_*` | 🟡 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🟡 | 820 ordinates copy Hazus exactly; Charley/OIR/Michael/IBHS evidence is richer but claims- or coverage-based, not structure repair/RCN (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Warehouse (SPMBL new deck) | `TCRE_IND_HAZUS_SPMBL_NEWDECK_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | Almost no independent warehouse loss evidence; large overhead doors not represented (Follow-up table; catalogue). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Office (SECBM) | `TCRE_OFF_HAZUS_SECBM_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | No office-specific field fit (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Retail or low-rise (SECBL, unserved) | `TCRE_COM_HAZUS_SECBL_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | National defaults, no Hazard profile; must not stand in for the office (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| v0.2 points at a stale v0.1 tier table; Hazard serves a v1.0 identity, Damage proposes v0.2 (hash not aligned) | Identity gap | all types |
| Hazard serves open, suburban, trees only; light-suburban and light-trees are Damage-only | Variant scope | all types |
| Older national-default roof connections (code-built reads lower) (catalogue) | Construction assumption | house |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.


## Charts and archives pass, 2026-11-30

**Opened and checked:** the original [IBHS Hurricane Charley executive summary](https://ibhs.org/wp-content/uploads/member_docs/Hurricane-Charley-Natures-Force-vs-Structural-Strength-Executive-Summary_IBHS.pdf), PDF pp. 4–5, Figures 5 and 6, rendered from the PDF and read from printed labels. The event year is 2004; this is a static report, so there is no yearly page or archive snapshot to compare. The cell README, `SOURCES_TO_CURVES.md`, v0.2 artifact JSON, and v0.2 workbook source sheet were swept. Their external curve sources are versioned FEMA/Hazus releases and a commit-pinned SimCenter table; none is a cited page replaced annually. The Hazus 6.1 and SimCenter loss tables contain numerical rows, not chart-only ordinates. The cited FEMA 7.0 manual has figures and tables relevant to building selection; its PDF could not be exported from the built-in browser.

| Source and figure | Printed values | Unit and denominator | Sample and selection | New / repo difference | Curve effect | Why missed |
|---|---|---|---|---|---|---|---|
| IBHS Charley (2004 event), Fig. 5 | Roof 96% / 88%; pool cage or screened porch 78% / 82%; soffits 70% / 76%; windows 50% / 41%; garage door 44% / 29% (pre-1996 / 1996–2004 homes) | Percent of **reviewed claims in each construction group** with that component damaged; not percent of exposed policies, repair cost, or replacement value | 270 claims manually reviewed in total; per-group counts and how those claims were selected are not stated. Residential homes; no warehouse or office mixed into the group. | New chart labels absent from the cell's fit/data table. The existing source map discusses Charley severity and code differences, but does not record these component frequencies. No contradictory repo value found. | Could motivate separate code-era/roof/opening sensitivity and a component allocation check. No gust by property or component repair/RCN denominator, so no numerical refit. | Chart-only |
| IBHS Charley (2004 event), Fig. 6 | Roof $18; exterior attachments $11; openings $2; interior $16; contents $7; ALE $4; other $42. Printed labels sum to 100. | Chart title is “Loss Cost Distribution,” but the dollar scale/denominator is **not stated**. Do not relabel these as percentages or as dollars per claim. Contents and ALE are outside this physical-destruction curve. | The report's component review used 270 claims; Fig. 6 does not explicitly state its own sample or selection. Claim mix may include different construction years, but group weights are not given. | New labels absent from the cell's fit/data table. No contradictory repo value found. | Roof/interior scope may help a component split after the figure's basis is confirmed; the 7/4 contents/ALE slices must be excluded. No refit from the present labels. | Chart-only / pooled number |

All Figure 5 and 6 numbers were read from **printed labels**, not bar measurement; calibration was unnecessary. They are insurance-claim outcomes for Hurricane Charley, not Hazus whole-building damage ratios. The existing 37% claim frequency and $24/$14 per ft² conditional claim severity remain as reviewed; the new figures do not change those numbers. No revised confidence: the cell was already red because the warehouse and office lack compatible independent field fits, and the new residential component chart does not resolve that.

**Could not open:** Florida OIR 2024 Figures 3-1 and 3-7—the PDF was discovered in the built-in browser, but its 19 MB asset export failed; the web PDF tool rejected its size. FEMA Hazus 7.0 manual figures, Tables 5-76/77 and C-2—the browser discovered the PDF but asset export failed, and the web PDF endpoint returned 403. Underlying OIR bin data were not available from the opened source. These remain unverified chart/table images; no values were inferred from summaries.
