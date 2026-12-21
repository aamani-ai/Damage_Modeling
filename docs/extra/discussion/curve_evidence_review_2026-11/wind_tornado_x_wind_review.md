# wind_tornado × wind: evidence-completeness review

**Cell in repo:** `docs/cells/wind_tornado_wind` (catalogue hazard "Convective wind"; covers straight-line wind and tornado)
**Live curve reviewed:** model v1.0, docs r4 artifact `current/wind_tornado_wind__model_v1_0__docs_r4__curve_artifact.json` (SHA `908f38…2c127a`). The non-canonical v2.0 proposal in `proposed/` was checked.
**Run:** track wind, 30 Nov 2026. Coordinator plus Researcher A (full review, one rework round) and Researcher B (blind search).
**Data file:** `wind_tornado_x_wind_review.xlsx` (Fit, Data, Sources_A, Sources_B, Label_mismatches, Coordinator_checks, Pages_to_check)

---

## 1. Verdict: red

v1 has no hard zero, unlike the solar cell. Its logistic curves give small, non-zero damage at all speeds. But at its default settings (IEC Class II, EF-midpoint tornado input) it makes turbines **much stronger than every turbine-level data point found**. Choosing the right class narrows the gap but does not close it.

**What v1 gives near the design gust:**
- At the design gust (V/Ve50 = 1), every part is at or below about 1% damage.
- Tower damage only reaches 50% at 1.48 × Ve50. For the default IEC Class II, that is about 88 m/s hub gust (197 mph).

**The two best public sources disagree with v1:**
- **Greenfield radar study (BAMS 2025).** Every turbine that saw at least 69 m/s toppled. v1 gives the tower 0.03–0.38 at 69 m/s:
  - default Class II tornado mode: 0.10
  - straight-line mode: 0.03
  - the turbines' actual Class III: 0.38
- **ESSL International Fujita scale, turbine table.** "Tower collapse" for an average turbine is at 70 m/s. v1 gives a Class II tower 1–12% at that speed.

**Other disagreements:**
- The Highmore 2026 mini-derecho and the hurricane proxies (Usagi, Maemi, Saomai) point the same way.

**Where v1 fits:**
- It does fit the 2020 Iowa derecho, but only when the measured 80 m gust is used. That was a no-major-damage case.

**Built-in errors on top of the misfit:**
- **The one anchor compares unlike things.** The blade midpoint was set "consistent with" the Greenfield EF4 185 mph. That figure is a damage-estimated event maximum in town, not a hub-height wind at the turbines.
- **The tornado input is circular.** The workbook tells users to feed the EF-range midpoint, which flips the answer:
  - Greenfield as EF4 gives tower ≈ 1.0.
  - The radar winds at the turbines give 0.05–0.38.

## 2. Sources found vs sources used (gap list)

v1 cites 8 source IDs in the artifact (7 rows in the workbook Sources sheet). All are design-basis, method or case-context sources. None gives a turbine damage-vs-wind number. The researchers logged 55 sources (A) and 62 (B).

Most important unused sources (grep-confirmed; † = used only by v2):

| Source | What it gives | Why it matters |
|---|---|---|
| AMS BAMS Dec 2025 pp.775–776, Greenfield radar study † [coordinator verified] | ≥69 m/s: all turbines toppled; <65 m/s: all survived; ±20% error bars; radar height 30 m stated for the house comparison | The only turbine-level measured tornado threshold. v1 under-predicts it badly |
| ESSL IF-scale v1.0 (Aug 2023) Table 12 [coordinator verified] | Average turbine: blade broken 50, deformation 60, collapse ≥70 m/s. Strong turbine: +10 m/s. Instantaneous wind at the height of damage | The only published turbine damage-degree table. Neither v1 nor v2 cites it |
| NWS Aberdeen 2026, Highmore SD mini-derecho (preliminary) [A verified] | 131 mph gust at a 10 m mesonet station; turbines "knocked over" at the 27-turbine wind farm nearby; ">20 of 27" is an unverified observer claim | The best straight-line event. v1 blade contradicts it unless Class III with the 1/7 bridge |
| NWS Des Moines 2020 derecho page [coordinator verified] | Tall-tower gusts 46.71 m/s at 10 m, 53.88 m/s at 80 m | Measured 10→80 m ratio of 1.154 vs v1's default 1.346; a no-major-damage check |
| NWS Des Moines 2024 Greenfield survey † [A verified] | EF4 estimated peak 175–185 mph, damage-based | Correct source for the EF figure. v1 quotes NASA's single 185 |
| Carnegie Mellon CEIC-12-01 tower-buckling fragility [A verified; hurricane proxy] | Log-logistic on 10-min hub wind; yaw-working median 174 kt, no-yaw 140 kt | v1's tower midpoint equals the no-yaw case. Losing yaw moves the median about 20%, three times v1's tornado shift |
| Usagi 2013 post-mortem (DTU/EWEA) [A verified; typhoon proxy] | 8 of 25 towers and 11 of 75 blades failed at an estimated 76 m/s hub wind vs a 70 m/s design | v1 tower gives 0.013 vs 0.32 observed |
| Maemi 2003 (Kyoto DPRI), Saomai 2006 (WES 2026 review table) [A; proxy] | Collapses at gusts of 74–87 m/s | Same direction. The review table and primary survey disagree on counts |
| French ARIA record 50913 (2018) [A verified] | Collapse after pitch failure, overspeed and worn brakes, in winds over 40 m/s | Control-failure path that v1 holds only as a flag |
| Jacksboro TX 2022 tornado survey † [repo summary only] | Blades shredded on 4 of 4 turbines at ~51 m/s; towers stood | Blade failure well below v1's blade midpoint. Not yet verified |
| Turbine accident statistics (Caithness, now Scotland Against Spin; ICE 2018 collapse review; IMIA claims via BSEE TAP 633) [A/B] | Structural failure counts; storm 4% of claims and 2% of cost (Denmark) | Frequency context only: no wind speeds, no denominators, pooled causes. The yearly page changes between versions |
| NREL Cost of Wind Energy Review 2024 edition † [A computed] | Nacelle 477 of 1,623 $/kW = 0.294 | v1's 0.345 nacelle share does not reproduce |

**Search gap:** v1 lists no field, claims or test source at all. v2's register cites BAMS, Jacksboro, Buffalo Ridge and Maemi, but not the ESSL table, Highmore, the derecho tall tower or the Carnegie Mellon fragility.

## 3. Label errors

24 items are in the Label_mismatches sheet. The main ones:

1. **The blade anchor mixes heights and meanings (LM01).** The workbook (Wind_Base_Curve_Fit!E8) sets the blade midpoint "near 82 m/s / 184 mph, consistent with EF4". That is a hub-height midpoint matched to a damage-estimated, near-ground event maximum in Greenfield town. [coordinator confirmed]
2. **The tornado input is circular (LM08).** Hazard_Metadata!C6–C7 says to use the EF range midpoint as the speed. NWS says EF speeds are estimates from damage. The height bridge document has no tornado rule, so a near-ground EF speed is lifted to hub height with a 1/7 power law. [coordinator confirmed]
3. **The EF figure is quoted from the wrong source (LM02).** v1 gives "EF4 185 mph" from NASA. NWS gives 175–185 mph, and NASA gives no turbine count or turbine-site wind. [coordinator confirmed]
4. **Sources cited for parameters don't support them (LM03, LM04).** Every D50 and k cites the NIST fragility note, which is about buildings and never mentions turbines. The tornado shift cites NASA and the NWS EF scale, and neither gives a shift.
5. **The default height bridge (LM05).** 1/7 gives ×1.346 from 10 m to 80 m. The IEC extreme profile uses 0.11 (×1.257), and the measured 2020 derecho gave ×1.154.
6. **Untraceable IDs and value shares (LM13, LM24).**
   - The artifact IDs `AWN_15_DECLARED_BRIDGE` and `SOLAR_WIND_VALUE_BREAKDOWN` have no source row.
   - Value shares cite an "NREL CWER mapping" with no edition, and the nacelle share does not reproduce from the 2024 edition. This is the same pattern as the solar cell.
7. **Design anchor vs default class (LM07).** The DOE design anchor (156 mph) is Class I, but the default class is II (133 mph).
8. **Errors in repo summaries (LM09, LM10, LM21, LM22).**
   - The collapse review called "UTM 2024" is a 2018 paper. Its base is 70 towers, not 47.
   - Usagi "~32% damage @ ~140 mph" is really 32% of towers collapsed, not % of value.
   - The research file's "V_hub ≈ 62.8 m/s, below design" is wrong: the post-mortem gives 76 m/s hub against a 70 m/s design.
9. **v2 register errors (LM16–LM20, LM23).**
   - The Buffalo Ridge title is wrong.
   - The BAMS pages are given as 776–777 but are 775–776 [coordinator confirmed], and the BAMS title is wrong.
   - The 65/69 m/s winds are treated as "rotor-effective" though the paper gives no turbine height.
   - The ESSL table is not cited.
10. **Minor.**
    - Site_Applied_Loss headers say "%" but hold fractions (LM14).
    - The power-electronics D50 at r = 1.2 conflicts with its own source, which says thresholds are likely exceeded at cut-out (25 m/s) (LM15).

## 4. Contradictions from the fit check

The Fit sheet has 122 rows. The coordinator recomputed all v1 values from the artifact, and all match. v2 columns are A's.

| Point | Wind | Observed | v1 | Verdict |
|---|---|---|---|---|
| Greenfield, ≥69 m/s (radar) | 69 m/s, height unstated | All toppled | Tower 0.03 (II, straight) / 0.10 (II, tornado) / 0.38 (III, tornado) | Contradicts (p ≈ 0.01 or less that all topple) |
| Greenfield, <65 m/s | <65 m/s | All survived | Tower up to 0.20 (III, tornado) | Consistent |
| Greenfield fed as EF4 midpoint | 175–185 mph, bridged to hub | 5–10 turbines toppled out of many on the day | Tower ≈ 0.99–1.00 | Circular input; gives the opposite answer to the radar winds |
| ESSL IF DoD3, average turbine | ≥70 m/s | Collapse | Tower 0.005–0.17 (I–III, straight); 0.02–0.43 (tornado) | Under-predicts |
| ESSL IF DoD1, average turbine | 50 m/s | Blade broken | Blade ≤ 0.02 | Under-predicts |
| Highmore 2026 | 58.6 m/s at 10 m → 67–77 m/s hub | Turbines knocked over; ">20 of 27" (unverified) | Blade contradicts except Class III with 1/7 bridge | Contradicts (event preliminary) |
| 2020 Iowa derecho | 53.9 m/s measured at 80 m | No major turbine damage (second-hand) | Tower 0.2–0.7% | Consistent. With the 1/7 bridge from 10 m, Class III blade jumps to 10% |
| Jacksboro 2022 | ~51 m/s | Blades shredded on 4 of 4 | Blade 0.006–0.024 | Contradicts (repo summary only) |
| Usagi 2013 (proxy) | 76 m/s hub vs 70 design | 8 of 25 towers | Tower 0.013 (Class I) | Contradicts |
| Maemi, Saomai (proxy) | 74–87 m/s gusts | 3/7 and about 5/28 collapsed | Tower 0.01–0.11 | Under-predicts |
| CMU fragility (proxy) | Medians 125 / 101 m/s 3-s | 50% tower buckling | v1 tower midpoint equals the no-yaw case | v1 slope matches; yaw effect missing |

**Reading the misses.** Each event is small and the winds have ±20% error. But the lines of evidence are independent and all point the same way:
- radar at Greenfield
- the European rating table
- an anemometer-measured derecho
- typhoon post-mortems

How big the gap is depends on class and mode:
- **Default Class II, straight-line.** v1's tower midpoint (88 m/s) sits about 25–45% above the observed collapse speeds (Greenfield about 67–69 m/s; ESSL "average" 70 m/s instantaneous, about 60 m/s as a 3-s gust). That is roughly 1.6–2× in load.
- **The turbines' correct Class III in tornado mode.** The Greenfield gap shrinks to about 5% (71 vs about 68 m/s). The curve still under-predicts "all toppled", and it stays about 20% above the ESSL average-turbine value.

So much of the misfit comes from the default class and the weak tornado input route, not only from the base curve. The one good no-damage case (the 2020 derecho) does not conflict with a lower midpoint.

## 5. Field check

- **Fleet loss frequency.** Turbine collapses are rare. The operator reported only one turbine lost to wind (also a tornado) between 2004 and Greenfield. Storm was 2% of claim cost in the Danish data. So a lower midpoint must not create frequent losses at ordinary gusts. v1's very steep curves (k = 9–12) are consistent with rarity. The Carnegie Mellon fragility's slope matches v1. The misfit is in location, not slope.
- **Tornado vs straight-line.** v1 shifts tornado midpoints by only 0.05–0.12. At Greenfield the turbines failed at about the speed the IF table gives for any windstorm (its turbine table is not tornado-specific). So the evidence does not show a large extra tornado effect. The base curve and default class matter more.
- **Control state.** Usagi (bad parked position), ARIA 50913 (pitch failure) and the Carnegie Mellon paper (no yaw: −20% median) all show control loss as a first-order driver. v1 has operating, feathered and yaw state as flags with no number.
- **Class selection matters a lot.** The Greenfield turbines were Class III, yet v1 defaults to Class II. With Class III, v1's Greenfield tower value rises from 0.10 to 0.38.
- **v2.0 proposal.**
  - Its central tornado case brackets Greenfield: 0.64 terminal damage at 69 m/s and 0.35 at 65 m/s.
  - Its central straight-line case fits Highmore and the IF "strong" turbine.
  - Its upper-resistance scenario still contradicts Greenfield, and it under-predicts the IF "average" turbine and blade breakage.
  - It carries the register errors above, and it does not use the ESSL table.

## 6. Findings sorted

**(a) Quick documentation fixes**

1. Make artifact source IDs match the workbook, and add source rows for `AWN_15_DECLARED_BRIDGE` and `SOLAR_WIND_VALUE_BREAKDOWN`.
2. State the NREL Cost of Wind Energy Review edition for value shares, or correct nacelle and foundation shares to the cited edition.
3. Cite NWS for Greenfield (175–185 mph, damage-estimated). Say plainly that it is a town-area maximum, not a turbine-site wind.
4. Retag the D50, k and tornado-shift source IDs as T4 judgment with no supporting source, instead of citing NIST, NASA or NWS.
5. Add a warning to the tornado input field: an EF rating is damage-derived, and using it as input is circular. Prefer radar or modelled wind at hub height.
6. Fix the repo summaries: Usagi 76 m/s hub and 32% of towers; the collapse review is 2018 with 70 towers.
7. Fix the v2 register: Buffalo Ridge title, BAMS pages and title, and the height of the Greenfield winds. Add the ESSL table.
8. Workbook: change "%" headers to "fraction", and note the power-electronics D50 conflict with its own source.

**(b) Refits possible now (described only, not done)**

1. **Move the tower and blade midpoints down** so that a Class III tower reaches about 50% near 67–70 m/s hub gust. Anchor on the Greenfield bracket and the ESSL "average" table, keep the Carnegie Mellon slope, and check that the 2020 derecho (54 m/s at 80 m) stays below about 1%.
2. **Make the blade-onset curve consistent with ESSL DoD1 (50/60 m/s).** If confirmed, Jacksboro (51 m/s) points the same way.
3. **Replace the EF-midpoint tornado input** with radar-derived or modelled hub winds where available. Otherwise use the EF lower bound with a stated bias, and cut the tornado D50 shift, since the base curve explains most of the misfit.
4. **Use 0.11 (IEC) as the default height-bridge exponent** instead of 1/7, or require a site value. The 2020 tall tower suggests even lower exponents in convective gusts.
5. **Add a numeric yaw or control-loss state.** The Carnegie Mellon paper gives about −20% on the median.

**(c) Questions needing more research or data**

1. The Greenfield turbine-level winds at hub height, and the time of failure for each turbine. Ask the BEST radar team (University of Alabama in Huntsville). The Engineering Failure Analysis 2026 Greenfield paper may hold them.
2. The Highmore 2026 farm: which turbines collapsed vs lost blades, the IEC class, and the operator's count. Ask the owner, the SD PUC or the NWS Aberdeen final survey.
3. Values for the US EF-scale turbine damage indicator (DI 30), once the ASCE/SEI/AMS standard is published. Ask NIST or the ASCE committee.
4. Insurer turbine losses split by wind peril and turbine class. Ask GCube or the IMIA working group. None is public.
5. Share of THE TEAM's modelled loss from this pair, to set refit priority. Ask DP or SJ.

## 7. Pages still to check

All are in the Pages_to_check sheet. The main ones:

- **web.archive.org** (blocked for researchers; each load needs JL's approval): Caithness CWIF yearly accident tables, including the 2017 version behind the collapse review.
- **Paywalled:**
  - Engineering Failure Analysis 2026 Greenfield turbine paper
  - Natural Hazards 2023 German tornado-turbine damage speeds (used by v2)
  - Wind Energy 2017 Buffalo Ridge full text
  - PNAS 2012
  - JWEIA 2015 Usagi forensic paper
  - Jacksboro survey (ResearchGate)
- **Chart only:** PNNL-33587 turbine fragility figures; WES 2026 Table 1 supplement (xlsx).
- **Preliminary or interactive:**
  - NWS Aberdeen Highmore page (will change)
  - NWS Damage Assessment Toolkit Greenfield points (are the "EF2" points the turbines themselves?)
  - SD Mesonet gust averaging

## 8. What the coordinator verified vs what was taken from researchers

**Verified by the coordinator:**
- **Re-opened in the browser or by fetch:**
  - BAMS Dec 2025 radar passage
  - ESSL IF-scale v1.0 Table 12 and the §2.4 wind definition. This corrects B's "near-ground" reading: the speeds are at the height of damage.
  - NASA Greenfield page
  - NWS 2020 derecho tall-tower values
- **Recomputation:**
  - All 122 v1 fit rows
  - An independent v1-vs-ESSL comparison
- **Repo checks:**
  - workbook cells (Hazard_Metadata C6–C7, Wind_Base_Curve_Fit E8, Value_Link, Sources)
  - artifact source IDs
  - repo-wide grep for unused sources

**Taken from Researcher A** (A reports reading the source; the coordinator did not re-open):
- Highmore page and mesonet height
- Carnegie Mellon parameters
- Usagi post-mortem quote
- Maemi survey
- ICE review table
- BSEE TAP 633
- ARIA 50913
- AP and operator Greenfield counts
- NREL Cost of Wind Energy Review split
- RenewEconomy derecho note
- the v2 values in the Fit sheet

**Repo summary only:** Jacksboro (51 m/s, 4 of 4), the German damage speeds, Buffalo Ridge winds.

**Needs a human look:**
1. Highmore: verified damage count and the turbine class.
2. Whether the NWS "EF2" points at Greenfield are the turbines themselves. If so, using them as a check is circular.
3. The height of the 65/69 m/s radar winds relative to the hubs.

---

**Reuse for later cells in this track:**
- For tropical_cyclone_wind × wind: the Usagi, Maemi and Saomai post-mortems, the WES 2026 review table, the Carnegie Mellon fragility, the PNNL figures and the PNAS 2012 paper.
- For tropical_cyclone_wind × wind and × BESS: the height-bridge and gust-basis findings (1/7 vs 0.11 vs measured).

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/wind_tornado_wind/current/wind_tornado_wind__model_v1_0__docs_r4__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Blade | `WT_BLADE_STRUCT` | 🔴 | 0.173 vs 0.174 (BLADE row) | 🟢 | 🔴 | ESSL IF table: blade broken at 50 m/s vs v1 ≤0.02; Jacksboro 4/4 blades shredded at ~51 m/s (repo summary); anchor matches a town-area EF4 estimate, not a hub wind (§1, §3 LM01, §4). Value: Matches the BLADE row. JL's 0.208 is rotor + pitch (blade 0.174 + hub 0.026 + pitch 0.008); hub and pitch (0.034) have no curve. |
| Tower | `WT_TOWER_STRUCT` | 🔴 | 0.169 vs 0.170 | 🟢 | 🔴 | Greenfield radar: all turbines at ≥69 m/s toppled vs v1 0.03–0.38; ESSL collapse at ≥70 m/s vs 1–12%; Usagi 8/25 vs 0.013 (§1, §4). Value: Matches. |
| Nacelle (gearbox, generator, yaw) | `WT_NACELLE_CONSEQ` | 🟡 | 0.345 vs 0.209 (NACELLE: structure 0.047 + drivetrain 0.145 + yaw 0.017); 0.163 for the named gearbox/generator/yaw | 🔴 | 🔴 | Untested: the report has no nacelle outcome; consequential to blade/tower failure, may double count (catalogue). Value: +65% vs list; review found NREL CWER 2024 nacelle module 477/1,623 = 0.294 (which also holds power electronics) (LM24). Served: Hazard's range page sums the cell shares (0.749) and so uses 0.345 (JL). |
| Foundation (overturning) | `WT_FOUNDATION_OT` | 🟡 | 0.062 vs 0.074 | 🔴 | 🔴 | Untested: no foundation outcome in the report. Value: −16%; does not reproduce from CWER 2024 (120/1,623). |
| Power electronics (opt-in, not in default aggregate) | `WT_POWER_ELEC_ACCEL` | 🔴 | 0.037 vs 0.084 (list row is CWER "nacelle electrical assembly") | 🔴 | 🔴 | D50 at r = 1.2 conflicts with its own cited source, which says thresholds are likely exceeded at cut-out (25 m/s) (LM15, listed as minor in the report). Value: −56%; does not reproduce. JL's note calls the 0.084 row pad electrical; the list labels it nacelle electrical assembly. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Default IEC Class II (Greenfield turbines were Class III) | Tower at 69 m/s: 0.10 (II) vs 0.38 (III) (§5) | all five |
| EF-midpoint tornado input is circular (LM08) | Greenfield as EF4 gives tower ≈1.0; radar winds give 0.05–0.38 | all five (tornado mode) |
| Default 1/7 height bridge (×1.346 to 80 m) vs IEC 0.11 (×1.257) vs measured 1.154 (LM05) | Hub wind too high from 10 m inputs | all five |
| Tornado D50 shift −0.05 to −0.12 cites sources that give no shift (LM04) | Small, unsupported | all five |
| Operating, feathered and yaw state are flags with no number (§5) | Control loss is a first-order driver | all five |
| No cascade rule between blade/tower and nacelle | Summing can double count | nacelle, blade, tower |
| Default aggregate shares sum to 0.749 vs 0.627 on the list for the same four parts | Served loss ~19% higher at equal DR | blade, tower, nacelle, foundation |
| SCADA, collection, substation, civil, hub and pitch have no curve | Not covered | ⬜ rows |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened. The value findings for this cell were first checked by JL on 30 Nov; I re-read the same files and confirm them, with the corrections noted in the table.


---

## Charts and archives pass, 2026-11-30

Targeted pass only. I did not re-claim the cell or redo the review, and I ran no new field-event searches or outside checks. I did this pass myself, without sub-agents. New rows are in the data file (`wind_tornado_x_wind_review.xlsx`, Data sheet), below the marker line "Charts and archives pass, 2026-11-30". Screenshots and the downloaded table are in `evidence/charts_archives_2026-11-30/wind_tornado_x_wind/`.

**Result in one line:** no new evidence changes the cell's red grade. Four findings matter:
- The WES 2026 typhoon table (final version) weakens the review's line that "the typhoon proxies point the same way" for the tower.
- That table also adds one typhoon point (Dujuan 2003) that strongly supports lowering the blade onset.
- CWER editions show that the v1 value shares mix editions and denominators.
- One v2 source label is wrong (TOR-S008).

### What was opened

| Item | How | Result |
|---|---|---|
| WES 2026 Table 1 (final, 3 Aug 2026) | Downloaded the table's own XLSX from the article page and opened it. Footnote symbols taken from the full-text XML. The table is only an image on the HTML page. | Read in full (12 rows). The References column is empty in the XLSX. |
| PNNL-33587 (Oct 2022) Figs. 8, 10, 11 | Opened the PDF in the browser and read the figure images | Fig. 11 measured. Figs. 8 and 10 are seismic. |
| CWIF accident summary, archived | web.archive.org index listing: 42 distinct versions of `accidents.pdf` (Dec 2008 to Aug 2021) and 34 of `fullaccidents.pdf`. Opened the Dec 2017 snapshot ("to 30 September 2017") pages 1–4 as screenshots. | Yearly tables read. Compared with the 2021 and 2024 SAS versions. |
| v1 sources that are updated in place: DOE severe-weather page, Rice page, Simis IEC page, NWS EF page, ESSL IF-scale PDF | web.archive.org index listings. First and latest snapshots of DOE and Rice compared as text. | DOE and Rice unchanged. Simis formulas could not be read from the archive text (rendered maths). NWS EF page not compared. ESSL has only one archived copy (v1.0, Jul 2023). |
| NWS Aberdeen Highmore page (preliminary) | First (14 Jul 2026) and latest (5 Oct 2026) snapshots compared | Text unchanged |
| NREL Cost of Wind Energy Review (value shares cite it with no edition) | 2019, 2020, 2022 and 2024 editions, read with the fetch tool | See "Value shares" below |
| v2 TOR-S008 (AMS EF-scale revision paper) | Fetch tool on the PDF | No turbine degrees of damage in it |
| v2 TOR-S003 BAMS p.776 turbine map | Opened the image at 100% and 300% | Too coarse to read |
| v2 TOR-S007 Natural Hazards 2023 Table 3 and Fig. 7 | Publisher page | Paywalled; not opened |

### Values found

**1. WES 2026 Table 1 (typhoon proxy, final version).** Footnotes, quoted exactly: "** 3 s gust. ‡ Instantaneous maximum wind speed. † Estimated maximum gust at turbine site from numerical simulation." The v1 values below are my recomputation from the artifact, using the straight-line mode for Classes I / II / III. They are a proxy check only: these are typhoons, and the turbine classes are not stated.

| Event | Turbines | Wind | Damage | v1 at that wind | New? | Differs from review data? |
|---|---|---|---|---|---|---|
| Dujuan 2003 | 25 × 660 kW | 57 m/s ‡ | blades on 9; no tower collapse | blade 0.001 / 0.006 / 0.028; tower 0.001–0.013 | **yes** | n/a |
| Saomai 2006 | 28 (250–750 kW mix) | >80 m/s ** (lower bound) | blades 15; **towers 3; foundations 2** | tower 0.024 / 0.18 / 0.62 | no | **yes**: the review counted "about 5/28 collapsed" from the article text ("collapse of five towers") |
| Maemi 2003 | **6** × 400–500 kW | **90 m/s †** (simulated, at the turbine site) | **towers 2; foundation 1** | tower 0.11 / 0.59 / 0.93 | no | **yes**: the review used DPRI's 7 turbines, 3 collapsed, with station gusts of 74–87 m/s |
| Usagi 2013 (10–15 km from the track) | 25 × 660 kW | 75.8 m/s ** | blades 11; towers 8 | tower 0.013 / 0.094 / 0.40 | no | label only: the post-mortem calls 76 m/s a hub estimate, not a 3-s gust |
| Usagi 2013 (60–70 km) | 33 × 1.5 MW | not reported | blades 2; tower 1 | — | yes | — |
| Rammasun 2014 | 33 × 1.5 MW | not reported | blades 15; towers 13 | — | no | no |
| Jangmi 2008 | not given | 53.4 m/s ‡ | blade and tower damage (no counts) | tower ≤0.006 | yes | — (untestable) |
| Megi 2010 | 85 (mix) | not reported | blade 1; tower 1 | — | yes | — |
| Ragasa 2025 | 5 | >60 m/s ** | blades yes; no collapse | tower 0.001–0.024 | yes | — |
| Maria 2017 | — | — | table: no tower collapse. Article text: Punta Lima had "collapsed towers" | — | no | the source contradicts itself |

**2. PNNL-33587 Fig. 11** (citing Zuo et al. 2020, offshore turbine blades, parked). The x-axis is "mean wind speed at the hub height". The damage states are blade-displacement limit states ("ultimate limit states and serviceability"), not repair damage.
- **How it was read:** measured from the curves, calibrated on the printed axis ticks. Blade #1: 9.56 px per m/s and 172 px per 1.0, at 125% zoom. The text prints no median to calibrate against. Reading error is about ±0.5 m/s.
- **Blade #1:** DS1 reaches 50% at about 20.8 m/s. At 25 m/s: DS1 0.95, DS2 0.48, DS3 0.10, DS4 0.01.
- **Blade #2 (#3):** DS1 reaches 50% at about 19.4 m/s. At 25 m/s: DS1 0.99, DS2 0.67, DS3 0.17, DS4 0.02.
- **Figs. 8 and 10:** seismic. Fig. 8's x-axis is Sa(T,5%) in g; Fig. 10 uses PGA. Out of scope.

**3. CWIF summary to 30 Sep 2017** (snapshot 13 Dec 2017; screenshots verified by me).
- **Totals:** 2,159 accidents in all; structural failure 194; blade failure 375; fire 312.
- **Definition of structural failure:** CWIF says it "mainly concerns storm damage to turbines and tower collapse. However, poor quality control, lack of maintenance and component failure can also be responsible." So it is a pooled bucket.
- **Structural failures by year:** before 2000: 15; then 2000–2017: 9, 3, 9, 7, 4, 7, 9, 13, 9, 16, 9, 13, 10, 14, 13, 12, 11, 11 (2017 to Sep). These add up to 194.
- **Later versions revise the yearly counts.** I read the 2021 and 2024 SAS versions with the fetch tool, not by eye.
  - Structural failures: 2013 goes from 14 to 15. 2017 goes from 11 to 14 (Dec 2021 version) to 15 (Dec 2024 version).
  - Blade failures: 2013 goes from 35 to 37.
  - Total accidents: in the Dec 2024 version, 2020 is 731 and 2021 is 766. The Dec 2021 version gave 316 and 174 for the same years. So total counts cannot be compared across versions.
- **Within the 2017 PDF itself,** the page-1 bar chart shows 2017 at about 84. I measured this on the printed axis and checked the calibration against the 2016 bar (about 162 measured vs 164 in the table). The table says 153. The chart was not updated.
- **The 2018 collapse review** ("CWIF 2017", 47 cases, 70 towers) used a filtered subset. It cannot be rebuilt from this summary.

**4. Pages updated in place.**
- **DOE severe-weather page:** "sustained winds of 112 mph and peak 3-second gusts of 156 mph". The figures are the same on 18 Jul 2024 and 20 Nov 2026. Only the URL moved, from /eere/articles/ to /cmei/wind/articles/.
- **Rice page:** 64% / 48% / 37% at the 25 m/s cut-out. Unchanged from 2023 to 2026.
- **NWS Highmore page:** unchanged from Jul to Oct 2026. It still says the 131 mph gust is unverified ("should it be officially verified") and gives no turbine count.

**5. Value shares (CWER editions).** v1's shares are 0.173 blade, 0.169 tower, 0.345 nacelle, 0.062 foundation and 0.037 power electronics. They cite "NREL CWER" with no edition.
- **Blade and tower** reproduce the 2024 physical base: 282/1,623 and 276/1,623.
- **Nacelle does not.** Nacelle as a share of total CapEx is:

  | Edition | Nacelle / total CapEx | Note |
  |---|---|---|
  | 2019 | 488/1,436 = 0.340 | |
  | 2020 | 508/1,462 = 0.347 | Fig. 1 chart label: 35.0% |
  | 2022 | 424/1,750 = 0.242 | 0.294 of the physical base |
  | 2024 | 477/1,968 = 0.242 | 0.294 of the physical base |

  So v1's 0.345 matches the 2019–2020 share of total CapEx, not the 2024 physical base the other parts use.
- **Foundation 0.062 and power electronics 0.037** match the 2024 installed shares (÷1,968) of Foundation (0.061) and Electrical infrastructure (0.037). That last row is plant collection and substation, not the converter.
- This is **my arithmetic, not confirmed** in the repo. It suggests the shares mix editions and denominators. It explains LM24 and the part-grade value mismatches.

### Label errors found in this pass

1. **Saomai: the review used "five towers collapsed".** WES Table 1 splits this into 3 tower collapses and 2 foundation failures. The article text pools them (pooled number).
2. **Maemi: the review's wind and counts come from another version.** It used DPRI (7 turbines, 3 collapsed, 74–87 m/s station gusts). The final WES table gives 6 turbines, 2 towers plus 1 foundation, and 90 m/s simulated at the site. The WES text itself says 74 m/s.
3. **v2 register, TOR-S008:** the register says the source permits "proposed commercial-turbine DODs as an engineering prior". The paper lists only "30 Wind Turbines (WT)" as a damage indicator (Table 4), with no degrees of damage and no speeds.
4. **Review Pages_to_check, PNNL-33587:** it called these "turbine wind fragility curves", with medians to read. Read now, they are offshore blade displacement limit states below cut-out, not damage fragilities. They should not be used as an anchor.
5. **v1 value-share source:** no CWER edition is stated, and the shares do not come from one edition or one denominator (see 5 above).

### Possible refits (described only; nothing fitted)

- **Tower midpoint.** In the review, the typhoon proxies (Usagi, Maemi, Saomai) were one of four independent lines pointing to a lower tower midpoint. With the final WES values:
  - Maemi is consistent with v1 at Class II (0.59 vs 2/6) and only weakly low at Class I (P(≥2 of 6) = 0.13).
  - Saomai is consistent at Class II and mildly low at Class I (P(≥3 of 28) = 0.03, and >80 m/s is only a lower bound).
  - Only Usagi still contradicts v1 at Classes I and II.

  The tower refit therefore rests mainly on Greenfield and the ESSL table, which are unchanged. The typhoon line should be described as "mixed, depends on class".
- **Blade onset.** Dujuan 2003 is new: blade damage on 9 of 25 turbines at 57 m/s instantaneous, where v1 gives at most 0.028 (P ≤ 2×10⁻⁸ for every class). This adds a typhoon point to ESSL DoD1 (50 m/s) and Jacksboro (about 51 m/s) for refit (b)2. Caveats:
  - "blade damage" may include partial damage;
  - the wind height is not stated;
  - the turbine class is not stated.
- **Value shares.** Re-basing nacelle, foundation and power electronics to one edition and denominator would change served loss, not the damage curve. For example, with the 2024 physical base the nacelle is 0.294 including nacelle electrical, or 0.209 for the list's NACELLE row.
- **PNNL and CWIF:** no curve effect. CWIF is frequency context with pooled causes and no winds or denominator. PNNL is a different endpoint, wind measure and asset.

### Why these were missed before

| Item | Why it was missed |
|---|---|
| WES Table 1 | Chart only: the table is an image on the HTML page. The review used the preprint table (rebuilt by a fetch tool) and the article text. |
| Saomai count | Pooled number |
| Maemi | Differing versions (DPRI, the preprint, and the final WES table) |
| PNNL | Chart only |
| CWIF | Replaced page; its 2017 chart is also stale |
| CWER | Yearly report with no edition stated; the 2020 percentages are chart labels only |
| TOR-S008 | Wrong label |

### Still could not be opened, and why

- **Other CWIF versions on web.archive.org** (13 year-end summaries and 34 full-table versions). Every load and every action on that site needs JL's approval, and reading inside the page with an outside PDF reader was refused. The snapshot IDs are in the status file.
- **BAMS p.776 turbine map:** the embedded image is too coarse. The original figure would have to come from the authors (UAH BEST team).
- **Natural Hazards 2023 Table 3 and Fig. 7:** paywalled.
- **Jacksboro Table 7:** on ResearchGate, not reachable.
- **Engineering Failure Analysis 2026:** paywalled.
- **Simis IEC page:** the formulas are rendered maths and could not be read from the archive text.
- **NWS EF page:** 13 versions, not compared (low priority).
- **ESSL IF-scale:** later versions not checked on the ESSL site.

### Verified by me vs taken from a tool summary

**Verified by me:**
- by looking at screenshots: the PNNL figures, CWIF Sep 2017 pages 1–4, and the BAMS map;
- by opening the file: the WES XLSX, plus its footnotes and text from the XML;
- by reading archived page text: DOE, Rice and Highmore;
- the web.archive.org index listings;
- all v1 values and binomial probabilities, recomputed from the artifact parameters.

**Taken from fetch-tool summaries** (not checked by eye):
- the SAS Dec 2021 and Dec 2024 yearly tables;
- the CWER 2019, 2020 and 2022 figures (the 2024 figures match the repo workbook);
- the AMS EF-scale paper's contents;
- the Springer paywall status.

**Confidence:** unchanged, red. The worst parts (tower and blade) still fail against Greenfield, ESSL and Jacksboro, none of which changed in this pass.
