# Flood × substation and reused response bindings: evidence-completeness review

**Verdict — yellow, with red evidence flags for the wind and wildfire transfers.** The flood artifact exactly repeats the eleven knots of the pinned flood × wind FEMA table. All four substation binding source hashes match current artifacts; the three catalogue hashes match the corresponding binding files. This establishes reproducible reuse. It does not establish empirical fit. Independent substation estimates exceed the flood table under different conditions. Hurricane/convective wind and wildfire responses are Tier-4 synthetic transfers without observed same-axis repair-cost calibration. Coastal flood use is a separate Tier-4 decision, and 52.38% of the fenced station value remains withheld for wildfire.

## Source and response inventory

| Application | Numerical source and target | Boundary |
|---|---|---|
| Pluvial, riverine and coastal flood | [FEMA Hazus-MH 2.1 Table 7.9](https://www.fema.gov/sites/default/files/2020-09/fema_hazus_flood-model_technical-manual_2.1.pdf): whole-substation DR 0–15% at 0–10 ft; same ESSL/ESSM/ESSH knots | Coastal use copies the response without a salt/wave adjustment as an explicit T4 screening index. [Current Hazus 7](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-fltm_06272025_0.pdf) does not run electric-power loss functions. |
| Hurricane wind | Pinned `tropical_cyclone_wind_solar` `TCWS21_GSU_SUBSTATION_SCREENING_T4_ORDERED_STATES`: state costs 0/.08/.35/1, β=.35, central pressure-ratio medians .95/1.30/1.70 | Whole GSU source response transferred to the selected 345/138 kV AIS yard; unweighted lower/central/upper resistance scenarios. |
| Convective strong wind and tornado direct loading | Same hurricane numerical response | Additional cross-hazard T4 transfer; tornado debris, rotation, pressure change, duration and electrical cascades are unmodeled. |
| Wildfire | Pinned `wildfire_solar` `WSV1_MV_EQUIPMENT_THERMAL`: DR .001/.006/.03/.12/.35/.70 at FSim classes 1–6 | Solar MV equipment response transferred to eight station equipment value rows. Other fenced value withheld. |

The [CSV](flood_x_substation_review.csv) gives every flood knot, all wind resistance scenarios at five pressure ratios, wildfire class rows, and external comparison points. I independently recomputed the wind ordered-state expected DR from the artifact's medians, β and state costs. At pressure ratio 1, its lower/central/upper DRs are 0.30902/0.14797/0.05743. Class-6 wildfire equipment DR is 0.70. These are model outputs, not observations.

## Unused evidence and fit challenges

- [Williams et al. 2025](https://onlinelibrary.wiley.com/doi/full/10.1111/jfr3.70045), §3.2.2/Figure 7: New Zealand expert-estimated 3 m substation damage is 52–76% for medium voltage and 49–70% for a high-voltage grid exit point, versus this artifact's 14.84% at 3 m. The study gathered 46 responses overall, not 46 for each substation type. This is a synthetic cross-region sensitivity comparison; the component-specific sample and full lower-depth table remain to extract.
- [Entergy Texas 2009](https://interchange.puc.texas.gov/Documents/37744_220_642867.PDF), Appendix D: a Katrina/Rita-informed typical-substation engineering estimate gives 22% at 4 ft and 25% at 8 ft, versus 7% and 12% here. Water/storm-surge state and cleanup are mixed. The current curve withholds at Entergy's 12 ft point.
- [NEMA CS 70006-2026](https://ieci.org/wp-content/uploads/2026/07/NEMA-CS-70006-2026-Evaluating-Water-Damaged-Electrical-Equipment-GD-1.pdf), now accessible in full: saltwater, contaminants and exposure duration affect electrical equipment; electronic protective relays/trip units require replacement, while overall switchgear and liquid-filled transformers may be reconditionable with manufacturer checks. It gives disposition guidance, not station DR knots. [Ameren Illinois's 2026 climate exhibit](https://www.icc.illinois.gov/docket/P2026-0051/documents/375149/files/657598.pdf), Appendix E Table 10, contains component flood-depth repair/replace thresholds; the chart/image requires direct visual confirmation before importing its cells. These are inputs for future component work and a reason to pressure-test the coastal equal-depth transfer.
- [Pyrologix California 2022](https://pyrologix.com/reports/CAL_WildfireRiskPilot_Report.pdf), Table 6, gives *whole-substation relative-value response scores* 0/0/0/−10/−20/−30 for six fire-intensity levels. The reused wildfire DR is 0.001/.006/.03/.12/.35/.70 on **equipment value**. The source and model share six intensity bins but differ in endpoint and denominator. Their class-6 magnitudes differ by 40 points; this is a warning against treating the T4 DR as measured, not a statistical contradiction.
- [PNNL-33587](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-33587.pdf) summarizes a terrain-dependent substation wind fragility based on internal Hazus tables. It describes damage-state probabilities, not same-station repair-cost DR. No independently measured wind-speed/repair-ratio series was found for the hurricane or convective transfer.

## Value and field check

The flood, hurricane and convective bindings each use the same $27,353,236.37 fenced installed-cost proxy; road and support allowances total $3,061,823.44 outside it. At 10 ft flood depth, the screening direct-loss amount would be $4,102,985.46 for this reference only. Wildfire binds $13,025,357 of equipment value, leaving $14,327,879.37 of fenced value without a response; class 6 would produce $9,117,749.90 on that equipment basis, or about 33.33% of the fenced value. I checked the binding values and source SHA pins directly.

[NERC's 2022 flood lesson](https://www.nerc.com/pa/rrm/ea/Lessons%20Learned%20Document%20Library/LL20220404_Substation_Flooding_Events_Highlight_Potential_Design_Deficiencies.pdf) records shallow relay-room flooding and operational trips, without an event repair-cost ratio. [Con Edison's Sandy plan](https://www.coned.com/-/media/files/coned/documents/services-outages/post-sandy-enhancement-plan.pdf) documents salt-surge damage but no matched depth/value pair. I found no measured substation event series with both local flood depth, wind demand or wildfire class and direct repair cost on this bound value basis.

## Label corrections

1. `docs/cells/flood_substation/SOURCES_TO_CURVES.md` marks the current Hazus status manual and `SUB-A01` station value binding as sources from which curve *numbers* come. Only FEMA Table 7.9 supplies the flood ordinates; the binding supplies the station and dollar denominator.
2. The page says FEMA's Table 7.9 was “built for fresh water.” The indexed original manual did not establish that water-quality domain. The clean-freshwater restriction is a T4 gate in `flood_wind`; this standalone cell separately makes a T4 coastal transfer. State those choices as choices, without attributing them to FEMA.
3. The page says the three artifact tier rows carry no source IDs. Each row has a singular `source` key (`FW-S011`, `SUB-A01`, `SUB-A02`).
4. The binding selects `ESSM` for a 345/138 kV station. The rationale in `docs/plans/substation_damage/assumptions.md` should cite the applicable Hazus voltage-class definition explicitly. This is a classification traceability issue; all three source curves are numerically identical here.

## Recommended follow-up

**Quick fixes:** Correct the source-role/water-quality/provenance labels and make the ESSM rationale explicit. **Refit possible now:** none that meets same-unit field-calibration standards. Williams/Entergy support a bounded flood sensitivity; Pyrologix supports a clearly labeled wildfire alternative-score comparison; neither should silently replace the current source. **Research/data questions:** acquire substation-specific event repair bills and local hazard measurements; review NEMA/Ameren component dispositions against the 31-row station inventory; seek measured wind and fire component response and verify the coastal loss scope with site records.

**Pages still to check:** original FEMA Table 7.9 image against all eleven transcribed knots; Williams supplement Data S4/Figure 7 at 0.5/1/2 m and per-component sample counts; Ameren Table 10 image; NEMA current guide applicability to the selected station's exact equipment; Pyrologix class-to-FSim mapping details; consumer behavior for >10 ft unknown-response annual contributions. No web archive was needed for the claims above.

**Verification record:** Coordinator independently read current cell artifacts, bindings, catalogue, source and value records; recomputed FEMA, ordered-state and wildfire outputs; checked all four local source SHA pins; opened Williams, Entergy, NEMA and Pyrologix primary sources. Two researchers performed independent public searches. The FEMA table image, Ameren chart cells and Williams supplement remain unverified in this run; external cross-context differences are explicitly labeled as sensitivity checks.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/flood_substation/current/flood_substation__model_v1_0__docs_r1__curve_artifact.json; docs/contracts/hazard_handoff/substation_{hurricane,convective_wind,wildfire}_screening_v1/binding.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Whole station — flood | `FW_HAZUS_2_1_SUBSTATION_SCREENING_PWL` | 🟡 | 1.0 × $27,353,236.37 fenced vs Hazard budget station TIV $27,353,236.37 | 🟡 | 🟡 | Knots repeat the pinned FEMA table exactly; Williams (52–76% at 3 m) and Entergy (22%/25% at 4/8 ft) exceed it under different conditions; coastal use is a T4 copy (Unused evidence). Value: Matches Hazard's budget; the MISO MTEP24 rates were not re-opened in any review and $1.26M (4.6%) are twin/agent allowances. |
| Whole station — hurricane wind | `TCWS21_GSU_SUBSTATION_SCREENING_T4_ORDERED_STATES (reused)` | 🟡 | 1.0 × $27.35M vs $27.35M | 🟡 | 🟡 | Untested T4 transfer of the solar GSU record to a 345/138 kV yard; the source record itself has no wind evidence (TC × solar §5); PNNL fragility gives damage-state probabilities, not DR. Value: As above. |
| Whole station — convective wind and tornado | `same reused record` | 🟡 | 1.0 × $27.35M vs $27.35M | 🟡 | 🟡 | Same untested transfer, plus tornado debris, rotation and pressure change unmodeled. Value: As above. |
| Electrical equipment — wildfire (8 rows) | `WSV1_MV_EQUIPMENT_THERMAL (reused)` | 🟡 | $13,025,357 (0.476 of fenced) vs Hazard budget's eight equipment rows, $13,025,357 | 🟡 | 🟡 | 70% at c6 vs Pyrologix substations 30%; the later wildfire reviews found GTR-235/Thompson at 80%, so it sits inside a 30–80% spread (wildfire × solar §9.1). Value: Matches; the other $14,327,879.37 (52.38%) of fenced value is withheld, not zero. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Station value is a MISO MTEP24 new-build proxy (2023 vs 2024 USD wording in the source) | Every dollar result | all four |
| ESSM class chosen without a cited Hazus voltage definition (Labels 4); all three classes identical here | Traceability only | flood |
| Wind bindings use an ASCE MRI300 regional design reference, not station capacity; resistance scenarios unweighted | Demand ratio | hurricane, convective |
| Flood response withheld above 10 ft; consumer handling unknown (Pages still to check) | Deep-water loss | flood |
| First-run 'red evidence flags' for the wind and wildfire transfers: no evidence against the wind transfers was found (untested), and the wildfire flag is softened by GTR-235 | Why these parts are yellow, not red | hurricane, convective, wildfire |

**Cell confidence:** stays yellow; the worst part is yellow.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

---

## Charts and archives pass, 2026-11-30

Scope: only numbers in chart or table images, and older or replaced versions of pages. No new field-event searches and no new outside checks. Rows FSCA01–FSCA10 sit below the "Charts and archives pass" marker in the data file. The flood items (FEMA, Williams, Entergy and NEMA) were read once for flood × wind and are reused here. Their full rows are FWCA01–FWCA09 in `flood_x_wind_review.csv`, and the screenshots are in `evidence/charts_archives_2026-11-30/flood_x_wind/`.

**Result in one line:** no anchor, and confidence stays **yellow**. The flood knots are now verified against the original FEMA page. The higher Williams and Entergy values are firmer than before, but they are still judgment estimates. Two statements in this cell's first report were wrong. The station value rests on a cost guide that MISO has since replaced twice.

### What was opened

| Item | Opened | How |
|---|---|---|
| FEMA Table 7.9 (original) | PDF p.360 | Page image (shared with flood × wind) |
| Williams 2025 Figure 7, Figure 11(e), Data S4 | Full-size images; supplement p.1 | Measured with calibration; printed cells |
| Entergy 2009 Appendix D | Scanned exhibit pp.45–52 | Page images |
| NEMA CS 70006-2026 Annex A | PDF pp.19–20 | Printed table |
| MISO cost guide, MTEP24 / MTEP25 / MTEP26 | MTEP24 guide tables; MTEP25 and MTEP26 PSC presentations and MTEP26 guide text | Fetch summaries; sums mine |
| Ameren 2026 Table 10 | **Not opened** | ICC reCAPTCHA |

**Sweep flags.** (i) Published yearly or updated in place:

- The MISO cost guide behind SUB-A01 and every binding's dollar value. MISO states it updates the guide yearly; MTEP25 came out in June 2025 and MTEP26 in June 2026.
- The Hazus release series behind FW-S012 (now Hazus 7.2).
- The NEMA GD 1 successor, used in this cell's first report.

(ii) Key numbers in an image: FEMA Table 7.9, the Williams figures and supplement, the Entergy scans and Ameren Table 10.

The reused hurricane, convective and wildfire records (TCWS21, WSV1) were swept in the tropical_cyclone_wind × solar and wildfire × solar passes. The convective binding's NIST and NWS EF-scale pages are text only. No web-archive snapshot was needed.

### Values found

- **Flood knots (FSCA01).** ESSM matches 0–15% at 0–10 ft, and the three classes are identical. The table page states no water type, sample or derivation.
- **Williams Data S4 (FSCA02).** The class closest to the 345/138 kV reference is the HV grid exit point (n=14):

  | Depth | Curve | Weighted min-hazard | 5th percentile | Weighted max-hazard |
  |---|---|---|---|---|
  | 0.5 m | 3.3% | 14.0% | 0.0 | 34.1% |
  | 1 m | 6.3% | 22.0% | 1.2 | 45.5% |
  | 2 m | 9.6% | 34.7% | 11.3 | 61.0% |
  | 3 m | 14.8% | 48.8% | 17.8 | 69.7% |

  The curve is below the 5th percentile at 2 and 3 m. The MV substation (n=16) and LV distribution substation (n=19) are similar. The authors' Fig. 11(e) draws this same Hazus table under their minimum curve. Fig. 7's box statistics do not match S4, probably because Fig. 7 is unweighted (inferred).
- **Entergy (FSCA04).** 22% / 25% / 58% at 4 / 8 / 12 ft and 111% at 16 ft, of a $5.5M new typical substation. The 0–12 ft estimates are water damage only, and cleanup is 1.4–2.3%.
- **NEMA 2026 Annex A (FSCA05).** Liquid-filled transformers are "Replace", with an insulating-oil analysis required. Breakers in MV/LV switchgear and LV switchgear "may be reconditioned".
- **MISO value basis (FSCA06–07).** Every MTEP24 unit cost I checked reproduces the budget rows: breakers, disconnects, bus supports, VTs, relay panels, control enclosure, transformer $/MVA and site work. The later editions raised costs:
  - MTEP25: electrical equipment material +8%, steel support material +6%, everything else +4%.
  - MTEP26: +4% to 2026 USD, with breakers, disconnects and power transformers raised more (rate not stated).

  **Estimated by my arithmetic, not read from the workbooks:** the $27,353,236.37 proxy is about 8–12% or more below the 2026 basis. That raises dollar loss in proportion and leaves the damage ratio unchanged.

### Label errors

1. **This cell's first report, NEMA.** It said the 2026 guide lets liquid-filled transformers be reconditioned with manufacturer checks. Annex A marks them "Replace", subject to oil analysis.
2. **This cell's first report, Entergy.** It said water/storm-surge state and cleanup are mixed. The exhibit limits 0–12 ft to water damage, and cleanup is small.
3. **First-report label 2 is now confirmed.** The original Table 7.9 page says nothing about fresh water.
4. **Value basis.** `MISO_MTEP24_PUBLISHED_TABLES_UNESCALATED_REFERENCE` is accurate but two editions old. The catalogue and dashboard text "MISO MTEP24 published cost tables" should carry the edition year as a limitation.
5. **FW-S012 (inherited).** The limitation cites the Hazus 7.0 manual; Hazus 7.2 is current.

### Possible refits (described only; nothing fitted)

- **Flood, freshwater and coastal.** An upper sensitivity using the Williams S4 weighted minimum-hazard values would be:
  - HV GXP: 14.0 / 22.0 / 34.7 / 48.8% at 1.64 / 3.28 / 6.56 / 9.84 ft.
  - MV: 14.3 / 25.0 / 42.0 / 52.4% at the same depths.

  Entergy 22% / 25% at 4 / 8 ft falls between the current curve and that band. This would raise the curve about 3–4 times at 1–3 m. For the coastal T4 copy, Entergy's salt-water experience is the closer match.
- **Value.** Re-pricing the 31 rows from the MTEP26 workbook would move every dollar result by the escalation factor. It is not a curve refit.

### Still could not open, and why

- **Ameren Appendix E Table 10.** The ICC docket site needs a reCAPTCHA solved by a person. I did not work around it. JL can open it in a browser and save the page.
- **MTEP25 and MTEP26 workbooks.** They are xlsx files at unconfirmed addresses; the MTEP25 guide PDF link returned an error.
- **Hazus 7.2 release notes.** They ship only with the software download.
- **NEMA MV-switchgear row.** It is cut off at the page edge.
- **Not opened** (not chart items): Pyrologix Table 6 and its class mapping.

### Verified vs taken from others

**Verified by the coordinator from the page or image:** the FEMA table, Data S4 cells, Entergy scans and NEMA Annex A.

**Measured, with calibration given:** Fig. 7 and Fig. 11(e).

**Taken from fetch summaries of MISO documents:** the MTEP24 unit costs (my sums reproduce the repo rows exactly) and the MTEP25/26 escalation rates.

**Reused:** the tropical_cyclone_wind × solar and wildfire × solar passes for the reused bindings.
