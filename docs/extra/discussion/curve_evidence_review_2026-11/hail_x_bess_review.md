# Hail × BESS — evidence-completeness review

**Date:** 2026-11-30 · **Track:** late · **Scope:** gap evidence search only

## Verdict — yellow

THE TEAM has no hail × BESS curve to audit or fit. The `docs/cells/catalogue/hail_bess.json` marks a gap, and there is no `docs/cells/hail_bess/` directory. Public evidence identifies credible hail-exposed parts—enclosure shells, roof deflagration panels, cooling fins, and exposed power electronics—but this search found no measured utility BESS hail damage ratio and verified no named field loss with an event intensity and repair cost. The result is a useful component and research scope, **not a calibrated curve**. Confidence is yellow because the NOAA, NITE, and insurer occurrence surfaces remain unchecked at source.

## Sources found versus used

| ID | Source and exact pointer | What it establishes | Fit role |
|---|---|---|---|
| EPRI-1 | [EPRI climate vulnerability inventory](https://apps.epri.com/climate-vulnerabilities-adaptations/en/vulnerabilities.html), search-index rows 73–75 | Three distinct BESS hail mechanisms: electrical equipment and controls (73), deflagration panels (74), enclosure integrity (75). | Mechanism inventory; no failure count, intensity or DR. Full interactive rows still to check. |
| FM-1 | [FM Data Sheet 1-34 (2026)](https://www.fm.com/FMAApi/data/ApprovalStandardsDownload?itemId=%7B360F78C2-585A-496E-AD04-CD891A30A93D%7D), §§2.2.1.8, 2.2.2.7–8, 3.3.1, 3.4.1 and Figs 3.3.1-1–2 | Small hail can damage HVAC condenser fins; hail guards protect them. Exposed fragile equipment can require replacement. Its 72 J and 19 J recommendations concern protected outdoor equipment in specified hazard areas. | Generic equipment analogue and design guidance; neither energy is a BESS failure threshold. |
| REMBE-1 | [REMBE BESS product page](https://rembe.us/industries/bess/), “BESS Smart Venting Series” and product list | OEM says moving venting from the roof to container sides removes its snow/hail concern. | Configuration lead; marketing/design claim, no observed loss. |
| TCEQ-1 | [Texas state-commissioned study](https://www.tceq.texas.gov/downloads/p2/recycling/tceq-sb1290-final-report_sfr-132.pdf), October 2024, PDF p.37 | Qualitative assessment that reinforced steel structures usually protect battery packs from hail and other weather hazards. | Protective counterpoint; no sample, observed zero-loss case, or DR. |
| TSH-1 | [City of Tshwane tender](https://www.etenders.gov.za/home/Download/?blobName=81775aea-ffff-4d6a-96c2-2d90c2d98458.pdf&downloadedFileName=EED+08-2024.25.pdf), 2024, PDF pp.34–35 | Requires a small PV streetlight battery enclosure to be hail resistant and tested with 11 impacts of 25 mm ice balls at terminal velocity, adapting a PV module test. | Adjacent test requirement only; no results, utility-container transfer, or damage ratio. |
| CAL-1 | [California Energy Commission filing](https://efiling.energy.ca.gov/GetDocument.aspx?DocumentContentId=73259&tn=239815), response 48, PDF p.6 | An example proposed BESS enclosure has an IK09 impact rating; the filing says the design was not yet selected. | Product-design example; IK rating is not a hail curve or a measured loss. |
| KOP-1 | [2025 steel-sheet experiment](https://www.acadlore.com/article/JCHE/2025_3_1/jche030105), Tables 2–3 | Hail impacts dent thin steel sheets; geometry, thickness, energy and dent depth are recorded. | Material analogue only. Dent depth is not replacement-value DR or loss of enclosure integrity. |
| PARKER-1 | [Parker battery-inverter manual, third-party mirror](https://manualzz.com/doc/7042351/890gtb-battery-inverter-product-manual), §§3, 5 | Manufacturer text says damaging hail can injure enclosure paint or condenser fins; coil-area bands guide inspection/repair. | Direct PCS mechanism and repair-unit lead, but no hail size, frequency, event sample or DR. Official-hosted manual still to check. |

**Used by the existing curve:** none; no hail × BESS curve or cell package exists. The `docs/evidence/occurrence/bess/hail.json` and `docs/evidence/occurrence/bess/hail.md` leave all five buckets at `not_searched`. This review does not change those governed files. Researcher B independently found EPRI-1, TCEQ-1, REMBE-1, TSH-1, KOP-1 and PARKER-1; Researcher A independently found EPRI-1, TCEQ-1, TSH-1 and FM-1. The coordinator re-opened every source used for a numerical or principal finding.

## Label errors

No curve labels or anchors exist to check. The catalogue's “no curve and no documented plan” label matches the checked files. The occurrence register's `not_searched` is still the right status: an open-web search is not the two-surface occurrence search required by its own rule. In particular, the Texas study must not be relabelled as a measured zero-loss case, the municipal 25 mm test must not be labelled utility-scale performance, and the FM 19/72 J advice must not be labelled a failure threshold.

## Fit and field check

There is no artifact, so no predicted DR, residual, contradiction table or refit is possible. The accompanying [data table](hail_x_bess_review.csv) records every numerical item cited here and a fit row marked `not_applicable`. No named, dated, place-specific utility BESS hail damage case was verified. The 2024 Texas statement is an expectation about enclosure protection; FM's damaged HVAC photographs are generic equipment, not a utility BESS event.

## Findings

### Quick documentation fixes

1. In a future governed update, link the catalogue gap to a bounded hail × BESS research plan and preserve `not_searched` until the occurrence protocol is run. This report is the external review record; it does not edit THE TEAM's repo.
2. Scope distinct failure units: exposed PCS/controls, roof or side deflagration panels, enclosure weather seal/shell, and HVAC condenser fins. Battery cells inside an intact enclosure need a separate ingress or internal-damage pathway rather than a direct hail assumption.
3. Record selectors for enclosure material and impact rating, vent position, coil guarding, and exposed equipment. State clearly that IK and PV-module ice-ball tests are design checks, not repair-cost curves.

### Refits possible now

None. There is no existing hail × BESS curve and no matched `hail intensity → component repair cost / replacement value` dataset. The steel-sheet dent experiment cannot supply the missing repair and safety consequences.

### Research questions and likely respondents

- **OEMs and test labs:** What are the hail-size/energy pass and failure observations for actual container roofs, seals, vents, PCS, and cooling units? What were the sample sizes, selected impact points, and post-test water/electrical checks?
- **Operators and insurers:** Are there utility BESS hail claims or post-storm inspections with site hail estimates, component invoices, and confirmed no-loss exposures?
- **THE TEAM with JL:** Which of the candidate failure units and value buckets belong in the first screening response, and which are withheld until a physical repair rule is defensible?

## Pages and records still to check

- EPRI's interactive full rows 73–75 and linked references; its fragility inventory for any hidden hail-specific BESS item.
- NOAA Storm Events narratives, NITE Japan accident CSV, and insurer/operator notices using the occurrence register's specified searches. A general web search does not close these.
- The official-hosted Parker manual and actual OEM enclosure/vent/HVAC test reports, including any results behind the municipal tender.
- FM Figures 3.3.1-1–2 at full image resolution, if image details will be used to define a future repair state; no number was measured from them here.
- A field source with date, place, named BESS component, hail intensity and repair outcome, if one exists.

## Verification boundary

The coordinator directly checked the local catalogue and occurrence files and re-opened the EPRI search-index rows, FM PDF text and figure captions, tender PDF pp.34–35, Texas report p.37, REMBE page, California filing, steel-sheet tables and Parker mirrored manual text. The EPRI interactive page itself returned no readable full rows; the Parker text is a third-party mirror. “No utility BESS hail loss found” is the result of this bounded search, **not** evidence that none has occurred.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `none (gap; catalogue/hail_bess.json)`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

No curve exists for this cell, so there are no parts to grade. All BESS parts are ⬜ for this hazard in `PART_MATRIX.md`.

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| No curve, no artifact, no value binding | Nothing to grade; mechanisms named (exposed electronics, deflagration panels, cooling fins) | all BESS parts ⬜ |

**Cell confidence:** stays yellow (gap cell; no part curves).

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
