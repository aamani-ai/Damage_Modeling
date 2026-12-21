# Convective wind × BESS: evidence-completeness review

**Cell in repo:** `docs/cells/catalogue/convective_wind_bess.json` (gap; no cell package, curve artifact, workbook, or damage-code release). **Run:** single-cell takeover requested by JL, 30 Nov 2026. **Data file:** `convective_wind_x_bess_review.xlsx`. **Scope:** operating, outdoor utility BESS under straight-line convective wind; construction-stage and tornado evidence are kept separate.

## 1. Verdict: yellow (provisional)

This is a genuine curve gap, not a defective live curve. I found no public, named straight-line convective-wind event with both a utility BESS damage outcome and a comparable site gust, and no observed repair-cost ratio. The available material identifies plausible failure paths and widely different product/site wind ratings, but cannot fit a damage-ratio response. This review is provisional because the occurrence register's NOAA, NITE, insurer and operator searches have not been completed. The catalogue and register accurately say no curve exists; the register's five value buckets remain `not_searched` as of this review.

## 2. Sources found vs sources used

No source is used by a convective-wind BESS curve because there is no curve. The existing catalogue cites only the BESS plan and the adjacent hurricane-wind cell to explain the gap. The source list below is for scoping a first curve, not an implied calibration set. The accompanying workbook records each source, quantity, wind metric, sample, scope and verification status.

| Source | What it contributes | Limit |
|---|---|---|
| [EPRI Climate READi inventory, item 81](https://apps.epri.com/climate-vulnerabilities-adaptations/en/vulnerabilities.html) | Flying debris can affect BESS structural steel, mounting and foundations | Qualitative vulnerability inventory; item 82 is wind-spread grassfire, a different pathway |
| [Aviva BESS ongoing-care guidance](https://static.aviva.io/content/dam/document-library/risk-solutions/grid_scale_battery_energy_storage_systems_ongoing_care_lps.pdf) | Damaged footings, vents, hatches and unsecured site items raise wind damage risk; identifies inspection surfaces | Insurer guidance, no event or fragility point |
| [J.S. Held severe-convective-storm article](https://www.jsheld.com/insights/articles/severe-convective-storms-risk-field-reality-and-the-path-to-resilience) | Staged BESS components during construction may blow over; inspection/shutdown can follow physical damage | Practitioner mechanism statement; no named claim, wind speed, count or repair cost. Construction is a distinct selector |
| [AGL Broken Hill fire-safety appendix, Fluence Gen 6 Cube specification](https://www.agl.com.au/content/dam/digital/agl/documents/about-agl/how-we-source-energy/broken-hill-battery-energy-storage-system/230713-fss-report-broken-hill-bess-agl-rev-05b.pdf) | Enclosure wind specification approximately 112 mph (180 km/h), maximum 149 mph (240 km/h) with optional wind kit | Product rating, not onset of damage; gust/mean, height and duration are not stated in the reproduced table |
| [Cross Trails BESS Texas PUC filing, p.17](https://interchange.puc.texas.gov/Documents/53385_3719_1522614.PDF) | Site 300-year MRI wind 100 mph; B-Vault structurally analysed for 180 mph; mechanical and civil anchoring designed for 150 kN lateral force at enclosure top edge, described as 180 mph equivalent | Design assertions for one product/site, not measured survival or a damage threshold; basis of the 180 mph speed is not stated |
| [Verisk U.S. severe-thunderstorm model 2025 release](https://docs.risksolutions.verisk.com/releaseReadiness/releaseNotes_13-0/ts-tsre_all/releaseReadiness_13-0_m_us-st.html) | Construction code 514 is BESS for ground-mounted solar; more than 70 solar-exposure damage functions collectively cover hail, straight-line wind and tornado | Proprietary functions; no BESS-specific curve values or validation shown. Co-located solar scope is narrower than standalone BESS |
| [EIB/JASPERS 2024 guidance, BESS tables](https://jaspers.eib.org/LibraryNP/JASPERS%20Working%20Papers/2024/JASPERS_climate_resilience_sectoral_guidance_Nov2024.pdf) | Structural/support damage, impact damage, ingress and electrical surge are separate paths | Mixed storm/hurricane/tornado scenario; qualitative sensitivity, not measured loss |
| [California DSA IR N-3](https://www.dgs.ca.gov/-/media/Divisions/DSA/Publications/interpretations_of_regs/IR-N-3.pdf) | BESS structural documents should include wind coefficients, openings, external component attachments and anchorage | Design/submittal requirements; not evidence that a particular BESS survived a given wind |
| [ACP 2024 extreme-weather fact sheet](https://cleanpower.org/wp-content/uploads/gateway/2024/08/ExtremeWeather_FactSheet_240909.pdf) | Outdoor enclosures protect against wind; post-storm checks assess structural/electrical condition | Industry guidance, no empirical response |

**Related, not transferable:** The finished convective-wind × solar review found tracker/fastener failures below design gust. Those are mechanisms for exposed PV hardware, not BESS outcome data. The hurricane-wind × BESS review includes equipment and rain-ingress context but no same-axis convective DR point. [PNNL-33587 Figure 28](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-33587.pdf) shows an earlier model's battery-storage-plant *hurricane failure probability* as a chart. It is neither a physical repair-cost DR nor a convective-wind observation.

## 3. Label and boundary checks

No anchor label can be wrong yet because there are no anchors. For any first package, three likely mistakes need explicit prevention:

1. Preserve **wind metric and basis**. The Fluence specification and Cross Trails 180 mph analysis do not state a common gust duration/height in the inspected excerpts. The 100 mph site MRI is a design hazard, not an observed wind or damage threshold.
2. Keep **straight-line wind, tornado, hurricane, wind-driven rain, debris, lightning and flooding** separately identified. EPRI's grassfire item 82 is not direct wind damage, and BESS downtime from grid failure is not physical BESS loss.
3. Distinguish **operating installed equipment from staged construction components**. J.S. Held's blow-over statement concerns the latter. Verisk code 514 describes BESS at ground-mounted solar, not all standalone systems.

## 4. Fit check

**Not applicable.** There is no convective-wind BESS artifact, curve parameters, or fit table to recompute. The 112/149/180 mph values are rated/design conditions, not measured damage observations; fitting a curve through them would invent a damage outcome. No refit is possible now.

## 5. Field check

The [NSW parliamentary inquiry](https://files.parliament.nsw.gov.au/fileapi/ParlFiles/GetArtifact/Report%20-%20The%20electricity%20outages%20affecting%20Far%20West%20NSW%20in%20October%202024%20%28June%202025%29.pdf?serverRelativeUrl=%2Fladocs%2Finquiries%2F3084%2FReport+-+The+electricity+outages+affecting+Far+West+NSW+in+October+2024+%28June+2025%29.pdf) records a severe thunderstorm on 16 October 2024 that collapsed seven transmission towers. The nearby 50 MW/50 MWh Broken Hill BESS was held offline under grid/islanding rules; the operator said it was ready to operate in islanded mode by 19 October, and it came online on 26 October after approval. This supports *no documented physical BESS damage in that account*, not a zero-DR observation: the local gust at the BESS, exact exposure and inspection outcome are unreported. [Transgrid's 27 October notice](https://www.transgrid.com.au/media-publications/news-articles/further-emergency-towers-lifted-into-place-as-grid-scale-battery-charges-up/) confirms charging. The adjacent Florida Bay/Irma and Grenada/Beryl battery accounts concern tropical cyclones and do not calibrate this cell.

## 6. Findings sorted

**(a) Quick documentation fixes.** Add this search's source inventory and explicit `no curve / no fit` result to the occurrence search log, with exact search surfaces and dates. Keep the register buckets `not_searched` until their required NOAA/NITE/news/insurer passes are actually logged. State the installed-vs-staged, standalone-vs-co-located and wind-vs-rain/debris boundaries in the eventual cell README. Record the Fluence and Cross Trails ratings as design context with undefined gust basis, not as loss anchors. This review is report-only and changes no repo files.

**(b) Refits possible now.** None: there is no curve and no site gust paired with physical repair-cost observations. The first curve could only be a clearly labelled judgemental screen unless matching claims or tests are obtained. Verisk's proprietary functions may offer a comparison if access is licensed and their BESS applicability is confirmed; they are not public calibration data.

**(c) Questions needing data.** Ask BESS operators/OEMs for post-storm inspection and repair invoices paired with site gust, gust duration/height, product and anchorage (especially enclosure skin/doors/vents/HVAC, separate PCS, transformers, civil works). Ask insurers/claims engineers for named straight-line wind claims, including construction-stage claims split out. Ask Verisk for code-514 straight-line-wind function scope, input axis and validation basis. Ask DP or SJ for this pair's share of THE TEAM's modelled loss to prioritize first-curve work.

## 7. Pages and data still to check

- NOAA Storm Events narrative/data search for installed BESS at named severe-thunderstorm/derecho sites; NITE Japan accident CSV; insurer/broker claim records; OEM/operator notices. Search snippets do not satisfy the occurrence register's `none_after_search` rule.
- EPRI Climate READi inventory item 81's underlying citations and the fragility inventory's full BESS entries; the web renderer exposed search-index text but no directly readable page table.
- Fluence Gen 6 Cube wind-rating test method and optional Wind Kit scope; Cross Trails calculations and as-built anchorage; post-storm outcomes for either site.
- PNNL-33587 Fig. 28 original Bennett assumptions and chart values, only if considering a separately labelled hurricane proxy. The figure must not be relabelled a convective repair-cost curve.
- Florida Bay 2017 and Grenada 2024 battery-survival accounts: researchers found links, but the coordinator could not re-open their files; they do not drive this verdict.

## 8. Verification boundary

**Coordinator re-opened and checked:** the repo catalogue, occurrence JSON/search stub, adjacent BESS review; EPRI search-index item 81/82; Aviva, J.S. Held, AGL/Fluence, Cross Trails, Verisk, EIB/JASPERS, California DSA and ACP primary pages; the NSW parliamentary report and Transgrid notice. The coordinator confirmed that no artifact exists and therefore no numerical fit can be computed. **Researchers' independent interim leads:** EPRI, Verisk, Cross Trails, Fluence, Broken Hill, PNNL and the two cyclone accounts. Their turns ended before final source tables; the coordinator independently checked every number used above. **No claim of exhaustive field absence:** NOAA/NITE/operator/insurer searches remain open.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `none (gap; catalogue/convective_wind_bess.json)`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

No curve exists for this cell, so there are no parts to grade. All BESS parts are ⬜ for this hazard in `PART_MATRIX.md`.

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| No curve, no artifact, no value binding | Nothing to grade; vendor wind ratings are design claims, not loss data | all BESS parts ⬜ |

**Cell confidence:** stays yellow (gap cell; no part curves).

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
