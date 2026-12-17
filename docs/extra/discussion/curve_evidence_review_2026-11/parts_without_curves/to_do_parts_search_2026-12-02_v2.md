> **Provisional: failure mechanisms and ratings, not damage evidence.** These searches say how a part can fail and
> what it is rated for. They do not give repair cost against hazard intensity, so no curve rests on them.

# Search results: the Damage 'to do, not researched' parts (version 2)

Written 2 December 2026 from the prompt `to_do_parts_search_prompt_2026-12-02.md` and the reply `to_do_parts_search_reply_2026-12-02.md`. Version 1 is kept beside this file. Report only: no repository file was changed.

## What changed from v1

- Part 8 (substation): now shows both Damage team verdicts on the proxy curve (19 November: wrong as a curve; 30 November: yellow, untested). The decision depends on which verdict is kept. Classification changed from 'usable' to 'existing labelled proxy curve, under review'. Corrected: Hazard's substation tornado contact is on branch `codex/substation-conus`, not `main`.
- Part 10 (civil works): decision changed from 'no direct damage' to 'withheld until the value is split'; classification changed from 'nothing found' to 'found, not usable'. The tornado scale has a fence indicator (chapter 31, opened), and buildings are in this row.
- Parts 7 and 9: same label for the same kind of evidence. Both are now 'found, not usable': the tornado scale gives wind speed for damage states but no repair cost. Decisions unchanged (withheld).
- Parts 4 and 6 (rotor, nacelle): classification changed from 'no damage' to 'nothing found'. Decision stays 'no direct damage', marked as a reasoned judgment.
- Parts 3 to 6: '0 to 2 m' reworded. It is the range of the flood x solar curves, not of the flood depths Hazard models.
- Vanneuville 2006: origin and maximum value are confirmed with page numbers (pp. 30, 34, 43). The formula and the damage values are still not confirmed.
- Dashboard notes updated for parts 4, 6, 8, 9 and 10.

## How I read the prompt

- **Classification** is by the best evidence found for the part.
- **Sources I could not open** are listed as not opened, with no numbers quoted from them.
- **Hazard** means the Hazard team's model. I read it from GitHub (`aamani-ai/hazard_modeling`, `main`, commit 57f8d69, 25 November 2026).
- **Not searched:** `infrasure-damage-curves` and `Learning/` were not reachable from this chat. Only what the Damage repository already holds from them was searched.
- Anything marked *inference* is my reasoning, not a statement from a source.

## Summary

| # | Cell | Part | Value share | Hazard can drive it? | Classification | Proposed decision |
|---|---|---|---|---|---|---|
| 1 | hail × solar | Mounting: trackers and racking | 0.125 hardware only (0.175 with fitting labour) | yes | found, not usable | withheld |
| 2 | hail × solar | SCADA and communications | 0.0015 | yes | found, not usable | withheld |
| 3 | flood × solar | Civil works: roads, fencing, buildings | 0.036 | partly | found, not usable | withheld |
| 4 | flood × wind | Rotor | 0.208 | no | nothing found | no direct damage |
| 5 | flood × wind | Tower | 0.170 | no | found, not usable | withheld |
| 6 | flood × wind | Nacelle | 0.209 (0.294 if nacelle electrical is counted with it) | no | nothing found | no direct damage |
| 7 | convective wind (tornado) × wind | Collection system | not split: 0.044 together with the substation | partly | found, not usable | withheld |
| 8 | convective wind (tornado) × wind | GSU / substation | not split: 0.044 together with the collection system | partly | existing labelled proxy curve, under review (not evidence about wind farm substations) | depends on which verdict the Damage team keeps: withheld (19 Nov rework stands) or labelled judgment curve (30 Nov yellow replaces it) |
| 9 | convective wind (tornado) × wind | Control and communications | no value row | partly | found, not usable | withheld |
| 10 | convective wind (tornado) × wind | Civil works: roads, pads, buildings, fences | 0.029 | partly | found, not usable | withheld |

Three things stand out. First, the tornado × wind substation has a proxy curve in the repository that the cell never points to, but the Damage team has two different verdicts on it, so the decision waits on that. Second, the turbine really is about two thirds of a wind farm's physical value (0.672), but the rotor and nacelle sit far above any flood depth. Third, the wind farm value breakdown blocks parts 7 to 10 more than missing evidence does: cables and substation share one row, and buildings and fences sit inside civil works.

## 1. hail × solar: Mounting: trackers and racking

**Value share.** 0.125 hardware only (0.175 with fitting labour). Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: tracker and racking hardware 109.99 of 877.80 USD/kWdc physical base (NREL bottom-up cost model); with labour row 43.27 it is 153.26.

**Can Hazard drive a curve?** Yes. Hazard gives hail size (daily maximum MESH, a radar estimate, in mm) for hail x solar (Hazard `docs/hazards/hail/README.md` lines 53 to 62). It gives no wind speed for the same storm.

**Blocker.** None from Hazard for hail size. Tracker damage in hail storms may be driven by wind in the same storm, which the hail model does not carry (inference).

**Repository search.** Searched `docs/evidence`, `docs/source_drops` and every cell folder for hail with racking, tracker or torque tube. Only the hail x solar coverage table (dossier section 16, lines 866 to 874) and unrelated roof-hail text in the real estate cells. No hail damage record for racking.

**Web search.** Searches: hail damage to trackers, racking and torque tubes; insurer hail claim reports; hail on steel. Opened: VDE Americas, AXIS.

**What was found.**

- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): for tracker sites where stow failed, the insurer says claims cost more partly because other parts were damaged, and names the trackers themselves. It gives 380 thousand USD/MW for failed stow against 340 for fixed tilt and 150 for a successful stow, but no split by part and no hail size.
- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): 90% of weather claims have modules as the main damaged part.
- [VDE Americas, Reevaluating hailstorm damage at the Fighting Jays solar project (2025)](https://www.vde.com/en/vde-americas/newsroom/250114-reevaluating-fighting-jays): at three Texas sites under hail of 65 mm or more, damage was a few dozen modules where one tracker motor did not stow; the page reports no damage to trackers or steel. Absence of a report is not proof of no damage.

**Classification.** found, not usable (missing: hail size, number of damaged trackers, cost)

**Proposed decision.** withheld. An insurer confirms trackers do get damaged in hail claims, but nothing gives a hail size, a count or a cost for them.

**Dashboard note.** The cell said hail can damage racking in extreme cases and left the question open. A search on 2 December found one insurer report saying trackers themselves were damaged in some hail claims where stow failed, with no hail size, count or cost, and field reports that describe module damage only. Withheld; look again if an insurer or owner shares hail claims split by part.

## 2. hail × solar: SCADA and communications

**Value share.** 0.0015. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: system monitor 1.31 of 877.80 USD/kWdc (NREL bottom-up cost model, fixed cost). Well sourced and very small..

**Can Hazard drive a curve?** Yes. Hazard gives hail size (daily maximum MESH, a radar estimate, in mm) for hail x solar (Hazard `docs/hazards/hail/README.md` lines 53 to 62). It gives no wind speed for the same storm.

**Blocker.** None from Hazard.

**Repository search.** Same repository search as part 1, plus pyranometer, met station and sensor. One line only: the hail x wind search log lists a query on sensor damage, with no result recorded.

**Web search.** Searches: hail damage to pyranometers, weather stations and sensors at solar plants. Opened: AXIS, FM Data Sheet 13-10. Not opened: a pv magazine article on hail and pyranometers (the site would not load; search summary only, nothing quoted).

**What was found.**

- [AXIS, Solar vs Hail, section 'What the claims data is telling us' (2025)](https://axiscapital.foleon.com/thought-leadership/solarvshail/what-the-claims-data-is-telling-us): in one case with a successful stow, hail damaged string cables and the casings of electrical equipment while modules were unharmed. No hail size or cost.
- [FM Data Sheet 13-10, Land-Based Wind Turbines and Farms (April 2025, interim revision October 2025)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/13-mechanical/fmds1310.pdf), section 1.1.1.B, p. 4: hail can damage exposed anemometers and wind vanes (written for wind farms; the same kind of exposed instrument). No numbers.

**Classification.** found, not usable (missing: hail size, count, cost)

**Proposed decision.** withheld. Hail does damage exposed instruments, but there is no number to build from, and the whole part is 0.15% of plant value, so even total loss would barely move the result.

**Dashboard note.** The cell judged this part too small and ran no search. Its value share is now confirmed at 0.15% of the plant (NREL cost model). A search on 2 December found that hail does damage exposed instruments and equipment casings, but no source gives a hail size, a count or a cost. Withheld; look again only if claims data split by part becomes available.

## 3. flood × solar: Civil works: roads, fencing, buildings

**Value share.** 0.036. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Solar_Map: site preparation 31.22 of 877.80 USD/kWdc (NREL bottom-up cost model). The row mixes grading, fencing, access roads and the maintenance building and is not split..

**Can Hazard drive a curve?** Partly. Hazard gives water depth only, with no water speed; that is why it leaves out FS_FOUND (`perils/flood/src/flood/resources/damage/flood_solar/consumption_pin.json`, `excluded_units`). The '0 to 2 m' in Hazard's code is the range of the flood x solar curves (depth above each part's base, held flat beyond 2 m; `perils/flood/src/flood/damage.py` line 11), not a limit on the flood depths Hazard models.

**Blocker.** Road, fence and grading damage is driven by fast water and erosion, and Hazard gives depth only. The value row is not split between buildings and roads or fences.

**Repository search.** Searched all cells, evidence and source drops for flood with road, fence, grading, erosion and for First Solar. Found only the 30 November review note on the court case. The flood x real estate cell holds building depth curves that could serve a site building.

**Web search.** Searches: flood or washout damage to solar farm roads and fences; road flood damage functions. Opened: the court opinion, Natural Power, van Ginkel 2021, Huizinga 2017.

**What was found.**

- [First Solar v. Zurich, 11th Circuit opinion (2026)](https://media.ca11.uscourts.gov/opinions/pub/files/202510606.pdf), pp. 3 to 4: a 1,038-acre Georgia plant under construction; five rain events from December 2019 to April 2020 damaged arrays, access roads, security fences, grading and other works. No water depth, no rainfall, no cost by item; p. 26 notes no water speed was ever calculated. The opinion states no damage total (the 4.917 million USD figure in the 30 November review comes from the trial judgment, which I did not open).
- [Natural Power, Increasing solar project flood risk (undated)](https://www.naturalpower.com/mediaLibrary/other/english/4405.pdf), page headed 2: even minor flooding can erode or block access roads. No numbers.
- [van Ginkel et al. 2021, NHESS 21, 1011](https://nhess.copernicus.org/articles/21/1011/2021/nhess-21-1011-2021.html), section 2.4: road depth-damage curves exist, in pairs for slow and fast water. For simple major roads in slow water the text gives about 1% to 4% of construction cost; in fast water about 10% to 35%. The table for minor roads was not readable in the page text, and the curves rest mostly on expert judgment. These are paved public roads, not gravel site tracks.
- [Huizinga et al. 2017, Global flood depth-damage functions (JRC)](https://core.ac.uk/download/132627018.pdf), pp. 33 to 35: no infrastructure damage function for North America; the European road value is 24 EUR/m2 (2007 prices), from very few sources.

**Classification.** found, not usable (missing: water depth or speed, and cost by item, for the solar case; generic road curves need water speed for the damaging case)

**Proposed decision.** withheld. The damage is real, but the only solar case has no depth and no cost by item, and the road curves that exist show depth alone causes little damage while fast water, which Hazard does not give, causes most of it.

**Dashboard note.** Earlier versions left roads and fences out as often repairable. A search on 2 December confirmed one US court case where rain damaged roads, fences and grading at a solar plant, with no water depth and no cost by item. Published road curves say standing water does little damage and fast water does most, and Hazard gives depth only. Withheld; look again if Hazard adds water speed, or to give the site building a standard building curve once its value is split out.

## 4. flood × wind: Rotor

**Value share.** 0.208. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: blades 282 + hub 42 + pitch 13 = 337 of 1,623 USD/kW physical base (NREL Cost of Wind Energy Review 2024). Rotor, nacelle, nacelle electrical and tower together are 1,090 of 1,623 = 0.672, so 'about two thirds' is confirmed..

**Can Hazard drive a curve?** Partly. Hazard gives water depth only, with no water speed; that is why it leaves out FS_FOUND (`perils/flood/src/flood/resources/damage/flood_solar/consumption_pin.json`, `excluded_units`). The '0 to 2 m' in Hazard's code is the range of the flood x solar curves (depth above each part's base, held flat beyond 2 m; `perils/flood/src/flood/damage.py` line 11), not a limit on the flood depths Hazard models. Hazard also keeps wind farms out of its national flood grid for now (decision JD-FL-22, Hazard `docs/hazards/flood/README.md` lines 136 to 138).

**Blocker.** Not a missing input: the part sits tens of metres above the ground, far above any flood depth (reasoned judgment). It can only be lost if the turbine falls, which is the foundation's failure, already deferred.

**Repository search.** Searched all cells, evidence and source drops for flood with turbine, tower or nacelle and for Vanneuville. Only the wind twin crosswalk and the 30 November review note. The cell's own search log covered electrical parts only.

**Web search.** Searches: flooded onshore wind farms, turbines in floodwater, flood damage to tower base. Opened: FM Data Sheet 13-10, Vanneuville 2006. No report of flood damage to a rotor or nacelle was found.

**What was found.**

- [FM Data Sheet 13-10, Land-Based Wind Turbines and Farms (April 2025, interim revision October 2025)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/13-mechanical/fmds1310.pdf), section 1.1.1.F, pp. 4 to 5: lists what flood can harm at a wind farm: foundations (soaked soil, undermining), equipment at the tower base and in the substation, and debris striking the tower and equipment. Rotor and nacelle are not on the list. It also says flood is not a common hazard for land-based wind farms.
- [Vanneuville et al. 2006](https://www.vliz.be/imisdocs/publications/120081.pdf), p. 30, p. 34 and p. 43 (confirmed in my reading): the whole-turbine flood function is taken over from a 1999 Dutch method (Vrisou van Eck et al.) and shares its formula with transmission masts; the maximum damage of 712,000 EUR per turbine is 1,000 EUR/kW times an average 712 kW machine, from a 2004 German study. It is not based on observed turbine damage. Still not confirmed: the formula itself, so the damage values at 0.5, 1, 2 and 2.5 m quoted in the 30 November review.

**Classification.** nothing found

**Proposed decision.** no direct damage. Reasoned judgment, not evidence of survival: the rotor sits tens of metres above any flood depth, and no source reports flood damage to one. The insurer list of flood risks at wind farms also leaves it out.

**Dashboard note.** The cell left the turbine out because it sits above the water, without a search. A search on 2 December found no report of flood damaging a rotor, and no source that says rotors survive floods either. Insurer guidance lists foundations, tower-base equipment and the substation as the parts at risk. No direct damage, as a reasoned judgment: the rotor sits tens of metres above any flood depth. A turbine lost to a washed-out foundation belongs with the foundation part.

## 5. flood × wind: Tower

**Value share.** 0.170. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: tower module 276 of 1,623 USD/kW physical base (NREL Cost of Wind Energy Review 2024)..

**Can Hazard drive a curve?** Partly. Hazard gives water depth only, with no water speed; that is why it leaves out FS_FOUND (`perils/flood/src/flood/resources/damage/flood_solar/consumption_pin.json`, `excluded_units`). The '0 to 2 m' in Hazard's code is the range of the flood x solar curves (depth above each part's base, held flat beyond 2 m; `perils/flood/src/flood/damage.py` line 11), not a limit on the flood depths Hazard models. Hazard also keeps wind farms out of its national flood grid for now (decision JD-FL-22, Hazard `docs/hazards/flood/README.md` lines 136 to 138).

**Blocker.** Debris strike on the tower needs water speed, which Hazard does not give. Equipment inside the tower base is a separate part (turbine electrical), already withheld.

**Repository search.** Same as part 4.

**Web search.** Same as part 4.

**What was found.**

- [FM Data Sheet 13-10, Land-Based Wind Turbines and Farms (April 2025, interim revision October 2025)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/13-mechanical/fmds1310.pdf), section 1.1.1.F, pp. 4 to 5: flood-borne debris could cause impact damage to the tower; section 2.2.7.2, p. 14 asks owners to protect the tower from flood water. No depth, speed or cost.
- [Vanneuville et al. 2006](https://www.vliz.be/imisdocs/publications/120081.pdf): same finding as part 4; not usable as a tower curve.

**Classification.** found, not usable (missing: water speed, any count or cost)

**Proposed decision.** withheld. Insurer guidance names debris damage to towers as possible, but gives no numbers, and it depends on water speed that Hazard does not produce.

**Dashboard note.** The cell left the turbine out without a search. A search on 2 December found insurer guidance saying flood-borne debris could strike the tower, with no depth, speed or cost, and no recorded case. Standing water alone is not shown to harm the steel tower. Withheld; look again if Hazard adds water speed, together with foundations.

## 6. flood × wind: Nacelle

**Value share.** 0.209 (0.294 if nacelle electrical is counted with it). Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: nacelle structure 76 + drivetrain 236 + yaw 28 = 340 of 1,623 USD/kW (NREL Cost of Wind Energy Review 2024); nacelle electrical is a further 137..

**Can Hazard drive a curve?** Partly. Hazard gives water depth only, with no water speed; that is why it leaves out FS_FOUND (`perils/flood/src/flood/resources/damage/flood_solar/consumption_pin.json`, `excluded_units`). The '0 to 2 m' in Hazard's code is the range of the flood x solar curves (depth above each part's base, held flat beyond 2 m; `perils/flood/src/flood/damage.py` line 11), not a limit on the flood depths Hazard models. Hazard also keeps wind farms out of its national flood grid for now (decision JD-FL-22, Hazard `docs/hazards/flood/README.md` lines 136 to 138).

**Blocker.** Not a missing input: the part sits tens of metres above the ground, far above any flood depth (reasoned judgment). It can only be lost if the turbine falls, which is the foundation's failure, already deferred.

**Repository search.** Same as part 4.

**Web search.** Same as part 4.

**What was found.**

- [FM Data Sheet 13-10, Land-Based Wind Turbines and Farms (April 2025, interim revision October 2025)](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/13-mechanical/fmds1310.pdf), section 1.1.1.F, pp. 4 to 5: the nacelle is not among the parts flood can harm.
- [Vanneuville et al. 2006](https://www.vliz.be/imisdocs/publications/120081.pdf): same finding as part 4.

**Classification.** nothing found

**Proposed decision.** no direct damage. Reasoned judgment, not evidence of survival: the nacelle sits tens of metres above any flood depth, and no source reports flood damage to one.

**Dashboard note.** The cell left the turbine out because it sits above the water, without a search. A search on 2 December found no report of flood damaging a nacelle, and no source that says nacelles survive floods either. No direct damage, as a reasoned judgment: the nacelle sits tens of metres above any flood depth. A turbine lost to a washed-out foundation belongs with the foundation part.

## 7. convective wind (tornado) × wind: Collection system

**Value share.** not split: 0.044 together with the substation. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: electrical infrastructure 72 of 1,623 USD/kW; the NREL review does not split cables from the substation..

**Can Hazard drive a curve?** Yes for wind speed: Hazard uses the mid-point gust of each EF band and works out how much of the turbine layout the tornado path crosses (`perils/convective_wind/src/convective_wind/coupling.py`). But the path is laid over turbine points only; it has no location for the substation, cables, buildings or roads of a wind farm.

**Blocker.** Value is not split from the substation. Hazard has no cable route, and nothing says how much of the collection system is overhead.

**Repository search.** The draft v2.0 value crosswalk marks this row 'split required'. No tornado evidence for cables in any cell.

**Web search.** Searches: tornado damage to wind farm collection lines and pad transformers. Opened: Civil Renewables, the Canadian EF scale tables.

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 26: electrical transmission lines](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-26.html): for overhead lines, expected 3-second gusts are 130 km/h for first visible damage, 195 km/h for broken wood poles and 210 km/h for broken or bent steel or concrete poles. This is wind speed against damage state, with no cost.
- [Civil Renewables, Tornados vs. wind turbines (2024)](https://www.civilrenewables.com/blog/tornados-vs-wind-turbines-a-wake-up-call): in the May 2024 Iowa tornadoes 10 turbines at three farms were destroyed or damaged; the article mentions no damage to cables or pad transformers. Absence of a report is not proof.

**Classification.** found, not usable (missing: cost for each damage state, and how much of the system is overhead. The tornado scale gives a wind speed for each damage state but no repair cost, so it cannot give a damage ratio without the team's own judgment on cost; I label that 'found, not usable' for every part that rests on it.)

**Proposed decision.** withheld. Buried cable is out of the wind (my inference), and overhead line has a published wind-speed-to-damage scale but no cost and no known length at a wind farm.

**Dashboard note.** The cell treated this as a minor part and ran no search. A search on 2 December found a published scale for wind damage to overhead lines (poles break at about 195 to 210 km/h gusts), but no cost, and no report of cable damage in the 2024 Iowa wind farm tornadoes. Buried cable is not exposed to wind. Withheld; look again once the value is split from the substation and the overhead share is known.

## 8. convective wind (tornado) × wind: GSU / substation

**Value share.** not split: 0.044 together with the collection system. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: electrical infrastructure 72 of 1,623 USD/kW; not split..

**Can Hazard drive a curve?** Yes for wind speed: Hazard uses the mid-point gust of each EF band and works out how much of the turbine layout the tornado path crosses (`perils/convective_wind/src/convective_wind/coupling.py`). But the path is laid over turbine points only; it has no location for the substation, cables, buildings or roads of a wind farm. Hazard's tornado contact for a fenced substation exists only on the Hazard branch `codex/substation-conus`, not on `main` (checked: the branch exists on GitHub; `main` has no substation code under `perils/convective_wind`).

**Blocker.** The proxy curve is under review by the Damage team (two verdicts, below). Value is not split from the collection system. Hazard needs the substation's location, and its substation tornado contact is not on `main` yet.

**Repository search.** The repository holds a direct-wind proxy curve for a substation under strong wind and tornado (`Damage Modeling/docs/contracts/hazard_handoff/substation_convective_wind_screening_v1/README.md`, 17 October 2026). It reuses the hurricane x solar substation curve on gust pressure ratio 0 to 2, for direct wind only. It is a proxy under review, not evidence about wind farm substations. The wind farm cell never points to it.

**Web search.** Searches: tornado damage to substations. Opened: NewsChannel 5 (Madison, Tennessee).

**What was found.**

- **Verdict 1, 19 November (status matrix, from the 12 November review):** marked wrong. `dashboard/data/team_review.json`, events for `substation_convective_wind_screening_v1` and `substation_hurricane_screening_v1`: not fine as a curve, fine only as a labelled placeholder; a solar transformer response stands in for the whole station and leaves out tornado debris. This is the latest verdict on the dashboard. The Damage team's reply adds that the written direction was to rebuild the curve from the parts wind damages (insulators and bus supports, masts, control-house roof, HVAC), with a debris state for tornado and transformers near zero; I confirmed the verdict line but could not find the status matrix file to read that direction myself.
- **Verdict 2, 30 November (evidence-completeness review):** `m_n/curve_reviews/flood_x_substation_review.md`, line 55, grades 'Whole station, convective wind and tornado' yellow: the same untested transfer, with tornado debris, rotation and pressure change not modelled; line 66 adds that no evidence against the wind transfers was found.
- [NewsChannel 5 Nashville, Madison substation one year after the tornado (2024)](https://www.newschannel5.com/news/remember-the-fireball-one-year-later-the-critical-substation-damaged-in-madison-tornado-is-almost-repaired): a December 2023 tornado crossed a transmission substation; a high-voltage breaker took a direct hit and steel structures were struck; the station worked again in a few days and was almost fully repaired a year later. The article speaks of EF2-force winds and gives no cost. Field context only.
- Lead not opened: the 2011 Joplin tornado damage survey lists one substation among the losses.

**Classification.** existing labelled proxy curve, under review (not evidence about wind farm substations)

**Proposed decision.** depends on which verdict the Damage team keeps: withheld (19 Nov rework stands) or labelled judgment curve (30 Nov yellow replaces it). If the 19 November rework stands, withhold until the substation wind curve is rebuilt, then reuse the rebuilt curve. If the 30 November yellow replaces it, reuse the proxy as a labelled judgment curve, for direct wind only.

**Dashboard note.** The cell treated the substation as a minor part and ran no search. The repository holds a labelled direct-wind proxy curve for substations (October 2026). The Damage team marked it wrong as a curve on 19 November (a solar transformer response stands in for the whole station, with no tornado debris) and graded it yellow, untested, on 30 November. If the rework stands: withheld until the substation wind curve is rebuilt. If the yellow grade replaces it: reuse the proxy as a labelled judgment curve. Either way the substation's value must be split from the cables.

## 9. convective wind (tornado) × wind: Control and communications

**Value share.** no value row. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map has no row for a control or O&M building or SCADA; buildings sit inside 'site access, staging and facilities' (47 of 1,623 USD/kW), not split..

**Can Hazard drive a curve?** Yes for wind speed: Hazard uses the mid-point gust of each EF band and works out how much of the turbine layout the tornado path crosses (`perils/convective_wind/src/convective_wind/coupling.py`). But the path is laid over turbine points only; it has no location for the substation, cables, buildings or roads of a wind farm.

**Blocker.** No value for this part. Hazard has no building location.

**Repository search.** The current version never names a control or O&M building. No evidence in any cell.

**Web search.** Searches: tornado and storm damage to wind farm O&M buildings. Opened: the Canadian EF scale table for metal buildings, Civil Renewables. Not opened: a 2026 South Dakota windstorm report that mentions O&M building roofs torn off (page would not load; nothing quoted).

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 21: metal building systems](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-21.html): for metal buildings (the usual O&M building type), expected gusts are 110 km/h for first visible damage, 155 km/h for panels pulled off, 230 km/h for frame collapse and 250 km/h for total destruction. Wind speed against damage state, no cost.
- [Civil Renewables, Tornados vs. wind turbines (2024)](https://www.civilrenewables.com/blog/tornados-vs-wind-turbines-a-wake-up-call): staff sheltered in O&M buildings during the 2024 Iowa tornadoes; no building damage is reported.

**Classification.** found, not usable (missing: cost for each damage state, and a value for this part. The tornado scale gives a wind speed for each damage state but no repair cost, so it cannot give a damage ratio without the team's own judgment on cost; I label that 'found, not usable' for every part that rests on it.)

**Proposed decision.** withheld. The tornado scale for metal buildings gives wind speeds for damage states but no cost, and the part has no value of its own to apply a curve to.

**Dashboard note.** The cell does not name a control or O&M building and ran no search. A search on 2 December found the official wind-damage scale for metal buildings (first damage near 110 km/h gusts, destruction near 250 km/h). It gives no repair cost, and the wind farm value breakdown has no row for this part. Withheld; look again once the building and SCADA value is split out of civil works.

## 10. convective wind (tornado) × wind: Civil works: roads, pads, buildings, fences

**Value share.** 0.029. Source: docs/method/value_basis/solar_wind_value_breakdown.xlsx, Wind_Map: site access, staging and facilities 47 of 1,623 USD/kW (NREL Cost of Wind Energy Review 2024); mixes roads, pads and buildings..

**Can Hazard drive a curve?** Yes for wind speed: Hazard uses the mid-point gust of each EF band and works out how much of the turbine layout the tornado path crosses (`perils/convective_wind/src/convective_wind/coupling.py`). But the path is laid over turbine points only; it has no location for the substation, cables, buildings or roads of a wind farm.

**Blocker.** The value row mixes roads and pads with buildings and fences, and is not split. Hazard has no location for buildings or fences.

**Repository search.** Civil has no row in the v0.1 or v1.0 coverage sheets. No evidence in any cell.

**Web search.** Searches as for parts 7 to 9. Opened: the Canadian EF scale list of damage indicators, Civil Renewables.

**What was found.**

- [Environment and Climate Change Canada, EF scale damage indicators, chapter 31: sheds, fences or lawn furniture](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-31.html): a wood fence is blown down at an expected gust of 90 km/h (range 70 to 110). Wind speed against damage state, no cost. The indicator describes wood fences; wind farm fences are usually chain link (my inference), so the speed may not transfer.
- [Environment and Climate Change Canada, EF scale damage indicators, chapter 21: metal building systems](https://www.canada.ca/en/environment-climate-change/services/seasonal-weather-hazards/publications/enhanced-fujita-scale-damage-indicators/chapter-21.html): metal buildings, first visible damage at 110 km/h and total destruction at 250 km/h (same source as part 9). No cost.
- Roads and pads: the tornado scale has no indicator for them, and no report of tornado damage to wind farm roads or pads was found. That wind does not break them is my inference.
- [Civil Renewables, Tornados vs. wind turbines (2024)](https://www.civilrenewables.com/blog/tornados-vs-wind-turbines-a-wake-up-call): no road, pad, fence or building damage reported in the 2024 Iowa wind farm tornadoes. Absence of a report is not proof.

**Classification.** found, not usable (missing: cost for each damage state, and a split of the value row. The tornado scale gives a wind speed for each damage state but no repair cost, so it cannot give a damage ratio without the team's own judgment on cost; I label that 'found, not usable' for every part that rests on it.)

**Proposed decision.** withheld. Fences and buildings in this row are damaged by tornado winds, but there is no cost and the value is not split. Once it is split, roads and pads alone could be 'no direct damage'.

**Dashboard note.** The cell treated civil works as a minor part and ran no search. A search on 2 December found that the official tornado damage scale covers fences (blown down near 90 km/h gusts) and metal buildings (first damage near 110 km/h), with no repair cost, and nothing on roads or pads. Withheld until the value is split between roads and pads, buildings and fences. Roads and pads alone could then be no direct damage, as a reasoned judgment.

## Not confirmed or not opened

- Vanneuville 2006: the page 43 formula was garbled in the text I could read, so the damage values at 0.5, 1, 2 and 2.5 m quoted in the 30 November review are not confirmed. The origin and the maximum value are confirmed (pp. 30, 34, 43).
- First Solar v. Zurich: the 4.917 million USD total is in the 2025 trial judgment, which I did not open; the appeal opinion gives no total.
- The 19 November status matrix file itself (`2026-11-19_curve_status_matrix.md`) was not found in the connected folders; I read its verdict through `team_review.json`.
- van Ginkel 2021, Table 2 (minor road values) and Huizinga 2017, Appendix F (European road curve): not in the text I could read.
- pv magazine, 'Storm-proofing your solar data' (hail and pyranometers): page would not load.
- A 2026 South Dakota windstorm report on wind farm O&M buildings: page would not load.
- The 2011 Joplin tornado survey and the 2024 Greenfield tornado paper (turbine failures against radar wind speeds): seen in search results only.
- No licensed papers were saved anywhere.
