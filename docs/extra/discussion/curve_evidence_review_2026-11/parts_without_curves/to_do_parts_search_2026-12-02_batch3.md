> **Provisional: failure mechanisms and ratings, not damage evidence.** These searches say how a part can fail and
> what it is rated for. They do not give repair cost against hazard intensity, so no curve rests on them.

# Search results: the third batch, the hail × solar parts the cell calls 'no direct damage'

Written 2 December 2026 from the prompt `to_do_parts_search_prompt_2026-12-02_c.md`. It follows the layout of the earlier batches (`to_do_parts_search_2026-12-02_v2.md` and `to_do_parts_search_2026-12-02_batch2.md`) and the corrections in `to_do_parts_search_reply_2026-12-02.md`. Report only: no repository file was changed.

## How I read the prompt

- **Where I read the repositories.** Only `m_n` was connected to this chat. The `Damage Modeling` folder could not be connected, so I read the Damage repository from GitHub (`aamani-ai/Damage_Modeling`, `main`, commit 06b5c22, 2 December 2026, 07:20 US Eastern). Anything changed on the computer and not yet pushed is not in what I read. Hazard was read from GitHub too (`aamani-ai/Hazard_Modeling`, `main`, commit 57f8d69, 25 November 2026), the same commit as the earlier batches.
- **Not searched:** the explainer pages in `damage-review-res/` (the folder was not connected and I could not find it), `infrasure-damage-curves` and `Learning/`.
- **The rule between the two outcomes** is the prompt's: is there a believable way for hail to damage this part? No gives 'no direct damage'. Yes, or it cannot be ruled out, gives 'withheld'.
- **What counts as damage.** A dent that leaves a steel cabinet or panel working is not counted as damage here, the same reading the hail × real estate cell uses (decision D-HRE-05). Broken fins, gauges, plastic boxes, cable insulation, glass and ruptured panels are.
- **Classification** is by the best evidence found. A decision that rests on my reasoning and not on a source is classified 'nothing found' and marked as a reasoned judgment, as the reply asked.
- **Mixed rows** are decided as a whole. If any part of the row is damaged and the value is not split, the row is withheld until it is split, as in the earlier batches.
- **Labelled judgment curve.** I used the earlier batches' test: damage is clearly real, the part matters, and Hazard can drive it. No part here passes all three today.
- **`team_review.json`** was read at commit 06b5c22. Each of the five parts has two `kind: "call"` events, both 'no direct damage': 21 June 2026 (the v1.3 package) and 24 November 2026 (cell declaration, 'no one has reviewed this part on its own yet'). Each `no_curve_notes` entry has status `no_damage`, checked 1 December.
- **Latest reviews.** There is no `hail_x_solar_review.md`. Hail × solar was reviewed separately on 24 November and is not in the per-part pass.
- Sources I could not open are listed at the end, with nothing quoted from them. Anything marked *inference*, *my reading* or *my reasoning* is mine, not a statement from a source.

## Summary

| # | Cell | Part | Value share | Hazard can drive it? | Classification | Proposed decision |
|---|---|---|---|---|---|---|
| 1 | hail × solar | Foundations | 0.035 | yes | nothing found | keep 'no direct damage' |
| 2 | hail × solar | Inverters and combiners | 0.045 (inverters 0.037, combiner boxes 0.008) | yes | found, not usable | change to withheld |
| 3 | hail × solar | Collection cable | 0.079 | yes | found, not usable | change to withheld |
| 4 | hail × solar | Transformers, switchgear and the GSU substation | 0.121 | yes | found, not usable | change to withheld |
| 5 | hail × solar | Civil works: roads, fencing, buildings | 0.036 | yes | found, not usable | change to withheld (until the value is split) |

Four things stand out. First, only foundations keep 'no direct damage'; the other four change to withheld. Second, the same insurer case answers two of the prompt's leads: two-inch hail damaged DC string cables and equipment casings at a stowed plant where the modules were unharmed, and the value workbook puts DC cables in the cable row, not the module row. Third, the cell's own workbook was less firm than the dashboard notes: it already allowed for exposed enclosures, damaged substation housings and auxiliaries, and above-ground cable. Fourth, no source gives a count or a repair cost for any of these parts, so nothing here supports a curve; every sign is that the damage is small next to the modules, but small is not zero. The five parts together are 31.6% of the plant's physical value, and the four that change are 28.1%.

## 1. hail × solar: Foundations

**Value share.** 0.035. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map row 4: driven piers 25.95 and the pad for inverters and electrical equipment 5.17, together 31.12 of 877.80 USD/kWdc physical base (NREL bottom-up cost model).

**What the cell said and why.** The v1.3 write-up (dossier section 16, line 874) puts civil works, foundations and site drainage in one row: 'DR≈0 for direct hail v1', because direct hail does not normally drive their replacement. The workbook (`Hail_Solar_Coverage` row 20, piles and drainage) says it is not a direct hail failure mechanism and matters for flood, wind and snow instead. The v1.2 version said the same (archive, `README_hail_solar_v1_2.md` line 85). No source is named in any version. `team_review.json` has two `kind: "call"` events, both 'no direct damage': 21 June (the v1.3 package) and 24 November (cell declaration, from `docs/cells/catalogue/hail_solar.json` line 15), which says no one has reviewed this part on its own yet. The `no_curve_notes` entry (checked 1 December) calls it the team's judgment with no search or field data.

**Latest reviews.** None for this part. `REVIEW_PROGRESS.md` says hail × solar was reviewed separately on 24 November, with no status file, outside the per-part pass. `PART_MATRIX.md` shows ⬜ for foundations under hail. The coverage standard itself uses this as its example of a true zero (`docs/method/standards/03_failure_unit_coverage_standard.md` line 102).

**Can Hazard drive a curve?** Yes for hail size. Hazard gives daily maximum MESH (a radar estimate, in mm) for hail × solar, and a day counts as severe from 25.4 mm (Hazard `docs/hazards/hail/README.md` lines 61 to 62). But Hazard's hail × solar result stands for the module field only (the same file, line 43, says the site result covers PV array value and is not whole-plant), and it gives no wind speed for the same storm.

**Blocker.** None from Hazard. There is no believable way for hail to damage the part, so there is nothing to price.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, `docs/extra`, `docs/method` and every cell folder for hail with foundation, pile, pier and pad. Nothing describes hail damage to a foundation. One contrary rule exists: the hail × wind farm proposal refuses to give foundations a numeric zero only because the impact looks weak (`docs/cells/hail_wind/proposed/CLAIM_PARAMETER_REGISTER_hail_wind__model_v0_1__docs_r1.csv`, claim HW-C021), and asks for a reviewed near-zero study first. That rule is about a number in a curve file; here the question is the dashboard call.

**Web search.** Searches: hail damage to solar piles, piers and equipment pads; hail claims by component; hail on galvanized steel. Opened: AXIS, the 2021 workshop summary, FM 1-34, DOE/FEMP hail page, the Verisk poster.

**What was found.**

- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): 90% of natural catastrophe and extreme weather claims have modules as the main damaged part. The other parts it names for hail are trackers, DC string cables and casings of electrical equipment. Foundations are not named.
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), section 9.7, p. 62: besides modules, hail can damage wire ties, non-metallic boxes, conduit and instruments. Foundations are not named.
- [Verisk, Hail Simulation Framework: A Component-based Approach, poster at the European Conference on Severe Storms 2025](https://presentations.copernicus.org/ECSS2025/ECSS2025-280_supplement.pdf): an insurer-modeller's hail framework lists 'racking and foundation' among the components it prices for a solar farm, next to panels. It shows no damage function, threshold or number for them, so it is not evidence that foundations are damaged.
- My reasoning: the piles are steel posts driven into the ground and sit under the modules and torque tube. The equipment pad is a concrete slab under the inverter skid. Hail cannot bend a driven steel post or break a slab.

**Classification.** nothing found (no source describes hail damage to a solar foundation; searches listed above)

**Proposed decision.** keep 'no direct damage'. Reasoned judgment, not evidence of survival: the piles are steel in the ground under the array, the pad is concrete, and no source reports hail damaging either.

**What would reopen it.** An insurer or owner report of hail damage to piles or pads.

**Other option or split.** None. If the team wants the hail × wind farm rule (no numeric zero without a study) applied here too, the label would become 'withheld', but nothing found supports a believable damage path.

**Dashboard note.** The cell said hail does not normally cause foundations to be replaced, with no search. A search on 2 December found no report of hail damaging piles or equipment pads; insurer and field sources name modules, trackers, cables and equipment casings. No direct damage, as a reasoned judgment: the piles are steel in the ground under the array and the pad is concrete (about 3.5% of the plant's value). Look again if an owner or insurer reports hail damage to them.

## 2. hail × solar: Inverters and combiners

**Value share.** 0.045 (inverters 0.037, combiner boxes 0.008). Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map rows 5 and 6: central inverter hardware 32.31 and combiner boxes 6.83 of 877.80 USD/kWdc physical base (NREL bottom-up cost model). The inverter pad sits in the foundation row.

**What the cell said and why.** The v1.3 write-up (dossier section 16, line 871): 'DR≈0 for direct hail v1', because the equipment is enclosed and is not a first-order direct hail failure. The workbook (`Hail_Solar_Coverage` row 15, cell C15) is less firm than the dashboard note: 'DR≈0 / optional secondary', generally enclosed, not the first-order failure 'unless exposed enclosures/skids are known', and it lists enclosure rating and outdoor exposure as things to record later. The v1.2 version said 'unless enclosures are exposed and fragile' (archive, `README_hail_solar_v1_2.md` line 80). No source is named. `team_review.json` has two `kind: "call"` events, both 'no direct damage': 21 June (v1.3 package) and 24 November (cell declaration, from workbook cell C15, not reviewed on its own). The `no_curve_notes` entry (checked 1 December) calls it the team's judgment.

**Latest reviews.** None for this part (`PART_MATRIX.md` ⬜; hail × solar was reviewed separately on 24 November). Two nearby results: the 1 December SCADA decision in this cell already records that hail damages 'equipment casings' (AXIS), and the 30 November hail × battery storage review names cooling fins, enclosure shells and exposed power electronics as the parts hail reaches (`hail_x_bess_review.md`).

**Can Hazard drive a curve?** Yes for hail size. Hazard gives daily maximum MESH (a radar estimate, in mm) for hail × solar, and a day counts as severe from 25.4 mm (Hazard `docs/hazards/hail/README.md` lines 61 to 62). But Hazard's hail × solar result stands for the module field only (the same file, line 43, says the site result covers PV array value and is not whole-plant), and it gives no wind speed for the same storm. A count of damaged inverters would also need to know where they sit in the plant, which Hazard does not carry.

**Blocker.** No count or cost for damaged enclosures, and only one hail size.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, `docs/extra`, `docs/method` and every cell folder for hail with inverter, combiner, enclosure, cabinet and fin. Nothing on hail damage to solar inverters. The hail × battery storage occurrence log (`docs/evidence/occurrence/bess/hail.md`) is still 'not searched'. The hail × wind farm proposal withholds its pad electrical equipment and does not zero it (claim HW-C018: missing evidence does not prove immunity). The hail × real estate cell withholds outdoor equipment such as AC condensers ('withheld, not zero', decision D-HRE-04).

**Web search.** Searches: hail damage to inverter enclosures, cooling fins and combiner boxes; hail claims by component; enclosure impact ratings. Opened: AXIS, the 2021 workshop summary, FM 1-34, Zurich, the Koontz test paper, InterNACHI, DOE/FEMP hail page.

**What was found.**

- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): in one case in Europe, the Middle East or Africa, the trackers were at full stow, two-inch hail (about 50 mm) hit, the modules were unharmed, and hail did some damage to DC string cables and to the casings of electrical balance-of-plant equipment. The claim was minimal. No count and no cost. The page does not say which equipment the casings belonged to, so they could be combiner boxes, inverters or transformers (my reading).
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), section 9.7, p. 62: besides modules, hail can damage non-metallic boxes, conduit, wire ties and instruments. Inverters are not named. Plastic combiner or junction boxes would fall under 'non-metallic boxes' (my reading).
- [FM Data Sheet 1-34, Hail Damage (March 2018, interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/01-construction/fmds0134.pdf), sections 3.3.1 and 3.4.1, pp. 11 to 12: cooling fins and condenser coils are the equipment hail damages most easily, and exposed glass or plastic parts can be cracked or holed and may need replacing. It asks for critical outdoor equipment to resist 19 J where hail is 1.75 to 2 in and 72 J where hail is above 2 in, or to have hail guards (sections 2.2.2.8 and 2.2.1.8, pp. 4 to 5). It does not address electrical equipment by name. These energies are design advice, not failure thresholds.
- [Crenshaw and Koontz, Hail: Sizing It Up! (undated, about 2001; copy hosted by a metal roofing maker)](https://www.mcelroymetal.com/hubfs/assets/Hail.pdf): ice balls of 1, 2 and 3 in were fired at 20-gauge steel equipment cabinets and aluminium cooling fins. Cabinets dented; fin damage grew sharply with size. No puncture of a cabinet is reported. The numbers are in charts I could not read.
- [InterNACHI, Mastering Roof Inspections: Hail Damage, Part 11](https://nachi.org/hail-damage-part11-38.htm): metal electrical panels show hail spatter marks, used as a sign of hail direction, not as damage.
- [DOE/FEMP, Hail Damage Mitigation for Solar Photovoltaic Systems](https://www.energy.gov/cmei/femp/hail-damage-mitigation-pv-systems): says hail mainly affects the modules and gives advice for modules only.
- Enclosure impact ratings: no maker's hail or impact rating for a central inverter was opened. The battery storage review found one enclosure rated IK09 in a California filing, which is a design rating and not a hail curve.
- My reasoning: a steel cabinet that is dented still works, so dents alone are cosmetic. Air-cooled inverters have fans, louvres and heat exchangers on the outside, and some combiner boxes are plastic; those are the parts hail can break.

**Classification.** found, not usable (one insurer case with a hail size but no count or cost; guidance that fins and plastic parts are damaged; missing: number of damaged units and repair cost)

**Proposed decision.** change to withheld. An insurer reports hail damaging equipment casings at a solar plant, and insurer guidance says cooling fins and plastic parts are what hail breaks. The damage looks small, but it is not zero and nothing prices it.

**What would reopen it.** An insurer or owner sharing hail claims split by part, or a maker's impact test for an inverter enclosure and its cooling parts.

**Other option or split.** If the team counts dents that leave the equipment working as no damage (the hail × real estate cell does this for metal roofs and walls, decision D-HRE-05), steel-cased central inverters alone could stay 'no direct damage'. Plastic combiner boxes and outside cooling parts would still be withheld, and the value row does not split them. A rough curve is not possible: one event, one hail size, 'minimal' cost.

**Dashboard note.** The cell said hail does not damage inverters because they are enclosed, with no search. A search on 2 December found one insurer case where two-inch hail damaged the casings of electrical equipment while the modules were unharmed, and insurer guidance that cooling fins and plastic parts are what hail breaks; no source gives a count or a cost. Withheld: the damage looks small but is not zero. Look again if an insurer or owner shares hail claims split by part.

## 3. hail × solar: Collection cable

**Value share.** 0.079. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map row 7: conductors 37.51 (DC and AC cables), a 2.4-mile transmission line with poles and towers 30.13, and shipping 1.68, together 69.32 of 877.80 USD/kWdc physical base (NREL bottom-up cost model; split read from `Solar_Raw_NREL` rows 42, 47 and 49).

**What the cell said and why.** The v1.3 write-up has no row for cable: the coverage table in dossier section 16 (lines 866 to 874) lists modules, tracker, racking, inverter, substation, SCADA and civil works. The decision is only in the workbook (`Hail_Solar_Coverage` row 18, cell C18): 'DR≈0 for direct hail', because cables and trenches are not a direct hail-impact failure bucket 'in normal configuration', with one thing to record later: above-ground cable exposure 'if unusual'. The v1.2 version said the same (archive, `README_hail_solar_v1_2.md` line 83). The catalogue entry (`docs/cells/catalogue/hail_solar.json` line 15) does not list cable at all. No source is named. `team_review.json` has two `kind: "call"` events, both 'no direct damage': 21 June (v1.3 workbook) and 24 November (cell declaration, workbook cell C18, not reviewed on its own). The `no_curve_notes` entry (checked 1 December) says no search is recorded.

**Latest reviews.** None for this part (`PART_MATRIX.md` ⬜). Two findings from other reviews apply: the flood × solar review notes that this value row includes a 2.4-mile transmission line, and the 2 December convective wind decision withheld the same row until it is split into buried cable, above-ground wiring and the overhead line.

**Can Hazard drive a curve?** Yes for hail size. Hazard gives daily maximum MESH (a radar estimate, in mm) for hail × solar, and a day counts as severe from 25.4 mm (Hazard `docs/hazards/hail/README.md` lines 61 to 62). But Hazard's hail × solar result stands for the module field only (the same file, line 43, says the site result covers PV array value and is not whole-plant), and it gives no wind speed for the same storm. Hazard has no cable route and nothing that says how much cable is above ground.

**Blocker.** The value row is not split between buried cable, above-ground string wiring and the overhead line. No count or cost for hail damage to any of them.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, `docs/extra`, `docs/method` and every cell folder for hail with cable, wire, conduit and line. Nothing on hail damage to cable. The value workbook answers the lead in the prompt: DC cables are in this row ('DC and AC cables', `Solar_Raw_NREL` row 42), not in the module row, which holds module hardware only. So the string cables in the AXIS case belong to this part as the value basis defines it.

**Web search.** Searches: hail damage to PV cables, wire management and conduit; hail claims by component; hail damage to overhead line insulators. Opened: AXIS, the 2021 workshop summary, DOE/FEMP hail page, FM 1-34.

**What was found.**

- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): with trackers at full stow and two-inch hail (about 50 mm), the modules were unharmed and hail did some damage to DC string cables (and equipment casings). The claim was minimal. No length, count or cost.
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), section 9.7, p. 62: besides modules, hail can damage wire ties and conduit. No hail size or cost.
- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): 90% of natural catastrophe and extreme weather claims have modules as the main damaged part, as opposed to cables or other balance of plant.
- My reasoning: string cables run above ground along the back of every row, held by clips and ties. That is the normal layout, not an unusual one, so the cell's exception applies to every plant. At a steep stow angle the back of the row faces the sky more, which may be why cables were hit when modules were not (inference).
- Overhead line: a Texas utility filing found in search results says bad hail breaks porcelain insulators and meters. The page would not load, so nothing is quoted from it (see the last section).
- Buried cable: no source describes hail damage to buried cable. That hail cannot reach it is my inference.

**Classification.** found, not usable (one insurer case with a hail size but no length or cost; missing: how much cable was damaged, repair cost, and a split of the value row)

**Proposed decision.** change to withheld. An insurer reports hail damaging DC string cables at a stowed plant, string cables are above ground on every plant, and the value basis puts them in this row.

**What would reopen it.** A split of the cable row into buried cable, above-ground wiring and the overhead line; or hail claims split by part.

**Other option or split.** With a split: buried cable no direct damage, as a reasoned judgment; above-ground string wiring and the overhead line withheld. The same split is already asked for by the convective wind decision. A rough curve is not possible: one event, one hail size, 'minimal' cost.

**Dashboard note.** The cell said cables and trenches take no direct hail damage unless cables run unusually above ground, with no search. A search on 2 December found one insurer case where two-inch hail damaged DC string cables at a stowed plant, and a field guide that names wire ties and conduit; string cables run above ground on every plant and sit in this value row. Withheld until the row is split; buried cable alone could then be no direct damage, as a reasoned judgment.

## 4. hail × solar: Transformers, switchgear and the GSU substation

**Value share.** 0.121. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map row 8: transformers 38.12, switches 4.37, breakers 11.22 and the step-up substation 52.79, together 106.50 of 877.80 USD/kWdc physical base (NREL bottom-up cost model; split read from `Solar_Raw_NREL` rows 39 to 41 and 45). The row also holds the small transformers spread through the array.

**What the cell said and why.** The v1.3 write-up (dossier section 16, line 872): 'DR≈0 for direct hail v1', because the electrical internals are not directly exposed like modules. The workbook is less firm than the dashboard note (`Hail_Solar_Coverage` row 16): 'DR≈0 / optional secondary', and it says direct hail may damage housings and auxiliaries but is not a dominant loss term, with transformer siting and control-house exposure to record later. The v1.2 version said the same (archive, `README_hail_solar_v1_2.md` line 81). So the cell's own files already say some hail damage is possible. No source is named. `team_review.json` has two `kind: "call"` events, both 'no direct damage': 21 June (v1.3 package) and 24 November (cell declaration, catalogue line 15, not reviewed on its own). The `no_curve_notes` entry (checked 1 December) calls it the team's judgment.

**Latest reviews.** None for this part (`PART_MATRIX.md` ⬜). The repository disagrees with itself here. The stand-alone hail × substation entry is a declared gap, not a zero: hail was left out of the first substation delivery, no station hail response was found, and 'missing evidence is not zero risk' (`docs/cells/catalogue/hail_substation.json` line 8; `docs/extra/discussion/substation_damage/05_cross_hazard_reuse_inventory.md` lines 34 and 87). The 30 November flood × substation review does not cover hail.

**Can Hazard drive a curve?** Yes for hail size. Hazard gives daily maximum MESH (a radar estimate, in mm) for hail × solar, and a day counts as severe from 25.4 mm (Hazard `docs/hazards/hail/README.md` lines 61 to 62). But Hazard's hail × solar result stands for the module field only (the same file, line 43, says the site result covers PV array value and is not whole-plant), and it gives no wind speed for the same storm. Hazard has no location for the substation or the array transformers inside the plant.

**Blocker.** No count or cost for hail damage to substation parts, and no hail size tied to a damage state.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, `docs/extra`, `docs/method` and every cell folder for hail with substation, transformer, bushing, insulator, radiator, switchgear and control house. No hail damage record for a substation. Found the hail × substation gap (above) and the hail × wind farm proposal, which withholds its step-up substation and pad equipment for hail and says not to give them a numeric zero (claims HW-C015 and HW-C018). The hail × wind farm search log lists one query on substation hail damage with no result recorded.

**Web search.** Searches: hail damage to substation insulators, bushings, radiators, control houses and cabinets; hailstorm substation outage; hail on pad-mounted transformers. Opened: the VDE Americas poster, AXIS, FM 1-34, Zurich, the Verisk poster, the Koontz test paper, the CLM article.

**What was found.**

- [VDE Americas, Advanced Hail Risk Modeling and Mapping for Solar PV Systems, poster at the PV Performance Modeling Collaborative 2025 (hosted by Sandia)](https://www.sandia.gov/app/uploads/sites/243/dlm_uploads/2025/05/52_PVPMC_Poster_Weaver_VDEAmericas.pdf): at one Texas plant (Old 300) in the storms of 15 and 16 March that also hit the Fighting Jays plant, the trackers stowed, about 40 modules on one faulted tracker were damaged, and an oil gauge on one medium-voltage transformer was damaged, which shut down that inverter skid. Radar hail at the site was between 30 to 40 mm in one storm and 75 to 100 mm in the other; the poster does not say which storm broke the gauge, and I read the sizes from a small table, so they may be matched to the wrong site. No cost. Two other plants under 30 to 75 mm hail reported no hail damage at all.
- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): casings of electrical balance-of-plant equipment were damaged by two-inch hail in one case (see part 2). The page does not say whether transformers were among them.
- [FM Data Sheet 1-34, Hail Damage (March 2018, interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/01-construction/fmds0134.pdf), section 3.8, p. 17, and sections 3.3.1 and 3.4.1, pp. 11 to 12: hail losses are mostly roofs, then cooling fins and condenser coils, then skylights; exposed glass and plastic parts of outdoor equipment can be cracked. It does not address transformers or switchgear. A control house has a roof and an air-conditioning unit, which are the two things this data sheet says hail damages most (my reading).
- [Verisk, Hail Simulation Framework: A Component-based Approach, poster at the European Conference on Severe Storms 2025](https://presentations.copernicus.org/ECSS2025/ECSS2025-280_supplement.pdf): an insurer-modeller's hail framework lists the substation and balance of plant as components of a solar farm that it prices. It shows no damage function or number for them.
- [Zurich North America, Prepare for the growing risk of damaging hail (August 2023)](https://zurichna.com/knowledge/articles/2023/08/prepare-for-the-growing-risk-of-damaging-hail): lists cooling coils, fins and fan blades as the outdoor equipment hail commonly damages. Transformers are not named.
- Utility field reports: none opened. Two leads would not load (a Texas utility filing saying hail breaks porcelain insulators and meters; a Missouri news report where a utility was checking a substation transformer after a hailstorm). Nothing is quoted from them.
- My reasoning: the transformer tank, radiators, steel structures and breakers are heavy steel, and porcelain and polymer insulators are made to live outdoors. The parts hail can break are small: gauges, sight glasses, fan and cooler fins, cabinet fittings, and the control house roof and air conditioning.

**Classification.** found, not usable (one field case of a broken transformer gauge under very large hail, and one insurer case of damaged casings; missing: hail size tied to the damage, count and cost)

**Proposed decision.** change to withheld. A field report shows hail breaking a transformer gauge and tripping an inverter skid, the cell's own workbook says housings and auxiliaries can be damaged, and the repository already treats hail × substation as a gap and not a zero.

**What would reopen it.** A utility or insurer count of hail damage to substation parts against hail size; or the hail × substation gap being filled, which this row should then follow.

**Other option or split.** This row and the stand-alone hail × substation entry are the same question and should carry the same answer. The direct damage is likely small next to modules (gauges, fins, a control house roof), so a low labelled judgment curve would also be defensible later, but nothing found gives a cost to anchor it. The gauge case also shows a small part can stop a whole skid; that is lost production, which this cell does not price.

**Dashboard note.** The cell said hail does not damage the substation because its electrical parts are not exposed like module glass, with no search. A search on 2 December found a field report of very large hail breaking an oil gauge on a transformer and shutting down an inverter skid, and an insurer case of damaged equipment casings; no source gives a count or a cost. Withheld: small parts can be broken, and the stand-alone hail × substation entry is already a gap, not a zero. Look again if a utility or insurer shares hail damage to substation parts by hail size.

## 5. hail × solar: Civil works: roads, fencing, buildings

**Value share.** 0.036. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map row 14: site preparation fieldwork 31.22 of 877.80 USD/kWdc physical base; the row note reads grading, fencing, access roads, maintenance buildings (NREL bottom-up cost model). Not split.

**What the cell said and why.** The v1.3 write-up (dossier section 16, line 874) puts civil works, foundations and site drainage in one row: 'DR≈0 for direct hail v1', because direct hail does not normally drive civil or foundation replacement. The workbook (`Hail_Solar_Coverage` row 19) names 'roads/fencing/site works' and says hail does not normally create first-order civil replacement loss. The v1.2 version said the same (archive, `README_hail_solar_v1_2.md` line 84). None of them names buildings: 'buildings' comes from the value row and the dashboard row name, so the cell never decided on buildings as such. No source is named. `team_review.json` has two `kind: "call"` events, both 'no direct damage': 21 June (v1.3 package) and 24 November (cell declaration, catalogue line 15, not reviewed on its own). The `no_curve_notes` entry (checked 1 December) calls it the team's judgment.

**Latest reviews.** None for this part under hail (`PART_MATRIX.md` ⬜). The same row was withheld on 2 December for convective wind and earlier for flood, both times because it mixes roads with fences and buildings. The 30 November hail × real estate review grades the warehouse steel roof curve red (the 2.5 in evidence is dents and seam distortion; full replacement at 3.5 in and the 12% roof share are assumptions) and the window curves yellow.

**Can Hazard drive a curve?** Yes for hail size. Hazard gives daily maximum MESH (a radar estimate, in mm) for hail × solar, and a day counts as severe from 25.4 mm (Hazard `docs/hazards/hail/README.md` lines 61 to 62). But Hazard's hail × solar result stands for the module field only (the same file, line 43, says the site result covers PV array value and is not whole-plant), and it gives no wind speed for the same storm. Hazard has no location for a building or fence inside the plant. Note that the hail × real estate curves take a different hail input (Hazard's MESH75 conversion, 0 to 203.2 mm), not the daily maximum MESH used for hail × solar.

**Blocker.** The value row is not split between roads and grading, fences and buildings, so the building's value is unknown. The nearest building curve is an unreleased proposal graded red.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, `docs/extra`, `docs/method` and every cell folder for hail with road, fence, fencing, building and civil. Nothing on hail and roads or fences. The hail × real estate proposal (`docs/cells/hail_real_estate/proposed/`, model v0.1, not released) has three building types: a wood house, a steel warehouse and a three-storey office. A plant's O&M building or control house is usually a small steel building (my inference), so the warehouse is the nearest. Its roof curve (`HRE_IND_ROOF_STANDING_SEAM_STEEL`) starts at 2.5 in hail and reaches full replacement at 3.5 in, on a roof share of 12% of building cost; its window curve (`HRE_IND_WINDOWS_T4`) runs from 1.5 to 2.5 in on a 0.57% share (dossier lines 92, 148 and 151; both the 3.5 in point and the shares are the team's judgment). The cell leaves out dents that leave a metal roof or wall working (decision D-HRE-05) and withholds outdoor equipment. The hail × wind farm value crosswalk asks for the same split of its civil row into roads, pads, buildings, fences and drainage.

**Web search.** Searches: hail damage to metal buildings, chain link and other fences, roads; hail damage thresholds for steel panels. Opened: the CLM article, FM 1-34, InterNACHI, Zurich, the Koontz test paper, AXIS, the 2021 workshop summary.

**What was found.**

- [Kestner and Kennedy, Testing Your Mettle, CLM Magazine (21 July 2016)](https://www.theclm.org/Magazine/articles/Testing-Your-Mettle/1223): citing a 2010 Haag test report, the usual hail size needed to rupture metal roof panels in good to fair condition is at least 2.5 in (about 64 mm), from ice balls fired straight at the panel, which the authors call a worst case. Dents that do not open a seam, loosen a fastener or break the coating are not counted as damage by many in the trade. This is the same source the hail × real estate cell uses for its warehouse roof.
- [FM Data Sheet 1-34, Hail Damage (March 2018, interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/01-construction/fmds0134.pdf), section 3.8, p. 17: hail losses are mostly to roofs, then cooling fins and condenser coils, then skylights; windows and walls see much less. Section 2.2.1.4, p. 4, asks for hail-rated wall panels in severe hail areas.
- [InterNACHI, Mastering Roof Inspections: Hail Damage, Part 11](https://nachi.org/hail-damage-part11-38.htm): on metal fences hail only knocks off surface oxidation, which soon blends back in; wood fences are dented or discoloured; painted fences may need repainting; vinyl fences can crack or be holed. Chain link is not mentioned. A home inspectors' training page, not a study.
- [Zurich North America, Prepare for the growing risk of damaging hail (August 2023)](https://zurichna.com/knowledge/articles/2023/08/prepare-for-the-growing-risk-of-damaging-hail): tells owners to check siding, windows and skylights after hail. No hail sizes.
- Roads and grading: no source describes hail damage to gravel roads or graded ground. That hail cannot damage them is my inference. Heavy rain and run-off in the same storm can, but that is flood, not hail.
- Fences: solar plant fences are usually galvanized chain link on steel posts (my inference). No source reports hail damaging one, and open mesh gives hail little to hit.
- Building share of the row: not found. The NREL row is not split, so how much of the 3.6% is the building is unknown. It is likely the smaller part next to grading and roads (my inference).

**Classification.** found, not usable (published hail thresholds exist for metal building roofs, and the repository has a proposed curve built on them; missing: the building's value inside the row, and a released, accepted curve. Nothing found for roads; for fences only an inspectors' page saying metal fences are not harmed)

**Proposed decision.** change to withheld until the value is split. The row holds a building, hail does damage building roofs, windows and air conditioning, and the team already has hail curves for buildings; roads, grading and a chain link fence are not damaged.

**What would reopen it.** A split of the row between roads and grading, fences, and buildings; and a released hail × real estate warehouse curve.

**Other option or split.** For the row as a whole the answer is withheld, by the same rule used for this row under wind and flood. With a split: roads and grading no direct damage; chain link fence no direct damage, as a reasoned judgment; the building could take the hail × real estate warehouse roof and window curves as a labelled judgment curve once that cell is released. That curve gives a steel roof no damage below 2.5 in hail, so the building would add loss only in the largest hail, and the result on the plant total would be very small.

**Dashboard note.** The cell said hail does not normally cause roads, fencing or site works to be replaced, with no search, and never named buildings. A search on 2 December found nothing on hail damaging roads or chain link fences, but this value row also holds the maintenance building, and published tests put the rupture of steel roof panels at hail of about 2.5 in and larger. Withheld until the value is split; roads, grading and fence alone could then be no direct damage, and the building could use the hail × real estate warehouse curve once it is released.

## Is anything enough for a rough curve?

No. The prompt asks whether any source gives hail size with damage, or repair cost against value. Two sources give a hail size with damage to these parts: the insurer case (two-inch hail, cables and casings, 'minimal' claim) and the field poster (30 to 100 mm hail, one transformer gauge). Neither gives a count or a cost. The only numbers that could carry a curve are the steel roof thresholds behind the hail × real estate warehouse curve, and those apply to the building inside part 5 only, whose value is not split out.

## Not confirmed or not opened

- A Texas utility filing (Public Utility Commission of Texas, docket 28813, item 1558) seen in search results says bad hail breaks porcelain insulators, meters and street lights. The page would not load. Nothing is quoted from it; it is a lead for parts 3 and 4.
- Springfield Daily Citizen: after a 28 April hailstorm (year not confirmed) a Missouri utility put most outages down to two substation problems and was checking a transformer for hail damage. The page would not load. Search summary only; a lead for part 4.
- VDE Americas poster: the hail sizes for each site sit in a small table that did not read cleanly. The gauge damage and the 'no hail damage reported' lines are clear; which hail size belongs to which site and storm may be off.
- 2021 workshop summary: the page number (62) is from the running page header in extracted text and may be off by a page.
- FM Data Sheet 1-34: figures 3.4.1-1 and 3.4.1-2 were not viewed as images. Section 2.2.2.8 begins 'when provided', so how widely the 19 J advice applies is unclear.
- Crenshaw and Koontz test paper: the dent sizes are in charts that did not come through as text. I use it only for what was tested and that no cabinet puncture is reported. Its date and publisher are not stated.
- J.S. Held, 'Solar Farm Hail Damage: The Perfect Storm': the part of the page I could read covers modules and stow only. The earlier batch's line about inspecting buildings, substation and civil works could not be confirmed.
- The Haag 2010 test report itself was not opened; I read it through the 2016 CLM article by a Haag author.
- No maker's impact or hail rating for a central inverter enclosure was found or opened.
- AXIS: the page gives no split of claim cost by part and does not say which equipment the damaged casings belonged to.
- The Damage repository was read from GitHub, not from the folder on the computer (see the first note at the top).
- No licensed papers were saved anywhere.
