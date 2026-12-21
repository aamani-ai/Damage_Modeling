# Wildfire × wind — evidence-completeness review

Date: 30 Nov 2026 · Track: wildfire · Repo: `aamani-ai/damage_modeling` main @ `646836a` · Model: v1.0 docs r1 (partial screening, released 2026-08-08)
Data file: `wildfire_x_wind_review.xlsx` (sheets: Curve, Fit, Events, Data, Labels).

## 1. Verdict — **yellow**

The cell is honest about being partial. Two units have numbers: the turbine pad transformer/switchgear (`WT_PAD_ELECTRICAL`) and the shared substation protection-control-DC package (`WT_GSU_PROTECTION_CONTROL_DC`). Every other unit is withheld, not set to zero. Both tables are an owner-approved Tier-4 judgment (assumption WW1-A001) and are numerically identical to two wildfire × solar tables: pad = solar MV equipment, GSU package = solar SCADA.

It is yellow rather than green for three reasons:

1. **The cell's own key source points lower for the pad unit than the curve does.** Butler, Wallace and Hogge (2015) state: "Transformer and junction enclosures were not susceptible to damage primarily due to the steel exterior material." The cell uses this source only to rank the pad below the GSU package, yet the pad table reaches 35 % at class 5 and 70 % at class 6. The study is preliminary and simulation-based, so this is a tension, not a contradiction.
2. **An unused same-axis benchmark sits well below the pad curve at the top.** The California pilot assessment (Pyrologix 2022) rates substations and power plants 0, 0, 0, 10, 20, 30 % loss by flame class, against 70 % for the pad at class 6.
3. **The one public wind-farm overrun found showed no equipment damage.** In July 2023 a fire in tall grass, brush and timber "quickly raced across" two Washington wind projects with 132 turbines; they were "back to mostly normal operations Monday". The dashboard says the field review was "not searched". The register also gives a wrong title for Butler et al.

## 2. Sources found vs sources used

Used by v1.0: FSim RDS-2016-0034-3 (axis), Severino et al. 2024, NEMA GD 2-2016, Butler/Wallace/Hogge 2015 (ordering only), and the owner direction WW1-A001 (all ordinates). The solar cell is listed for audit only.

Not used:

| Source | What it gives | Why it may matter |
|---|---|---|
| Pyrologix California pilot 2022, Tables 4 and 6 | Substations and Power Plants 0/0/0/−10/−20/−30; comm sites tree/shrub/grass | Same-axis bracket for both units |
| PNW QWRA 2017, Table 9 | Comm sites −10/−30/−60/−80/−100/−100 | Upper bracket for the GSU electronics |
| Montana WRA 2020 (researcher-read) | Comm sites grass 0/0/−10/−10/−20/−30 | Lower bracket in grass fuels, common at wind farms |
| White Creek + Harvest Wind, WA, Jul 2023 (AP / Claims Journal) | Fire overran 132 turbines; no damage reported; air filters | Only wind-farm overrun with an outcome |
| Butler et al. 2015, its full finding | Steel transformer/junction enclosures "not susceptible to damage"; steel structures need only 1–5 m clearance | Bears on the pad level, not just the ordering |
| v0.1 sources dropped at v1.0: FM DS 13-10 (2025), CFA DGMR v4.4 (2025), AFAC 2053 (2018), Uungula bushfire assessment (2020), Wang 2024 blade fire tests | Siting, firebreak and blade-material evidence | Context for the withheld units; may give clearance facts for a selector |

Out of scope but found: wind-farm-origin ignitions (Greece, Jul–Aug 2026; Clements Gap SA turbine fire, ~$2.2M). These are endogenous fires, which the cell rightly excludes.

## 3. Label errors (*Labels* sheet)

1. **WW1-S004 title is wrong** in the register and the dashboard citations. The repo gives "Wildfire vulnerability of power transmission and distribution infrastructure (USFS, 2015)". The real title is "Vegetation clearance distances to prevent wildland fire caused damage to telecommunication and power transmission infrastructure", Proc. RMRS-P-73 (2015), pp. 257–261.
2. **WW1-S004's main finding is not recorded.** The "not susceptible to damage … steel exterior" sentence is missing from the claim register, though it bears directly on the pad level.
3. **The identical-to-solar tables have no wind reason (WW1-C005, WW1-P003).** The GSU package copies solar SCADA, whose reasoning ("small exposed electronics") describes field cabinets. The wind unit is a package in the substation control building or yard, and no wind-specific reason is given for the identical numbers.
4. **The dashboard field review says "not searched"**, with no outside checks, although a public event and same-axis response functions exist.
5. There is no `SOURCES_TO_CURVES.md` for this cell; documentation only.

Checked and correct: Severino et al., Int. J. Wildland Fire 33(4), 2024, DOI 10.1071/WF22113; NEMA GD 2-2016 dispositions; FSim 3rd edition class edges.

## 4. Fit check (*Fit* sheet; curve minus source, as loss fractions)

| Curve unit | Source row | c4 | c5 | c6 |
|---|---|---:|---:|---:|
| Pad electrical | CA 2022 Substations (= Power Plants) | +2 pts | +15 | **+40** |
| Pad electrical | Butler 2015 enclosures, read as ~0 (assumed) | +12 | +35 | **+70** |
| GSU control/DC | CA 2022 Comm sites (grass) | +15 | +40 | +60 |
| GSU control/DC | CA 2022 Comm sites (shrub) | +5 | +20 | +40 |
| GSU control/DC | PNW 2017 Comm sites | −55 | −40 | −10 |

Reading: the GSU package sits inside the wide spread of expert comm-site opinion. The pad table sits well above every pad-like comparison at classes 5–6. No source has a wind-farm row, so every mapping is "same axis, different asset" (assumed).

## 5. Field check

- **White Creek / Harvest Wind, 21–22 Jul 2023.** Fire crossed the sites; turbines were taken offline; operations were "mostly normal" two days later; only air filters were likely replaced. That is near-zero damage across 132 pad units. The curve gives ≤ 3 % at classes 1–3, so this fits if the site's flame classes were mostly low. The class is unknown, but the site is in the US, so the Hazard team can pull FLP1–6 there and turn this into a real test.
- **Like units across cells.** Pad = solar MV and GSU package = solar SCADA. Wildfire × BESS PCS = solar inverter (BWF-P09). One judgment set therefore drives three cells, and none checks another.
- **Materiality.** The two released units are a small share of a wind farm's value. The turbine assembly, collection network, main transformer and switchgear are withheld, so any whole-farm use is (rightly) blocked.

## 6. Findings, sorted

**(a) Quick documentation fixes**
1. Correct the WW1-S004 title and venue in the register and `dashboard/data/citations.json`.
2. Record Butler et al.'s "not susceptible to damage … steel exterior" finding as a claim, and say how the pad table squares with it.
3. Add a wind-specific reason for the GSU package numbers, or flag that they are carried over from solar field SCADA.
4. Add the White Creek/Harvest 2023 event to an occurrence register and update the dashboard's "not searched".

**(b) Refits possible now (described only, not done)**
1. Lower the pad table toward the CA Substations row (about 20 % at class 5, 30 % at class 6), or state why a turbine pad should exceed a substation. Butler et al. support the lower direction.
2. Give the GSU package its own table bracketed by comm-site RFs (grass 30 % to PNW 100 % at class 6), with control-building construction as a selector.

**(c) Questions needing more research or data**
1. What FSim class distribution sits at White Creek / Harvest Wind (Klickitat County, WA)? The Hazard team (DP or SJ) could pull it.
2. Were any pad transformers, terminations or the GSU yard inspected or repaired after the 2023 fire? The plant operator could answer.
3. Does Pyrologix or the Wildfire Risk to Communities team hold any wind-farm or renewable-energy response functions not yet published?

## 7. Pages still to check

- Severino et al. full text (CSIRO page would not load in the fetch tool or the browser). The abstract and repository record were read; case heat-flux numbers not checked.
- FM DS 13-10 (2025) and CFA DGMR v4.4 for clearance and firebreak numbers (dropped v0.1 sources; not opened).
- NEMA GD 2 sections on relays, communications and UPS (only the electronics and transformer sections were checked).
- Montana WRA 2020 Table 9 (researcher-read only).

## 8. What was verified, and by whom

- **Coordinator (me), re-opened:** Butler et al. abstract (USFS treesearch page, full abstract read in the browser); Pyrologix CA 2022 Tables 4 and 6 and PNW 2017 Table 9 (read for the solar cell this session); Severino citation (repository records); NEMA GD 2 (fetch summary); Claims Journal/AP article on White Creek/Harvest; the wind value workbook (the "mixed 72 USD/kW electrical row" exists as stated); the cell's registers, parameter table and dashboard entry.
- **From the solar-cell blind search only:** Montana WRA 2020 row.
- **Process:** I did all researcher steps myself, as announced before JL's "go". There was no independent Researcher B blind search, so coordinator check 4 was not done.


## 9. Follow-up, 30 Nov 2026

This run filled the gaps the first run left. It did not redo the review. Confidence stays **yellow**; the reason is at the end of this section. The new rows sit below a yellow "Follow-up 2026-11-30" line in the *Fit*, *Events*, *Data* and *Labels* sheets. A new sheet, *Check4_ResearcherB*, compares B's source list with this report.

### What changed

1. **The response-function bracket is wider than I said (my error).** Two older US Forest Service sources give power plants and electric transmission lines a response on the same flame-length axis:
   - GTR-235 (Calkin et al. 2010), RF14
   - Thompson et al. (2011), RF8

   Both give 0, 0, −80, −80 % for Low, Moderate, High and Very High. Their class edges fall on FSim class edges, so High = c4–5 and Very High = c6. Communication towers get the same values.

   Comparison with the two wind units:

   | Unit | Curve at c4 / c5 / c6 | GTR-235 | California 2022 |
   |---|---|---|---|
   | Pad | 12 / 35 / 70 % | 80 % at each | 10 / 20 / 30 % |
   | GSU package | 25 / 60 / 90 % | 80 % at each (comm towers) | comm sites 10–30 / 20–40 / 30–50 % |

   - **Pad:** below GTR-235 and above California 2022. The expert spread at c6 is 30–80 %, and the pad sits near its top.
   - **GSU package:** inside the communication-site spread.

   So "lower the pad toward the California row" (§6(b)1) cannot rest on the response functions alone. It rests on Butler et al. 2015 ("not susceptible to damage … steel exterior") and on the field events below.
2. **More wind-farm field events. All show no or minor equipment damage; none gives a flame class** (*Events* 4–8):
   - **Newell Road 2023, second outlet.** "The wind turbines are within in the fire's footprint, but we've heard of no damage to those turbines at this time" (state liaison, Hermiston Herald, 25 Jul 2023). This confirms the AP account.
   - **Waterloo, South Australia, 17 Jan 2017.** A 60 ha grass fire. 18 turbines were stopped and restarted within a day, and 2 tripped on smoke. The minutes record no damage to the wind farm's infrastructure and say the farm's roads "played a vital role for controlling the fire" (community group minutes).
   - **Galicia, Spain, Aug 2006.** 77,000 ha burned, with "many" wind farms surrounded by flames. The Galician wind association said turbines, lines and substations "han resultado ilesas" (came through unharmed). No counts. Forest fires, so some sites may have seen high intensity (assumed).
   - **Quality Wind, British Columbia, Jun 2023.** The operator first reported damage to "a portion of above-ground electrical lines in the south section". The site manager later wrote "there was no damage or loss". The two statements disagree. Any damage was to overhead collection lines, a unit v1.0 withholds.
   - **Goshen North, Idaho, 2016 (Henry's Creek Fire).** Offline about three months because of "damage to the power grid"; the damaged components are not named. This is the only wind event found with a long outage, and the damage may be outside the project.

   These events strengthen the first-run finding. Where outside fires have reached wind farms, reported pad and substation damage is near zero, and roads act as firebreaks. The pad's 35–70 % at c5–6 is not contradicted by any one event, because no event has a known class. Even so, every outcome sits at the bottom of the curve's range.
3. **Severino et al. full text read.** The study is a 110/12 kV substation in Valparaíso. The damage criterion is ignition of a PMMA stand-in, with a critical flux of 5.0–16.6 kW/m² at 900 s.
   - Average case: ~4 m flames, 6–8 kW/m², ignition probability 0.07–0.37.
   - Extreme case: ~43 m flames, 171–214 kW/m² (215 elsewhere in the paper), probability ≈1.
   - This was a page still to check; now done.
4. **CFA DGMR v4.4 read.**
   - A fire break must be kept around the base of each wind turbine (no width given in the text read).
   - Turbines ≥300 m apart.
   - Fire breaks ≥10 m.
   - Substations surfaced to remove vegetation.

   Useful for a future site-condition selector.
5. **NEMA editions.** nema.org lists GD 2-2021 as active (search snippet), and CS 70008-2026 was announced in 2026. The cell cites GD 2-2016, two editions old (cross-cell, as noted in the BESS review).

### Check 4 (Researcher B vs this report): now done

A fresh sub-agent ran step 1 without seeing any report. It returned 68 entries.
- **Read and added by me:** GTR-235 RF14, Thompson 2011 RF8, Waterloo 2017, Galicia 2006, Quality Wind 2023 (both statements), Goshen North 2016, Newell Road (second outlet), CFA DGMR v4.4, Severino full text, Montana WRA 2020 (now verified).
- **Listed as B-reported, not re-opened:**
  - wind siting fire plans: Delburn, Moreton Hill, Wheatridge, Cascade, Campo
  - guidance: CFS SA 2016, AFAC 2053, Chubb clearances
  - pole and buried-pipe analogues
  - insurer and cat-model pages: none has a wind wildfire vulnerability or loss figure
  - more Australian and Greek events with no damage
  - turbine-origin fires (out of scope)

The full list with links is in *Check4_ResearcherB*.

### Now verified by me (this run)

- **Pyrologix CA 2022, Tables 4 and 6:** read in the browser from the PDF's text layer.
  - Substations and Power Plants: 0, 0, 0, −10, −20, −30.
  - Communication sites: tree 0/−10/−20/−30/−40/−50; shrub 0/−5/−15/−20/−40/−50; grass 0/0/−10/−10/−20/−30.
  - Scale −100 to 0. Set at one workshop on 12 Feb 2022.
- **Montana WRA 2020, Table 9:** as read before. Wind turbines get a relative-importance weight (RI 3) but no response function.
- **GTR-235 and Thompson 2011:** rows and rationale as quoted above.
- **The five events in item 2:** wording as quoted.

### Still unverified

- B-reported entries in *Check4_ResearcherB*.
- NEMA GD 2-2021 status (snippet only).
- The site flame classes for every event. Newell Road and Goshen North are in the US, so the Hazard team (DP or SJ) can pull FLP1–6 at those sites.

### Pages still to check (updated)

- FM DS 13-10 (2025).
- NEMA GD 2 relay, communications and UPS sections; NEMA GD 2-2021 and CS 70008-2026 bodies.
- CFA DGMR v4.4: the part beyond the first 100k characters (turbine base fire-break width).
- **Done this run:** Severino full text; Montana WRA Table 9.

### Confidence: stays yellow

The wider expert spread takes away the "pad is 2× the benchmark" point. The cell's own Butler source and five more field events still point to near-zero pad damage, and the label errors from the first run are unchanged. Nothing here moves the cell to red or green.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/wildfire_wind/current/wildfire_wind__model_v1_0__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Pad electrical (transformer/switchgear) | `WWV1_PAD_ELECTRICAL_FSIM_T4` | 🟡 | site value required (no default) vs no list row (mixed 72 $/kW row prohibited) | 🟡 | 🟡 | 35%/70% at c5/c6 near the top of the 30–80% expert spread; the cell's own Butler 2015 says steel enclosures "not susceptible to damage"; six wind-farm fires all show no or minor equipment damage, but no event has a known class (§1, §9.1–9.2). Value: No shared share to compare. |
| GSU protection, control and DC package | `WWV1_GSU_PROTECTION_CONTROL_DC_FSIM_T4` | 🟡 | site value required (no default) vs no list row | 🟡 | 🟡 | Inside the comm-site expert spread; numbers copied from solar SCADA with no wind-specific reason (§3.3, §4, §9.1). Value: No shared share to compare. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| FSim class is landscape flame length, not local heat | x-axis for both units | both |
| Both tables identical to wildfire × solar tables (pad = MV, GSU = SCADA) | No independent check | both |
| NEMA GD 2-2016 cited; GD 2-2021 and CS 70008-2026 exist (§9.5) | Source currency | both |
| Turbine assembly, collection, main transformer, switchgear, buildings, civil withheld | Whole-farm loss unknown, not zero | ⬜ rows |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

---

## Charts and archives pass, 2026-11-30

This is a targeted read of the cell's cited sources only. No field-event search, new outside source, curve fit, or repository edit was made. The cell remains **done / yellow**.

**Opened and classified.** The [FSim third-edition metadata](https://www.fs.usda.gov/rds/archive/products/RDS-2016-0034-3/_metadata_RDS-2016-0034-3.html) is a version-pinned 2023 product, not a yearly overwritten result page; its six flame classes were already recorded. The [Severino et al. 2024 article](https://doi.org/10.1071/WF22113) and its [full-size Fig. 11 image](https://connectsci.au/view-large/figure/8616662/WF22113_F11.gif) were opened. The figure plots compiled PMMA ignition observations and a probit against incident heat flux; it prints no wind-equipment repair-cost ratio or FSim-class point. Its experimental sample size is not stated in the figure. The test material is PMMA proxy fuel, not a mixed group of turbine products; group-selection rules for the compiled observations are not stated in the figure. No bar was measured, so no calibration is applicable. The article's Table 2 values (average-case ignition probability 0.069–0.373; extreme-case 1.0) are printed HTML values, already summarized as approximately 0.07–0.37 and 1.0 in this review's Data sheet. These are ignition probabilities at modeled local heat flux, not percent replacement value; they cannot be compared directly with either cell curve.

The cited [Butler, Wallace and Hogge 2015 landing page](https://research.fs.usda.gov/treesearch/49452) and [PDF](https://research.fs.usda.gov/download/treesearch/49452.pdf) were opened. The PDF has four selectable-text tables and no numbered chart or figure image. Its steel-enclosure conclusion and source-title mismatch were already in the review. The cited [NEMA GD 2-2016 URL](https://www.nema.org/docs/default-source/standards-document-library/nema-gd-2-2016-evaluating-fire-and-heat-damaged-electrical-equipment-guide.pdf) redirected to a secure PDF that the built-in browser did not render. It is a dated guide, not an overwritten yearly page. Its disposition table still needs a direct image check for this cell; the wildfire × solar report's reading is secondary here. The audit-only wildfire × solar artifact and owner assumption are local, fixed records, with no archive or image to inspect.

**Values and labels.** No new chart-only or archived value compatible with FSim-class damage ratio was found. No new label error beyond the existing Butler title error was verified. Fig. 11's heat-flux unit and ignition endpoint explain why its plotted observations cannot be fitted as pad or GSU replacement-cost anchors. No refit is supported by this pass. Nothing warrants changing the existing yellow confidence.

**Still to open.** NEMA GD 2-2016 original disposition table/sections (the cited URL now resolves to a secure PDF that did not render), plus the earlier review's FM DS 13-10 (2025), NEMA GD 2-2021 and CS 70008-2026 bodies, and remaining CFA DGMR v4.4 text. These are existing follow-ups; they were outside this targeted image/archive sweep or inaccessible.
