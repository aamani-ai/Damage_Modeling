# Wildfire × BESS — evidence-completeness review

Date: 30 Nov 2026 · Track: wildfire · Repo: `aamani-ai/damage_modeling` main @ `646836a` · Model: v1.0 docs r1 (conditional screening, 2026-10-19)
Data file: `wildfire_x_BESS_review.xlsx` (sheets: Inputs, DR_records, Fit, Data, Labels).

## 1. Verdict — **yellow**

The cell does what it says and labels itself honestly. It has seven exact-state records: two integrated-enclosure shapes × three cost hypotheses, plus a PCS table. I recomputed all seven from the class weights and costs, and they match the published records. The value arithmetic is exact ($94.4M bound, $15.4M residual of $109.8M), and there are 84 known-answer cases as the README states.

It is yellow because:

1. **The response is a judgment copied from a judgment.** The enclosure "electronics" shape and the PCS table are the wildfire × solar inverter table; the "heavy electrical" shape is the solar MV table. Both solar tables are themselves T4. The cell says this plainly (BWF-C03, BWF-C13), but it means three cells (solar, wind, BESS) rest on one unverified set of numbers.
2. **The most informative test is recorded without its numbers.** In the manufacturer's DNV-witnessed burn test, a container 15 cm from a neighbour that burned for 26 hours (peak 1,385 °C) reached 42 °C. It was undamaged, with 99 % availability afterwards. The cell records only that "some tested targets survive". Against this one product, the enclosure table's 45–80 % at classes 5–6 looks high for a modern LFP container. A 2021 field fire went the other way, so the evidence spans both outcomes.
3. **Documentation drift:**
   - `current/value_crosswalk.csv` is a byte-for-byte copy of the proposal file and still labels enclosures "UNBOUND_NOT_ZERO" and PCS "CANDIDATE_NOT_ADMITTED".
   - The NEMA guide has a 2026 edition the wildfire cells don't use.
   - The Tesla guide revision cannot be confirmed.
   - The field occurrence register was never searched.

No field case of a BESS damaged by an outside wildfire was found, so nothing contradicts the curve, and nothing confirms it either.

## 2. Sources found vs sources used

Used: wildfire × solar tables (shapes), Tesla ERG (mechanism), Sungrow whitepaper and CFA 2021 (endpoint constraints), UL 2026 announcement, DOE/FEMP, GTR-315 (axis), NEMA 2026 announcement (lead only), and the Hazard-side value and layout files (not accessible from here).

Not used:

| Source | What it gives | Why it may matter |
|---|---|---|
| Sungrow / DNV test numbers (already cited, BWF-S05) | 1,385 °C peak; neighbour at 15 cm reached 42 °C; B, C, D undamaged; availability 99/100/100 % | Only measured target outcome under severe adjacent fire |
| NFPA 855 (2023; 2026 edition published) | Outdoor ESS ≥ 10 ft from vegetation and other exposures, or a wall alternative (secondary sources) | Code-required clearance; natural first selector for site condition |
| Fire and Rescue NSW technical sheet, large-scale external LiBESS (Ver 02, 29 Apr 2026) | Must show a fire in one enclosure won't spread to an adjacent one; refers to Planning for Bush Fire Protection 2019 | Regulatory design basis in a bushfire state |
| Natural Hazards Research Australia project | Studies BESS fire risk from external factors including "bushfire impingement" | Possible future data source |
| EPRI storagewiki, Boulder City NV, 23 Sep 2025 | "2 out of 114 Megapacks burned" (internal initiation) | Adjacent-unit spread datum, alongside the CFA 2021 case |
| Pyrologix CA pilot 2022 | Substations / Power Plants 0/0/0/−10/−20/−30 | Same-axis bracket |

## 3. Label errors (*Labels* sheet)

1. **Stale crosswalk.** `current/value_crosswalk.csv` is identical to `proposed/local_candidate_v0_1/value_crosswalk.csv`. Its enclosure and PCS states say "unbound / not admitted", while `value_binding.json` and the seven records bind both.
2. **BWF-S05 / BWF-C05 leave out the measured numbers.** Some (availability, 150 and 350 cm spacings) appear only in figure labels.
3. **The Tesla ERG revision can't be confirmed (BWF-S04).** The register cites "rev 2.8 (existing captured bytes)". The live English URL gave the fetch tool Rev 2.6 (Nov 2022), and the translations are Rev 2.7. In Rev 2.6, damaged-product handling is §9, not §8. Needs a human look.
4. **NEMA (cross-cell).** CS 70008-2026, "Evaluating Fire- and Heat-Damaged Electrical Equipment", was announced 28 May 2026. This cell lists it only as a lead. The solar cell (accessed 9 Jul 2026) and the wind cell (8 Aug 2026) still cite GD 2-2016 as the current guide.
5. **The occurrence register was never searched.** `docs/evidence/occurrence/bess/wildfire.json` has `last_searched: null`.

Checked and correct: the 84 known answers; the value binding; the seven published records; the Sungrow report number and date (10522343-SHA-R-01 Issue E, 22 Apr 2025); the UL announcement date (23 Apr 2026, internal ignition only, no wildfire); the CFA 2021 account (one pack spread to a second, cause undetermined).

## 4. Fit check (*Fit* sheet)

| Comparison | Observation | Curve | Reading |
|---|---|---|---|
| Pyrologix CA 2022 Substations / Power Plants | 20 % (c5), 30 % (c6) | PCS / enclosure electronics 45 % (c5), 80 % (c6) | Curve about 2.5× higher at the top |
| Sungrow/DNV burn test (one product) | Neighbour at 15 cm: 42 °C, undamaged, 99 % available | Enclosure electronics, approved replacement: 80 % at c6 ($840k of $1.05M) | If an adjacent burn-out is as severe as a class 5–6 overrun (assumed), this enclosure would sit near 0 |
| CFA 2021 Victorian Big Battery | Neighbouring pack caught fire | — | Other bracket: an adjacent unit can be lost |
| Boulder City 2025 | 2 of 114 burned | — | Spread usually limited to a neighbour |

The repair hypotheses scale the same weights by 31.8 % (non-cell repair) and 19.5 % (limited repair) of enclosure value, so at class 6 they give 15.6–25.5 %. They are cost policies, not different physical responses.

## 5. Field check

- No public case of an outside wildfire physically damaging a utility BESS was found. Two web searches returned only internally started fires (Moss Landing 2025, Warwick NY, Valley Center, Boulder City, SRP Bolster).
- All three wildfire cells reuse the same solar tables: inverter → BESS enclosure/PCS, MV → BESS heavy shape and wind pad, SCADA → wind GSU. A change to the solar numbers carries into all three.

## 6. Findings, sorted

**(a) Quick documentation fixes**
1. Regenerate `current/value_crosswalk.csv` for v1.0, binding enclosures and PCS.
2. Record the Sungrow/DNV numbers in BWF-S05/C05 and mark which are chart-only.
3. Confirm and pin the Tesla ERG revision and section numbers.
4. Read NEMA CS 70008-2026 and update the NEMA citations in all three wildfire cells.
5. Run the occurrence-register search, or record this review's negative result.

**(b) Refits possible now (described only, not done)**
1. Add an enclosure-construction selector: a container system with a passed large-scale burn test (e.g. the DNV-witnessed test) vs untested. Use the heavy-electrical shape or lower for tested systems.
2. Add an NFPA 855 clearance selector (≥ 10 ft vegetation clearance or wall) as the first site-condition input.
3. Bracket the class 5–6 enclosure and PCS values with the CA substation row (20–30 %).

**(c) Questions needing more research or data**
1. Has any US or Australian BESS been inside a wildfire perimeter, and with what outcome? Insurers, EPRI (whose database excludes outside causes by design) and state fire agencies could answer.
2. What heat-flux exposure does the 15 cm neighbour see in a large-scale burn test, compared with a grass or brush fire front? DNV, UL or FRNSW could answer.
3. The full Hazard_modeling budget and layout files behind BWF-S01/S09 need checking by someone with access (DP or SJ).

## 7. Pages still to check

- pv-magazine Australia, 13 Apr 2026, "system-level fire testing" (redirect loop; >1,300 °C initiating container).
- NEMA CS 70008-2026 body.
- NFPA 855 2023 §4.4.3.4 and 2026 edition text (only secondary sources read).
- FRNSW technical sheet Ver 02 / Ver 03 full PDF.
- Tesla ERG current revision.
- Hazard_modeling files: `asset_model.json`, `layout.csv`, `reference_budget.csv`, `substation.py` (not reachable from this session).

## 8. What was verified, and by whom

- **Coordinator (me):** the seven published records and all value arithmetic (recomputed with formulas, matched to the dashboard curve files); the 84 known answers; Sungrow test details (fetch summary of the PDF); the UL and CFA pages; the NEMA 2026 announcement; the Tesla ERG text (fetch, Rev 2.6); the occurrence register file. NFPA 855, FRNSW, the NHRA project and Boulder City come from search snippets only.
- **Process:** I did all researcher steps myself; there was no independent Researcher B, so coordinator check 4 was not done.


## 9. Follow-up, 30 Nov 2026

This run filled the gaps the first run left. It did not redo the review. Confidence stays **yellow**; the reason is at the end of this section. The new rows sit below a yellow "Follow-up 2026-11-30" line in the *Fit*, *Data* and *Labels* sheets. A new sheet, *Check4_ResearcherB*, compares B's source list with this report.

### What changed

1. **Sungrow/DNV numbers are now verified in the browser, with one correction.** I read the whitepaper's text layer, PDF p.24–25 (printed p.24 is PDF p.25, as the repo's locator says).
   - Container A peaked at 1,385 °C.
   - Container B, back-to-back at 15 cm with no firewalls, "reached 42°C".
   - "Containers B, C, and D remained undamaged".
   - Availability after the test was 99 % (B), 100 % (C, 150 cm) and 100 % (D, 350 cm). These are figure labels (Figs. 36 and 39).
   - Conditions: 100 % SOC, suppression disabled, wind 3.3 m/s, runaway started by heating 52 cells.
   - **Correction:** the text says "The test lasted for 14 hours, with the fire reaching its peak" and "After 26 hours of continuous combustion, Container A did not reignite". So 26 h is total combustion, not test length.
   - The document is the 2026 whitepaper (PDF created 13 Apr 2026). The DNV report it reproduces is 10522343-SHA-R-01 Issue E, dated 22 Apr 2025.
   - The fire starts inside the container, not from a wildfire.
2. **Two more tests point the same way** (*Fit* 7–8):
   - **Trina Storage, Nov 2025 (TÜV Rheinland).** The initiating unit burned at >1,300 °C for about 9 h. Targets 10 cm away reached at most 43.9 °C at the cells, with "only superficial damage, with scorch marks and burnt paint". The article was written by the manufacturer.
   - **NITE / Sony, Jan 2017.** The only direct outside-fire test of a battery found. A 33.6 kWh LFP rack at 100 % SOC was exposed to propane burners for 90 minutes. The nearest module reached about 148 °C and air inside the rack exceeded 400 °C. "No abnormalities such as explosion or burst." However, the front resin parts of modules 9–14 "burned out and deformed". So the rack survived but was not untouched. Whether those modules would be replaced is not stated.

   Together with Sungrow, three tests show modern or rack-scale LFP units surviving severe nearby fire with little or no damage. The enclosure electronics shape gives 45 % at c5 and 80 % at c6. The tests are manufacturer-run or old, few in number, and none is a wildfire front. The first-run reading stands: the enclosure table looks high for tested LFP containers, and an enclosure-construction selector is the natural fix.
3. **The response-function bracket is wider than I said (my error).** GTR-235 (Calkin et al. 2010) RF14 and Thompson et al. (2011) RF8 give power plants 0, 0, −80, −80 %. Mapped to FSim this is 80 % from c4 up.
   - The electronics shape sits below it at c4–5 (18 %, 45 %) and equals it at c6 (80 %).
   - The California 2022 row is 30 % at c6, so the expert spread at c6 is 30–80 %.
   - The case for lower enclosure values (§6(b)3) now rests on the burn tests, not on the response functions.
4. **The main BESS failure database excludes wildfire by design.** EPRI's Oct 2026 report says: "Failures included in the database are caused by an issue internal to the BESS, …" Of 150 incidents (2018–2025), unit-to-unit spread happened in 11 of 68 (16 %), 10 of them outdoors. The median share of capacity damaged in outdoor systems was 6 %. This explains why no field case was found, and it means none will come from this source.
5. **Code text now read at first hand.**
   - IFC 2021 §1207.5.7 (Seattle Fire Code chapter): "Areas within 10 feet (3048 mm) on each side of outdoor ESS shall be cleared of combustible vegetation." §1207.8.3: ≥10 ft from listed exposures, or 3 ft with a 1-hour barrier.
   - CFA DGMR v4.4: BESS clear of vegetation "for at least ten (10) metres on all sides".
   - Queensland Fire and Rescue guide: the design should ensure bushfire radiant heat and embers do "not degrade BESS units or cause thermal runaway". It gives no numbers.
   - FRNSW Ver 02 (29 Apr 2026, read): its only bushfire text points to Planning for Bush Fire Protection 2019. It requires a large-scale test showing no spread to an adjacent enclosure, and 6 m between clusters.

   These give the clearance selector its first numbers (3 m / 10 ft in US code, 10 m in Victoria).
6. **Cross-cell NEMA note.** nema.org also lists a GD 2-2021 edition (snippet), between the 2016 guide the cells cite and CS 70008-2026. The CS 70008-2026 body is still unread (the store copy is paid; an ieci.org copy failed to load).

### Check 4 (Researcher B vs this report): now done

A fresh sub-agent ran step 1 without seeing any report. It returned 83 entries.
- **Read and added by me:** Trina 2026, NITE 2017, EPRI 3002034920, WPI 2017 (Tesla Powerpack test, second-hand: ~25 kW/m² at 6 ft from a 400 kW outside source), IFC §1207.5.7, CFA DGMR v4.4, the QFR guide, FRNSW Ver 02, and GTR-235/Thompson (from the wind search).
- **Listed as B-reported, not re-opened:**
  - other manufacturer large-scale tests without target temperatures (Fluence, Hithium, Canadian Solar)
  - Victorian guidance (CFA fire safety study guideline, FRV GL-55) and San Diego County's guideline ("flame impingement due to a wildfire" must be considered)
  - the German BVES guide; FM DS 5-28 (70 °C siting limit)
  - Fire & Risk Alliance's 35 US BESS fires, none external
  - GCube interview ("no major utility-scale wildfire losses" on its book)
  - internal-fire field events (Elkhorn, Bouldercombe, California Flats)
  - cat-model documents, none with BESS wildfire curves

The full list with links is in *Check4_ResearcherB*.

### Now verified by me (this run)

- Sungrow/DNV values as in item 1, read in the browser.
- Pyrologix CA 2022, Table 6 (read in the browser): Power Plants and Substations 0/0/0/−10/−20/−30. Table 4: communication sites.
- GTR-235 and Thompson 2011 RF rows.
- Trina, NITE and EPRI wording as quoted.
- IFC, CFA, QFR and FRNSW code and guide text.

### Still unverified

- B-reported entries in *Check4_ResearcherB*.
- NFPA 855 text itself; IFC §1207 was read instead.
- NEMA GD 2-2021 status (snippet).
- Whether NITE's scorched modules would count as a loss.

### Pages still to check (updated)

- pv-magazine Australia, 13 Apr 2026 (redirect loop, also for B).
- NEMA CS 70008-2026 body.
- NFPA 855 2023 §4.4.3.4 and 2026 text.
- Tesla ERG current revision.
- FM DS 5-33 (redirect).
- Hazard_modeling `asset_model.json`, `layout.csv`, `reference_budget.csv`, `substation.py` (not reachable).
- **Done this run:** FRNSW tech sheet Ver 02.

### Confidence: stays yellow

The new tests strengthen the first-run point that the enclosure table looks high for tested LFP containers. The new response functions remove the "2.5× the benchmark" point. The response is still a copy of the solar T4 tables, documentation drift is unchanged, and there is still no wildfire field case. Nothing here moves the cell to red or green.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/wildfire_bess/current/curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Integrated battery enclosure (2 shapes × 3 cost hypotheses) | `BWF01_ENC_* (6 records)` | 🟡 | 0.765 ($1.05M × 80) vs 0.765 | 🟡 | 🟡 | Solar inverter/MV T4 tables transferred (T4 of T4); Sungrow/DNV (42 °C at 15 cm, undamaged, 99% available), Trina 2025 and NITE 2017 point lower than 45–80% at c5–6, while CFA 2021 lost a neighbour; no wildfire field case (§1, §4; Follow-up). Value: Matches; current/value_crosswalk.csv is a stale proposal copy (labels say unbound). |
| Separate PCS | `BWF01_PCS_ELECTRONICS` | 🟡 | 0.0947 vs 0.0947 | 🟡 | 🟡 | Copy of the wildfire × solar inverter table; inside the expert spread; untested. Value: Matches the budget. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| FSim class is landscape flame length, not local heat | x-axis | both |
| Same solar T4 tables drive solar, wind and BESS wildfire cells | No independent check | both |
| No construction (burn-tested) or NFPA 855 10 ft clearance selector | Missing conditioners | both |
| Repair hypotheses scale the same weights by 31.8% / 19.5% (cost policies) | Choice changes DR ~3–5× | enclosure |
| $15.4M withheld (MV/shared electrical, civil, fieldwork) | Coverage | ⬜ rows |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
