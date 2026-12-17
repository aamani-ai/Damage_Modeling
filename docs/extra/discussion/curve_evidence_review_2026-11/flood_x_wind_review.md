# Flood × wind: evidence-completeness review

**Verdict — yellow (screening only).** The released model has one whole-substation damage-ratio curve and withholds fourteen other wind-farm units. Its eleven stored knots reproduce the cell's FEMA transcription exactly, and the model interpolates as documented. The original FEMA Table 7.9 image was not independently readable in this run, so the external knot transcription remains a check to finish. Independent expert and utility estimates are substantially higher near comparable depths, but differ in geography, water conditions, and asset design. They challenge transfer and the 15% endpoint; they do not prove a numerical error in the released freshwater curve. A whole-farm flood loss cannot be inferred from the one covered substation.

## Sources found and used

The released curve uses [FEMA Hazus-MH 2.1 Table 7.9](https://www.fema.gov/sites/default/files/2020-09/fema_hazus_flood-model_technical-manual_2.1.pdf) for all eleven ordinates, [USACE HEC-FIA](https://www.hec.usace.army.mil/confluence/fiadocs/fiatechref/latest/direct-damage/depth-percent-damage-relationships-direct-damage) for the interpolation method, and local T4 judgments for clean-freshwater gating and the valid domain. [FEMA Hazus 7](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-fltm_06272025_0.pdf) makes the legacy status material: electric-power facilities are mapping-only and the visible default functions are disabled. The [MEDiate 2024 report](https://mediate-project.eu/wp-content/uploads/2025/05/D3.1.pdf), Figure 2-17, independently reproduces the legacy substation function graphically, but does not establish a calibration sample.

The blind searches found these additional sources absent from the cell's 17-source register:

- [Williams et al. 2025](https://onlinelibrary.wiley.com/doi/full/10.1111/jfr3.70045), §3.2.2/Figure 7: New Zealand expert estimates at 3 m: medium-voltage substation 52–76%, high-voltage grid exit point 49–70%, low-voltage distribution substation 51–77%. Forty-six experts participated overall; the per-substation response count was not extracted. These are expert judgments, with minimum and maximum hazard settings that include velocity/duration differences, not observed losses.
- [Entergy Texas 2009 exhibit](https://interchange.puc.texas.gov/Documents/37744_220_642867.PDF), Appendix D pp.45–51: Katrina/Rita-informed engineering estimates for one $5.5m typical utility substation, including 22% at 4 ft and 25% at 8 ft. The document describes flood/storm surge and includes cleanup, so its values cannot be directly admitted to the clean-freshwater physical-response curve.
- [Vanneuville et al. 2006](https://www.vliz.be/imisdocs/publications/120081.pdf), pp.29,43: a borrowed whole-turbine depth function, with calculated DR 0.32/0.49/0.83/1.00 at 0.5/1/2/2.5 m. The €712k/turbine is an assumed maximum value, not an observed flood claim. This is a candidate for the withheld turbine unit, not a point on the substation curve.
- [World Bank/Miyamoto 2019](https://documents1.worldbank.org/curated/en/620731560526509220/pdf/Technical-Annex.pdf), Table 8 and Figure 38: calls land-based wind-farm flood susceptibility “Very low” and repeats the FEMA substation curve. This broad qualitative statement supplies no repair-cost ratio; “not vulnerable” would overstate it.
- [EPRI 2023](https://restservice.epri.com/publicdownload/000000003002026314/0/Product), p.25, and [EIB/JASPERS 2024](https://jaspers.eib.org/LibraryNP/JASPERS%20Working%20Papers/2024/JASPERS_climate_resilience_sectoral_guidance_Nov2024.pdf), Table 2.12: identify tower-base equipment, pad transformers, collection cables, substations, debris, and foundation scour as flood-sensitive subjects, without matched depth/cost data.
- [Duran and Demir 2026](https://doi.org/10.1016/j.ijdrr.2026.106003): wind-turbine flood exposure study; does not supply a validated depth-damage curve. It supports keeping turbine response withheld pending a reviewed chain.

## Fit check

The companion [CSV](flood_x_wind_review.csv) records every released knot, the external quantitative points found, source type, reading method, and comparability. I independently evaluated the artifact's piecewise-linear formula: 0–10 ft knots give **0 percentage-point internal difference**. At 4 ft the model gives 7% against Entergy's 22% (15 points lower); at 8 ft it gives 12% against 25% (13 points lower). At 3 m = 9.8425 ft, it gives 14.84% against Williams's medium-voltage 52–76% (37.16–61.16 points lower). These are sensitivity comparisons, not same-condition statistical residuals. The current model withholds at Entergy's 12 and 16 ft.

The FEMA response carries no reported fit sample or spread. The Williams supplemental data/figure values at 0.5, 1 and 2 m were not extracted, so this is not yet an every-point external fit test.

## Label and scope errors

1. `docs/cells/flood_wind/SOURCES_TO_CURVES.md` labels sources #12 (current Hazus status), #6 (USACE method), and the T4 freshwater rule as sources from which “numbers on the curve come.” The same phrase accompanies non-ordinate material for the other fourteen withheld units. **Only #11 supplies the released knots.** The source role table lower on the page is more accurate.
2. The same page says a replacement value is required before the curve “produces a number.” The runtime curve emits a damage ratio without value; a dollar loss additionally needs a same-substation value, ownership, and exposure.
3. It says the wind-farm flood loss “is the substation's loss and nothing else.” Fourteen units are withheld, so the farm-total flood loss is unknown. The substation result is a partial screening amount.
4. The historical negative search is described as no public depth–damage–cost chain “for any part.” Qualify it as a bounded search for component-local, same-unit evidence at the time. Later synthetic whole-turbine and substation estimates exist, though they have not passed this cell's admission gate.
5. The current workbook's `README`/`Scope_Coverage` and current parameter/claim registers retain “proposal,” “review implementation,” and `adopt_proposed` labels despite the canonical release. The dossier carries a release overlay explaining its historical proposal text; machine-readable and dashboard-facing status should still be reconciled where readers may take these labels literally.

## Field check

[NERC's 2022 flooding lesson](https://www.nerc.com/pa/rrm/ea/Lessons%20Learned%20Document%20Library/LL20220404_Substation_Flooding_Events_Highlight_Potential_Design_Deficiencies.pdf) reports about 8 inches of water at relay connections and six generating units/495 MW removed from service. This verifies an operational failure mechanism, not a physical damage ratio or a wind-farm repair cost. [NERC's Harvey 2018 analysis](https://www.nerc.com/pa/rrm/ea/Documents/NERC_Hurricane_Harvey_EAR_20180309.pdf) says wind generation had minimal physical damage and reports wider-grid flooded substations, but gives no unit-level wind-site depth/cost pair. No usable wind-site depth/repair-cost observation was found.

## Recommended follow-up

- **Quick documentation fixes:** Correct source-role labels, distinguish DR from dollar loss, describe the substation number as partial coverage, and update stale release-state text in current workbook/register views.
- **Refit possible now:** None for a released freshwater wind-farm curve. Williams and Entergy justify a governed sensitivity study of the legacy 15% endpoint, with water quality, asset construction, value basis, and cleanup separated. Vanneuville's turbine proxy warrants a separate evidence audit before any numerical turbine proposal.
- **Research/data questions:** Obtain FEMA Table 7.9 as a readable image for independent knot confirmation; ask the Williams authors for substation-specific response counts and full 0.5/1/2/3 m tables; obtain site or OEM repair records with substation-grade and turbine-base water depth, contamination, duration, disposition, and same-unit replacement value.

## Pages still to check

Original FEMA Table 7.9 image; Williams Data S4 and Figure 7 values at 0.5/1/2 m (supplement request returned 403); Vanneuville pp.29/43 directly (coordinator browser timed out); NEMA CS 70006-2026 body; IEA Constructors Bruenning's Breeze project page (search snippet only); Entergy exhibit's full design/cost boundary for transfer to wind-farm GSU. No web-archive page was needed to establish the current finding.

## Verification record

The coordinator independently read the repo's current artifact, cell README/source page, claim and parameter registers, and workbook sheet preview; recomputed every artifact knot and 3 m interpolation; opened the Williams article and Entergy exhibit's indexed PDF text; and checked the Hazus 7 limitation through the indexed official manual. Researcher B independently identified Vanneuville, World Bank/Miyamoto, EIB/JASPERS, Entergy, Williams, Harvey, and the Iowa study. Researcher A checked the source-role labels and NERC/EPRI/World Bank material. Direct FEMA table-image transcription, Vanneuville PDF values, and Williams supplemental rows remain unverified by the coordinator.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/flood_wind/current/flood_wind__model_v1_0__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| GSU and substation (whole facility) | `FW_HAZUS_2_1_SUBSTATION_SCREENING_PWL` | 🟡 | site value required (no default) vs no list row; only the mixed 72 $/kW electrical row (0.044), which the cell prohibits | 🟡 | 🟡 | Eleven FEMA Hazus-MH 2.1 knots reproduce; Williams 2025 (52–76% at 3 m vs 14.8%) and Entergy 2009 (22%/25% at 4/8 ft vs 7%/12%) are higher under different conditions; sensitivity, not residuals (Fit check). Value: No shared share to compare; same-facility site value is mandatory. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Legacy Hazus-MH 2.1 table; current Hazus 7 disables electric-power loss functions | Source status | GSU / substation |
| Clean-freshwater gate is a T4 choice; valid domain 0–10 ft | Coastal or deeper water withheld | GSU / substation |
| Fourteen other wind-farm units withheld (turbine-base electrical, pad transformers, collection, foundation scour, civil, elevated equipment) | Whole-farm flood loss unknown, not zero | ⬜ rows |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

---

## Charts and archives pass, 2026-11-30

Scope: only numbers that sit in chart or table images, and older or replaced versions of pages. No new field-event searches and no new outside checks. All values are in the data file below the "Charts and archives pass" marker (rows FWCA01–FWCA12), with links, screenshots and the calibration for every measured value. Screenshots are in `evidence/charts_archives_2026-11-30/flood_x_wind/`. The coordinator read everything in the built-in browser unless a row says "fetch summary" or "search".

**Result in one line:** no anchor, and confidence stays **yellow**. The released curve's eleven knots are now confirmed from the original FEMA table. Every independent value found sits well above the curve, but all of them are expert or engineering judgments made under different water, region and denominator conditions.

### What was opened

| Item | Opened | How |
|---|---|---|
| FEMA Hazus-MH 2.1 Table 7.9 (original) | PDF p.360 (printed 7-20), left and right halves | Printed table read from the page image |
| Williams 2025 Data S4 | Supplement PDF p.1, energy rows and header | Printed cells (opened once the Wiley Cloudflare check cleared) |
| Williams 2025 Figure 7 (0.5/1/2/3 m) | Full-size image, 2128×1683 | Pixel analysis, calibrated on gridlines |
| Williams 2025 Figure 11(e), Figure 2 | Full-size images | Fig. 11(e) measured; Fig. 2 has shares only, no counts |
| Entergy 2009 Exhibit CRI-5 Appendix D | Scanned pages (exhibit pp.45–52 = PDF pp.19–25) | Printed text in the page images |
| NEMA CS 70006-2026 Annex A | PDF pp.19–20 (ieci.org copy) | Printed table |
| Sweep | Hazus release pages, NREL/NLR CWER editions, carry-over from the flood × solar pass | Fetch summary or search where marked |

**Sweep flags.** (i) Published yearly or updated in place: the Hazus manual series (FW-S011/S012; Hazus is now at 7.2), NEMA GD 1 → CS 70006-2026 (FW-S002/S013), NREL CWER (FW-S008, yearly; 2024 is still the latest), HEC-FIA "latest" (FW-S006), DOE/FEMP (FW-S007), FERC pro forma LGIA (FW-S009; revised by Order 2023, used for definitions only, not opened). (ii) Key numbers in an image: FEMA Table 7.9 (FW-S011). The first review's comparison sources also had image-only numbers (Williams figures and supplement, Entergy scans), so they were opened too. FERC 2021 order, NERC lessons and FEMA P-348 have text only. No web-archive snapshot was needed: no cited page carried a number that has since been replaced.

### Values found

**FEMA Table 7.9 (FWCA01–02).** ESSL, ESSM and ESSH each read 0, 2, 4, 6, 7, 8, 9, 10, 12, 14, 15% at 0–10 ft. **All eleven repo knots match.** The functionality threshold depth is 4 ft. The comments column says the control room is damaged from 0 ft and is "maximized at 7′ depth", with additional damage to cabling and incidental damage to transformers and switchgear. Footnote 2 assumes switchgear 3 ft above grade. No sample, basis or water type is stated on the page. The same table gives small, medium and large power-plant functions (EPPS/EPPM/EPPL): 0, 2.5, 5 … 25, 30% at 0–10 ft. These are not in the source register.

**Williams 2025 Data S4 (FWCA03–05).** The supplement's last column is "Responses (n)": MV substation 16, HV grid exit point 14, LV distribution substation 19. Its "damage percentage" is the expertise-weighted value. The text and Fig. 11(e) use these same values.

| Depth | Curve | MV min (5th–95th) | MV max | HV GXP min (5th) | LV dist. min |
|---|---|---|---|---|---|
| 0.5 m (1.64 ft) | 3.3% | 14.3 (0.0–43.0) | 33.4 | 14.0 (0.0) | 14.6 |
| 1 m (3.28 ft) | 6.3% | 25.0 (6.9–62.5) | 48.4 | 22.0 (1.2) | 27.4 |
| 2 m (6.56 ft) | 9.6% | 42.0 (7.2–95.5) | 64.8 | 34.7 (11.3) | 43.3 |
| 3 m (9.84 ft) | 14.8% | 52.4 (7.4–95.5) | 75.5 | 48.8 (17.8) | 51.3 |

"Min" is the experts' estimate for low or no velocity and/or short duration, the closest match to the clean-freshwater gate. "Max" is high velocity and/or long duration.

- The curve is 3.5–4.4 times below the weighted minimum-hazard value at every depth.
- For the MV class, the curve is at or above the 5th percentile except at 1 m, where it is just below (6.3 vs 6.9). For the HV GXP class, closest to the 345/138 kV reference station, the curve is below the 5th percentile at 2 m and 3 m.

**Williams Fig. 11(e) (FWCA06).** The authors plot "Substation HAZUS-MH, 2009" against their curves. The plotted Hazus line reads 3.4 / 6.4 / 9.8% at 0.5 / 1 / 2 m, against 3.3 / 6.3 / 9.6% from Table 7.9. That is the same table, and it served as the calibration check (within 0.3 point). Their min/max curves match Data S4 within 0.8 point. The authors themselves describe the literature substation curve as lower than their minimum curve "by some margin". This was missed before because it is chart-only.

**Williams Fig. 7 (FWCA07).** The box plots do not match Data S4. For the MV substation at 3 m:

- Triangles ("mean"): 47.2 / 67.6 (min / max).
- Medians: 40 / 50.
- Data S4: weighted 52.4 / 75.5, medians 52.5 / 75.0.

The likely reason is that Fig. 7 shows the unweighted responses and S4 the weighted ones. This is my inference; the paper does not say. The 25th percentile of the minimum-hazard responses (~10 / 20 / 30% at 1 / 2 / 3 m) is still above the curve.

**Entergy 2009 (FWCA08).** The scanned pages confirm the first review's numbers:

| Depth | Damage | Share of the $5.5M "typical substation" | Cleanup |
|---|---|---|---|
| 4 ft | $1.2M | 22% | $17k (1.4%) |
| 8 ft | $1.4M | 25% | $32k (2.3%) |
| 12 ft | $3.2M | 58% | $72k (2.3%) |
| 16 ft | $6.1M (incl. a 10% cleanup/removal/environment line) | 111% | — |

Two points change the first review's reading:

- The exhibit says the 0, 4, 8 and 12 ft estimates "consider the damage from water ONLY". Structural surge damage starts at 16 ft.
- Cleanup is under 2.5% of the total below 16 ft.

So the 22% and 25% points are cleaner comparisons than first recorded. They remain coastal (salt-water) experience and one typical design. At 4 ft, $660k of the $1.2M is relay equipment and design. Entergy places relay equipment below 4 ft, while Hazus assumes switchgear 3 ft above grade.

**NEMA CS 70006-2026 Annex A (FWCA09).** Liquid-filled transformers stay "Replace", with the note that analysis of the insulating medium is required. Electronic trip units and electronic relays/meters/CTs are also "Replace". HV breakers in MV switchgear, LV power breakers, electromechanical relays and LV switchgear "may be reconditioned". These dispositions match the 2016 table, and the guide is now public.

### Label errors

1. FW-S011 locator "pp. 7-20 through 7-21": Table 7.9 is on 7-20 only (PDF p.360). Page 7-21 holds 7.2.7 References.
2. The dossier's paraphrase of the Table 7.9 comment drops "maximized at 7′ depth".
3. FW-S013 says the NEMA 2026 guide was not acquired or reviewed. It is publicly readable, and its Annex A keeps the 2016 dispositions for transformers and switchgear.
4. FW-S012's current-status limitation cites the Hazus 7.0 manual. Hazus 7.1 and 7.2 have since been released; whether either changed electric-power functions is not confirmed.
5. Corrections to this review's own first pass:
   - Entergy "pp.45–51" are exhibit page numbers (PDF pp.19–25).
   - Entergy's 4–12 ft values are water-only, with small cleanup, not "mixed".
   - Williams' 46 responses are spread over components; the substation classes have 14–19.

### Possible refits (described only; nothing fitted)

- **Freshwater sensitivity band.** A lower bound stays at the current FEMA knots. An upper "expert minimum-hazard" bound would use the Williams S4 weighted min values at 1.64 / 3.28 / 6.56 / 9.84 ft (14.3 / 25.0 / 42.0 / 52.4% for MV; 14.0 / 22.0 / 34.7 / 48.8% for the HV GXP). Entergy 22% / 25% at 4 / 8 ft would sit inside that band. This would move the curve up by a factor of about 3–4 at 1–3 m if adopted. Before it is adopted, the denominators must be reconciled: Williams uses % of a component, Entergy % of a $5.5M new typical station, FEMA % of the whole facility.
- **Shape.** Entergy's step at ≤4 ft (relay equipment) and FEMA's saturation of control-room damage at 7 ft both argue for a step tied to the relay/control elevation, not a smooth line, if a site's relay datum is known.
- **Withheld units.** Hazus EPPS/EPPM/EPPL (0→30% at 10 ft) is a possible whole-plant screening sensitivity, but its building-type assumptions fit open-field turbines poorly.

### Still could not open, and why

- **Hazus 7.2 release notes.** They ship only with the software download.
- **Williams per-response data.** The authors would have to say whether Fig. 7 is unweighted.
- **NEMA 2026 MV-switchgear row.** It is cut off at the page edge of the browser viewer.
- **Not opened** (comparison or definition sources, not chart items): Vanneuville 2006 pp.29/43; the Bruenning's Breeze project page; the current FERC LGIA.

### Verified vs taken from others

**Verified by the coordinator from the page or image:** the FEMA table, Data S4 cells, Entergy scans and NEMA Annex A. Fig. 7 and Fig. 11 values are measured, with the calibration given in the data file.

**Taken from search or fetch summaries:** the Hazus release status (MSC page fetch and search snippets) and the CWER edition status (search).

**Reused:** the flood × solar pass for NEMA 2016, HEC-FIA, DOE/FEMP and P-348; the wind_tornado × wind pass for CWER editions.
