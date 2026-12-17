# Flood × solar: evidence-completeness review

**Verdict — yellow, with a red evidence flag on the module response and the source-page field claim.** The current workbook and JSON artifact agree on eight piecewise curves, but every ordinate is an engineering choice rather than a measured depth–repair-cost point. A primary [IEA PVPS 2022 field report](https://iea-pvps.org/wp-content/uploads/2022/11/IEA-PVPS-Report-T13-25-2022-OandM-Guidelines.pdf) examines four flooded 2–15 MW solar plants. This directly overturns the source page's statement that no flooded utility plant was found. Its observations support serious inverter/combiner failure while showing that protected submerged modules can remain electrically serviceable. No source found supplies a plant or component depth paired with direct repair cost on this cell's value denominator, so there is no defensible numerical refit today.

## Current curves and the fit boundary

| Record | Local depth response | Evidence status |
|---|---|---|
| `FS_INV`, `FS_COMB`, `FS_SCADA` | Inverter 5/25/75/95/100% at .02/.05/.15/.30/.60 m; combiner and SCADA reach 100% by .30 m | Shape follows electrical water-damage guidance; all percentages chosen by THE TEAM. |
| `FS_SWG` | 10/40/85/100% at .02/.05/.15/.30 m | Generic NEMA disposition guidance does not supply this repair-cost slope. Whole assembly may be reconditioned after component checks. |
| `FS_XFMR` | 3/10/25/45/65/80/95/100% at .02/.05/.15/.30/.60/1/1.5/2 m | Liquid-filled versus dry-type and oil condition matter; no observed ordinate. |
| `FS_CABLE` | 2–65% over .02–2 m | Cable and termination pathways are grouped; no cost fit. |
| `FS_PVMOD` | 60/85/100% at .30/.60/1 m **above module lower edge** | IP rating, pottant, duration, flow and water quality can change disposition; uncalibrated default. |
| `FS_FOUND` | 0/5/15/35/70/100% at .5/1/1.5/2/3/4 m/s | Explicit Tier-4 scour placeholder without site hydraulic/geotech calibration. |

The [CSV](flood_x_solar_review.csv) contains every artifact knot, workbook value link, and the external cross-endpoint checks. I recomputed each selected model value by piecewise interpolation. The IEA and Thailand results measure performance, electrical condition or visible failure, not the model's direct repair-cost ratio. The CSV therefore leaves numerical residuals uncomputed. In the IEA P1 submergence range of roughly .3–1 m, `FS_PVMOD` gives 60–100% *if that range equals water above the model's lower-edge datum*. The IEA result is a material sensitivity challenge, not a 60–100 percentage-point measured error.

## Unused sources and observed outcomes

- [IEA PVPS Task 13 (2022)](https://iea-pvps.org/wp-content/uploads/2022/11/IEA-PVPS-Report-T13-25-2022-OandM-Guidelines.pdf), §5.5, Table 11 and Figures 33–41, studied P1 15 MW, P2 6 MW, P3 2 MW and P4 10 MW. At P1, some IP67/potted-junction-box modules were submerged under about .3–1 m for more than two days. Fourteen submerged and fourteen non-submerged modules were tested; Figure 39 and the authors report no statistically significant STC power difference. Bypass-diode failures were concentrated in one or two strings. The report says every submerged combiner box/inverter at P1/P2 failed catastrophically, without counts, depths or costs. P3 fast water and debris broke arrays and uprooted foundations; P2's low-tilt concrete canal-top structure largely survived flow but accumulated persistent staining and hot spots. P4 had burned combiners and some module edge burns without module submergence. These four cases establish equipment design, energized state, velocity, flow direction and duration as material conditioners; they do not establish DR ordinates.
- [Ketjoy et al. 2022](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0274839) measured a flooded Thai thin-film plant: 220 of 1,974 strings for leakage voltage, 716 of 15,792 modules for dry insulation, and only 14 modules directly for wet insulation. The authors *inferred* wet resistance for the 716 and reported 470/716 (65.64%) below a 40 MΩ criterion; 246/716 passed. Figures 7–11 and linked supporting XLSX carry the distributions. This is a valuable test/disposition lead and a warning against treating an electrical pass/fail fraction as a replacement-cost fraction. The article's “169 ... 35.96%” uses an unclear denominator (169/716 is 23.60%); do not import that percentage without author clarification.
- [First Solar v. Zurich, 2025 judgment](https://www.govinfo.gov/content/pkg/USCOURTS-gamd-5_21-cv-00408/pdf/USCOURTS-gamd-5_21-cv-00408-5.pdf) records $4.917 million labeled damages across five 2019–2020 heavy-rain events at a Georgia construction-stage project. The [2026 appellate opinion](https://media.ca11.uscourts.gov/opinions/pub/files/202510606.pdf) describes damaged arrays, roads, fences, grading and other works. The amount is a mixed court damages figure, **not** a validated component repair bill; the appeal affects the procedural posture. No unit depths or same-unit denominator are given. It is field context and a lead to underlying claims records, not a fit point.
- [IEA PVPS 2025](https://iea-pvps.org/wp-content/uploads/2025/12/IEA-PVPS-T13-33-2025-REPORT-Extreme-Weather-Impacts.pdf) repeats the flooded-plant mechanisms and includes insurer portfolio figures, without a local depth–repair-cost series. [DOE/FEMP's current solar flood guidance](https://www.energy.gov/cmei/femp/preventing-and-mitigating-flood-damage-solar-photovoltaic-systems) says submerged components should be replaced and documents conduit-fed water ingress into inverter/switchgear cabinets. It focuses on smaller onsite systems and gives no measured curve points. Its precautionary replacement advice differs in emphasis from IEA's observed protected modules; preserve both contexts rather than declaring either a universal mean.
- [NEMA CS 70006-2026](https://ieci.org/wp-content/uploads/2026/07/NEMA-CS-70006-2026-Evaluating-Water-Damaged-Electrical-Equipment-GD-1.pdf) is now available in full. §3.3 says whole low/medium-voltage switchgear assemblies may be reconditioned after manufacturer-guided cleaning, drying and testing, while electronic trip units/relays need replacement. §3.4 requires liquid-filled transformer insulating-medium analysis; dry-type categories generally need replacement. It has no quantitative depth or cost points. The source page's earlier advice to simply swap the switchgear and transformer curves is not justified by these category-specific rules alone.

## Labels and value reconciliation

1. `docs/cells/flood_solar/SOURCES_TO_CURVES.md` says no flooded utility solar plant with published loss was found and later says none was found at all. The four IEA field plants and the Georgia court record invalidate the broad absence claim. A narrower statement remains supportable: no verified **depth plus same-unit repair cost and value** series was found.
2. The current derivation dossier § evidence co-curation calls Ketjoy 2022 “empirical module depth-percent context.” The paper does not pair module-local depth with physical repair cost; it reports electrical insulation tests and estimated wet values. Relabel this as post-flood electrical-condition evidence.
3. The page calls GD 1-2019 the “current edition.” The 2026 NEMA guide is current and publicly readable. It presents the NEMA 2016 link as open, but that URL did not resolve in this review. Update the source link and the exact equipment-category reading.
4. The page describes all seven depth curves as “borrowed (T3)” and says published guidance determines their shape. The workbook's `Flood_Base_Curve_Fit` calls them engineering parameterizations and the dossier lists exact percentages as assumptions. Label each numeric response as chosen, with T3 denoting only a guidance-based proxy if the tier standard allows that usage. The foundation numbers remain T4.
5. The page says covered parts are ~66% of its reference plant and calls 48% an older split. The **current v1.0 workbook** `Value_Link` rows 5–12 sum to $53,860,673.11, **61.36% of the $87,779,570.24 physical base and 48.09% of the $112 million installed TIV** shown in `Flood_Dashboard`. State the denominator and reconcile the 66/58/48 narrative against the canonical workbook and Hazard binding. This does not imply the missing installed value is zero-risk.
6. The source page attributes universal replacement of submerged modules to DOE guidance, but IEA's sampled IP67 modules showed no significant power change; keep replacement guidance as a conservative disposition rule rather than empirical evidence that module DR always reaches 100% under immersion. The source page's recommendation to swap switchgear and transformer responses should be framed as a hypothesis needing equipment-specific bills and categories.

## Actionable findings

**Quick documentation fixes:** register the IEA 2022/2025 field studies, Ketjoy 2022, Georgia court case and NEMA 2026; correct the no-field-evidence claim, Ketjoy evidence role, NEMA current-version/link, T3 role labels and covered-value denominator. Explicitly separate depth above grade from depth above each equipment datum and classify source outcomes as failure, electrical performance, safety disposition or physical repair cost.

**Refits possible now:** none to the canonical DRs. A transparent **module sensitivity** for IP67/potted designs and a **flow/debris scenario** for structures could be described using the field cases, with assumptions and no claims-calibrated label. The NEMA component categories can guide a switchgear/transformer review, without numerical swaps inferred from the standard.

**Research/data questions:** ask the IEA field investigators for equipment inventories, unit replacement/repair records, waterline-to-datum measurements and module follow-up; request the Georgia claim's itemized work orders; ask the Thai researchers for per-module replacement decisions and flood-depth mapping; obtain OEM post-immersion disposition criteria and site-specific flow/geotech measurements. Review a solar plant's actual enclosure ratings and conduit routes before interpreting an above-grade depth as non-exposure.

**Pages still to check:** visually inspect IEA Figure 39 and Table 11 in the original PDF image for exact plotted ranges (the text conclusion and sample counts were verified); inspect Ketjoy supporting S1/S2 XLSX and Figure 3 waterline map against sampled module positions; inspect the 2025 IEA insurer charts and denominators; locate the original NEMA 2016 PDF via a stable archive if needed; read the Georgia claim itemization and post-appeal case status; reconcile workbook 48.09% with any later Hazard value binding. No archive-only annual source was identified in this bounded pass.

**Verification record:** The coordinator opened the IEA 2022 report, Ketjoy paper, DOE guidance, NEMA 2026 guide and Georgia court records; checked field sample sizes, endpoints and limitations; read the artifact and workbook; independently recomputed interpolation and value sums. Two researchers searched independently. Chart images, supporting spreadsheets and detailed claim bills remain unverified, and no external electrical failure percentage was treated as an observed physical damage ratio. Repository files were not changed.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/flood_solar/current/flood_solar__model_v1_0__docs_r4__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Inverters | `FS_INV` | 🟡 | 0.0368 vs 0.0368 (central inverter) | 🟢 | 🟡 | Percentages chosen by THE TEAM; IEA 2022 says every submerged inverter/combiner at P1/P2 failed, but gives no depths or costs ("Current curves"; "Unused sources"). Value: Matches the list; list profile checked against NREL Q1 2024 in the tropical_cyclone_wind × solar review. |
| Switchgear | `FS_SWG` | 🟡 | 0.0779 vs part of 0.1213 substation subsystem (switches + breakers + 34.5–115 kV substation rollup) | 🟡 | 🟡 | NEMA CS 70006-2026 §3.3: whole switchgear may be reconditioned, while the curve reaches 100% at 0.30 m; guidance, not numbers (Labels 4, 6). Value: Total with the transformer matches the list, but the switchgear unit carries the whole substation rollup row. |
| Main transformer and controls | `FS_XFMR` | 🟡 | 0.0434 vs 0.0434 (transformer row) | 🟢 | 🟡 | No observed ordinate; liquid-filled vs dry-type matters (NEMA §3.4) ("Current curves"). Value: Matches. |
| Combiner boxes and DC protection | `FS_COMB` | 🟡 | 0.0078 vs 0.0078 | 🟢 | 🟡 | Same as inverters: direction consistent with IEA P1/P2, no depth–cost pair. Value: Matches. |
| SCADA and monitoring | `FS_SCADA` | 🟡 | 0.0015 vs 0.0015 | 🟢 | 🟡 | Untested: no evidence in the report. Value: Matches. |
| AC and DC collection cable | `FS_CABLE` | 🟡 | 0.0790 vs 0.0790 (conductors + 2.4-mile transmission line + shipping) | 🟡 | 🟡 | Cable and termination pathways grouped; axis unit not pinned; no cost fit ("Current curves"). Value: Matches the list, but the row includes the overhead transmission line, which a depth curve for cable does not describe. |
| PV modules | `FS_PVMOD` | 🟡 | 0.3318 vs 0.3318 | 🟢 | 🟡 | Red flag kept as yellow, as in the report: IEA P1 14 submerged vs 14 dry IP67 modules showed no significant STC power difference after 0.3–1 m for >2 days, against 60–100% here; endpoint differs (power vs replacement), so a sensitivity challenge, not a measured error. Value: Matches. |
| Foundations | `FS_FOUND` | 🟡 | 0.0355 vs 0.0355 | 🟢 | 🟡 | T4 scour placeholder on a velocity axis; IEA P3 fast water uprooted foundations (existence only). Value: Matches. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Depth datum: above grade vs above each equipment datum not separated (Actions) | Shifts every curve along x | all eight |
| Covered-value narrative: README ~66%; current workbook 61.36% of physical / 48.09% of installed (Labels 5) | Documentation; not a share error | value colours (label only) |
| Enclosure rating and transformer type are flags only, no variant curves (catalogue) | No protected-equipment option | inverters, switchgear, transformer, combiners |
| NEMA GD 1-2019 cited as current; 2026 edition supersedes (Labels 3) | Source currency | switchgear, transformer, inverters |
| Mounting structure, civil and drainage have no curve (catalogue) | Withheld, not zero | not graded (⬜) |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.


---

## Charts and archives pass, 2026-11-30

Scope: only chart and table images, and older or moved copies of pages. No new field-event searches and no new outside checks. All values are in the data file below the "Charts and archives pass" marker (rows CA01–CA15), with links and the calibration for every measured value. The coordinator read everything in the built-in browser unless marked "fetch summary". PDFs were read as page images through the Google Docs viewer, and the xlsx supplements through the Office online viewer, because the PDF plug-in does not render in a hidden browser pane. No image files were saved: the browser cannot pass image files to the review folder, so each row gives the exact link and page instead. See `evidence/charts_archives_2026-11-30/flood_x_solar/README.md`.

**Result in one line:** nothing found is a same-unit depth and repair-cost point, so there is no anchor. Four findings matter. First, Ketjoy Fig. 3B gives the first approximate module-level depth (about 0.3–0.6 m above the module's lower edge), and at that depth about 66% of sampled modules failed the insulation test, which is close to the curve. Second, IEA Fig. 39 shows submerged modules with no power loss. Third, the original NEMA 2016 table contradicts two workbook labels. Fourth, two cited source links have moved or died. Confidence stays **yellow**.

### What was opened

| Item | Opened | How |
|---|---|---|
| IEA 2022 Figure 39 and Table 11 | PDF pp.107, 113 | Page image; Fig. 39 measured by pixel analysis. Table 11 is a text table |
| Ketjoy 2022 Fig. 3 waterline map; S1 and S2 data | Figure page at full size; both xlsx files | Fig. 3B measured; xlsx cells read |
| IEA 2025 insurer chart (Fig. 37, GCube) and flood section figures | PDF p.57; captions pp.51–54 | Bars and pie slices measured |
| NEMA GD 1-2016 table | NEMA-hosted copy (reached by redirect) and UConn EHS mirror | Printed table read; both identical |
| web.archive.org | CDX listings for the NEMA 2016 PDF and the DOE/FEMP page; DOE/FEMP snapshot of 16 Jun 2024 | Page text |
| Sweep of the curves' cited sources | DOE/FEMP (live and archive), NEMA GD 1-2019 page, NEMA enclosure types, HEC-FIA page, FEMA P-348 page | Browser, or fetch summary where marked |

**Sweep flags.** (i) Updated in place or moved: DOE/FEMP page (moved address, content unchanged), NEMA GD 1-2019 page (now dead), NEMA 2016 PDF (moved), HEC-FIA "latest" page (versioned; v3.3), Hazus flood manual (cited once in SOURCES_TO_CURVES; not opened, covered by the flood × substation item on FEMA Table 7.9). (ii) Key content in a table or image: NEMA 2016 table (text, but the column of each X is lost in text extraction), IEA Fig. 39, Ketjoy Fig. 3, IEA 2025 Fig. 37. NEMA enclosure types, FEMA P-348 and HEC-FIA have no image-only numbers.

### Values found

**Ketjoy 2022 (thin-film plant, Thailand)**

- Fig. 3B (CA01): the drawing shows the module lower edge at 0.80 m and upper edge at 1.785 m above ground. The operator-recorded flood line crosses the modules about 40% of the way up. **Estimated water level: about 1.1–1.4 m above ground, so about 0.3–0.6 m above the module lower edge.** This was measured, because the drawing is not to scale: the 0.80 m and 1.785 m marks imply 107.5 and 134 px per metre. It is one plant-wide level, not a per-module depth.
- Text under Fig. 10 (CA03): 470 of 716 modules (65.64%) failed the 40 MΩ wet-insulation criterion (estimated values), and 246 (34.36%) passed. **The "169 … 35.96%" is 169/470, a share of the failing modules**, not of the 716 (that would be 23.6%). This settles the denominator question in the first report.
- S2 Data (CA02): 14 modules were wet-tested directly. Wet values range from 2 to 60 MΩ, mean 25.6. 9 of 14 (64%) are below 40 MΩ, matching the text's "About 64%".
- S1 Data holds only monthly climate data (CA02b). **Neither supplement has per-module, per-string or depth data**, so the per-module waterline comparison asked for cannot be done from public files.

**IEA PVPS 2022, plant P1, Figure 39** (CA05, 14 submerged vs 14 non-submerged modules, 7 from each of two strings)

- Submerged: median about 249.5 W at STC, box about 246–256 W, range about 243–259 W.
- Non-submerged: median about 244–245 W, box about 244–247.5 W, range about 239–251 W.
- Calibration: the 255 W and 240 W tick labels are 139 px apart (9.27 px/W). The other labels fit the same scale within about 1 px, for an error of about ±0.5 W.
- **The submerged modules are, if anything, about 2% higher**, with no visible loss. The report prints no test, p-value, nameplate or pre-flood baseline, and does not say how the strings were chosen.
- Table 11 (CA06) is a text table with capacity, tilt and flood status only; no image-only numbers.

**IEA PVPS 2025** (CA07, CA08)

- Fig. 31 repeats the same P1 case ("1–3 feet deep water for about two days"). It is not independent.
- Fig. 37 (adapted from GCube 2023) is the only insurer chart in the report. Its "relative cost" axis is **share of claims incurred ($) ÷ share of claim count**. Flood is about 1.7, hurricane about 1.8, fire about 1.2 and hail about 36. Pie slices (measured; the slices carry no printed numbers) put flood at **about 1.2% of claim count and about 2.4% of claims incurred**.
- The denominator is the whole GCube solar claims book, including mechanical breakdown, electrical failure and theft. Period and geography are not in the caption (the text gives 2018–2023 for GCube), and the claim count is not stated.
- Checks: the hail count slice (1.4%) equals the GCube text; storm + flood + hurricane + wind + lightning ≈ 9.4%, which fits the text's "less than 10%". The hail dollar slice (≈48%) is below the text's 54.2%, a gap that is not explained.

**NEMA GD 1-2016, the original table** (CA09)

- **Liquid-filled transformers are marked in the Replace column**, with the note "(Analysis of the insulating medium is required for evaluation of this equipment.)". Dry-type and cast-resin transformers are also Replace.
- **Low- and medium-voltage switchgear are marked "May be reconditioned"**, as are LV power and HV breakers, panelboards and switchboards.
- Drives, semiconductor components, electronic trip units and electronic relays/meters are Replace.
- Wet-location cable may be reconditioned if its ends stayed dry; dry-location cable is Replace.

**Moved and dead links** (CA10–CA12)

- The repo's NEMA 2016 URL now redirects to a secure-library copy of the same document (10 pp., same table). The archive holds only one capture of the repo URL (19 Apr 2022, a 301 redirect, no PDF), so **there is no archived PDF**. The UConn EHS mirror (Aug 2024) is a stable public copy.
- The repo's NEMA GD 1-2019 page now redirects to the NEMA store home page. The 2019 full text is free (NJ DCA copy).
- DOE/FEMP moved from /femp/ to /cmei/femp/. The 16 Jun 2024 snapshot and the live page (updated 20 May 2026) say the same things the curves rely on: submerged parts "will need to be replaced"; "submerged (even if only partially) … likely a total loss"; conduit water paths. The live text sits partly in collapsed sections that a page-text summary misses.

### Label errors (new or corrected)

1. Workbook `Flood_Evidence_Params` PARAM_SWITCHGEAR_REPLACE says NEMA 2016 "Sets switchgear curve to near/full replacement after ingress". The NEMA 2016 table puts LV and MV switchgear under "May be reconditioned". Wrong label (CA09).
2. PARAM_TRANSFORMER_RECONDITION says liquid-filled transformers "may be evaluated/reconditioned". The table marks them Replace, with an oil-analysis note. SOURCES_TO_CURVES line 96 has this half right. Wrong label (CA09).
3. SOURCES_TO_CURVES #2 says the GD 1-2019 page is "the current standard page" and that "the full text is sold separately". The page is gone, the 2019 text is free, and NEMA CS 70006-2026 has replaced it (CA11).
4. The first report said the NEMA 2016 URL did not resolve. It resolves by redirect. The first report also said the Ketjoy 169/35.96% denominator was unclear; it is 169/470. Both are review corrections (CA03, CA10).
5. Ketjoy's evidence role should note that a plant-wide flood level relative to the module is drawn in Fig. 3B (approximate). The first report's "no paired local depth" was too strong (CA01).
6. The DOE/FEMP link in the workbook and dossier uses the old /femp/ address (it redirects) (CA12).

### Possible refits (described only; nothing fitted)

- **FS_PVMOD.** Two field cases now bracket the module curve:
  - Thin-film plant (Ketjoy): about 66% of sampled modules failed the insulation criterion at about 0.3–0.6 m above the lower edge. If the operator replaced those modules, that point would sit on the curve (60–85% there), but the paper reports no replacement decision.
  - IP67 crystalline modules (IEA P1): no measurable power loss at 0.3–1 m for more than two days (datum not stated).
  - A refit could split the module curve by module type or insulation design (a thin-film or insulation-limited default near the current curve, and a much lower IP67 crystalline variant). It needs replacement records first.
- **FS_SWG and FS_XFMR.** The cited table itself rates switchgear as reconditionable and liquid-filled transformers as Replace pending oil analysis. That points to a gentler switchgear sensitivity and a steeper transformer sensitivity. Switchgear carries 6.84 M$ against 3.81 M$ for the transformer, so this would lower shallow-depth plant loss. A category table gives no numbers, so this stays a sensitivity.
- **IEA 2025 Fig. 37** does not move any curve. It is a portfolio scale check only: flood is about 2–3% of solar claim dollars in one insurer's book.

### Why these were missed before

| Item | Reason |
|---|---|
| Fig. 39 values, Fig. 3B depth, Fig. 37 shares | Chart only |
| Ketjoy 169/35.96% | Pooled number with an unstated denominator |
| NEMA table columns | Wrong label: text extraction loses which column each X sits in |
| NEMA 2016 and 2019 links, DOE/FEMP address | Moved or replaced pages |

### Confidence

Stays **yellow**, with no part colour changed. The Ketjoy point is close to FS_PVMOD but on an electrical criterion, and IEA P1 points the other way for IP67 modules. Neither is a repair-cost point. The NEMA findings are label and direction issues, not measured contradictions.

### Still could not be opened, and why

- Ketjoy per-module replacement decisions and per-zone depths: not in S1/S2; ask the authors.
- IEA P1 nameplate, pre-flood baseline and string choice for Fig. 39: not printed; ask the IIT Bombay NCPRE authors.
- GCube "HAIL NO!" 2023 original (claim count, period, geography): not opened, and is the same item as in wildfire × solar.
- NEMA GD 1-2019 table columns: read as text only (notes match 2016), not visually.
- No archived NEMA 2016 PDF exists. JL may want to save the UConn or NEMA copy to the archive.
- Hazus flood manual substation elevation: cross-reference to flood × substation, FEMA Table 7.9.
- NEMA 250 current Type 6/6P test depth: not opened.
- Carried over: Georgia claim itemization and post-appeal status; Hazard value binding reconciliation.
