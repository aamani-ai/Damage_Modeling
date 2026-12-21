# tropical_cyclone_wind × solar: evidence-completeness review

**Cell in repo:** `docs/cells/tropical_cyclone_wind_solar` (catalogue hazard "Hurricane wind")

**Live curve reviewed:** model v2.1 docs r2, released.
- Artifact: `current/tropical_cyclone_wind_solar__model_v2_1__docs_r2__curve_artifact.json` (SHA `2fbc34…cd2113e`).
- Evaluator: `scripts/reference_helpers/tropical_cyclone_wind_solar_v2_1_curve_eval.py`.

**Run:** track wind, 30 Nov 2026. Coordinator, plus Researcher A (full review, one rework round) and Researcher B (blind search).

**Data file:** `tropical_cyclone_wind_x_solar_review.xlsx` (Fit, Data, Sources_A, Sources_B, Label_mismatches, Coordinator_checks, Pages_to_check).

**Naming:** the repo names the satellite-route curve after a dataset author. This report calls it the **NREL satellite dataset route**.

---

## 1. Verdict: red (the best-documented cell so far, but the field fit fails)

This cell is the most carefully governed of the three reviewed in this track:
- Sources are pinned by hash. The NREL dataset files match the repo's hashes.
- The satellite-route knots reproduce exactly from the public data (A's re-fit).
- Limits are written down, and every value row has a named profile.

The problem is fit, not paperwork.

**1. The fixed-tilt array curve and the full-plant curve sit below most Caribbean hurricane outcomes.** Often they sit below even the lower-resistance scenario:

| Site | Wind vs design | Observed | Model (module DR) |
|---|---|---|---|
| St Croix ground array | 104 vs 145 mph | total loss | 0.5% central, 2.4% lower-resistance |
| Estate Donoe | ~150 mph | ~50% of panels | 6% / 17% |
| Humacao Phase 2 | ~140 mph | ~75% | 10% / 27% on the 145 mph basis; 1% / 4% on 183 mph |
| Oriana | ~90 mph | ~10% | ≤0.4% |
| Konohana, Jebi (measured 10-min wind) | — | 37% | <0.3% |
| Mayreau, Union, Carriacou (Beryl) | Cat 4–5 | 60–69% | 7–17% central |

The curve does match the well-built plants: Estate Spanish Town (0.6%), Guam ground mounts (0.18–0.34%) and FPL after Ian (<0.04%). **So losses split by build quality, and the curve covers only the well-built half.**

**2. "Design wind" has no fixed meaning.** The inputs never say which ASCE 7 edition, risk category or load level the design speed refers to. That swings output by up to about 4×. At the Princeton 2023 ground-mount median (90 m/s), plant DR is 0.77 against a 145 mph design and 0.28 against its 183 mph strength-level equivalent. FEMA's Puerto Rico report states exactly this 145 ↔ 183 mph equivalence.

**3. The satellite module route rests on weak wind data** and is withheld exactly where utility ground damage happens (above 39 m/s).

**4. About half of central plant loss comes from site-facility units with no wind evidence.** The release rests on an outcome experiment ("Everglades M0→M4") that is not recorded in the repo.

## 2. Sources found vs sources used (gap list)

The cell registers about 40 sources with tiers, permitted uses and forbidden uses. Several outcome sources are registered but only as "audit_only" or with forbidden inferences, and so never test the curve. The researchers logged 25 sources (A, after rework) and 55 (B).

Unused or under-used sources (grep-confirmed):

| Source | What it gives | Status in cell | Why it matters |
|---|---|---|---|
| FEMA 2018 MAT USVI §7.1 [coordinator verified] | Spanish Town 0.6% at ~120 mph; Donoe ~50% at ~150 mph; courthouse array "almost the entire" at ~115 mph (same plant as GSA St Croix) | Registered (TCWS-S032); Donoe value not used | Two well-described plants either side of the curve |
| FEMA 2018 MAT Puerto Rico Ch. 6 [A verified] | Humacao Phase 1 ~25% and Phase 2 ~75% at ~140 mph; Oriana ~10% at ~90 mph; island design 145 mph = 183 mph strength level | Not in cell | Contradicts on both design bases; confirms the design-basis ambiguity |
| RMI Solar Under Storm III 2025 [coordinator verified] | Mayreau (built to 180 mph) 31% undamaged; Carriacou 35%; Union 40%; frame low-cycle fatigue; advises against trackers in Cat 3+ zones | Not in cell | Failure below design from fatigue, a mode the static-pressure axis cannot see. Small sites (100 kW class) |
| METI Japan 2018, Typhoon Jebi [A verified] | 23 incidents (20 wind, 3 surge); damaged parts: panels 21, power conditioners 5; Konohana 9.99 MW ground plant 37% broken glass (with gravel debris) | Not in cell | Measured wind; contradicts at low ratio. Sumiyoshi is rooftop (B mislabelled it) |
| kWh Analytics Resilient Power Report 2025 Fig. 1 [A read the image] | Re-plot of the NREL 48-site manual set; trend 0.26% at 100 km/h, 1.7% at 140 km/h | Not in cell | Agrees with the satellite route (it is the same data, so not independent) |
| kWh Analytics Solar Risk Assessment 2026 [A, press only] | Hurricane cyclic loading under-represented about 8× | Not in cell | Supports the fatigue finding |
| Princeton 2023 Natural Hazards Review [A, B] | Rooftop curve; Category 4 gives q = 0.4 | Not in cell (the RESS companion is registered) | Context |
| Fleet checks: Maria Puerto Rico (147.7 MW, 4.0 MW destroyed), Typhoon Danas 2025 Taiwan (0.24% of 14.6 GW) [A] | Fleet damage share | Not in cell | Maria fleet loss ≥ ~14% (with Humacao Phase 2) vs curve 0–11%. Danas is consistent but cannot test |

**Search gap:** the cell's search logs cover labs, standards, journals and government reports, but not insurers (kWh Analytics, GCube), RMI, FEMA Puerto Rico or Japanese government cases. This is the same gap as the convective_wind × solar cell.

## 3. Label errors

19 items are in the Label_mismatches sheet. The main ones:

1. **The release's outcome test is not in the repo (LM90).** The release decision (line 11) says the owner accepted v2.1 after the "Everglades observed-asset experiment" passed 18 checks. Nothing about that experiment is in the repo. The validation report tests coverage, ordering, monotonicity, hashes and parity only. [coordinator confirmed]
2. **The satellite route is tagged T1 "claims or field calibrated" (LM03).** But the register itself leaves the gust product's provider, height and averaging unresolved. A agrees with the register: it is a Visual Crossing station-based event maximum. Hazard feeds give a 3-s gust at 10 m. Feeding one into a curve fitted on the other is not prevented.
3. **The register forbids its own source's finding (LM07).** Claim TCWS-C017 forbids reading the St Croix 104 vs 145 mph case as failure below design. The source's own text says the array failed at "far less than the ASCE design wind speeds". [coordinator verified in an earlier cell]
4. **Mawar report cited wrongly (LM01, LM14).** The repo cites it as `NLR/TP-7A40-89629`; the actual report is `NREL/TP-5R00-89629`, Nov 2024. The 544 vs 755 module-count conflict inside the report is correctly flagged.
5. **Stale status labels (LM04–LM06).**
   - The artifact's parameter tier table still says "scenario loss: withheld".
   - The workbook README sheet and basics/MODEL_REFERENCE say "docs r1" and "not canonical".
6. **Dataset endpoint description (LM09).** The register says "percent visibly damaged module area". A finds the endpoint is mostly missing ("blown away") modules.
7. **Scope overlap with the neighbour cell (LM08).** The convective_wind × solar README says it covers "straight-line / hurricane / derecho-style" loading. A separate `substation_hurricane_screening_v1` binding could also price the plant substation twice. The repo has no rule stopping either.
8. **Humacao has four damage values (LM18).**
   - FEMA: 25% / 75% by phase.
   - NREL dataset: 41% (station gust 48.2 m/s).
   - Princeton supplement: 60% (repo summary).
   - ASU 2021: Phase 2 "destroyed", Phase 1 "largely untouched".
   - The kWh report says the most-damaged site was still under construction.

   It should not anchor anything until phase and status are resolved.
9. **The "GSU/substation" value row also holds the distributed MV transformers**, not only the main GSU (A, rework).

## 4. Contradictions from the fit check

The Fit sheet has 85 rows. Curve values come from the repo evaluator. The coordinator checked A's wrapper against the repo's published full-plant table (123/123 fixed-tilt rows match) and recomputed four module-DR rows. Points with sustained winds use a gust factor of 1.23. Designs are assumed where the source gives none.

| Point | Ratio (event/design pressure) | Observed | Model, central / lower-resistance | Verdict |
|---|---|---|---|---|
| St Croix ground (GSA) | 0.51 (0.32 vs 183 mph) | Total loss | Module 0.5% / 2.4% | Contradicts |
| FEMA courthouse (same plant) | 0.63 | ~95% | 1.7% / 6% | Contradicts (not independent) |
| Estate Donoe | 0.83 (165 mph design assumed) | ~50% | 6% / 17% | Contradicts |
| Humacao Phase 2 | 0.93 / 0.59 | ~75% | 10% / 27%; 1% / 4% | Contradicts on both bases (site status unclear) |
| Humacao Phase 1 | 0.93 / 0.59 | ~25% | 10% / 27%; 1% / 4% | In band only on the 145 mph basis |
| Oriana | 0.39 / 0.24 | ~10% | ≤0.4% | Contradicts |
| Konohana (Jebi) | 0.36 (10-min, measured) | 37% (debris included) | <0.3% | Contradicts. Only if event = design does it fall in band |
| Mayreau, Union, Carriacou | 0.84–1.11 (category-based) | 60–69% | 7–20% / 19–46% | Contradicts (small sites; winds from category) |
| Estate Spanish Town | 0.53 | 0.6% | 0.6% / 2.7% | Consistent |
| Guam ground mounts | ~0.6–0.85 vs 195 mph design | 0.18–0.34% | Low | Consistent |
| FPL Ian fleet | ≤0.39 (assumed) | <0.04% | 0.05% | Consistent |
| Satellite blocks (34 rows) | 17–39 m/s station gust | Block means | Knots reproduce exactly | Internally consistent; the wind basis is the issue |

**Reading the misses.**
- Every failing site is a single plant, and the winds are estimates (FEMA Exposure C at 33 ft, or a category).
- The failures span three events and four islands.
- They cluster at weak details: one-bolt clips, flexible purlins, thin frames that fatigue, unbraced rows.
- The well-built plants fit.

That pattern says the curve represents good construction and misses the vulnerable share. In the solar cell this showed up as a hard zero; here it shows up as a centre set too high.

## 5. Field check

- **Satellite route.**
  - 59% of the 34 fitted rows are Florence 2018, a major flood storm, and no flood screen is applied. Only 4 rows are Maria.
  - The top block (1.8% at 39 m/s) drops about 5.4× if Maria is left out.
  - Station gusts at Maria sites span only 34–50.6 m/s; the Princeton paper reconstructs failures at ≥83 m/s for the same storms.
  - The ~1,500-site fleet figure in the NREL paper is 1,510 rooftop plus 6 utility ground sites. It says almost nothing about utility plants.
  - Above 39.1 m/s the route withholds output. Utility ground rows there range from 0 to 82%.
  - *Correction:* the convective_wind × solar review called kWh Fig. 1 "~1,500 sites". It is the 48-site manual set. That report has been corrected.
- **Site facilities.** Foundation, power/collection, GSU, SCADA and civil supply 48–56% of central plant loss at ratios 0.5–1.0. Field evidence points the other way:
  - In Jebi, power conditioners were damaged in 5 of 23 incidents, against panels in 21.
  - Guam inverters had little wind damage.
  - Most reported civil and electrical damage is erosion or water, which this wind-only cell excludes.
  - At ratio 1.0 the model gives power-equipment damage nearly as often as module damage (0.62 vs 0.71 state probability).
- **Value profile.** It matches the NREL Q1 2024 benchmark well (modules 26% vs 30%; structure + foundation 12.6% vs 12.5%; electrical 17.2% vs 16.6%). The replacement-support row (21.6% of physical value) does not change DR, but it scales dollars by 1.275 and so amplifies any over-stated site-facility damage.
- **Trackers.** No measured-gust field data for trackers under hurricanes was found. There is only a vendor-sponsored "no damage" claim (Irma) and RMI's advice against trackers in Cat 3+ zones. The tracker curves cannot be field-checked yet.
- **Neighbour cell.** strong_wind_solar (convective) also claims hurricane scope (see LM08). Running both cells would double count.

## 6. Findings sorted

**(a) Quick documentation fixes**

1. Make the design-wind input explicit: ASCE 7 edition, risk category and load level (allowable vs strength). Reject calls that leave it out.
2. Retag the satellite route from T1 to T3. State that its wind is a station-based event maximum, and block hazard 3-s 10 m gusts from feeding it without a stated bridge.
3. Remove the forbidden-inference wording on St Croix (TCWS-C017), or match it to the source's own words.
4. Fix the Mawar citation; the stale "withheld", "docs r1" and "not canonical" labels; and the endpoint description of the dataset.
5. Record the Everglades experiment, or link to its record, in the release decision.
6. Remove "hurricane" from strong_wind_solar's scope, or add a rule that only one of the two cells prices TC wind.
7. Rename or split the GSU value row so it no longer holds the distributed MV transformers.

**(b) Refits possible now (described only, not done)**

1. **Add a "vulnerable construction" scenario or mixture** using the FEMA, RMI and METI plant outcomes. For example, a share of plants with a lower array median at ratio ≈ 0.5–0.9. Keep the present curve as the "well-built" branch, matched to Spanish Town, Guam and FPL.
2. **Pin the design-wind basis to one convention** and restate the anchors on it. That removes the up-to-4× ambiguity before any other refit.
3. **Screen Florence flood sites out of the satellite fit**, or flag them, and report the curve with and without Maria.
4. **Lower the site-facility state probabilities** relative to modules, using Jebi incident counts and Guam as bounds, or withhold them as T4 placeholders outside the default plant DR.
5. **Add frame fatigue (duration or cycle count) as a conditioner**, following RMI and kWh SRA 2026.

**(c) Questions needing more research or data**

1. What was the Everglades experiment, and what observed data did it use? Ask the cell owner.
2. Humacao: which phase had which damage, and was it complete in 2017? Ask the NREL dataset team or the plant owner.
3. Site-level wind fields at reconstruction quality (e.g. ARA or HWind) for the FEMA and RMI plants, so the failures can be placed on a reliable axis. Ask FEMA, ARA, or the Princeton group behind the 2023 fragility paper.
4. Tracker outcomes under hurricane wind with measured gusts. Ask tracker vendors, kWh Analytics, or the 2026 Guam adjacent-array case in the kWh report.
5. Share of THE TEAM's modelled loss from this pair, to set refit priority. Ask DP or SJ.

## 7. Pages still to check

All are in the Pages_to_check sheet. The main ones:
- The Everglades experiment record (not in repo).
- Princeton 2023 supplement per-site table (blocked; the matched values used come from the repo's own audit file).
- web.archive.org (each load needs JL's approval): kWh Analytics Solar Risk Assessment 2023–2025.
- Full kWh SRA 2026 article (press release only).
- NWS Mawar wind assessment details.
- FEMA wind-map figures (Fig. 1-8, Puerto Rico Ch. 2).
- METI typhoon incident detail pages beyond the summary.

## 8. What the coordinator verified vs what was taken from researchers

**Verified by the coordinator:**
- **Sources re-opened in the browser:**
  - FEMA 2018 MAT USVI §7.1.2–7.1.3: Spanish Town and Donoe values and wind basis.
  - RMI Solar Under Storm III Appendix B: Mayreau built to 180 mph, 31% undamaged; Carriacou 35%; Union 40%.
  - DOE/FEMP–GSA 2023 St Croix (earlier in this track).
- **Repo files read:**
  - Validation report and release decision. The Everglades experiment is not in the repo.
  - Satellite fit statistics and event sensitivity.
  - Source register entries for the dataset.
- **Recomputation:**
  - A's evaluator wrapper against the repo full-plant table: 123/123 match.
  - Four module-DR fit rows.
- **Grep:** confirmed the unused sources.

**Taken from Researcher A:**
- FEMA Puerto Rico Ch. 6 values.
- METI Jebi values, including the rooftop status of Sumiyoshi.
- kWh Fig. 1 chart reading (measured from chart, estimated).
- The PAVA re-fit reproducing the 8 knots, and the dataset hash match.
- Florence and Maria composition details and the station gust ranges.
- Fleet figures (Maria, Danas).
- Value-profile comparison.
- Guam and FPL values.

**Not checked against a primary source:**
- The Princeton per-site values (repo audit file only).
- The Danas 41.1 m/s gust (B only).

**Needs a human look:**
1. Humacao phase and construction status.
2. The design speeds assumed for Donoe (165 mph) and the RMI sites (180 mph stated only for Mayreau).
3. Whether the Everglades experiment tested against observed damage.

---

**Reuse for later cells in this track.**
- **tropical_cyclone_wind × wind:** the design-basis (edition, risk category, load level) and gust-basis findings apply. Hurricane turbine sources come from the wind_tornado × wind review: Usagi, Maemi, Saomai, the WES 2026 review table, the Carnegie Mellon fragility, PNNL-33587.
- **tropical_cyclone_wind × BESS:** the site-facility findings apply (equipment damage rarer than module damage; much of it water).

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/tropical_cyclone_wind_solar/current/tropical_cyclone_wind_solar__model_v2_1__docs_r2__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| PV module field, fixed tilt | `TCWS2_FIXED_MODULE_SYNTHETIC_T4_ORDERED_STATES` | 🔴 | 0.332 vs 0.332 | 🟢 | 🔴 | Below most Caribbean/Jebi outcomes, often below the lower-resistance scenario: St Croix total loss vs 0.5%, Donoe ~50% vs 6%, Oriana ~10% vs ≤0.4%, Konohana 37% vs <0.3%, Beryl sites 60–69% vs 7–17% (§1, §4). Fits only well-built plants. Value: Matches (VALUE_CROSSWALK row 1). |
| PV module field, tracker | `TCWS2_TRACKER_MODULE_SYNTHETIC_T4_ORDERED_STATES` | 🟡 | 0.332 vs 0.332 | 🟢 | 🟡 | Untested: no measured-gust tracker outcome under hurricanes (§5 Trackers). Value: Same module row, alternative architecture (not added to the fixed-tilt row). |
| PV module hardware, satellite-data route | `TCWS_PERRY_GROUND_FIXED_VISIBLE_REPLACEMENT_PROXY_V1` | 🟡 | module row (material only) vs 0.332 | 🟡 | 🟡 | Knots reproduce from the public data, but the axis is a station-based event maximum, 59% of rows are Florence, output withheld above 39 m/s; tagged T1, should be T3 (§1, §5, LM03). Value: Cost tier T4 for a material-only endpoint; mostly missing modules, not damaged area (LM09). |
| Mounting structure, fixed tilt | `TCWS2_FIXED_STRUCTURE_SYNTHETIC_T4_ORDERED_STATES` | 🔴 | 0.1253 vs 0.1253 (tracker/racking hardware) | 🟢 | 🔴 | Array-level misses (St Croix courthouse "almost the entire" array; Humacao Ph2 ~75%) cluster at structural details: one-bolt clips, flexible purlins, unbraced rows (§4 "Reading the misses"). Report did not split module vs structure DR. Value: Matches. |
| Mounting structure, tracker SBOS | `TCWS2_TRACKER_SBOS_SYNTHETIC_T4_ORDERED_STATES` | 🟡 | 0.1253 vs 0.1253 | 🟢 | 🟡 | Untested (§5 Trackers). Value: Matches. |
| Foundations | `TCWS21_FOUNDATION_SCREENING_T4_ORDERED_STATES` | 🟡 | 0.0355 vs 0.0355 | 🟢 | 🟡 | T4; no wind evidence; reported foundation/civil damage is mostly erosion or water, outside this wind-only cell (§5 Site facilities). Value: Matches. |
| Power conversion and collection | `TCWS21_POWER_COLLECTION_SCREENING_T4_ORDERED_STATES` | 🔴 | 0.1332 vs 0.1332 (inverter + combiner + cable + grounding) | 🟢 | 🔴 | Ranking contradicted: at ratio 1.0 the model gives power equipment 0.62 vs modules 0.71 state probability, while Jebi had power conditioners in 5 of 23 incidents vs panels in 21 and Guam inverters had little wind damage (§5). Value: Matches; distributed MV transformers sit in the GSU row instead (LM #9). |
| GSU and substation | `TCWS21_GSU_SUBSTATION_SCREENING_T4_ORDERED_STATES` | 🟡 | 0.1213 vs 0.1213 | 🟡 | 🟡 | T4; no wind evidence for this unit (§5). Value: Matches the list, but the row also holds the distributed MV transformers, not only the main GSU (§3 item 9). |
| SCADA and communications | `TCWS21_SCADA_SCREENING_T4_ORDERED_STATES` | 🟡 | 0.0015 vs 0.0015 | 🟢 | 🟡 | Untested; T4. Value: Matches. |
| Civil infrastructure | `TCWS21_CIVIL_SCREENING_T4_ORDERED_STATES` | 🟡 | 0.0356 vs 0.0356 | 🟢 | 🟡 | T4; field civil damage is mostly water/erosion (out of scope) (§5). Value: Matches. |
| Replacement support (no own curve) | `value-weighted DR of the other parts` | 🟡 | 0.2160 vs 0.2160 (field labour 0.0942 + site management/rental/inspection 0.1217) | 🟢 | 🟡 | Derived, not fitted; scales dollars by 1.275 and so amplifies any over-stated site-facility damage (§5 Value profile). Value: Matches. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Design-wind basis undefined (ASCE edition, risk category, ASD vs strength) | Up to ~4× swing in plant DR (0.77 vs 0.28 at 90 m/s) (§1.2) | all parts except the satellite route |
| Sustained-to-gust conversion 1.23 and assumed design speeds in the fit (§4) | Fit-point placement | fixed-tilt module, fixed structure |
| Site-facility units use the site demand ratio and carry 48–56% of central plant loss (§5) | Plant DR dominated by untested units | foundations, power conversion, GSU, SCADA, civil, support |
| Unweighted lower/central/upper resistance scenarios | Not probabilities | all ordered-state parts |
| Wind-only scope: rain ingress, debris, frame fatigue and erosion excluded (§5, §6b5) | Missing observed mechanisms | all parts |
| Overlap with strong_wind_solar scope and with the substation hurricane binding (LM08) | Possible double count | all parts; GSU |
| Release rests on the Everglades experiment, not in the repo (LM90) | Release evidence unverifiable | all parts |
| Dashboard shows modules 0.664 (adds fixed-tilt and tracker module records) and repeats power conversion and collection under two rows | Dashboard display issue; the cell's VALUE_CROSSWALK uses 0.332 | display only |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened. The value findings for this cell were first checked by JL on 30 Nov; I re-read the same files and confirm them, with the corrections noted in the table.


---

## Charts and archives pass, 2026-11-30

**Scope.** This pass covers two things only:
- numbers that exist only in chart or table images;
- older copies of pages that are replaced each year or updated in place.

It adds no new field-event searches and no new outside checks. All values are in the Data sheet under the "Charts and archives pass" marker (rows TA01–TA11). Saved images are in `evidence/charts_archives_2026-11-30/tropical_cyclone_wind_x_solar/`. The coordinator read everything in the built-in browser unless a row says otherwise.

**Result in one line:** the Princeton per-site table and its gust chart are now read. They show that the fit verdict depends on which wind estimate is used.
- On FEMA/ARA winds, the failed plants sit far above the curve.
- On the Princeton winds (1.3–1.7× higher at the same plants), the failed plants fall in band, but two undamaged plants at the highest winds would be predicted heavily damaged.

So no wind basis rescues the curve. This supports the first review's reading that build quality, not wind, separates the outcomes. Confidence stays **red**.

### What was opened

| Item | Opened | How |
|---|---|---|
| Princeton 2023 supplement (docx) | Supplementary Table 2 and Supplementary Fig. 1 | The docx is blocked to fetch tools, so I rendered it in the Office online viewer and zoomed |
| Princeton 2023 paper (accepted manuscript) | Fig. 4b (ground sites, 3-s gust) and §2.1 text | Rendered the PDF at 250% and measured the dots |
| FEMA P-2020 Puerto Rico MAT | Fig. 1-7, Maria preliminary gust map (PDF p.43) | Read the contours |
| FEMA P-2021 USVI MAT | Fig. 1-8 (Irma) and Fig. 1-9 (Maria) gust maps (PDF p.41) | Read the contours and caption |
| kWh SRA 2022, 2023, 2024, 2025 | Full PDFs. 2023–2025 are on kwhanalytics.com; 2022 is an older copy found on squarespace | Text keyword and caption lists. The 2025 Fig. 1 hurricane bar was re-measured on the saved image |
| kWh SRA 2026 | Press coverage only | The full report sits behind DocSend |
| Sweep: DOE PV cost benchmark page (cited by the register row NREL_Q1_2024_MMP_TRACKER) | Live page; archive snapshots of 16 Mar 2025 and 27 Mar 2026 | Text |

### Values found

**Princeton supplementary Table 2 (14 ground sites, read from the printed table).**
- The 10 rows not in the repo are now recorded, with size, coordinates and damage (TA01).
- The four values the repo used in its cross-method audit match (13 / 60 / 90 / 13%). So does the one row at exactly 50% (claim TCWS-C118).
- The table has **no wind column**, so it gives no fit points on its own.
- By coordinates (my inference; names are not printed), four rows are the FEMA plants: Christiansted 0.5 MW, St Croix 5.4 MW, St Thomas 5.0 MW and Humacao 40 MW. Their damage agrees with FEMA:

| Plant (by coordinates) | Princeton table | FEMA |
|---|---|---|
| Christiansted, St Croix | 100% | "almost the entire" array |
| St Croix 5.4 MW (Estate Spanish Town) | 1% | 0.6% |
| St Thomas (Estate Donoe) | 50% | ~50% |
| Humacao 40 MW | 60% | 25% / 75% by phase |

The table also covers the two 29 MW Isabela sites (13% each), which match FEMA's Oriana (~10%). The table likely cites FEMA for the USVI rows (ref [12]), so these are not independent checks.

**Princeton Fig. 4b (3-s gust at each ground site; measured).**
- Calibration: on the printed ticks, 80 and 100 m/s sit within 1 px of where expected. The text figures also check: measured first failure 83.2 vs "83 m/s", and measured mean 91.3 vs "91 m/s". Reading error is about ±1 m/s.
- Failed sites: ≈ 83, 87.5, 88.5, 95.5 and 101.6 m/s.
- Undamaged sites: ≈ 67, 75–77, 79–83, **88 and 101 m/s**. Overlapping grey dots cannot all be separated.
- The two groups overlap over 83–101 m/s.

**FEMA gust maps (preliminary ARA model: 3-s gust, 10 m, flat open terrain).**
- Humacao: ~130–140 mph.
- Isabela: ~90 mph.
- St Thomas (Irma): ~150 mph.
- Christiansted (Maria): ~110–120 mph.

This confirms the basis the first review assumed for the FEMA site values (TA04–TA06). At the same plants, the Princeton gusts are about **1.3–1.7× the ARA gusts**, so pressure is about 1.7–2.9×.

**Princeton §2.1 text** (found on the figure page; not a chart value): Puerto Rico design levels are "63 to 72 m/s and from 57 to 76 m/s for structures with risk categories I and II", and "Ground-mounted solar panels can be designed with a risk category I". This adds a third design basis to the 145 vs 183 mph question (TA07).

**kWh Solar Risk Assessments.**
- 2025 Fig. 1 hurricane bar, re-measured: ≈ 4% of loss dollars and ≈ 9% of loss incidents (calibrated on the printed hail 73%; measured 72.9).
- 2022, 2023 and 2024 have no hurricane numbers and no peril-split chart.
- 2026 (press only): the GameChange/CPP article reports more than 8,000 cycles at up to 1,400 Pa for a Hurricane Ian site, against a standard of 1,000 cycles at 1,000 Pa.

### Label errors

1. The first review's "IEC under-represents hurricane cyclic loading by 8×" is a **cycle-count** ratio (8,000 vs 1,000), not a load ratio. Peak pressure is also 40% higher (TA10).
2. **Replaced page.** Register row NREL_Q1_2024_MMP_TRACKER cites "Figure 1" Q1 2024 values (336 / 140 / 33 / 186 / 229 / 1119, 2023 USD/kWdc) from the DOE cost-benchmark page. That page now shows **2025Q1 PV+ESS in 2024 USD** ("last updated September 2, 2026"), with the breakdown only in a chart image. The 16 Mar 2025 archive copy at the old address is a stored error page. The cell's value basis does not depend on this row; it is a citation fix only (TA11).
3. Nothing else read in this pass contradicts a repo label.

### Possible refits (described only; nothing fitted)

1. **The fit verdict depends on the wind source.** On v2.1 fixed tilt with a 145 mph (64.8 m/s) design:
   - The Princeton failure winds give ratios of 1.64–2.43. That means central plant DR is 0.62 to ≥ 0.80, in band with the 50–100% observed.
   - The undamaged sites at 88 and 101 m/s (ratios 1.84 and 2.43) would also be predicted at ≥ 0.7.
   - On ARA winds the failed plants sit at ratios ≈ 0.5–0.9, where the model gives module DR of 0.5–17% (central to lower-resistance), as the first review found (§4).

   Either way, failed and undamaged plants share the same wind range. This strengthens refit (b)1, a "vulnerable construction" branch or mixture, over any shift of the single curve.
2. **Pin the wind basis before any refit** (strengthens (b)2). The Princeton reconstruction implies a 1-min to 3-s factor of roughly 1.4–1.5 (my estimate; the paper does not state its factor), against the 1.23 used in the first review's fit check. Hazard feeds use ARA-like 3-s, 10 m, open-terrain gusts, so ARA-basis field points are the right ones to fit against.
3. The 14-row table gives a ready-made failure / no-failure sample for a binary check of the array curve's extensive-damage state, once each site has a wind value on the hazard-feed basis.

### Why these were missed before

| Item | Why |
|---|---|
| Princeton table | Blocked docx (robots rule); the repo extracted only 4 rows for its audit |
| Princeton per-site gusts | Chart only (Fig. 4b) |
| FEMA wind basis | Chart only (the map caption carries the basis) |
| Cost-benchmark citation | Page replaced in place |
| kWh "8×" | Pooled wording in press coverage |

### Still not opened, and why

- kWh SRA 2026 full article: DocSend gate (asks for contact details, which I won't enter).
- Perry 2025 Fig. 5: OSTI was unreachable from the fetch tool. Fig. 4a was read in the convective_wind × solar pass.
- DOE cost-benchmark page, Q1 2024 version: the archive copy is an error page. A 2024–2025 snapshot at the /cmei/ address is still to check.
- FM DS 7-106 versions (Jun 2025 vs Apr/Oct 2026): carried over from the convective_wind × solar pass. Here it is a gate, not a curve input.
- Visual Crossing documentation (living page that defines the satellite route's wind): older archive copies not compared. Each archive action needs a separate approval.
- Everglades experiment record (not a public page).

**Confidence:** stays **red**. The new values sharpen the reason (outcomes split by construction quality at equal wind; wind basis undefined) and do not remove it.
