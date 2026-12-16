# tropical_cyclone_wind × BESS: evidence-completeness review

**Cell in repo:** `docs/cells/tropical_cyclone_wind_bess` (catalogue hazard "Hurricane wind"; standalone outdoor LFP BESS)

**Live model reviewed:** v1.0 docs r1, `current/curve_artifact.json`, with value binding, capability and consumption pin.

**Run:** track wind, 30 Nov 2026. Coordinator, plus Researcher A (full review, one short rework round) and Researcher B (blind search).

**Data file:** `tropical_cyclone_wind_x_bess_review.xlsx` (Fit, Data, Sources_A, Sources_B, Label_mismatches, Coordinator_checks, Pages_to_check)

**Search limit:** the session's web-search budget was used up before this cell started. Both researchers worked from known URLs only, so the evidence search is incomplete (see §7).

---

## 1. Verdict: red

The cell is openly a T4 placeholder. It is careful about scope: $94.4M of $109.8M is covered, and $15.4M is unbound rather than treated as zero. But:

1. **It contradicts its own claim register.** The live enclosure and PCS curves are the solar v2.1 power-and-collection site-facility record, unchanged (medians 0.9 / 1.25 / 1.65, β 0.35). Claim BW-C06 says "no mapping admitted" and lists that exact inference as prohibited. BW-C02 says "BESS admission false". [coordinator confirmed]

2. **It reverses the field ranking.** At the reference wind (x = 1), central enclosure DR under the replacement policy is 0.31, with a 26% chance of major compromise. That is higher than the solar fixed-tilt module DR at the same ratio (about 0.14). Field evidence ranks it the other way:
   - Modules fail most.
   - Equipment wind damage is rare and mostly cosmetic.
   - Guam after Typhoon Mawar: inverters showed "no evidence of damage… aside from several that lost shade covers".
   - The AES Dominicana BESS arrays kept operating through Irma and Maria.
   - The EPRI incident database has no cyclone-linked BESS incident.

3. **The Guam inverter record contradicts the PCS proxy.** Against the Guam design wind, the model expects 6–9.5 of 30 systems with at least minor damage. Two were observed (p = 0.034 and 5.6e-4). These were string inverters, not PCS skids, so this is a proxy test.

4. **It models the wrong mechanism.** The likely BESS losses in hurricanes are wind-driven rain, debris and poor anchorage. Rain already causes thermal runaway in ordinary storms (EPRI 2024), and sideways hurricane rain gets into NEMA 3 enclosures (RMI 2018). The cell excludes rain ingress and debris, and puts its loss on direct wind pressure instead.

5. **It inherits the solar cell's undefined design basis.** The reference wind is left to the consumer. For one 150 mph event, enclosure DR is 0.38, 0.06 or 0.03 against a 145 mph (ASD), 183 mph or 197 mph reference. That is a 14× swing.

## 2. Sources found vs sources used (gap list)

The cell registers 13 sources:
- one live numeric source, the solar v2.1 record;
- product manuals, permit drawings and a press release (context);
- the PVSCM cost inputs (value).

The researchers logged 28 sources (A, after rework) and 30 (B). Neither could run a web search.

| Source | What it gives | In cell? | Why it matters |
|---|---|---|---|
| NREL 2024 Typhoon Mawar report (NREL/TP-5R00-89629) [A verified, full text] | PV-only assessment of 30 systems. Inverters: only shade covers lost. Water inside "electrical boxes, batteries, or inverters" at 2 systems. Battery buildings kept power | No | The only measured-wind equipment record; contradicts the PCS proxy |
| EPRI BESS Failure Incident Database CSV (read live 30 Nov 2026) [A] | 165 stationary incidents, none linked to a tropical cyclone | Occurrence register lists it as "not searched" | No public record of wind damage to a utility BESS. The page changes over time; read date recorded |
| EPRI/TWAICE/PNNL 2024 white paper [A verified] | Rain ingress causing arcing and thermal runaway: Elkhorn 2022; NY and Idaho 2023 | No | Rain, not cyclone. Shows the water path can reach total unit loss |
| RMI Solar Under Storm I (2018), II (2020), III (2025) [A verified; III also checked by coordinator earlier] | Sideways rain penetrates NEMA 3; equipment "rarely analyzed or properly secured"; 70% debris failures (mostly own modules); an inverter housing overturned on Union Island | No | Gives the actual failure mechanisms. One possible under-prediction for light housings (count unknown) |
| FEMA 2018 MAT Puerto Rico (P-2020) [A, B] | Rooftop HVAC blown off pads, anchorage torn out; design 145 mph ASD = 183 mph strength level | No | Equipment anchorage proxy; confirms the design-basis ambiguity |
| Fluence/AES 2017 Dominican Republic arrays [cell BW-S07; A] | Kept operating during Irma and Maria | Yes (context only) | Survival context; no local wind |
| Tesla ERG rev 2.8 (2026) Table 4 [cell BW-S11; A] | Megapack 2 XL mass 38.1 t | Yes | A's rigid-body estimate (not data): unanchored overturning ~248 mph, sliding ~231 mph |
| NREL 2025 battery cost projections (TP-6A40-93281) Table 3 [A verified] | Enclosure row = container, racks, fire suppression; 70:30 management/thermal split | No (cost rows cite PVSCM) | Confirms the state-cost arithmetic; should be registered |
| PNNL-33283 (2022) [A verified, read from figure] | Storage BOS (container, HVAC, disconnects) = 18.9% of SB + SBOS for LFP 10 MW 4 h | No | Same order as the cell's 14.2% / 19.5% state costs, with different boundaries |

**Gap in the cell's own process:** the occurrence register (`docs/evidence/occurrence/bess/hurricane_wind.json`) has never been searched (`last_searched: null`). It is the cell's own tool for answering "has hurricane wind damaged a BESS in the field?" [coordinator confirmed]

## 3. Label errors

8 items are in the Label_mismatches sheet. The main ones:

1. **The live curve breaks the cell's own rule (LM02, high).** See §1. [coordinator confirmed]
2. **Mawar citation (LM01).** The solar cell's dashboard citation gives the title as "…and Energy Storage System Field Assessments…" with number NLR/TP-7A40-89629. Its DOI and URL point to the PV-only report NREL/TP-5R00-89629. The BESS cell does not cite Mawar at all, so the one relevant equipment record is missing.
3. **Wrong axis label (LM03).** Every scenario says "site-facility demand/design ratio". The BESS axis is event / declared-reference pressure.
4. **Source over-read (LM04).** Register BW-S09 says the abstract gives storage fragility. The abstract applies fragility to transmission lines only.
5. **Occurrence register note (LM05, medium).** The EPRI white paper is cited for "excludes exogenous causes by definition". The paper contains no such sentence and lists water-intrusion incidents.
6. **Register never searched (LM06).** [coordinator confirmed]
7. **Cost source not registered (LM07).** NREL TP-6A40-93281 is used for the state-cost split.
8. **Vague catalogue text (LM08).** The catalogue says "solar TC-wind ordered damage-state curves" without naming the single reused record.

## 4. Contradictions from the fit check

The Fit sheet has 21 rows. A used the repo's shared ordered-state evaluator, which reproduces all 20 known answers. The coordinator recomputed all 78 model values in the Fit sheet from the artifact medians, β and state costs: 78 of 78 match.

| Point | Ratio basis | Observed | Model (central; lower) | Verdict |
|---|---|---|---|---|
| Guam inverters, 30 systems, gusts 103–187 mph | vs 210 mph (RC III/IV) | 2 of 30 with minor (cover) damage | Expected 6.0 systems ≥ DS1 | Contradicts (p = 0.034). String inverters, so a proxy |
| Same | vs 195 mph (RC II) | 2 of 30 | Expected 9.5 | Contradicts (p = 5.6e-4) |
| Union Island inverter housing, Beryl | x ≈ 0.69–0.89 (estimated) | 1 overturned (count of housings unknown) | P(DS3) 0.007–0.04 | Possible under-prediction; untestable without a denominator |
| AES Dominicana arrays, Irma/Maria | no local wind | Kept operating | — | Untestable |
| Rigid-body overturning (A's estimate, not data) | ~248 mph unanchored | — | DS3 well inside the domain at much lower x | Model DS3 is not a rigid-body failure. What it represents is undefined |
| Reference sensitivity, 150 mph event | 145 ASD / 183 / 197 mph | — | Enclosure DR 0.38 / 0.06 / 0.03 | A 14× swing from the reference choice alone |

## 5. Field check

- **Equipment vs modules.** At equal ratio, the BESS enclosure is about 2× as damaged as solar modules. Field reports rank equipment far below modules for wind damage (Guam, RMI, FEMA). This is the inherited solar site-facility problem, made larger because the enclosure is 77% of this plant's value.
- **Mechanism.** Rain ingress, debris and anchorage are excluded but are the observed paths:
  - Rain can reach total unit loss (thermal runaway) at low wind.
  - The flood cell does not cover rain driven in above grade.
  - On co-located sites, the main debris source is the solar plant's own modules. Neither cell carries that cross-asset path.
- **Replacement policy.** Full replacement at major compromise (state cost 1.0 vs 0.19 for repair sensitivity) moves DR more than any cost benchmark can. It is a policy choice (BW-Q01), not evidence.
- **Double counting.** On hybrid or DC-coupled sites, shared inverters/PCS and the POI substation could be charged by both the solar power-and-collection curve and this PCS curve. Only the "standalone" selector guards against this. The repo has no tropical-cyclone substation curve to compare against (the Hazard substation binding is outside this clone).

## 6. Findings sorted

**(a) Quick documentation fixes**

1. Resolve the BW-C06 / BW-C02 contradiction. Either admit the mapping with a stated reason and tier, or withhold the enclosure response.
2. Cite the Mawar report correctly (NREL/TP-5R00-89629, PV-only) and record its equipment findings.
3. Relabel the scenario axis as event / declared-reference pressure.
4. Correct BW-S09 and the occurrence-register EPRI note.
5. Register NREL TP-6A40-93281.
6. Name the single reused record in the catalogue.
7. Run and log the occurrence register search. Its surfaces are already listed: EPRI database, NOAA Storm Events, NITE.

**(b) Refits possible now (described only, not done)**

1. **Lower the enclosure and PCS state probabilities** below the solar module curve at equal ratio. Use Guam (2 of 30 minor) as an upper bound on minor-state frequency at ratios around 0.5–0.8.
2. **Add a wind-driven-rain state, or a labelled companion pathway**, that can reach thermal runaway at low wind. Use the EPRI rain-ingress cases as existence evidence (T4 probability).
3. **Tie DS3 to anchorage failure.** Use the rigid-body overturning and sliding estimate and the permit anchorage details, so "major compromise" has a physical meaning.
4. **Pin one design-wind convention**, as in the solar cell.

**(c) Questions needing more research or data**

1. Any field record of hurricane wind damage to a utility BESS (Florida 2022–2024, Texas Beryl, Caribbean microgrids including Mayreau's battery, Guam utility BESS). Needs a web search pass and operator or insurer contacts (GCube, kWh Analytics).
2. Manufacturer wind and anchorage test data for integrated enclosures (66 m/s supplier sheet basis, Megapack anchorage design). Ask vendors.
3. The declared reference used in the Hazard test (MRI-1700). It is in the Hazard repo, which is not in this clone.
4. Share of THE TEAM's modelled loss from this pair. Ask DP or SJ.

## 7. Pages still to check

All are in the Pages_to_check sheet. The main ones:

- **No web search was available.** Florida, Texas Beryl, Dorian, Australia, Japan, Taiwan, Philippines and Hawaii BESS cases, and insurer reports (GCube, Munich Re, Swiss Re, DNV, Clean Energy Associates) were never searched. NOAA Storm Events narratives were not searched either.
- **Blocked or offline:**
  - PVSCM 2024 archive (HTTP 503). The 96.3 / 17.5 / 7.5 / 20 inputs come from repo summaries only.
  - CEC 66 m/s supplier sheet.
  - nrel.gov in the coordinator's browser.
- **Paywalled:** ASCE 7, FM data sheets, NFPA 855, UL 9540.
- **Outside this clone:** Hazard repo files (BESS r1 profile, substation binding, MRI-1700 case).
- **Not yet read:** PNNL-33283 100 MW tables.

## 8. What the coordinator verified vs what was taken from researchers

**Verified by the coordinator:**
- **Reused record:** the live BESS curves are identical to the solar v2.1 power-and-collection record (both artifacts read).
- **Claims register:** BW-C02 and BW-C06 forbid that reuse.
- **Occurrence register:** never searched.
- **Recomputation:** all 78 model values in the fit table, plus independent spot values at x = 1 (enclosure 0.55 / 0.31 / 0.14; PCS 0.36 / 0.19 / 0.08 for lower / central / upper).
- **RMI Solar Under Storm III:** re-opened earlier in this track.

**Taken from Researcher A** (A reports reading each source; the coordinator could not re-open them):
- Mawar report contents (nrel.gov refused in the coordinator's browser)
- EPRI database count
- EPRI white paper and RMI I/II quotes
- FEMA Puerto Rico HVAC findings
- NREL and PNNL cost splits (PNNL read from a figure)
- Tesla ERG mass and the rigid-body estimate (A's own calculation)
- Guam binomial test and reference-sensitivity values (A's calculation; the curve values within them were recomputed)

**Needs a human look:**
1. Whether string-inverter outcomes at Guam are a fair proxy for PCS skids.
2. The declared reference in the Hazard test.
3. Whether full replacement at major compromise is the intended policy.

---

**Reuse:** these equipment findings apply to any cell reusing the solar site-facility records, and to convective_wind × BESS (next in this track; a gap cell for evidence search only).

---

## Follow-up, 30 Nov 2026

**Run:** follow-up on the done cell (state kept "done", not re-claimed). Coordinator plus one Researcher A (field-evidence search). No blind Researcher B this time. This is the web search the first run never had: about 40 searches by the researcher and about 10 by the coordinator. Repo read at commit 646836a (read-only).

**Verdict: still red (unchanged).** Red reason 1 is reworded below. Even without it, the cell stays red on reasons 2–5, and the field search makes reasons 2 and 4 stronger.

### 1. Red reason 1, reworded: a stale claim register, plus an open admission question

JL's finding is confirmed:
- `current/claim_parameter_register.csv` is byte-identical to `proposed/local_candidate_v0_1/claim_parameter_register.csv` (same SHA-256, e45b816f…).
- So are the source register, parameter register, value crosswalk and known answers.

The trail, from the coordinator's own file reads:

| Step | Record | What it says |
|---|---|---|
| 06 intake | `evidence/hurricane/claims.csv` | BW-C01 to C08 are written here, **before any transfer was made**. BW-C06: "no mapping admitted"; update trigger "Enclosure-specific evidence and reviewed proxy derivation". BW-C02: "BESS admission false". |
| 07 costed review, §2 | `07_hurricane_enclosure_candidate.md` | "For research only, transfer the existing **T4 synthetic** electrical-equipment state-probability skeleton…"; "the transfer to enclosure construction is another T4 assumption"; "it does not demonstrate identical physical fragility". New claims C09–C15 are added; **C01–C08 are not updated**. |
| BW-Q01 owner ruling, 2026-10-19 (07 §3; claim BW-C16) | | "Test full replacement; retain repair as a sensitivity (Recommended)". The ruling covers the **repair policy**; it then says "Proceed with the exact proposed candidate". BW-C16 lists "Annual admission or empirical calibration" as prohibited. |
| v0.1 package | `proposed/local_candidate_v0_1/` | The curve already uses the transfer, so BW-C06 contradicted v0.1 too. |
| 08 annual qualification → v1.0 | `08_hurricane_annual_qualification.md`; `current/derivation.md` | "Owner direction: continue the annual-loss proof"; "The analyst qualification below extends the supported consumer use after numerical gates; BW-Q01 remains an owner approval of the local policy". `current/derivation.md`: the qualification "changes downstream admission after validation, without recalibrating those conditional curve records". `validation.json`: "response_and_unit_values_vs_v0_1": "exactly_unchanged"; review scope "same-author validation … no external scientific review". |

**Reworded red reason 1 (LM02-FU):**
- **Stale register.** The claim register is a stale copy. It was never updated after the 07 review made the transfer, so BW-C06 and BW-C02 already contradicted the v0.1 curve, and v1.0 copied them unchanged. v1.0 did not break a rule; it inherited an out-of-date record.
- **Open question: was the admission justified?** No record admits the enclosure transfer against BW-C06's own update trigger, which asks for enclosure-specific evidence and a reviewed proxy derivation. The 07 §2 derivation is explicitly "for research only". The owner ruling chose a repair policy. The v1.0 admission to annual use is an analyst qualification of numerical gates under owner direction, not a decision on physical transfer.
- **Still a label error.** It is not a numerical one.

**Same cause, newly logged:**
- LM10: source register BW-S02 disposition still reads "BESS transfer unresolved".
- LM09: the cell README's front matter still says "proposed local-test candidate only".
- LM11: the "owner-directed" author lines; the admission was an analyst qualification.

**Is the cell still red without reason 1? Yes.**
- **Reason 2:** enclosure DR at x = 1 is above the solar module DR, against the field ranking.
- **Reason 3:** the Guam contradiction.
- **Reason 4:** loss sits on wind pressure while water, debris and anchorage are excluded.
- **Reason 5:** the reference choice swings DR about 14×.

All four stand, and the follow-up search makes 2 and 4 stronger (section 2).

### 2. Field evidence (the search the first run never had)

**No case anywhere of a utility BESS damaged by tropical-cyclone wind.** The search covered Florida, Texas, Puerto Rico and the Caribbean, Guam and the Pacific, Australia, Japan, Korea, Taiwan, the Philippines, insurers, NOAA and vendors. This is a bounded-search absence, not proof of absence.

Survival cases, none with a measured site wind:

| Case | Unit | Event | Outcome | Read |
|---|---|---|---|---|
| AES Dominicana, Andres (building) and Los Mina (4 containers), 10 MW each | Li-ion | Irma, Maria 2017 | "no outages were experienced at either array" | coordinator |
| Thevenard Island mini-grid, WA | 640 kWh Li-ion | Olwyn 2015 (Cat 3) | "continued running throughout, on stored battery power"; no damage reported | coordinator |
| Babcock Ranch, FL | 10 steel battery units | Ian 2022 (~100 mph, residents' report) | town kept power; battery state not stated | A |
| Culebra and Puerto Rico schools | small cabinets | Fiona 2022 | no damage reported | A |
| Jamaica homes; Tainan fish farm | residential / small | Melissa 2025; Danas 2025 | no damage reported | A |

Outcomes not found:
- The Guam utility BESS sites in Mawar (GPA Talofofo and Hagatna; KEPCO Mangilao).
- Mayreau's battery in Beryl.
- Ta'u (60 Powerpacks) in Gita 2018.
- Duke Energy Florida Trenton in Idalia, Helene and Milton.

**Mechanisms named by insurers and engineers** (AXIS RCG white paper, Altelium via energy-storage.news, Marsh 2023, Sungrow's PowerTitan 2 paper; all read by A):
- Water: saltwater, flood, rain ingress.
- Humidity after HVAC or auxiliary power loss.
- **None names wind pressure, and none gives claims data.**

The Korean ESS fire inquiry and the EPRI incident database link no fire to weather. Surge or flood damage to a BESS was not reported in any case found; water appears only in guidance and in the Mawar water-in-battery finding already in hand.

**Wind ratings.**
- No major vendor publishes a wind rating. Checked by A: Megapack 2 XL datasheet; Fluence Gridstack and Gridstack Pro; Sungrow PowerTitan 2; Star Charge; Renepoly.
- What vendors give instead: IP55/IP66/NEMA 3R, and seismic options (Gridstack Pro: "SDC D, Conforms to ASCE 7-10").
- Wind capacity is a site anchorage and foundation design item.
- The closest published enclosure analogue is Florida product approvals for generator enclosures (Vult 186–200 mph, Exposure D). One of them states it does not certify operation after the design event.
- No BESS with a Florida approval or a Miami-Dade NOA was found.

**What this changes in the fit.** Six follow-up Fit rows (below the marker) are all untestable: there is no site wind and no denominator. The absence of any wind-damage case, together with the water-only mechanism list, supports refit (b)1 (enclosure and PCS below solar modules at equal ratio) and refit (b)2 (a separate wind-driven-rain pathway).

### 3. Pages still to check from the first run: what was reached

- **CEC 66 m/s sheet.** Read by the coordinator with pdf.js on the CEC site (TN268070, PDF p.193). "Wind load 66m/s", with no averaging, height or exposure. Same sheet: 3,793.92 kWh, 35 t, 20 ft, IP55, C4-M, "Snow load 40 psf", "Seismic zone Zone 4". Register BW-C04 describes it correctly.
- **PNNL-33283.** Coordinator rendered Fig. 4.3 (printed p.24). 10 MW 4 h, 2021: storage block $173.67/kWh, storage balance of system $40.38/kWh, so SBOS is 18.9% of the total (first-run figure confirmed). SBOS is defined as "container, cabling, switchgear … and HVAC" (p.8). **The report has no 100 MW component table**; 100 MW appears only as total cost ranges (Fig. 4.4). That split lives in PNNL's online database.
- **PVSCM 2024 archive.** Still "Temporarily Offline" (HTTP 503) in the browser; the zip could not be fetched. The cost split is still from repo summaries.
- **ASCE 7, FM DS 5-33, NFPA 855, UL 9540.** The standards themselves are still unread (paywalled; the public "DS 5-33" copy is actually DS 5-28, and another redirects). Public code text found: the IFC 1207 construction-documents list (Washington adoption) asks for the "Support arrangement associated with the installation, including any required seismic restraint". IFC 1207.3 sends installation to NFPA 855, the listings and the manufacturer's instructions. **No public text found sets a wind resistance for BESS enclosures.** Wind anchorage falls to the building code (ASCE 7 "other structures" provisions).

### Now verified by the coordinator
- Claim-register copy (hash) and the full admission trail (06, 07 §2–3, BW-C16, 08, current README, derivation, validation, capability, changelog, version register).
- CEC sheet p.193 and PNNL Fig. 4.3.
- The AES Dominicana and Thevenard articles.

### Still unverified (taken from Researcher A)
- Babcock Ranch, Culebra, Melissa, Danas, Guam GPA, Ta'u, Mayreau, Duke and FPL items.
- The insurer and engineer mechanism statements.
- The vendor datasheet checks.
- The Florida product approvals.
- Note: no blind Researcher B was run in this follow-up.

### Pages still to check (updated)
- **Data and standards:** PVSCM 2024 zip (503); ASCE 7, NFPA 855, UL 9540 and FM DS 5-33 texts.
- **Occurrence register:** NOAA Storm Events bulk CSV (blocked by the proxy), so the cell's own occurrence register is still unsearched.
- **Insurer material:** AXIS talk on tropical cyclones and BESS (content not available); GCube full reports; kWh Analytics SRA.
- **Utility filings:** Duke Energy Florida and FPL storm-cost filings; LUMA/PREB; Texas PUC.
- **Unknown storm outcomes:** Guam utility BESS (Mawar); Mayreau (Beryl); Ta'u (Gita).
- **Cost data:** PNNL online database (100 MW split).
- **Outside this clone:** Hazard repo files (BW-S01, BW-S13, MRI-1700).

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/tropical_cyclone_wind_bess/current/curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Integrated battery enclosure | `BESS_ENCLOSURE_TC_REPLACE_MAJOR_V0_1; ..._REPAIR_SENSITIVITY_V0_1` | 🔴 | 0.765 ($1.05M × 80) vs 0.765 | 🟡 | 🔴 | Reverses the field ranking: central DR 0.31 at x = 1 vs solar module ~0.14, while equipment wind damage is rare and mostly cosmetic; no TC-wind BESS damage case found anywhere; losses placed on wind pressure while rain, debris and anchorage are the observed paths (§1, §5; Follow-up). Value: Matches the budget; per-unit cost not re-checked against a public source. |
| Separate PCS | `BESS_SEPARATE_PCS_TC_PROXY_V0_1` | 🔴 | 0.0947 vs 0.0947 | 🟡 | 🔴 | Guam: 2 of 30 inverter systems with minor damage vs 6.0–9.5 expected (p = 0.034 / 5.6e-4); string inverters, so a proxy test (§4). Value: Matches the budget. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Reference wind left to the consumer: 145 ASD / 183 / 197 mph gives DR 0.38 / 0.06 / 0.03 for one event | 14× swing | both |
| Claim register is a stale copy of v0.1 (BW-C02/C06 written before the transfer) | Admission basis open | both |
| Full replacement at major compromise (BW-Q01) moves DR more than any cost benchmark | Policy, not evidence | enclosure |
| Hybrid/DC-coupled sites: shared PCS and POI could be charged by solar and BESS cells | Double count | PCS |
| MV and shared electrical, civil, fieldwork ($15.4M) withheld | Coverage | ⬜ rows |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

## Charts and archives pass, 2026-11-30

**Opened and verified.** The [PVSCM 2024 ZIP Wayback capture of 21 March 2026](https://web.archive.org/web/20260321214257/https://data.nlr.gov/system/files/307/1764611886-PVSCM%202024.zip) contains an HTTP 302 to a time-limited S3 URL. Wayback says the target ZIP was not archived. This does not verify the source cost rows (20/141.3 and 27.5/141.3); they remain values taken from the repository summary, not independently read from the ZIP. The [Tesla guide archive](https://web.archive.org/web/20260123235832/https://digitalassets.tesla.com/tesla-contents/image/upload/Lithium-Ion_Battery_Emergency_Response_Guide_en.pdf) shows seven captures from 23 January to 21 November 2026, with no earlier capture shown. The January PDF body rendered blank, so revision text could not be compared. No chart or table image with a new curve value was readable in these two archive checks.

**Values and labels.** No new damage ratio, cost row, sample size, or label correction was verified. The existing 14.2% limited-damage and 19.5% repair-sensitivity costs remain unverified against the original PVSCM ZIP. They are fractions of selected battery cabinet cost rows, not observed storm damage. No sample or test-group selection applies to the ZIP cost allocation. The Tesla guide contributes a qualitative handling rule, not a fit point.

**Possible refit.** None from this pass. If the original ZIP changes either cost numerator or denominator, recompute the two conditional state costs and the enclosure curves' vertical response; do not fit from this inaccessible archive.

**Still to open.** The PVSCM 2024 ZIP bytes or an independently preserved original; Tesla guide PDF bodies from the 2026 snapshots to compare revisions. The other outstanding sources in the status file remain open.

## Follow-up web search (1 Dec 2026)

**Run:** follow-up search only, by one agent working for the coordinator. The cell was not re-claimed and its state stays "done". No repository, artifact, data file or `team_review.json` was changed. The Data and Fit sheets were not changed either, because no new fit point was found.

**How sources were read.** Every source below was opened through a page-fetch tool that returns extracts of the page, not the raw page. Quotes are as the tool returned them. "Read" means read this way. "Summary" means the source is itself someone else's summary of another report. No chart or image was read. No web-archive page was needed.

### What was searched

About 40 web searches (English, Japanese and Chinese), aimed at the items §7 and the 30 Nov follow-up left open:
- **Storm outcomes still unknown:** Guam utility battery sites after Mawar (2023); Mayreau after Beryl (2024); Ta'u after Gita (2018); Duke and FPL sites after Helene and Milton (2024); Texas after Beryl (2024); Puerto Rico (LUMA/PREB filings); Northern Mariana Islands after Sinlaku (April 2026).
- **Other regions:** Japan (METI and NITE typhoon accident material), China (Typhoon Yagi 2024, Hainan and Guangdong), the Philippines, Western Australia (Cyclone Seroja 2021), Queensland (Alfred 2025), Jamaica (Melissa 2025).
- **Insurers and engineers:** kWh Analytics, GCube, AXIS, FM Global, Swiss Re, Munich Re, AEGIS, Altelium, ESS News.
- **Wind tests and ratings:** vendor datasheets, Florida product approvals, Chinese container typhoon or wind tests, and the DOE/NREL federal battery specification template.
- **NOAA Storm Events:** web search only. The bulk CSV was not reached.

### What was found

**Still no case anywhere of a utility battery container or PCS damaged by tropical-cyclone wind.** This widens the 30 Nov search. It is still a limited search, not proof that no case exists.

| # | Source (link) | What it says | Read how | Weight |
|---|---|---|---|---|
| 1 | [GPA post-typhoon recovery slides, 2023 (NSPE copy)](https://www.nspe.org/sites/default/files/resources/pdfs/23GPAPostTyphoonRecoveryResiliencyEfforts.pdf) | Mawar winds given as up to about 150 mph. Of the 60 MW KEPCO Mangilao solar site (which has a battery system): "It suffered minor damages." The 25 MW Dandan solar site also had minor damage. The battery systems are named only as future "dual service" plans, with no damage status. | Read | Site-level only. Says nothing about the battery part |
| 2 | [Guam CCU board book, 29 Aug 2023, Part 1](https://guamccu.org/wp-content/uploads/2024/04/Board-Books_CCU-Board-Mtg-08-29-23_Part1.pdf) (minutes of 30 May 2023 special meeting, p.3 of 16) | Six days after Mawar, the solar farms had only minimal damage. They would stay off until GPA could "get both energy storage battery systems up and operating". No reason is given for the batteries being off. Damage, grid state and controls are all possible. | Read | First record of the two Guam utility battery sites after Mawar. Outcome: not operating at day 6, cause not stated. Cannot be tested |
| 3 | [GPA progress updates, 8 and 26 June 2023](https://admin.guampowerauthority.com/uploads/GPA_Summary_of_Progress_Mawar_26_June_2023_FINAL_d18e343fdb.pdf) | List thermal units only. No battery or solar status. | Read | None |
| 4 | [Pacific Island Times, 9 Jul 2023, column by a Guam residential installer](https://www.pacificislandtimes.com/post/sun-after-the-storm) | On its home batteries after Mawar: "Our storage systems were not damaged." About 20% needed service only because they had run flat. Its commercial rooftop losses were mostly from debris and loose equipment. | Read | Small home units, probably sheltered. Survival context only, and debris again |
| 5 | [CIGRE Electra, June 2023, Western Power after Cyclone Seroja](https://electra.cigre.org/328-june-2023/global-connections/restoration-of-cyclone-damage-in-rural-western-australia-through-long-term-off-grid-supply); also [Energy Magazine](https://www.energymagazine.com.au/deploying-sps-for-was-cyclone-seroja-recovery-and-beyond/) | Six existing stand-alone solar and battery systems "did not experience any outages during the cyclone". Gusts of almost 200 km/h at landfall (Kalbarri). The systems were inland near Mullewa, so their local wind is unknown. Neither article reports any battery or enclosure damage. | Read | Survival case with no site wind and very small units |
| 6 | [People's Daily energy edition, 23 Sep 2024 (Typhoon Yagi)](https://paper.people.com.cn/zgnybwap/html/2024-09/23/content_26083285.htm); [Huxiu, Sep 2024](https://www.huxiu.com/article/3448062.html) | Yagi losses are named for wind turbines (Wenchang) and solar plants: Hainan Haikong about 43 million yuan; a 40 MW fishery-solar plant in Xuwen. Storage is not mentioned. | Read | Absence of a storage report in a large solar-and-wind loss event |
| 7 | [METI notice, Aug 2025](https://www.meti.go.jp/policy/safety_security/industrial_safety/oshirase/2025/08/250820_00001.html); [METI new-energy working group, doc 024](https://www.meti.go.jp/shingikai/sankoshin/hoan_shohi/denryoku_anzen/newenergy_hatsuden_wg/pdf/024_01_00.pdf); [Hokkaido Shimbun on NITE data, FY2020–2025](https://www.hokkaido-np.co.jp/article/1358276/); [NITE accident report](https://www.nite.go.jp/data/000160839.pdf) | Japan's typhoon accident material covers solar and wind only. One example: 42 solar natural-disaster cases in FY2019. None of these documents mentions battery storage sites. | Read | Absence in Japan's regulator records found. A full storage-site accident series was not found |
| 8 | [Jamaica Observer, 18 Nov 2025](https://www.jamaicaobserver.com/2025/11/18/hurricane-melissa-impacts-renewable-energy-players/); [Gleaner, 22 Mar 2026](https://jamaica-gleaner.com/article/business/20260322/hurricane-melissa-damage-prompts-rethink-solar-reliance-220mw-auction) | Melissa caused "catastrophic" damage at the 37 MW Eight Rivers / Paradise Park solar site. Neither article mentions a battery system there; Jamaica's grid storage is still planned. | Read | Not a battery case |
| 9 | [Risk & Insurance, 27 Oct 2026, summarising kWh Analytics' 2026 Resilient Power Report](https://riskandinsurance.com/case-studies-show-how-operational-discipline-cuts-renewable-energy-losses/) | One owner's battery enclosures were prone to HVAC fires and "water ingress that could lead to thermal runaway". The storm cases in the report are for solar only (Mawar clamp failures). It gives no weather-loss figures for batteries. | Summary (the report itself was not opened) | Water path again. Not storm-specific |
| 10 | [ESS News, 20 Mar 2026](https://www.ess-news.com/2026/03/20/why-bess-insurers-are-sweating-transformers-and-contractor-errors-over-battery-fires/) | Insurers see losses in ancillary equipment and contractor error. IP seals "can be affected either inadvertently or carelessly during install". No share for natural catastrophe or wind. | Read | Water path. No claims split |
| 11 | [Altelium via energy-storage.news](https://www.energy-storage.news/mitigating-energy-storages-unique-natural-catastrophe-risk-with-insurance) | Re-opened. Water is named as the most damaging natural-catastrophe element. Wind is mentioned only as a design item, with no figures. | Read (same source as 30 Nov) | Confirms 30 Nov |
| 12 | [HIS HISbatt-L20 datasheet, 2026](https://a.storyblok.com/f/315858/x/538752e143/datasheet-hisbatt-l20-3720-2026_en.pdf); [Trina Elementa datasheet](https://cdn.enf.com.cn/z/pp/2024/8/vea55p0k75y/trinastorage-elementa-datasheet-compressed.pdf) | IP55 / C4 and IPX5 / C4-H. No wind load, snow load or seismic rating. | Read | Confirms that vendors publish no wind rating |
| 13 | [Florida product approvals FL28906](https://www.floridabuilding.org/upload/PR_Tech_Docs/FL28906_R5_AE_-EVAL1.pdf) and [FL46879](https://www.floridabuilding.org/upload/PR_Instl_Docs/FL46879_R2_II_-DWG2.pdf) | Generator enclosures: Vult 186 and 200 mph, Exposure D, ±65 psf ASD. The generator itself is out of scope. No battery enclosure approval was found. | Read | Same as 30 Nov. Not a battery container |
| 14 | [DOE federal Li-ion battery specification template, 2024](https://www.energy.gov/sites/default/files/2025-04/technical-specifications-lithium-ion-battery-storage-2024.docx); [NREL webinar PR-7A40-93921, 2025](https://docs.nrel.gov/docs/fy25osti/93921.pdf) | The template leaves the wind rating for the buying agency to fill in and asks for NEMA 3R or better. "In severe weather locations, NEMA 4 ratings are recommended." ASCE 7 is cited for seismic only. The 2025 version of the template could not be fetched. | Read (2024 version) | Shows that the federal template treats water as the enclosure question and leaves wind to the site |
| 15 | [DOE/FEMP-0001, 2023, PV storm resilience](https://www.osti.gov/servlets/purl/2570301) | Covers PV only, with nothing on batteries. In St Croix the PV array failed from wind, wind-driven rain and flash flooding, at winds below its design. | Read | Not a battery source |
| 16 | FM DS 5-33: [Oshtemo copy](https://www.oshtemo.org/files/assets/public/v/1/about/documents/pa-233-and-bess/fm-global-ds-5-33.pdf); a Li-ion Tamer copy | The Oshtemo file is really DS 5-28 (DC Battery Systems, interim revision Oct 2025). It has flood and seismic guidance and no wind guidance. The Li-ion Tamer link redirects away. | Read | DS 5-33 is still unread |
| 17 | Mayreau: [Searchlight, 16 Jul 2024](https://www.searchlight.vc/news/2024/07/16/herculean-task-still-awaits-vinlec-beryl); [Caribbean Today, 19 Jul 2024](https://caribbeantoday.com/sections/environment/sections-of-canouan-and-mayreau-could-get-electricity-soon) | The storm "ripped through" the Union Island power station. For Mayreau, only a restoration time is given; the state of its solar and battery microgrid is not reported. | Read | Outcome still unknown |
| 18 | Ta'u (Gita 2018); [CNMI CUC update on Sinlaku, 22 Apr 2026](https://governor.cnmi.gov/gov_content/uploads/2026/04/JIC08-CUC-Situation-Report-4.22.26-.pdf); [Duke Lake Placid (Milton)](https://reneweconomy.com.au/tornadoes-spawned-by-hurricane-milton-carve-corridor-through-florida-solar-farm) | Ta'u: only commissioning articles (2016–2018) found. CNMI: only substation DC batteries are mentioned, and they were not damaged. Lake Placid: damage from a tornado spawned by Milton to a 62 MW solar plant, with no battery mentioned. | Read | No battery storm outcome |

### What it confirms or changes

- **No change to any number, label or fit row.** No source gives a site wind, a count of exposed battery units and a damage outcome together. So there is still no fit point for the enclosure or the PCS curve.
- **Guam utility batteries (new, weak).** The two GPA battery systems were not operating six days after Mawar. The solar farms around them had only minor damage, and GPA gave no damage reason. This neither supports nor contradicts the curve: at x near 1 the curve expects real but mostly partial enclosure damage (central DR 0.31), and "not yet back on" fits both damage and a grid that was still down. A GPA or KEPCO incident report would settle it.
- **The findings on mechanism get stronger.** Insurer and engineering material (Altelium, ESS News, kWh Analytics via Risk & Insurance, the DOE template, FM DS 5-28) names water, humidity, installation seals and flood as the battery risks. None names wind pressure on containers, and none gives a claims split. This supports refit (b)2 (a separate wind-driven-rain path) and red reason 4.
- **The field ranking finding gets stronger.** In Japan (METI/NITE), China (Yagi) and Jamaica (Melissa), regulators and owners report solar and wind turbine typhoon losses but never a storage loss. This supports red reason 2 and refit (b)1 (enclosure and PCS below solar modules at equal ratio). It is still an absence of reports, not a measured comparison.
- **Wind ratings:** confirmed again that none is published. Wind capacity remains a site anchorage design item.

**Team view.** The 30 Nov verdict, "problem: can't tell whether usable", still holds. It should not become "wrong": every contradiction is still a proxy (string inverters at Guam, solar module ranking, absence of reports). No measured battery outcome at a known wind contradicts the curve. Nor does anything found support using it.

**Confidence after follow-up: red, unchanged** (Integrated battery enclosure red / Separate PCS red). The red rests on the stale claim register, the ranking reversal, the Guam proxy test, the mechanism and the 14× reference swing. Nothing found today removes any of these.

### Remaining gaps (pages still to check)

- **GPA / KEPCO incident or outage reports** for the Hagatna and Talofofo battery systems and the KEPCO Mangilao battery system after Mawar: why they were off, and whether any container, HVAC or PCS was damaged. Later CCU board books (Jun–Jul 2023) were not searched page by page.
- **Mayreau microgrid (Beryl)** and **Ta'u (Gita)** outcomes: ask VINLEC or RMI, and ASPA or Tesla.
- **NOAA Storm Events bulk CSV** narrative search (proxy blocked). The cell's occurrence register is still unsearched.
- **The kWh Analytics 2026 Resilient Power Report itself** (only the Risk & Insurance summary was read); GCube full reports; the AXIS talk on tropical cyclones and batteries.
- **Japan storage-site accident series.** A METI/NITE accident list for battery storage sites was not found.
- **Standards:** FM DS 5-33 (the public copies are DS 5-28 or redirect), ASCE 7, NFPA 855, UL 9540. Also the 2025 DOE specification template (fetch blocked).
- **Carried over:** the PVSCM 2024 ZIP (503); Duke/FPL storm filings, LUMA/PREB, Texas PUC; the PNNL online database (100 MW split); Hazard repo files (BW-S01, BW-S13, MRI-1700); the Tesla 2026 archived PDF bodies.
