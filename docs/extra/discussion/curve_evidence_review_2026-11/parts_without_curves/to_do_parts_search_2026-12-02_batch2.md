> **Provisional: failure mechanisms and ratings, not damage evidence.** These searches say how a part can fail and
> what it is rated for. They do not give repair cost against hazard intensity, so no curve rests on them.

# Search results: the second batch of Damage parts with no curve

Written 2 December 2026 from the prompt `to_do_parts_search_prompt_2026-12-02_b.md`. It follows the layout of the earlier batch (`to_do_parts_search_2026-12-02_v2.md`) and the corrections in `to_do_parts_search_reply_2026-12-02.md`. Report only: no repository file was changed.

## How I read the prompt

- **Which wind.** The cell covers straight-line thunderstorm wind and says tornado is outside it. Hazard nevertheless runs tornado gusts through the same curves. I decide each wind part for wind as Hazard uses the cell (straight-line and tornado), and say where tornado changes the answer. In this batch it does not change any decision.
- **The rule between the two outcomes** is the prompt's: is there a believable way for this hazard to damage this part? No gives 'no direct damage'. Yes, or it cannot be ruled out, gives 'withheld'.
- **Labelled judgment curve.** The prompt lists it without a test, so I used the earlier prompt's: damage is clearly real, the part matters, and Hazard can drive it. No part here passes all three.
- **Classification** is by the best evidence found. A decision that rests on my reasoning and not on a source is classified 'nothing found' and marked as a reasoned judgment, as the reply asked.
- **Mixed rows** are decided as a whole. If any part of the row is damaged and the value is not split, the row is withheld until it is split.
- **The tornado scale** gives a wind speed for each damage state and no repair cost. I label that 'found, not usable' everywhere, as the earlier batch did.
- **Hazard** means the Hazard team's model. I read it from GitHub (`aamani-ai/hazard_modeling`, `main`, commit 57f8d69, 25 November 2026), the same commit as the earlier batch.
- **Latest reviews.** There is no `hail_x_solar_review.md`: hail × solar was reviewed separately on 24 November and is not in the per-part pass.
- **`team_review.json`** was read as saved at 02:48 on 2 December. None of the seven parts has a `kind: "call"` event. The civil works note still reads 'no direct damage'; the 2 December reopening is not in the file yet.
- **Not searched:** `infrasure-damage-curves` and `Learning/` were not connected. Sources I could not open are listed at the end, with nothing quoted from them.
- Anything marked *inference* or *my reasoning* is mine, not a statement from a source.

## Summary

| # | Cell | Part | Value share | Hazard can drive it? | Classification | Proposed decision |
|---|---|---|---|---|---|---|
| 1 | convective wind × solar | Inverters and combiners | 0.045 (inverters 0.037, combiner boxes 0.008) | partly | found, not usable | withheld |
| 2 | convective wind × solar | Collection cable | 0.079 | partly | found, not usable | withheld |
| 3 | convective wind × solar | Transformers, switchgear and the GSU substation | 0.121 | partly | found, not usable | depends on the verdict kept for the substation wind proxy: withheld, or labelled judgment curve |
| 4 | convective wind × solar | Civil works: roads, fencing, buildings | 0.036 | partly | found, not usable | withheld |
| 5 | hail × solar | Grounding and lightning protection | 0.0096 | yes | nothing found | no direct damage |
| 6 | flood × solar | Grounding and lightning protection | 0.0096 | partly | nothing found | withheld |
| 7 | convective wind × solar | Grounding and lightning protection | 0.0096 | partly | found, not usable | withheld |

Four things stand out. First, only one part comes out as 'no direct damage': grounding under hail. Second, three of the four wind parts are blocked more by unsplit value rows than by missing evidence: the cable row holds an overhead line, the civil row holds buildings and fences, and the grounding row holds lightning rods. Third, the solar plant substation is the same question as the wind farm substation in the earlier batch, and waits on the same choice between two verdicts. Fourth, the earlier 'no direct damage' for civil works does not hold for the row as written, because the official wind damage scale puts first damage to metal buildings and wood fences inside the range of gusts Hazard models.

## 1. convective wind × solar: Inverters and combiners

**Value share.** 0.045 (inverters 0.037, combiner boxes 0.008). Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: central inverter hardware 32.31 and combiner boxes 6.83 of 877.80 USD/kWdc physical base (NREL bottom-up cost model). The inverter pad sits in the foundation row, not here.

**What the cell said and why.** The docs r1 workbook (`StrongWind_Coverage` row 8) lists the inverter as 'reviewed only, no v1 curve': direct wind damage is secondary unless debris hits it or the enclosure or skid is exposed. It names no source. The v0.1 version said the same. The running version (docs r3 artifact) has five curves and does not mention inverters at all. The draft v2.0 (12 July) marks inverter and combiner rows 'withheld' inside one bundle, `PV_POWER_CONVERSION_AND_ELECTRICAL` (inverter, combiner, cable, MV equipment, substation, grounding), with the reasons 'no direct aerodynamic curve' and 'debris and ingress pathways not modelled'. Its line 'withheld is null, not zero' covers that whole bundle, not this part alone. There is no `kind: "call"` event for this part in `team_review.json`.

**Latest reviews.** The 30 November convective wind × solar review does not grade this part (⬜ in `PART_MATRIX.md`). It does record that insurer charts put straight-line convective wind at about 2% of US and Canada solar loss dollars, and tornado at 18%.

**Can Hazard drive a curve?** Partly. Hazard gives a 3-second gust at 10 m for this cell: straight-line wind from the ASCE 7-22 return-period maps (events from 58 mph up), and tornado as the middle gust of each EF band (65 to 253 mph), capped at 113 m/s (Hazard `perils/convective_wind/src/convective_wind/config.py` lines 28 to 30 and 38 to 45). Hazard runs both through this cell's curves (`solar_damage.py` lines 3 to 5), although the cell itself leaves tornado out. For a tornado, Hazard counts the share of the array's area that the path sweeps (`solar_coupling.py` lines 11 to 16). That share fits panels spread over a field. It does not say whether one inverter was hit.

**Blocker.** No wind speed, count or cost for damaged inverters. For tornado, Hazard has no location for inverters inside the plant.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for wind with inverter, combiner and enclosure. Nothing on convective wind. The nearest material is in hurricane × solar: curve 3b there (inverters and collection) is a labelled judgment curve, and the cell says its one field source confirms damage but gives no wind or cost (`docs/cells/tropical_cyclone_wind_solar/SOURCES_TO_CURVES.md` lines 62 to 84). The draft v2.0 of this cell rejected moving hurricane numbers across (`BOUNDED_EVIDENCE_SEARCH_LOG`, 'Retained and rejected transfer').

**Web search.** Searches: derecho, downburst and tornado damage to solar inverters and combiner boxes; insurer claims by component; storm restoration guides. Opened: Solar Power World, DOE/FEMP 2018, DOE/FEMP 2023, the 2021 workshop summary, AXIS, IEA PVPS 2025, FM 7-106, CPR News.

**What was found.**

- [Solar Power World, How to restore utility-scale solar projects after extreme weather damage (18 May 2020)](https://www.solarpowerworldonline.com/2020/05/emergency-operations-maintenance-solar-projects-extreme-weather/): written by two restoration contractors. In one case a tornado ripped the top and a side panel off an older inverter. The enclosure was repaired, which avoided more than 200 thousand USD for a new power conversion station. No tornado rating, wind speed or site.
- [DOE/FEMP, Solar Photovoltaic Systems in Hurricanes and Other Severe Weather (August 2018)](https://nrel.gov/docs/fy18osti/72099.pdf), section 'Enclosures Rating and Maintenance': in the 2017 hurricanes, enclosure doors blew open and water got past weak gaskets, causing significant damage. No wind speed, count or cost. Hurricane, not convective wind.
- [DOE/FEMP, GSA, NREL and LBNL, Toward Solar Photovoltaic Storm Resilience: Learning from Hurricane Loss and Rebuilding Better (2023)](https://www.energy.gov/sites/default/files/2023-02/femp-toward-solar-pv-storm-resilience-learning-from-hurricane-loss-rebuilding-better_0.pdf), PDF p. 14: damage was seen in all the electrical balance-of-system hardware at the inspected sites, and the report puts it down to water (flooded conduit, wind-blown rain), not wind pressure or debris. No counts or costs.
- [IEA PVPS Task 13, Operational and Economic Impacts of Extreme Weather on PV Power Plants, T13-33:2025](https://iea-pvps.org/wp-content/uploads/2025/12/IEA-PVPS-T13-33-2025-REPORT-Extreme-Weather-Impacts.pdf), section 2.2, p. 16: heavy rain can get inside combiner and power conditioner boxes. Section 3.2.2, pp. 25 to 26: the straight-line wind cases (gusts of 74 to 100 km/h) describe structure and tracker damage only.
- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): 90% of natural catastrophe and extreme weather claims have modules as the main damaged part, as opposed to cables or other balance of plant. No split for wind.
- [FM Data Sheet 7-106, Ground-Mounted Solar Photovoltaic Power (interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/07-hazards/fmds07106.pdf): wind design covers arrays, trackers and carports only (section 2.1.2). Nothing on inverters or enclosures in wind.
- [CPR News, A tornado wrecked a Colorado solar farm (20 May 2025)](https://www.cpr.org/2025/05/20/tornado-wrecked-colorado-pioneer-solar-farm/): a tornado tore through an 80 MW plant in May 2025. The report describes panels only, and farm-building sheeting blown into them. Absence of a report is not proof.

**Classification.** found, not usable (missing: wind speed, number of damaged units, cost)

**Proposed decision.** withheld. Wind can damage inverter enclosures (doors blown open, panels torn off, debris), but nothing gives a wind speed, a count or a cost.

**What would reopen it.** An insurer or owner sharing wind or tornado claims split by part, or a storm survey that counts damaged inverters against wind speed.

**Other option or split.** A labelled judgment curve is possible by borrowing hurricane × solar curve 3b, which uses the same kind of axis. I do not propose it: the damage is not clearly wind-driven (the best field report blames water), and the draft v2.0 of this cell already rejected hurricane transfers.

**Dashboard note.** The earlier workbook gave inverters no curve: wind damages them only if debris hits them or the enclosure is exposed. A search on 2 December found one contractor account of a tornado tearing panels off an inverter and hurricane reports of enclosure doors blown open, with no wind speed, count or cost. Withheld; look again if an insurer or owner shares wind claims split by part.

## 2. convective wind × solar: Collection cable

**Value share.** 0.079. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: conductors, transmission line and shipping 69.32 of 877.80 USD/kWdc (NREL bottom-up cost model). The row mixes buried cable, above-ground string wiring and the project's electrical line.

**What the cell said and why.** The docs r1 workbook (`StrongWind_Coverage` row 7) lists cable as 'reviewed only, no v1 curve': damage follows from structural collapse and is not a direct wind curve. It names no source. The running version (docs r3) does not mention cable. The draft v2.0 marks the row 'withheld' inside the same electrical bundle as part 1 and asks for a split into exposed, buried, conduit, termination and line segments. There is no `kind: "call"` event for this part.

**Latest reviews.** Not graded on 30 November (⬜). The flood × solar review notes that this same value row includes a 2.4-mile transmission line, which a cable curve does not describe (`flood_x_solar_review.md` line 60).

**Can Hazard drive a curve?** Partly. Hazard gives a 3-second gust at 10 m for this cell: straight-line wind from the ASCE 7-22 return-period maps (events from 58 mph up), and tornado as the middle gust of each EF band (65 to 253 mph), capped at 113 m/s (Hazard `perils/convective_wind/src/convective_wind/config.py` lines 28 to 30 and 38 to 45). Hazard runs both through this cell's curves (`solar_damage.py` lines 3 to 5), although the cell itself leaves tornado out. For a tornado, Hazard counts the share of the array's area that the path sweeps (`solar_coupling.py` lines 11 to 16). That share fits panels spread over a field. It does not say whether one cable run or pole was hit.

**Blocker.** The value row is not split between buried cable, above-ground wiring and the electrical line. No cost for any wind damage state.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for wind with cable, conduit, wire management, pole and line. Nothing on convective wind damage to solar plant cable. The only overhead-line material is the tornado scale already used in the earlier batch (tornado × wind farm, part 7).

**Web search.** Searches: wind and derecho damage to solar plant cables and wire management; tornado damage to power poles at solar plants; the Canadian tornado scale. Opened: the Canadian EF scale chapter 26, the 2021 workshop summary, IEA PVPS 2025, T&D World, Wikipedia tornado list, AXIS.

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 26: C-1 electrical transmission lines](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-26.html): for overhead lines, first visible damage at an expected gust of 130 km/h (range 110 to 155), wooden poles snapped at 195 km/h (145 to 220), steel or concrete poles snapped or bent at 210 km/h. Wind speed against damage state, no cost. It covers lines and poles only.
- [Wikipedia, List of tornadoes in the outbreak of March 10-12, 2026](https://en.wikipedia.org/wiki/List_of_tornadoes_in_the_outbreak_of_March_10%E2%80%9312,_2026): on 10 March 2026 a high-end EF1 tornado in Jasper County, Indiana damaged a solar panel field and several power poles, then more solar fields. No count, and it does not say whose poles they were. Wikipedia summary of the weather service survey; I did not open the survey itself.
- [T&D World, Derecho Leaves Behind Path of Destruction (24 September 2020)](https://www.tdworld.com/disaster-response/article/21141233/derecho-leaves-behind-path-of-destruction): in the August 2020 derecho one Iowa utility replaced more than 3,400 poles and more than 1,200 miles of wire. Utility lines, not a solar plant. No cost per pole.
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), p. 82: heavy wind can make loose PV wires rub until the insulation wears through. No wind speed or cost.
- [IEA PVPS Task 13, Operational and Economic Impacts of Extreme Weather on PV Power Plants, T13-33:2025](https://iea-pvps.org/wp-content/uploads/2025/12/IEA-PVPS-T13-33-2025-REPORT-Extreme-Weather-Impacts.pdf), section 2.2, p. 16: high winds can loosen cables and wear connectors, which then take in moisture. No numbers.
- Buried cable: no source describes wind damage to buried cable. That wind cannot reach it is my inference.

**Classification.** found, not usable (missing: cost for each damage state, and a split of the value row. The tornado scale gives a wind speed for each damage state but no repair cost, so I label it 'found, not usable', the same reading as the earlier batch.)

**Proposed decision.** withheld. The row holds an overhead line and above-ground wiring that wind does damage, with no cost and no split of the value.

**What would reopen it.** A split of the cable row into buried cable, above-ground wiring and overhead line. Buried cable alone could then be 'no direct damage', as a reasoned judgment.

**Other option or split.** If the row is split, the overhead line could share whatever is decided for the tornado × wind farm collection system (earlier batch, part 7).

**Dashboard note.** The earlier workbook gave cable no curve: it is damaged only after the structure collapses. A search on 2 December found that this value row also holds an overhead line, and the official tornado damage scale gives wind speeds for pole damage (first damage near 130 km/h gusts) with no repair cost. Withheld until the row is split; buried cable alone could then be no direct damage, as a reasoned judgment.

## 3. convective wind × solar: Transformers, switchgear and the GSU substation

**Value share.** 0.121. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: transformer, switches, breakers and step-up substation rollup 106.50 of 877.80 USD/kWdc (NREL bottom-up cost model). The row also holds the small transformers spread through the array (`PART_MATRIX.md`, value check for hurricane × solar).

**What the cell said and why.** The docs r1 workbook (`StrongWind_Coverage` row 9) lists switchgear and the main transformer as 'reviewed only, no v1 curve': not first-order for wind loading on a solar array, to be revisited under a tornado and debris pathway. It names no source. The running version (docs r3) does not mention it. The draft v2.0 marks the row 'withheld' in the same electrical bundle ('no direct convective fragility'). The cell puts tornado outside its scope and points to a future tornado × solar cell (`NEIGHBORING_WIND_AND_COMPOUND_BOUNDARY`). There is no `kind: "call"` event for this part.

**Latest reviews.** Not graded on 30 November (⬜). Two Damage verdicts exist on the nearest curve, the stand-alone substation wind proxy (`docs/contracts/hazard_handoff/substation_convective_wind_screening_v1/`), which reuses the hurricane × solar step-up substation judgment curve: 19 November, wrong as a curve and fine only as a labelled placeholder (`team_review.json`, curve `TCWS21_GSU_SUBSTATION_SCREENING_T4_ORDERED_STATES`); 30 November, yellow, an untested transfer (`flood_x_substation_review.md`).

**Can Hazard drive a curve?** Partly. Hazard gives a 3-second gust at 10 m for this cell: straight-line wind from the ASCE 7-22 return-period maps (events from 58 mph up), and tornado as the middle gust of each EF band (65 to 253 mph), capped at 113 m/s (Hazard `perils/convective_wind/src/convective_wind/config.py` lines 28 to 30 and 38 to 45). Hazard runs both through this cell's curves (`solar_damage.py` lines 3 to 5), although the cell itself leaves tornado out. For a tornado, Hazard counts the share of the array's area that the path sweeps (`solar_coupling.py` lines 11 to 16). That share fits panels spread over a field. It does not say whether one substation was hit. Hazard's tornado contact for a fenced substation is on branch `codex/substation-conus`, not `main` (from the earlier batch's reply; not re-read here).

**Blocker.** No cost for wind damage to substation parts. For tornado, Hazard has no location for the substation inside the plant on `main`.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for wind with substation, transformer, switchgear and control house. Found the substation wind proxy and its two verdicts (above). No measured wind damage to a solar plant substation in any cell.

**Web search.** Searches: 2020 derecho substation damage; tornado damage to solar plant transformers and substations; the Canadian tornado scale. Opened: T&D World, the Canadian EF scale list and chapter 26, DOE/FEMP 2023, FM 7-106, Wikipedia tornado list, local news on the Indiana tornado.

**What was found.**

- [T&D World, Derecho Leaves Behind Path of Destruction (24 September 2020)](https://www.tdworld.com/disaster-response/article/21141233/derecho-leaves-behind-path-of-destruction): after the August 2020 derecho, one Iowa utility said its substations were generally not directly damaged and only a handful had minor damage, while it replaced more than 3,400 poles. The article quotes winds of up to 140 mph in some areas. One utility's account in a trade magazine: no count of substations, no cost, and the peak wind was not at every site.
- [Environment and Climate Change Canada, EF scale damage indicators, list of 31 indicators](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators.html): the scale has no indicator for substations, transformers or electrical cabinets. The only electrical indicator is overhead lines.
- [DOE/FEMP, GSA, NREL and LBNL, Toward Solar Photovoltaic Storm Resilience: Learning from Hurricane Loss and Rebuilding Better (2023)](https://www.energy.gov/sites/default/files/2023-02/femp-toward-solar-pv-storm-resilience-learning-from-hurricane-loss-rebuilding-better_0.pdf), PDF p. 14: switchgear and transformers were damaged at hurricane sites, by water rather than wind pressure or debris.
- [FM Data Sheet 7-106, Ground-Mounted Solar Photovoltaic Power (interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/07-hazards/fmds07106.pdf), section 2.2.2.3: asks for lightning and surge protection at the substation. Nothing on wind.
- [Wikipedia, List of tornadoes in the outbreak of March 10-12, 2026](https://en.wikipedia.org/wiki/List_of_tornadoes_in_the_outbreak_of_March_10%E2%80%9312,_2026) and [ABC57, utility statement after severe weather damaged the Wheatfield solar farm (11 March 2026)](https://www.abc57.com/news/nipsco-releases-statement-after-severe-weather-damaged-wheatfield-solar-farm): the March 2026 Indiana tornado damaged solar fields and power poles. Neither mentions the substation. Absence of a report is not proof.
- My inference, a rough check on the proxy: at a 120 mph design gust, a 140 mph gust is 1.36 times design pressure, about where the proxy's 'major repair' state is centred (1.3). The derecho account reports only minor damage at a handful of substations. The comparison is loose: the 140 mph was a local peak and the substations' design gust is unknown.

**Classification.** found, not usable (one account that substations mostly survived a strong straight-line wind event with minor damage at a few; no count or cost. Nothing found for tornado. The repository's proxy is an existing labelled judgment curve under review, not evidence)

**Proposed decision.** depends on which verdict the Damage team keeps on the substation wind proxy: withheld (19 Nov rework stands) or labelled judgment curve by reusing the proxy (30 Nov yellow replaces it). Straight-line wind seems to do little to substations, but minor damage and tornado debris cannot be ruled out, and the only curve to hand has two verdicts.

**What would reopen it.** The Damage team's decision on the proxy; a rebuilt substation wind curve; or a utility or insurer count of substation damage against wind speed.

**Other option or split.** This is the same question as the earlier batch's part 8 (tornado × wind farm substation), so the two should get the same answer. If the proxy is reused, the small transformers in the array need their own check, because they do not sit in a fenced yard.

**Dashboard note.** The earlier workbook gave the substation no curve: not a main wind risk on a solar plant, to be looked at again for tornado debris. A search on 2 December found one utility account that substations mostly came through the 2020 derecho with minor damage at a few, no cost data, and nothing on tornado. The decision waits on the stand-alone substation wind curve, which has two verdicts: withheld if it must be rebuilt, or a labelled judgment curve if it is kept.

## 4. convective wind × solar: Civil works: roads, fencing, buildings

**Value share.** 0.036. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: site preparation fieldwork 31.22 of 877.80 USD/kWdc; the row note reads grading, fencing, access roads, maintenance buildings (NREL bottom-up cost model). Not split.

**What the cell said and why.** The docs r1 workbook (`StrongWind_Coverage` row 12) gives site drainage and civil infrastructure 'DR≈0 for v1': not directly damaged by straight-line wind unless debris or civil-access damage is scoped. It names no part inside the row and no source. The dashboard note records this as 'no direct damage'. The running version (docs r3) does not mention civil works. The draft v2.0 reverses it: `PV_CIVIL_INFRA` (roads, fencing, grading, drainage, buildings) is 'withheld', with the reasons 'mixed asset bucket requires split' and 'no convective civil fragility'. That 'withheld, not zero' covers the whole bundle. There is no `kind: "call"` event for this part. The file I read still shows the note as 'no direct damage'; the 2 December reopening in the prompt is not yet in it.

**Latest reviews.** Not graded on 30 November (⬜). Hurricane × solar has a judgment curve for the same row (curve 3e), graded yellow.

**Can Hazard drive a curve?** Partly. Hazard gives a 3-second gust at 10 m for this cell: straight-line wind from the ASCE 7-22 return-period maps (events from 58 mph up), and tornado as the middle gust of each EF band (65 to 253 mph), capped at 113 m/s (Hazard `perils/convective_wind/src/convective_wind/config.py` lines 28 to 30 and 38 to 45). Hazard runs both through this cell's curves (`solar_damage.py` lines 3 to 5), although the cell itself leaves tornado out. For a tornado, Hazard counts the share of the array's area that the path sweeps (`solar_coupling.py` lines 11 to 16). That share fits panels spread over a field. It does not say whether one building or fence line was hit.

**Blocker.** The value row mixes roads and grading with fences and buildings, and is not split. No repair cost for any damage state.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for wind with fence, road, building and civil. Nothing in `docs/evidence` or `docs/source_drops`. The tornado scale chapters used for the tornado × wind farm civil row (earlier batch, part 10) apply here too.

**Web search.** Searches: solar farm fence blown down; chain link fence wind failure; the Canadian tornado scale; metal building wind damage. Opened: the Canadian EF scale chapters 21 and 31, the fence makers' wind load guide, DOE/FEMP 2018, FM 7-106.

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 21: metal building systems](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-21.html): metal buildings show first visible damage at an expected gust of 110 km/h (range 85 to 135), overhead doors collapse at 145 km/h, panels are pulled off at 155 km/h, and total destruction is at 250 km/h. The scale is meant for wind damage in general, not only tornadoes. No cost.
- [Environment and Climate Change Canada, EF scale damage indicators, chapter 31: C-6 sheds, fences or lawn furniture](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-31.html): a wood fence is blown down at an expected gust of 90 km/h (range 70 to 110). The indicator describes wood fences; solar plant fences are usually chain link (my inference), so the speed may not transfer. No cost.
- [Chain Link Fence Manufacturers Institute, Wind Load Guide for the Selection of Line Post and Line Post Spacing, WLG 2445 (2023)](https://res.cloudinary.com/engineering-com/image/upload/v1682557865/tips/WLG-Final-2.12-23-ml_zmd6z7.pdf), pp. 1, 6 and 12 to 24: line post tables start at 105 mph and run to 210 mph, based on ASCE 7-22, with a factor for the open area of the mesh. A design guide, not damage evidence. It suggests a chain link fence built to it should stand at most straight-line gusts (my inference).
- [DOE/FEMP, Solar Photovoltaic Systems in Hurricanes and Other Severe Weather (August 2018)](https://nrel.gov/docs/fy18osti/72099.pdf), section 'Perimeter Fencing': suggests wind-slowing fences to protect outer rows. It reports no fence damage.
- Hazard's straight-line events start at 58 mph (93 km/h), so the first damage states for buildings and wood fences fall inside the range Hazard models.
- Roads and grading: the scale has no indicator for them, and no report of wind damage to solar plant roads was found. That wind does not break them is my inference.

**Classification.** found, not usable (missing: cost for each damage state, and a split of the value row. The tornado scale gives a wind speed for each damage state but no repair cost, so I label it 'found, not usable', the same reading as the earlier batch.)

**Proposed decision.** withheld. Buildings and fences in this row are damaged by strong wind, but there is no cost and the value is not split.

**What would reopen it.** A split of the row between roads and grading, buildings, and fences. Roads and grading alone could then be 'no direct damage', as a reasoned judgment.

**Other option or split.** For the row as a whole the answer is withheld. With a split: roads and grading no direct damage; buildings and fences withheld, or a judgment curve from the scale's damage states if the team sets costs.

**Dashboard note.** The earlier workbook said straight-line wind does not directly damage roads, fencing or drainage unless debris hits them. A search on 2 December found that the official wind damage scale covers metal buildings (first damage near 110 km/h gusts) and wood fences (blown down near 90 km/h), with no repair cost, and nothing on roads. Withheld until the value is split; roads and grading alone could then be no direct damage, as a reasoned judgment.

## 5. hail × solar: Grounding and lightning protection

**Value share.** 0.0096. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: grounding and lightning rods 8.385 of 877.80 USD/kWdc (NREL bottom-up cost model; the row note says it covers earthing cables and lightning rods). Well sourced and small.

**What the cell said and why.** The cell never mentions it. The coverage table in the v1.3 write-up (section 16, lines 866 to 874) lists modules, tracker, racking, inverters, substation, SCADA and civil works, and has no row for grounding. No earlier version mentions it either. There is no `kind: "call"` event for this part.

**Latest reviews.** No per-part review exists. `REVIEW_PROGRESS.md` says hail × solar was reviewed separately on 24 November, with no status file and outside the per-part pass; there is no `hail_x_solar_review.md` in `m_n/curve_reviews/`. `PART_MATRIX.md` shows ⬜.

**Can Hazard drive a curve?** Yes. Hazard gives hail size (daily maximum MESH, a radar estimate, in mm) for hail × solar (Hazard `docs/hazards/hail/README.md` lines 60 to 62; the consumption pin shows values up to a 203.2 mm cap). The hail curve's own valid range is 0 to 100 mm, which is a narrower thing.

**Blocker.** None from Hazard. There is no evidence to build from.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for grounding, earthing and lightning protection. It appears only in value tables and in wildfire × solar and hurricane × solar, never with hail.

**Web search.** Searches: hail damage to grounding, bonding, earthing and lightning rods; hail claims by component. Opened: the 2021 workshop summary, FM 7-106, J.S. Held, AXIS, IEA PVPS 2025.

**What was found.**

- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), section 9.7, p. 62: besides modules, hail can damage wire ties, non-metallic boxes or conduit, and instruments. Grounding and lightning rods are not named. Section 10, pp. 66 to 70, on lightning protection, describes no damage from other weather.
- [FM Data Sheet 7-106, Ground-Mounted Solar Photovoltaic Power (interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/07-hazards/fmds07106.pdf): hail requirements cover modules only (section 2.1.3), and the loss history lists three hail events with module damage only (section 3.8.1).
- [J.S. Held, Solar Farm Hail Damage: The Perfect Storm (2023)](https://www.jsheld.com/insights/articles/solar-farm-hail-damage-the-perfect-storm): an adjuster's guide. It discusses modules; a search summary shows it tells inspectors to also check trackers, weather stations, buildings, substation and civil works. Grounding is not named.
- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): 90% of natural catastrophe and extreme weather claims have modules as the main damaged part.
- My reasoning: earthing cable and ground rods are buried, bonding jumpers sit under the modules, and lightning rods are solid metal. Hail cannot reach the first two and cannot break the third.

**Classification.** nothing found (no source describes hail damage to grounding or lightning protection; searches listed above)

**Proposed decision.** no direct damage. Reasoned judgment: the part is buried, shielded or solid metal, and no source reports hail damaging it.

**What would reopen it.** An insurer or owner report of hail damage to grounding or lightning protection.

**Other option or split.** Surge arresters sit inside combiner boxes and inverters, which the cell already treats as enclosed, so they do not change this.

**Dashboard note.** The cell never mentioned grounding or lightning protection. A search on 2 December found no report of hail damaging it; the sources name modules, wire ties, plastic boxes and instruments. No direct damage, as a reasoned judgment: the cables and rods are buried or solid metal (about 1% of the plant's value). Look again if an owner or insurer reports hail damage to it.

## 6. flood × solar: Grounding and lightning protection

**Value share.** 0.0096. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: grounding and lightning rods 8.385 of 877.80 USD/kWdc (NREL bottom-up cost model). The cell's own `Value_Link` has no row for it.

**What the cell said and why.** The cell never mentions it. The nearest line (`MODEL_REFERENCE.md`, coverage reconciliation, lines 63 to 68) treats site drainage and flood defence as protection, not as parts that get damaged. The v0.1 and v1.0 write-ups have no line on grounding. There is no `kind: "call"` event for this part.

**Latest reviews.** The 30 November flood × solar review does not grade it (⬜). It lists the plant-level sources (IEA PVPS 2022 and 2025, DOE/FEMP, NEMA 2026) that I re-opened for this part. The 1 December racking decision is the nearest call: withheld, because the damage needs fast water.

**Can Hazard drive a curve?** Partly. Hazard gives water depth only, with no water speed. That is why Hazard leaves the foundation curve (FS_FOUND) out (Hazard `perils/flood/src/flood/resources/damage/flood_solar/consumption_pin.json`, `excluded_units`; `perils/flood/src/flood/damage.py` lines 11 and 24).

**Blocker.** The believable way for flood to damage grounding is scour by fast water, and Hazard has no water speed. No evidence to build from either.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for grounding, earthing and lightning with flood. Nothing. Flood × substation and flood × BESS do not treat grounding as a damaged part either.

**Web search.** Searches: flooded solar plant grounding and earthing; corrosion of grounding after flood; scour exposing buried conductors; water-damaged electrical equipment guidance. Opened: IEA PVPS 2022 section 5.5, NEMA 2026, DOE/FEMP flood page, the 2021 workshop summary, FM 7-106.

**What was found.**

- [IEA PVPS Task 13, Guidelines for Operation and Maintenance of PV Power Plants in Different Climates, T13-25:2022](https://iea-pvps.org/wp-content/uploads/2022/11/IEA-PVPS-Report-T13-25-2022-OandM-Guidelines.pdf), section 5.5, about pp. 105 to 117: four flooded plants. The damaged parts named are modules, junction boxes, combiner boxes, inverters, and at the plant hit by fast water, structures, clips, foundations uprooted and soil eroded around them. Earthing and lightning arresters are not mentioned.
- [NEMA CS 70006-2026, Evaluating Water-Damaged Electrical Equipment (formerly GD 1)](https://ieci.org/wp-content/uploads/2026/07/NEMA-CS-70006-2026-Evaluating-Water-Damaged-Electrical-Equipment-GD-1.pdf): has no entry for grounding or bonding equipment. Section 3.6, p. 13: the metal in wire and cable can corrode after water exposure. Section 3.7, pp. 13 to 14: surge arresters must be replaced, but those sit in the inverter and combiner rows, not this one.
- [DOE/FEMP, Preventing and Mitigating Flood Damage to Solar Photovoltaic Systems](https://www.energy.gov/cmei/femp/preventing-and-mitigating-flood-damage-solar-photovoltaic-systems): says submerged modules, inverters, switchgear and meters need replacing. Nothing on grounding.
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), flood section 6.2, pp. 48 to 54: five flood failure modes, none naming grounding. Section 13.1.2, pp. 85 to 87: grounding and bonding parts do corrode (coastal air, mixed metals with moisture) and are costly to replace across a site, but this is slow corrosion, not a flood event.
- [FM Data Sheet 7-106, Ground-Mounted Solar Photovoltaic Power (interim revision April 2026)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/07-hazards/fmds07106.pdf): nothing on grounding in flood; section 2.4.8.5.2 asks for grounding tests every 5 to 10 years.
- My reasoning: buried bare copper and ground rods are made to sit in wet soil, so still water of any depth should not damage them. Fast water that erodes soil and uproots foundations (the IEA fast-water plant) could expose or break earthing cable. Salt water could speed corrosion.

**Classification.** nothing found (no source describes flood damage to grounding or lightning protection; searches listed above)

**Proposed decision.** withheld. Reasoned judgment: still water should not damage it, but scour by fast water cannot be ruled out and Hazard has no water speed.

**What would reopen it.** Hazard adding water speed to its flood model, together with foundations and racking; or a field report of grounding repairs after a flood.

**Other option or split.** If the team prefers to judge on water depth alone, the answer would be 'no direct damage'. I chose withheld to match the 1 December racking decision, which rests on the same fast-water reasoning.

**Dashboard note.** The cell never mentioned grounding or lightning protection. A search on 2 December found no report of flood damage to it: field reports on four flooded plants name modules, combiner boxes, inverters and foundations only. Withheld, as a reasoned judgment: still water should not harm buried earthing, but fast water that scours soil could, and Hazard has no water speed. Look again with foundations and racking.

## 7. convective wind × solar: Grounding and lightning protection

**Value share.** 0.0096. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: grounding and lightning rods 8.385 of 877.80 USD/kWdc (NREL bottom-up cost model). The draft v2.0 value crosswalk carries the same row (`SOLAR_VALUE_009_GROUNDING`).

**What the cell said and why.** The v0.1 version, the docs r1 workbook and the running docs r3 artifact never mention it. The draft v2.0 value crosswalk (12 July) lists the row as 'withheld', with the note that lightning is a separate pathway and the row takes no share of the wind-pressure curves. It sits inside the electrical bundle of part 1, so 'withheld, not zero' there covers the bundle, not grounding on its own. No search is recorded. There is no `kind: "call"` event for this part.

**Latest reviews.** Not graded on 30 November (⬜). In hurricane × solar, grounding is priced inside the 'inverters and collection' judgment curve.

**Can Hazard drive a curve?** Partly. Hazard gives a 3-second gust at 10 m for this cell: straight-line wind from the ASCE 7-22 return-period maps (events from 58 mph up), and tornado as the middle gust of each EF band (65 to 253 mph), capped at 113 m/s (Hazard `perils/convective_wind/src/convective_wind/config.py` lines 28 to 30 and 38 to 45). Hazard runs both through this cell's curves (`solar_damage.py` lines 3 to 5), although the cell itself leaves tornado out. For a tornado, Hazard counts the share of the array's area that the path sweeps (`solar_coupling.py` lines 11 to 16). That share fits panels spread over a field. It does not say whether one lightning rod or mast was hit.

**Blocker.** The value row is not split between buried earthing cable and lightning rods. No cost for any damage state.

**Repository search.** Searched `docs/evidence`, `docs/source_drops`, every cell folder and the explainer pages for wind with grounding, earthing, bonding and lightning. Nothing beyond the value rows.

**Web search.** Searches: wind damage to lightning rods and masts; wind damage to grounding and bonding at solar plants; the Canadian tornado scale. Opened: the Canadian EF scale list and chapter 25, the 2021 workshop summary, DOE/FEMP 2018 and 2023, FM 7-106.

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 25: free-standing light poles, luminary poles, flag poles](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-25.html): a free-standing metal pole shows first visible damage at an expected gust of 130 km/h (range 110 to 160), is bent at 165 km/h and collapses at 190 km/h. This is the nearest indicator for a lightning mast. Light poles are taller than most lightning rods (my inference), so the speeds may not transfer. No cost.
- [Environment and Climate Change Canada, EF scale damage indicators, list of 31 indicators](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators.html): no indicator for grounding systems.
- [LBNL, NREL and Sandia, Weather Impacts on Solar PV Operations: summary of the 2021 PV Reliability Workshop](https://escholarship.org/content/qt5t8569hf/qt5t8569hf.pdf), section 10, pp. 66 to 70, and [DOE/FEMP, GSA, NREL and LBNL, Toward Solar Photovoltaic Storm Resilience: Learning from Hurricane Loss and Rebuilding Better (2023)](https://www.energy.gov/sites/default/files/2023-02/femp-toward-solar-pv-storm-resilience-learning-from-hurricane-loss-rebuilding-better_0.pdf): neither reports wind damage to grounding or lightning protection.
- My reasoning: buried earthing cable and ground rods cannot be reached by wind. Bonding jumpers on the racking are torn only when the racking itself fails. Rods and masts above ground are slender poles, which the scale shows can be damaged from about 130 km/h (81 mph), inside the range Hazard models.
- Lightning itself is a different hazard and is not part of this cell.

**Classification.** found, not usable (missing: cost, and a split of the value row; the pole indicator is only a rough stand-in for lightning rods. The tornado scale gives a wind speed for each damage state but no repair cost, so I label it 'found, not usable', the same reading as the earlier batch.)

**Proposed decision.** withheld. Most of the row is buried and out of the wind's reach, but lightning rods and masts are poles that strong wind can bend, and the row is not split.

**What would reopen it.** A split of the row between buried earthing and above-ground rods or masts. The buried part alone could then be 'no direct damage', as a reasoned judgment.

**Other option or split.** The row is about 1% of the plant, so either answer moves the plant total very little.

**Dashboard note.** The cell never mentioned grounding or lightning protection; a July draft withheld it because lightning is a separate hazard. A search on 2 December found no report of wind damage to it, but the official wind damage scale shows free-standing metal poles, the nearest thing to a lightning mast, are damaged from about 130 km/h gusts, with no repair cost. Withheld until the row is split; the buried earthing alone could then be no direct damage (about 1% of the plant's value either way).

## Not confirmed or not opened

- pv magazine, 'Tornado rips through solar farm in Florida' (October 2024, an EF-2 tornado at a 45 MW plant): the page would not load. Seen in search results only; nothing quoted.
- The weather service survey for the 10 March 2026 Indiana tornado: not opened. I read the Wikipedia summary and one local news page. Several other pages on this event make cost and 'total loss' claims that I could not trace to the owner or the weather service, so I did not use them.
- J.S. Held hail article: the page text I could read covers modules. The line telling inspectors to check trackers, weather stations, buildings, substation and civil works is from a search summary of the same page.
- 2021 workshop summary and IEA PVPS reports: page numbers are read from running page headers in extracted text and may be off by a page.
- IEA PVPS T13-33:2025 chapter 7 (floods) and T13-25:2022 section 5.6 (cyclones): not in the text I could read. The 30 November review covers the 2025 flood chapter.
- NEMA CS 70006-2026: the table columns do not survive text extraction; I relied on the section text.
- Hazard's substation tornado contact on branch `codex/substation-conus`: taken from the earlier batch's reply, not re-read.
- The 19 November status matrix: read through `team_review.json` only.
- No licensed papers were saved anywhere.
