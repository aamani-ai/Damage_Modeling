# Wildfire × solar — evidence-completeness review

Date: 30 Nov 2026 · Track: wildfire · Repo reviewed: `aamani-ai/damage_modeling` main @ `646836a` (24 Nov 2026) · Model: v1.0 docs r3 (runtime), docs r4 (human docs)
Data file: `wildfire_x_solar_review.xlsx` (sheets: Curve, Fit_RF, Fit_Events, Physics, Data, Labels).

## 1. Verdict — **yellow**

The curve does what its documents say. All ten failure-unit tables are the Damage team's judgment (T4), and the docs say so plainly. I recomputed the whole-plant values from the ordinate table and value weights, and they match the README to four decimals. The 100 MW worked example also checks. The cell's own lab, guidance and cost sources say what the cell claims, including the DOE/FEMP infrared/EL advice, which sits in a collapsed section of that page.

It is not green, for three reasons:

1. **The "field check" text in `SOURCES_TO_CURVES.md` has two unsupported statements.** "A 20 MW plant in Kern County lost more than 100,000 modules" has no source in any register. The only public account says the contractor assessed "the remains of 1,000 modules". The "two Australian plants, fire burned around their fences, no damage" also has no source.
2. **A published benchmark on the same axis was never used.** Wildfire risk assessments give expert response functions by the same six FSim flame-length classes. The California pilot (2022) has a "Power Plants" row (0, 0, 0, 10, 20, 30 % loss) and a "Substations" row. The curve's whole-plant value is about twice that at class 6 (58 % vs 30 %), and its MV equipment value is 70 % vs 30 %. Both sides are expert judgment, so this is a disagreement to explain, not proof of error.
3. **The few real events sit at both ends of the curve, or beyond it.** A 1 MW plant overrun by forest fire in Korea (2025) lost about 91 % of its modules (headline count) and its whole electrical room. Both are above the curve's class-6 caps (modules 65 %, MV 70 %). A French 11 MW plant with a 50 m cleared perimeter lost about 0.23 % of its modules in a 5,000 ha fire. That fits the curve only at class 1, which shows the site-clearance blind spot the cell already admits.

Nothing found contradicts the curve beyond what one-off events and expert disagreement allow. The curve is usable for screening as labelled. The documentation should be fixed, and the curve should be compared with the same-axis benchmarks.

## 2. Sources found vs sources used (gap list)

The cell lists 38 sources plus 3 repository rules: 24 in the v0.1 register and 17 in the r2 addendum. None gives a solar loss at a known flame class, and the cell says so. Evidence found in this review that the cell does not use:

| Not used | What it gives | Why it may matter |
|---|---|---|
| **Pyrologix, California Wildfire Risk Pilot, 9 May 2022**: Table 6 p.21 (Power Plants, Substations), Table 4 (comm sites), Table 5 (transmission) | Expert loss by FIL1–6, the same axis as the curve. Power Plants and Substations both 0, 0, 0, −10, −20, −30 | The only published same-axis numbers for power assets; an outside bracket for the plant and MV curves |
| **PNW Quantitative Wildfire Risk Assessment 2017**: Tables 6 and 9 | Comm sites −10, −30, −60, −80, −100, −100; HV and LV transmission | Bracket for SCADA (small electronics), steel structures and cable |
| Montana WRA 2020; RMRS-GTR-315 (2013) Table 18 | Comm sites, power lines (researcher-read) | Shows how widely expert RFs vary for like assets |
| Trévillach, France, 4 Jul 2026 (pv magazine) | 11 MW; ~100 of 43,500 modules; 50 m cleared perimeter; fence to replace | Only event with a module count and a known site control |
| Uiseong, Korea, Mar 2025 headline (already a cited source, #24) | "5,000 modules burned" of 5,500; electrical room melted | The usable count was not recorded |
| California Valley Solar Ranch, 5 Jun 2019 | 250 MW; panels not damaged; 84 % capacity offline; poles and cables replaced | Low-intensity grass fire inside a plant: near-zero module loss |
| Kern County 20 MW, 2020 (DEPCOM, Utility Dive, 8 Nov 2021) | "assessing the remains of 1,000 modules"; site first looked destroyed | Real source for the event the repo misquotes |
| Wellington North NSW Dec 2025; Beryl NSW Apr 2023; Finley NSW | Grass fires under panels; limited damage | Fits low classes |
| kWh Analytics Solar Risk Assessment 2026 (via PV Tech, 13 May 2026) | Fire is the 2nd-largest loss driver; fire losses run from "zero" to "as much as 80% of the total asset value"; only 4 % of PV fire incidents are in high-wildfire-risk areas | Real fire losses go past the curve's class-6 installed value (45.7 %), though most of these fires start inside the plant |
| IEA PVPS T13-33 Fig. 37 (already cited, #22) | Chart only: relative cost (incurred share ÷ claim-count share) ≈ Fire 1.5, Flood 2.1, Hurricane 2.2, Hail ≈ 36. Measured from bars, ±0.3 | Average fire claims are only ~1.5× the average claim, against ~36× for hail |
| GCube 2021 "Hail or High Water" (news summary, researcher-read) | ~50 % of extreme-weather solar claims were wildfire | Frequency side, not severity |
| Solar Power World, Aug 2020 (PVEL author) | Field damage: warped torque tubes, embrittled steel, melted inverter enclosures and junction boxes | Racking is not low-risk in a burn-over |
| Severino et al. 2023 (Chile substation) | Ignition probit vs incident heat flux | A method for a future equipment-level bridge |

## 3. Label errors

Full list in the *Labels* sheet. The important ones:

1. **`SOURCES_TO_CURVES.md` line 151, Kern County "lost more than 100,000 modules".** No register entry. The only source found ([Utility Dive / DEPCOM, 8 Nov 2021](https://www.utilitydive.com/spons/fight-fire-and-rise-above-floods-minimize-the-revenue-impacts-of-natural-d/609485)) says "assessing the remains of 1,000 modules" and gives no destroyed count. The repo's number is 100× larger and says "lost" where the source says "assessed".
2. **Line 151, "two plants in Australia … around their fences … no damage".** No source. The Australian reports found describe fires inside plants with limited damage.
3. **Line 153, "the outside check … turned out to be circular".** No pointer to where this was found; could not be checked. Needs a human look.
4. **#22 IEA PVPS T13-33.** Wrong title: the real title is "Operational and Economic Impacts of Extreme Weather on Photovoltaic Power Plants", Dec 2025. The entry also says "gives no number", yet Fig. 37 (p.57) has chart-only numbers. The repo's own claim register points to "section 8.3 and Figure 37" without reading the chart.
5. **#24 Yonhap/Uiseong.** Records 5,500 modules (plant size) but not the headline "5,000 modules burned". The article does not reconcile the two numbers.
6. **#7 Zhang 2022.** "One 9 mm lab cable ignited at 16.24 kW/m²": 16.24 is a calculated critical value below the lowest flux tested (20 kW/m²), and the cable is XLPE power cable, not PV DC cable.
7. **#27 FM DS 7-106.** Says "gives no number", but §2.1.7.4.1 gives vegetation ≤ 6 in. (150 mm). No fence recommendation was found in the text I read.
8. Minor: #20 puts the repo workbook and the NREL data submission under one entry. `VALUE_LINKAGE` tags cost weights as "T2 public lab standard or physics".

Checked and correct: Yang 2015 (26 kW/m² critical heat flux; 28–45 kW/m² tested; ≥2 repeats); DOE/FEMP ("generally destroyed"; IR and EL imaging in the collapsed "Imaging" section; page last updated 8 May 2026); NEMA GD 2-2016 (electronics replaced; no inverters named); FM DS 7-106 "Interim Revision April 2026"; FSim 3rd edition (2023) class edges; the value weights against the repo workbook (2024 USD/kWdc, 100 MWdc single-axis tracker).

## 4. Fit check (tables in *Fit_RF* and *Fit_Events*)

**Against same-axis response functions** (curve minus source, as loss fractions):

| Curve unit | Source row | c4 | c5 | c6 |
|---|---|---:|---:|---:|
| Whole plant (physical) | CA 2022 Power Plants | +1 pt | +10 pts | **+28 pts** |
| MV transformer/switchgear | CA 2022 Substations | +2 | +15 | **+40** |
| SCADA | CA 2022 Comm sites (grass) | +15 | +40 | **+60** |
| SCADA | PNW 2017 Comm sites | −55 | −40 | −10 |
| Racking/trackers | CA 2022 HV transmission (steel) | −28 | −42 | −35 |

How to read this: the curve sits inside the spread of expert opinion for small electronics. It sits well above the only published "power plant" and "substation" rows at classes 5–6, and well below steel-structure rows for racking. No source row is solar-specific, so every class mapping is "same axis, different asset" (assumed comparable).

**Against events** (class at the plant is never known, so it is assumed):

| Event | Observed | Curve at assumed classes | Result |
|---|---|---|---|
| Uiseong 2025, modules | 5,000/5,500 = 90.9 % | 32–65 % (class 5–6) | **above** the curve's maximum |
| Uiseong 2025, electrical room | total | 35–70 % | **above** |
| Trévillach 2026, modules | 100/43,500 = 0.23 % | 0.2 % (c1) to 65 % (c6) | fits only if read as class 1; a 5,000 ha brush fire suggests higher |
| CVSR 2019, modules | 0 | 0.2–1 % (c1–2) | consistent |
| kWh SRA 2026 worst fire loss | 80 % of asset value | class-6 installed 45.7 % | above (mostly fires that start inside the plant) |

**Physics** (*Physics* sheet): Byram converts the class edges to about 90, 400, 960, 1,800 and 4,350 kW/m of fireline intensity. The lab data show modules need about 15 minutes at 28 kW/m² to ignite, while cable needs about 1.5 minutes at 20 kW/m². That supports near-zero module values at classes 1–2 and cable ranking above modules. It gives no class value.

## 5. Field check

- The real events split into two groups. Grass fires inside or near maintained plants (CVSR 2019, Beryl 2023, Finley, Wellington North 2025, Trévillach 2026) cost few or no modules and mostly hit cable, poles and fences. Forest or brush fires overrunning a plant (Uiseong 2025; Kern County 2020 "looked … destroyed") come close to total loss. The curve's single class-6 table blends the two. In particular, its 65 % module cap is below the one forest-overrun count found.
- Ordering of units: cable ≥ SCADA > combiner > inverter > MV > civil > racking > grounding > foundation. The lab ignition times back cable above modules, and NEMA backs electronics above liquid-filled transformers. Field reports of warped torque tubes and embrittled steel suggest racking at 25 % in class 6 may be low. No source orders SCADA, combiner and inverter, and the cell says so.
- Other wildfire cells: wildfire × wind `WWV1_PAD_ELECTRICAL` equals solar MV, `WWV1_GSU_PROTECTION_CONTROL_DC` equals solar SCADA, and wildfire × BESS `BWF-P09` PCS equals solar inverter. The wind cell calls the match an "audit fingerprint only". In practice, three cells share one set of judgment numbers, so none checks another, and a change here should be weighed for all three.

## 6. Findings, sorted

**(a) Quick documentation fixes**
1. Replace the Kern County sentence with what the source says ("2020 fire; contractor assessed the remains of 1,000 modules; no destroyed count published"), cite the Utility Dive / DEPCOM page, and add it to the register.
2. Source or remove the "two Australian plants" sentence. If kept, use the real events (Beryl 2023, Finley, Wellington North 2025) with links.
3. Add a pointer for the "circular outside check" statement.
4. Fix the IEA T13-33 title, and record Fig. 37's relative-cost values as chart-measured (≈1.5 for fire vs ≈36 for hail).
5. Record the Uiseong headline count (5,000 of 5,500) and note the headline/body mismatch.
6. Reword the Zhang 2022 sentence (calculated critical heat flux, XLPE power cable). Record the FM 7-106 vegetation height (6 in. / 150 mm).
7. Split #20 into the repo workbook and the NREL submission.

**(b) Refits possible now with the data found (described only, not done)**
1. Bracket the MV and whole-plant class 5–6 values with the CA 2022 Power Plants/Substations rows (20–30 %) and the comm-site rows (40–100 %). Then either move toward the middle or state why solar should sit above "Power Plants".
2. Split class 6 (or add a selector) by fuel type around the site, forest/brush vs grass. Uiseong suggests module and MV loss near 90–100 % in a forest overrun, above today's 65 % and 70 % caps.
3. Use Trévillach 2026 (50 m clearance → 0.23 % modules lost in a large fire) as the first qualitative anchor for the site-clearance selector the cell already plans.

**(c) Questions needing more research or data**
1. What FSim class distribution sits at the pixels of the US events (CVSR 2019, Kern County 2020, Kings County 2023)? The Hazard team (DP or SJ) can pull FLP1–6 at those coordinates.
2. Which Kern County plant was it, and how many modules were destroyed? DEPCOM or the plant owner could answer.
3. What severity per fire claim, split into exogenous wildfire vs equipment-origin fire? GCube and kWh Analytics have portfolio data; the full SRA 2026 sits behind DocSend.
4. How was the "Power Plants" response function set, and what asset types were in it? Pyrologix (workshop of 12 Feb 2022) could answer.

## 7. Pages still to check

- Cohen 2000 PDF ([treesearch 4688](https://research.fs.usda.gov/treesearch/download/4688.pdf)): blocked to automated access; "70 kW/m² at 10 m modelled, 46 measured" not verified.
- NREL/NLR data catalog ([doi 10.7799/3009689](https://doi.org/10.7799/3009689)): "Temporarily Offline" on 30 Nov 2026; checked against the repo workbook only.
- Not opened: Wang 2025 (8–15 kW/m²), Zhao 2026, Bedon & Wang 2026, Frankman 2012 ("about tenfold"), Butler 2010, Mueller 2018, Modarres 2024, KIEE Jang 2026.
- Maeil Business ([pulse.mk.co.kr 11403773](https://pulse.mk.co.kr/news/english/11403773)): site blocked.
- kWh Analytics SRA 2026 full report ([DocSend](https://docsend.com/v/bk8f3/2026-solar-risk-assessment)) and its fire charts; SRA 2023–2025 wildfire sections (pv-magazine-usa redirect loop; web.archive.org copies not tried).
- IEA T13-33 Fig. 37 at higher resolution, or the GCube 2023 "HAIL NO!" original, to replace the bar measurements.
- Insurance Insider "$25mn–$28mn" Californian solar wildfire loss (paywall).
- FM DS 7-106 full PDF, to confirm there is no fence recommendation.
- RMRS-GTR-315 Table 18 rows (read by the researcher only).
- DOE/FEMP archived versions: not needed. The page was last updated 8 May 2026, before the cell's access date of 9 Jul 2026, so the live page is the version the cell used.

## 8. What was verified, and by whom

- **Coordinator (me), re-opened:** Utility Dive/DEPCOM text; Pyrologix CA 2022 Tables 4–6; PNW 2017 Tables 6 and 9; GTR-315 p.11 illustrative row; Yang 2015 (full text in browser); Zhang 2022 (full text in browser); DOE/FEMP (browser, including the collapsed section); NEMA GD 2 and FM DS 7-106 (fetch summaries of the PDFs); IEA T13-33 §8 text and Fig. 37 (chart read in browser; values measured from bars); Yonhap/fnnews Korean text; Trévillach (now.solar republication); PV Tech on kWh SRA 2026; FSim edition pages; the repo value workbook. I also recomputed every curve and plant value with formulas.
- **From Researcher A's blind search only (not re-opened):** CVSR 2019 "panels were not damaged" and $8–9M; Montana 2020 and GTR-315 Table 18 rows; GCube 2021 ~50 %; Solar Power World 2020; kWh "84 % equipment-driven".
- **Process gaps:** the session was interrupted (model change). Researcher A's work survived only as step 1 (the blind search). Researcher B's independent blind search was lost, so coordinator check 4 (compare B with A) was not done. I did steps 2–7 myself. Australian event statements come from search snippets, not opened pages.


## 9. Follow-up, 30 Nov 2026

This run filled the gaps the first run left. It did not redo the review. Confidence stays **yellow**; the reason is at the end of this section. The new rows sit below a yellow "Follow-up 2026-11-30" line in the *Fit_RF*, *Fit_Events*, *Data* and *Labels* sheets. A new sheet, *Check4_ResearcherB*, compares B's source list with this report.

### What changed

1. **The "only same-axis benchmark" claim in §2 and §6(b) was wrong (my error).** Two older US Forest Service sources give power plants a response on the same flame-length axis:
   - GTR-235 (Calkin et al. 2010), RF14
   - Thompson et al. (2011), RF8

   Both give power plants 0, 0, −80, −80 % for Low, Moderate, High and Very High. Their class edges (2, 6 and 12 ft) fall on FSim class edges, so they map exactly to c1, c2–3, c4–5 and c6. Their stated reason is that "only high to very high flame length causes damage … damage, when it occurs, is generally substantial."

   Published expert opinion at class 6 therefore runs from 30 % (California 2022) to 80 % (GTR-235). The curve's whole-plant value at class 6 is 58 %, MV equipment is 70 % and SCADA is 90 %. All three sit inside that range or near its top. At classes 4–5 the curve is 50–69 points below GTR-235 and 1–15 points above California 2022.

   So the refit idea in §6(b)1 ("move toward the California row") has no clear basis in the response functions alone. Only real outcomes can decide between the two expert views.
2. **Kern County: the source does not say the modules were destroyed.** I re-read the Utility Dive page in the browser. It is sponsored content by DEPCOM. It says the site "looked initially as if all 200 acres … were destroyed", then "assessing the remains of 1,000 modules, scores of junction boxes and a DC collection system". Later it says "awaiting replacements for destroyed components". It gives no count of destroyed modules and no total module count for the plant.
   - JL's check found that an agent wrote the repo sentence ("lost more than 100,000 modules") in commit 78716b6 (13 Nov). No source exists in either repo.
   - **Hazard is affected too.** Hazard's profile.md (`docs/data_sources/financial_range_solar_wildfire/profile.md`) says "DEPCOM (~1,000 of ~80,000 modules destroyed → 0.3% TIV)". The source supports neither "destroyed" nor "~80,000". The 0.3 % is probably 1,000/80,000 = 1.25 % of modules times the modules' ~26 % share of value (my estimate). **Question for DP:** should Hazard's 0.3 % TIV anchor be kept, re-labelled as "assessed, not destroyed", or dropped?
3. **The "circular outside check" item is closed.** The sentence is at line 155, not 153 as I wrote. JL found its source: Hazard's profile.md calls the 45.70 % band "our OWN curated curve", and `docs/discussion/research/wildfire/wildfire_loss_benchmark_ignition_mix.md` §6 says the same. The fix is to cite those two files at line 155.
4. **The "two Australian plants, fence, no damage" sentence still has no source** in either repo (JL). The blind search found only fires inside Australian plants: Beryl 2023, Wellington North 2025, Cohuna 2023 and Brigalow 2019 (during construction).
5. **New field rows** (*Fit_Events* 8–12):
   - **Newell Road Fire, Washington, July 2023.** The state liaison said initial attack forces "were successful in protecting … the solar farm, and they suffered no damage" (Hermiston Herald, 25 Jul 2023). The fire was stopped before it reached the plant. This shows suppression worked, not how the hardware responds, so it does not test the curve.
   - **Verwood, UK, 2022.** A grass fire inside the site. "A number of the solar panels were damaged" (no count). It burned about 3 % of the site area.
   - **Brigalow, Queensland, 2019.** A rubbish fire in the lay-down area during construction caught "conduits and solar panel boxes".
   - **Ineris / ONF-DFCI (2023).** A French study of 14 fires that started in or threatened PV parks next to forest. "Dans tous les cas analysés, le feu est entré dans les parcs" (in every case the fire entered the park). Outcomes are qualitative only:
     - Hostens 2022: "totalement parcouru" (fully burned over)
     - Rians 2017: a band burned in the core of the park
     - Louchats and Saint-Symphorien 2022: small bands burned
     - one unnamed case: fire crossed almost the whole park

     It gives no module counts. Its ignition threshold for panels is >25 kW/m², from Ineris/CSTB small-scale tests in 2010.
6. **kWh Analytics yearly reports, 2023–2025, read from the web archive:**
   - 2023 has no wildfire or fire-loss section.
   - 2024 has fire text only about BESS fire suppression.
   - 2025 calls fire "the second most costly peril" and says fire losses are "significantly driven by overgrown vegetation". Fire's share appears only in a chart (Fig. 1). I measured the bars against the stated hail values (73 % of $, 6 % of counts): fire is about 17 % of $ losses and 16 % of loss counts (±1 point). So an average fire claim costs about the same as an average claim (ratio ≈1.06), against ≈12 for hail. This agrees with the IEA Fig. 37 reading (fire ≈1.5). All fire causes are pooled. Nothing earlier was lost from these yearly pages.
7. **New physics and code context** (*Data*):
   - NRC fire-PRA cable damage criteria: 6 kW/m² for thermoplastic cable, 11 kW/m² for thermoset. Modules need >25 kW/m². This supports ranking exposed cable above modules.
   - Doerr et al. (2025), soil heating in 55 wildland fires: temperatures "rarely exceeding 300°C below 0.5 cm depth". Buried DC cable should see little damage. Whether the curve's `WSV1_CABLE_EXPOSED` is meant to exclude buried runs is a question for the cell owner.
   - California Fire Code 2025 §1205.5.1: a 10 ft brush-free perimeter, and a maintained surface under arrays.
   - CFA DGMR v4.4: fire breaks ≥10 m, grass ≤100 mm under panels, ≥6 m between panel banks, no unbroken block >25 ha.

   These are natural inputs for the site-clearance selector the cell plans.

### Check 4 (Researcher B vs this report): now done

A fresh sub-agent ran step 1 without seeing any report. It returned 65 entries; the wind search added the GTR-235 and Thompson rows.
- **Read and added by me:** GTR-235 RF14, Thompson 2011 RF8, Ineris/ONF-DFCI 2023, NRC cable criteria, Doerr 2025, California Fire Code §1205.5.1, CFA DGMR v4.4, Verwood 2022, Brigalow 2019.
- **Already covered:** Pyrologix CA 2022, PNW QWRA, GTR-315, Severino, DOE/FEMP, IEC 61730-2, kWh SRA 2026, GCube 2021, Trévillach, Beryl, Wellington North, Solar Power World.
- **Listed as B-reported, not re-opened:**
  - lab and roof-fire reviews (OFR for the UK regulator, Xiao 2025, Sandia HEAF)
  - guidance pages with no numbers that bear on the curve
  - smoke-loss studies (out of scope)
  - cat-model documents, none of which has a ground-mounted solar wildfire vulnerability
  - PV-origin fires (METI Nishi-Sendai 2024, Casas de Don Pedro 2025; out of scope)

The full list with links is in *Check4_ResearcherB*.

### Now verified by me (this run)

| Item | Result |
|---|---|
| Pyrologix CA 2022, Table 6 p.21 | Power Plants and Substations each 0, 0, 0, −10, −20, −30 (scale −100 to 0). Power Plants: 2 % share of relative importance, 3,924 acres mapped. Substations: 4 %, 7,065 acres. All HIFLD plants of every fuel type. |
| Pyrologix CA 2022, Table 4 p.19 | Communication sites by surrounding fuel: tree 0/−10/−20/−30/−40/−50; shrub 0/−5/−15/−20/−40/−50; grass 0/0/−10/−10/−20/−30. |
| How Pyrologix set the RFs | Started from "previous risk assessments", finalised at one virtual workshop on 12 Feb 2022. There is no sample: it is expert judgment. Read from the PDF's text layer in the browser. |
| Montana WRA 2020, Table 9 | Matches the researcher's reading (workshop 19 Dec 2019). |
| Utility Dive / DEPCOM | Wording as quoted in item 2 above. |
| kWh SRA 2023–2025 | Archived PDFs read in the browser. Fig. 1 of 2025 measured from bars. |

### Still unverified

- Hazard's profile.md and the ignition-mix note: JL's reading. I did not open the hazard_modeling repo.
- Commit 78716b6 authorship: JL's check.
- B-reported entries in *Check4_ResearcherB* marked "Researcher B (opened)".
- Verwood's damaged-panel count (not given in the source).

### Pages still to check (updated)

- Cohen 2000 PDF (blocked); NLR data catalog (offline).
- Not opened: Wang 2025, Zhao 2026, Bedon 2026, Frankman 2012, Butler 2010, Mueller 2018, Modarres 2024, KIEE Jang 2026.
- Maeil Business (blocked); kWh SRA 2026 full report (DocSend).
- IEA Fig. 37 at higher resolution, or the GCube 2023 original.
- Insurance Insider $25–28M (paywall).
- FM DS 7-106 full PDF (fence).
- GTR-315 Table 18 rows.
- GTR-235: the rest of the PDF beyond the first 100k characters (the RF tables were inside the part read).
- Ineris 2023: the last third of the PDF (fetch limit).
- **Done this run:** kWh SRA 2023–2025 web-archive copies.

### Confidence: stays yellow

The new response functions remove one reason for yellow. The curve is no longer "twice the only benchmark"; it sits inside a 30–80 % expert spread at class 6.

Two documentation problems remain:
- The Kern County sentence is unsourced and misquoted, and its source now also bears on Hazard's 0.3 % anchor.
- The Australian sentence is still unsourced.

Field outcomes still split by fuel and site clearance in a way one class-6 table cannot show. None of this moves the curve to red, and none of it makes it green.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/wildfire_solar/current/wildfire_solar__model_v1_0__docs_r3__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| PV modules | `WSV1_MODULE_THERMAL` | 🟡 | 0.3318 vs 0.3318 | 🟢 | 🟡 | Uiseong 2025 forest overrun ~91% (headline count, class assumed) is above the 65% class-6 cap; Trévillach and CVSR sit low; one event each way (§4 events, §5). Value: Matches (artifact cites Solar_Map!2). |
| Tracker and racking | `WSV1_RACKING_THERMAL` | 🟡 | 0.1253 vs 0.1253 | 🟢 | 🟡 | Field reports of warped torque tubes and embrittled steel suggest 25% at c6 may be low; steel transmission RF sits higher (§4, §5). Value: Matches. |
| Piles and inverter pads | `WSV1_FOUNDATION_THERMAL` | 🟡 | 0.0355 vs 0.0355 | 🟢 | 🟡 | Untested; low response by design. Value: Matches. |
| Central inverters | `WSV1_INVERTER_THERMAL` | 🟡 | 0.0368 vs 0.0368 | 🟢 | 🟡 | Untested; T4 table, inside the small-electronics expert spread. Value: Matches. |
| Combiner boxes | `WSV1_COMBINER_THERMAL` | 🟡 | 0.0078 vs 0.0078 | 🟢 | 🟡 | Untested; T4. Value: Matches. |
| Exposed AC and DC cable | `WSV1_CABLE_EXPOSED` | 🟡 | 0.0790 vs 0.0790 | 🟡 | 🟡 | Lab ignition times and NRC cable criteria support ranking cable above modules; no class value (§4 Physics, §9.7). Value: Matches, but the reference profile counts all cable as exposed; buried runs (Doerr 2025: little heating below 0.5 cm) should be removed (catalogue known_bias; §9.7). |
| Transformers and switchgear (MV) | `WSV1_MV_EQUIPMENT_THERMAL` | 🟡 | 0.1213 vs 0.1213 | 🟢 | 🟡 | 70% at c6 sits inside the 30–80% expert spread (CA 2022 to GTR-235) (§9.1); Uiseong electrical room destroyed (above cap). Value: Matches. |
| Grounding and lightning protection | `WSV1_GROUNDING_THERMAL` | 🟡 | 0.0096 vs 0.0096 | 🟢 | 🟡 | Untested; T4. Value: Matches. |
| SCADA and communications | `WSV1_SCADA_THERMAL` | 🟡 | 0.0015 vs 0.0015 | 🟢 | 🟡 | 90% at c6 inside the comm-site spread (CA 2022 grass 30% to PNW 100%) (§4, §9). Value: Matches. |
| Civil: fencing, roads, buildings, site prep | `WSV1_CIVIL_DIRECT` | 🟡 | 0.0356 vs 0.0356 | 🟡 | 🟡 | Untested; field events mostly hit fences and poles (§5). Value: Matches, but the mixed row is treated as all direct civil (catalogue known_bias). |
| Replacement support (no own curve) | `aggregate direct-and-civil DR (T4 rule)` | 🟡 | 0.2160 vs 0.2160 | 🟢 | 🟡 | Derived by rule, not fitted. Value: Matches (189.59 of 877.80 $/kWdc). |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| FSim class is landscape flame length, not heat at the equipment | Every part's x-axis | all parts |
| One class-6 table blends grass fires inside maintained plants and forest overruns (§5) | Under-predicts overruns, over-predicts cleared sites | all parts |
| No site-clearance selector yet (Trévillach 50 m; CFC §1205.5.1; CFA DGMR) (§6b3, §9.7) | Missing conditioner | all parts |
| Same T4 tables reused by wildfire × wind (pad = MV, GSU = SCADA) and wildfire × BESS (PCS = inverter) | No independent check between cells | MV, SCADA, inverter |
| Kern County and Australian field sentences unsourced (§3, §9) | Documentation; also affects Hazard's 0.3% TIV anchor | none numerically |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

---

## Charts and archives pass, 2026-11-30

This pass only read numbers that sit in chart or table images and looked for older versions of pages that change in place. It did no new field-event search and no new outside checks. Confidence stays **yellow**: nothing found here is a damage-at-flame-class point, so nothing can move the curve. New rows are in the *Data* sheet below the blue "Charts and archives pass, 2026-11-30" line (rows CA01–CA08). Calibration notes and links are in `evidence/charts_archives_2026-11-30/wildfire_x_solar/README.md`.

### What was opened

| Item | Source type | Result |
|---|---|---|
| IEA T13-33 Fig. 37, full resolution (listed) | chart image | Read at 3,200 px; bars and both pies measured |
| GCube 2023 "HAIL NO!" original (listed) | report behind Fig. 37 | **Not found** (see below); a second copy of the same chart found in Howden Re 2024 |
| NEMA GD 2-2016 table (sweep) | table whose columns are lost in text | Read as page images |
| DOE/FEMP wildfire page (sweep) | updated in place | Archived 2024-10, 2025-07, 2026-03 compared with live (May 2026) |
| FM DS 7-106 (sweep) | updated in place | Live = April 2026 (cited version); revision log read; full text searched |
| NLR cost benchmark catalog, submission 304 (sweep) | updated in place, live page offline | Archived 2025-12, 2026-01, 2026-04, 2026-09 compared |

### Values found

1. **IEA Fig. 37 (from GCube, 2018–2023).** Measured, not printed. Fire is about **16.8 % of claim count and 19.5 % of claim cost**, so an average fire claim costs about **1.17×** the average claim. Flood 1.68×, hurricane 1.83×, hail 36.4×. Calibration: hail read 1.5 % of count and 53.9 % of cost against the text's 1.4 % and 54.2 %; the non-hail weather slices add to 8.5 % against the text's "less than 10 %".
2. **Howden Re, "Watt now?", Sep 2024, Fig. 4.** It redraws the same GCube data as bars. Fire 17.0 % of count and 19.8 % of cost (ratio 1.16), which agrees with item 1. Two differences: Howden labels a category "Electrical fire" where IEA says "Electrical Failure", and its hail count bar is 2.6 % against GCube's stated 1.4 %.
3. **NEMA GD 2-2016 table.** Every transformer type is in the **Replace** column: liquid-filled (with a note that the oil must be analysed), dry-type and cast-resin. Electronics, MV fuses, wire and cable, junction boxes and surge arresters are also Replace. Only switchgear, power breakers, electromechanical relays, conduit and cable tray are "potential for reconditioning". Section 4.4 adds that replacing a liquid-filled transformer "may be justified even without significant visual damage".
4. **DOE/FEMP wildfire page.** No content change from the first capture (5 Oct 2024) to the live page (last updated 8 May 2026). The materials table, the recommendations, "generally destroyed" and the IR/EL advice are all the same. The recommendation boxes changed from tables to text, and the address moved from `/femp/` to `/cmei/femp/`.
5. **FM DS 7-106.** The live PDF is still the April 2026 interim revision the cell cites. The revision log shows the vegetation and fire-separation guidance was added in **January 2023**; later revisions were editorial or about hail stow. The full text mentions fences only as security fencing, so the open item "fence recommendation" is closed: there is none. Wildland separation is referred to FM DS 9-19, which this pass did not open.
6. **NLR cost benchmark.** The dataset files were replaced on **6 January 2026** (earlier files were dated 27 Oct 2025). The repo workbook cites the January 2026 files and the "March 12, 2026" update, which is still current in the September 2026 capture. The older files are not archived, so I could not tell whether any line item changed.

### Label errors

- **My own earlier reading of Fig. 37 was wrong.** §2 and §9 of this report give fire ≈1.5, flood ≈2.1 and hurricane ≈2.2. At full resolution they are **1.17, 1.68 and 1.83**. Hail ≈36 stands. The flood × solar pass read the same chart and got the same corrected values.
- **"Fire" is not "wildfire".** The IEA text says "insurance claims related to wildfire damage", but GCube's category is just "Fire", with no cause given. Howden's copy lists a separate "Electrical fire" category, IEA's copy calls the same slot "Electrical Failure". Without the original, nobody can tell whether "Fire" includes fires that start inside the plant. Any use of the 17 % / 19.5 % should say "all fire claims".
- **NEMA GD 2 is summarised the wrong way round for transformers.** `SOURCES_TO_CURVES.md` (curve 2 text) says NEMA lets "some heavier power equipment" be "checked and repaired", and that this "helped set the electronics above the transformers and switchgear". In the table only switchgear and breakers can be reconditioned; all transformers are Replace, the same as electronics. The likely cause is that the PDF's text layer loses which column each "X" is in. The same thing happened with NEMA GD 1 in flood × solar.
- Minor: repo #22 still says IEA T13-33 "gives no number". Fig. 37 does give numbers, but only as a chart with no printed values.

### Possible refits (described only)

- **MV equipment (`WSV1_MV_EQUIPMENT_THERMAL`, 0.1 / 0.6 / 3 / 12 / 35 / 70 %).** NEMA supports splitting it. The transformer rows would move toward the inverter table (45 % at c5, 80 % at c6), and switchgear could stay at or below today's values. In the value workbook, transformers are 38.1 of the 106.5 $/kW in this part (36 %), and a 52.8 $/kW substation roll-up mixes both. NEMA has no flame-class number, so this would be a sensitivity check, not a fit.
- **Grounding and lightning (`WSV1_GROUNDING_THERMAL`, 12 % at c6).** NEMA puts surge arresters in Replace, which argues for more than 12 %. The value share is under 1 % of the plant, so it hardly matters.
- **No refit from Fig. 37.** Claim shares are not damage at a flame class. They do agree with the field picture: fire claims are common but most are partial, with an average claim near the book average (1.17×; kWh SRA 2025 gave about 1.06×).

### Why these were missed before

- Fig. 37 values were chart-only, and my earlier reading was from a low-resolution page.
- NEMA GD 2 was read from the PDF's text layer, which loses the columns (wrong label).
- DOE/FEMP, FM DS 7-106 and the NLR catalog are updated in place. Nothing important was lost for this cell, but the NLR files did change in January 2026.

### Still could not be opened, and why

- **GCube "HAIL NO!" original.** The IEA link (`gcube-insurance.com/Insights/Reports/Hail-No`) does not load, and the copy at `gxprod.tmhcc.com` returns 404. The web archive has 5 captures of the GCube page: four are Cloudflare "Just a moment" pages (HTTP 403, 2024-03 to 2024-09) and one is a redirect (2025-08). None of the 67 archived PDFs on the domain is this report. It was probably behind a download form. So claim count, years, regions and the meaning of "Fire" are still unknown. GCube (now part of Tokio Marine HCC) would have to supply it.
- **FM DS 9-19 (Wildland Fire).** Not opened; it is a new source, outside this pass. It is where FM's separation distances would be.
- **NLR files from October 2025.** Not archived, so the version change cannot be diffed.
- **Figure-only lab papers** (Zhao 2026, Wang 2025, Bedon & Wang 2026, Frankman 2012, Butler 2010, Mueller 2018, Modarres 2024). Not opened. The curve takes no number from them.
- **Guidance pages that change in place** (NSW RFS OP 1.2.22, Energy Safe Victoria, Planning Victoria 2022 guideline). Not compared, because the curve takes no number from them.
- Carried over: Cohen 2000 PDF (blocked); Maeil Business (blocked; an archive copy was not tried); kWh SRA 2026 full report (DocSend); Insurance Insider (paywall); GTR-315 Table 18; the rest of GTR-235 and Ineris 2023; KIEE Jang 2026.

### Verified by me in this pass

All six items above were opened in the browser and measured or read by me. The pixel calibration is in the evidence README. The kWh SRA 2025 footnote saying GCube's loss history averages 4 years per site comes from a search snippet only and was not opened.
