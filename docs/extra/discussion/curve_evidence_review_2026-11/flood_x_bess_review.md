# Flood × BESS: evidence-completeness review

**Verdict — yellow, with red calibration flags.** The current v1.0 response is reproducible and explicitly called a conservative screening policy. It is not a measured conditional mean. The 0.30 m entry height, all-or-nothing active enclosure loss, saline PCS total loss and freshwater PCS plateau are Tier-4 choices; freshwater PCS ordinates are an exact copy of the flood × solar `FS_INV` engineering proxy (T3). Public field records confirm that water can damage battery systems, but this review found no grid-scale observation pairing local flood depth and same-unit repair cost. Annual use is conditionally admitted in the current artifact, subject to the consumer checks; complete-plant annual metrics remain withheld.

## What the artifact actually computes

| Failure unit and event state | External depth at local grade | Model DR | Same-unit value basis |
|---|---:|---:|---:|
| Active enclosure, fresh or saline | ≤0.30 m / >0.30 m | 0 / 1, strict boundary | $901,380.04 of active hardware, each of 80 |
| Separate PCS, freshwater | 0.30 / 0.32 / 0.40 / 0.45 / 0.60 / 0.90 m | 0 / .05 / .50 / .75 / .95 / 1 | $520,000, each of 20 |
| Separate PCS, saline | ≤0.30 m / >0.30 m | 0 / 1, strict boundary | Same PCS value |

The [CSV](flood_x_bess_review.csv) gives the response at selected depths and field-context rows. At 0.3000001 m, the model moves from zero to a $901,380.04 active-hardware loss per enclosure; saline PCS moves from zero to $520,000. This is a policy discontinuity, not an observed physical threshold. The freshwater PCS nine knots match `FS_INV` byte-for-value, and the source artifact and value-binding SHA-256 pins match the referenced files. The PCS proxy reaches 100% at 0.90 m external depth and remains there, so the deep-water extension is another policy choice.

The covered reference value is $82,510,403.40 of a $109.8 million 2024-dollar plant (75.15%). The remaining $27,289,596.60 (24.85%) is withheld: enclosure racks and fire suppression, electrical balance, civil works, and fieldwork. It is missing response scope, not zero damage. The model counts 80 distinct active enclosures and 20 distinct PCS units; it must not apply full-container cost on top of the active-hardware cost.

## Evidence found outside the current register

- [Tampa Electric's 2024 DSM report](https://www.floridapsc.com/pscfiles/website-files/PDF/Utilities/Electricgas/ARDemandSide/2024/Tampa%20Electric%20Company.pdf), pp. 25–28, documents Hurricane Helene storm-surge intrusion at the MacDonald Training Center BESS. Five of twenty LFP battery **modules** were damaged and replaced; the site had 102 kWh across five cabinets and two 15 kW inverters. The pad and cabinet elevation did not prevent intrusion. This is an adjacent commercial system, with no measured local flood depth or same-unit cost. The 5/20 module fraction is not a container DR or a calibration point, but it demonstrates partial physical replacement after surge water.
- [PG&E's Elkhorn investigation summary](https://www.pge.com/en/newsroom/currents/safety/pg-e-shares-findings-of-september-2022-moss-landing-megapack-inc.html) records rainwater ingress in 88 of 256 Megapacks due to a vent-shield installation defect. All 88 were inspected; damaged parts were replaced and units retested. One Megapack was a total fire loss, as the [fire report](https://www.pge.com/assets/pge/currents/safety/esrg-elkhorn-fire-report-09.2022.pdf) details. This is a useful counterexample to treating every water entry as entire active-hardware replacement, but its mechanism is rain ingress and fire, not external inundation depth.
- [Vistra's Moss Landing notice](https://investor.vistracorp.com/news?asPDF=1&item=217) reports water from a suppression system damaged about 7% of battery modules at its 300 MW/1,200 MWh facility. It supports a component-damage pathway, not a flood depth–DR point.
- [FEMA flood appeal D21](https://www.floodsmart.gov/es/node/534) confirms Hurricane Ian floodwater reached two residential Tesla Powerwalls, but denied full replacement because the claimant did not document the physical damage or repair-versus-replacement economics. This is a claims-evidence warning, not proof that those units escaped damage or a utility-scale DR observation. [NT WorkSafe’s March 2026 alert](https://worksafe.nt.gov.au/__data/assets/pdf_file/0007/1597705/safety-alert-worker-electrical-safety-risks-after-flood-damage.pdf) also documents submerged residential and commercial BESS in Katherine; it gives no unit cost or depth pair.
- The full [NEMA CS 70006-2026 guide](https://ieci.org/wp-content/uploads/2026/07/NEMA-CS-70006-2026-Evaluating-Water-Damaged-Electrical-Equipment-GD-1.pdf) is now accessible. §3.8.7 addresses ESS and acknowledges conditional repair, retrofit, replacement and reuse paths under NFPA 855 while noting NFPA 70's restriction on installing reconditioned ESS; the equipment tables distinguish replacement from manufacturer-guided component reconditioning. It gives no flood-depth or whole-unit cost fraction. Its conditional language deserves a component-by-component disposition check against this cell's blanket replacement policy. The current register's BF-S18 statement that the guide body was unavailable is stale.

[NEMA's 2019 guide](https://www.nj.gov/dca/codes/publications/pdf_other/NEMA_GD_1__2019.pdf) and the existing product manuals also give equipment disposition and safety context without ordinate values. No chart-only depth–damage points or archive-only empirical curve were found in this bounded search. The original `FS_INV` is itself an engineering proxy rather than observed inverter damage data.

## Labels and internal consistency to correct

1. `docs/cells/flood_bess/SOURCES_TO_CURVES.md` labels the Hazard reference plant, Sungrow manual, NEMA 2016 guide, and SMA manual as sources from which curve **numbers** come. The plant supplies an assumed mounting value and budget; the manuals/guide supply qualitative disposition and equipment context. The owner decisions create the step and saltwater rule; only `FS_INV` supplies copied PCS ordinates. The page later explains much of this correctly, making the role tags misleading.
2. The same page says no document describes a flooded utility battery plant. Narrow the claim to the missing evidence pair: no verified grid-scale event with local flood depth, unit repair cost and denominator was found. Tampa Electric documents surge-damaged BESS modules at an adjacent commercial scale; the page's unqualified absence claim now hides relevant field evidence.
3. The page repeatedly describes the October rulings as only “for local testing.” The current `curve_artifact.json`, `capability.json`, `value_binding.json`, `README.md` and release record now conditionally admit annual screening. `known_answers.json` still says “no annual admission” in its `scope` header, and `value_crosswalk.csv` still labels the two covered rows `local_candidate`. Align these status statements with the current owner decision BD-D10 while keeping the explicit prerequisites and partial-property limit.
4. BF-S18 says the 2026 NEMA guide body was unavailable. Record the now-readable guide and review its ESS-specific passage. Its conditional repair/reuse pathways must not be described as empirical proof for either a zero or a one DR.

## Follow-up

**Immediate documentation:** correct source-role tags and status language, add the Tampa Electric, PG&E, Vistra, FEMA and NT WorkSafe cases and current NEMA guide to the evidence register, and preserve the reported distinctions between modules, active enclosures and full plant. **Calibration path:** obtain per-unit post-flood inspection and replacement records with measured local depth, water chemistry/duration, mounting height, module counts, repair cost and unaffected same-unit replacement value. The Tampa Electric case is a promising source contact for module disposition, though its scale differs. **Sensitivity:** test plausible partial active-hardware replacement and entry-height ranges in a separately labeled scenario; do not silently reclassify the owner policy as an empirical mean.

**Pages still to check:** Tampa Electric's detailed work order/insurance costs and actual surge depth at its cabinets; NEMA 2026 Annex A's exact ESS and PCS table marks in the PDF image; equipment-specific Sungrow/Tesla/SMA flood clauses against the modeled failure-unit boundary; original `FS_INV` derivation for its source assumptions; Hazard consumer enforcement of water-condition selection, per-unit caps and missing mass; whether a grid-scale flood claims set exists in restricted insurer/operator records. Public field cases above do not permit fitting the response.

**Verification record:** The coordinator read the current artifact, binding, known answers and source page, checked source and value SHA pins, compared all nine PCS knots with `FS_INV`, and recomputed selected step/PCS outputs and value coverage. Two independent researchers searched public primary sources and checked the field cases. The NEMA ESS passage, FEMA appeal, NT alert and Tampa Electric record were opened; the NEMA Annex A marks and underlying claims records remain for direct image/owner verification. No repository file was changed.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/flood_bess/current/curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Battery enclosure — active hardware (cells, BMS, thermal) | `BESS_ACTIVE_CONTACT_STATE` | 🟡 | 0.657 ($901,380.04 × 80 = $72.11M of $109.8M) vs BESS budget enclosure 0.765 ($1.05M × 80 = $84M) | 🟡 | 🟡 | T4 owner policy: 0 to 1 step at 0.30 m, fresh or saline; Tampa Electric (5 of 20 modules replaced after surge) and PG&E Elkhorn (88 rain-ingress units repaired) show partial replacement happens, but no depth/cost pair ("What the artifact computes"; "Evidence"). Value: Deliberate: BF-Q01 replaces active hardware only (85.85% of the enclosure by a T3 donor-cost allocation, doc 04); container/racks/fire suppression ($11.89M) withheld. The dashboard label "enclosures 0.657" should read "active hardware". |
| Separate PCS | `BESS_PCS_INUNDATION_PROXY; BESS_PCS_SALINE_CONTACT_STATE` | 🟡 | 0.0947 ($520,000 × 20) vs 0.0947 | 🟡 | 🟡 | Freshwater shape is an exact copy of flood × solar FS_INV (itself an engineering proxy, T3); saline full replacement is T4. Value: Matches the budget; per-unit cost not re-checked against a public source. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Water assumed to enter at 0.30 m (mounting height), not an OEM rating | Step location for both parts | both |
| 24.85% of plant value withheld (racks/suppression, electrical balance, civil, fieldwork) | Coverage, not zero | ⬜ rows |
| known_answers.json says "no annual admission" and value_crosswalk.csv says local_candidate, against the current release (Labels 3) | Status labels | both |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened. The value findings for this cell were first checked by JL on 30 Nov; I re-read the same files and confirm them, with the corrections noted in the table.
