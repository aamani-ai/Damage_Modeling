# Part matrix — damage curves by part and hazard, 2026-11-30

Built by `scripts/build_part_grades.py` from the per-part grades added to each cell report today. Each mark is the **part colour**: the worse of the damage-ratio colour and the value-share colour. 🔴 evidence points against it, or its value basis does not hold · 🟡 usable for screening but unproven (includes untested) · 🟢 checked against outside data and fits · ⬜ no curve for this part and hazard (withheld or gap, not zero) · — curve exists but was not in this pass · ↑ inside the whole-building curve in the row above. A mark like 🔴ᵛ means red from the value share only (damage yellow). No part is green: no damage curve in the 19 cells has been checked against outside data and found to fit.

## Solar farm

| Part | Convective wind | Flood | Hurricane wind | Wildfire | Hail |
|---|---|---|---|---|---|
| PV modules | 🔴 attachment | 🟡 | 🔴 fixed tilt · 🟡 tracker · 🟡 satellite route | 🟡 | — (hail × solar, separate review) |
| Tracker structure | 🔴 | ⬜ | 🟡 tracker SBOS | 🟡 tracker + racking | ⬜ |
| Racking / fixed-tilt structure | 🔴 | ⬜ | 🔴 | ↑ same unit | ⬜ |
| Foundations | 🔴ᵛ | 🟡 | 🟡 | 🟡 | ⬜ |
| Inverters | ⬜ | 🟡 | 🔴 power conversion and collection | 🟡 | ⬜ |
| Combiner boxes | ⬜ | 🟡 | ↑ in power conversion | 🟡 | ⬜ |
| AC/DC collection cable | ⬜ | 🟡 | ↑ in power conversion | 🟡 | ⬜ |
| Grounding and lightning | ⬜ | ⬜ | ↑ in power conversion | 🟡 | ⬜ |
| Transformers and switchgear (GSU / MV) | ⬜ | 🟡 switchgear · 🟡 transformer | 🟡 | 🟡 | ⬜ |
| SCADA and communications | 🔴ᵛ | 🟡 | 🟡 | 🟡 | ⬜ |
| Civil (roads, fencing, buildings) | ⬜ | ⬜ | 🟡 | 🟡 | ⬜ |
| Replacement support (no own curve; derived) | ⬜ | ⬜ | 🟡 | 🟡 | ⬜ |

## Wind farm

| Part | Convective wind (wind_tornado) | Hurricane wind | Flood | Wildfire | Hail |
|---|---|---|---|---|---|
| Blade | 🔴 | ⬜ | ⬜ | ⬜ | ⬜ (hail × wind is a zero-curve scaffold) |
| Hub and pitch | ⬜ (no curve; 0.034 of physical base) | ⬜ | ⬜ | ⬜ | ⬜ |
| Tower | 🔴 | 🔴 | ⬜ | ⬜ | ⬜ |
| Nacelle | 🔴ᵛ | ⬜ | ⬜ | ⬜ | ⬜ |
| Foundation | 🔴ᵛ | ⬜ | ⬜ (scour withheld) | ⬜ | ⬜ |
| Power electronics (nacelle) | 🔴 (opt-in) | ⬜ | ⬜ | ⬜ | ⬜ |
| Pad electrical | ⬜ | ⬜ | ⬜ | 🟡 | ⬜ |
| GSU / substation (whole facility) | ⬜ | ⬜ | 🟡 | ⬜ | ⬜ |
| GSU protection, control and DC | ⬜ | ⬜ | ↑ inside whole facility | 🟡 | ⬜ |
| Collection network, SCADA, civil | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

## Substation

| Part | Flood | Hurricane wind | Convective wind | Wildfire | Hail |
|---|---|---|---|---|---|
| Whole fenced station ($27.35M) | 🟡 | 🟡 | 🟡 | ⬜ | ⬜ (gap) |
| Electrical equipment, 8 rows ($13.03M) | ↑ | ↑ | ↑ | 🟡 | ⬜ |
| Rest of fenced station for wildfire ($14.33M, 52.38%) | ↑ | ↑ | ↑ | ⬜ withheld | ⬜ |

## Battery storage (BESS)

| Part | Flood | Hurricane wind | Wildfire | Hail | Convective wind |
|---|---|---|---|---|---|
| Battery enclosure — active hardware (cells, BMS, thermal) | 🟡 | 🔴 integrated enclosure | 🟡 integrated enclosure | ⬜ (gap) | ⬜ (gap) |
| Enclosure container, racks, fire suppression | ⬜ withheld ($11.89M) | ↑ in integrated enclosure | ↑ in integrated enclosure | ⬜ | ⬜ |
| Separate PCS | 🟡 | 🔴 | 🟡 | ⬜ | ⬜ |
| MV and shared electrical, civil, fieldwork | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

## Real estate

| Part | Flood | Convective wind | Hurricane wind | Hail | Wildfire |
|---|---|---|---|---|---|
| House — whole building | 🟡 | 🔴 | 🟡 | parts below | 🔴 |
| House — roof | ↑ | ↑ | ↑ | 🟡 | ↑ |
| House — walls and windows | ↑ | ↑ | ↑ | 🟡 (opt-in) | ↑ |
| Warehouse — whole building | 🔴 | 🔴 | 🔴 | parts below | 🔴 |
| Warehouse — roof | ↑ | ↑ | ↑ | 🔴 | ↑ |
| Warehouse — windows | ↑ | ↑ | ↑ | 🟡 (opt-in) | ↑ |
| Office — whole building | 🔴 | 🔴 | 🔴 | parts below | 🔴 |
| Office — roof | ↑ | ↑ | ↑ | 🔴 | ↑ |
| Office — windows | ↑ | ↑ | ↑ | 🟡 (opt-in) | ↑ |
| Retail / low-rise (not served by Hazard) | 🟡 | ⬜ | 🔴 | ⬜ | ⬜ |
| Rooftop equipment; rest of structure for hail | ↑ | ↑ | ↑ | ⬜ withheld / not priced | ↑ |

## Value-share mismatches

Shares are of the physical replaceable base unless stated. Checked in this pass by reading the curve file or value crosswalk and the shared list. JL's 30 Nov checks cover the wind_tornado × wind, strong_wind × solar, tropical_cyclone_wind × solar and flood × BESS rows; corrections to those notes are in the Note column.

| Cell | Part | Curve file | Shared list | Gap | Served? | Note |
|---|---|---|---|---|---|---|
| wind_tornado × wind | Nacelle | 0.345 | 0.209 (NACELLE: structure 0.047 + drivetrain 0.145 + yaw 0.017); 0.163 for the three named components | +65% vs list | Yes: Hazard's range page sums the four default shares (0.749) | Review found NREL CWER 2024 nacelle module 477/1,623 = 0.294, which also includes power electronics; no edition reproduces 0.345 |
| wind_tornado × wind | Foundation | 0.062 | 0.074 | −16% | Yes (in the 0.749) | CWER 2024 120/1,623 |
| wind_tornado × wind | Power electronics | 0.037 | 0.084 | −56% | No (opt-in, outside the default aggregate) | List row is CWER "nacelle electrical assembly"; JL's note calls it pad electrical |
| wind_tornado × wind | Blade, tower | 0.173, 0.169 | 0.174, 0.170 | match | Yes | JL's 0.208 is rotor + pitch (blade + hub 0.026 + pitch 0.008); hub and pitch have no curve. Four-part total 0.749 vs list 0.627: served loss ~19% higher at equal DR |
| tropical_cyclone_wind × wind | Tower | 0.16 of project TIV | 0.170 of physical / 0.140 of installed | does not reproduce | Yes (tower-only binding) | Owner-selected scope (TCWW12-D01/D02); the source paper's DR is of total turbine cost (≈0.55 of CapEx per review) |
| strong_wind × solar | Module attachment | 0.40 | 0.332 | +21% | Live v1.0 | — |
| strong_wind × solar | Tracker + racking | 0.08 + 0.06 = 0.14 | mounting 0.175 (hardware 0.125: tracker 0.055, racking 0.071; + SBOS labour 0.049) | −20% vs subsystem; split reversed | Live v1.0 | — |
| strong_wind × solar | Foundations | 0.08 | 0.035 | ×2.3 | Live v1.0 | — |
| strong_wind × solar | Exposed SCADA | 0.02 | 0.0015 | ×13 | Live v1.0 | Cell shares total 0.64 vs 0.49 (hardware) / 0.54 (with labour) on the list |
| flood × BESS | Enclosure | 0.657 ($901,380.04 × 80 = $72.11M of $109.8M) | BESS budget enclosure 0.765 ($1.05M × 80) | −14% | Yes | Deliberate (BF-Q01): active hardware only, 85.85% of the enclosure by T3 donor-cost allocation; container/racks/fire suppression $11.89M withheld. Dashboard should label it "active hardware" |
| tropical_cyclone_wind × solar | Modules | 0.332 | 0.332 | match in the cell | — | Dashboard shows 0.664 because it adds the fixed-tilt and tracker module records and repeats power conversion and collection under two rows: a dashboard display issue |
| tropical_cyclone_wind × solar | GSU and substation | 0.121 | 0.121 | match | Yes | Row also holds the distributed MV transformers (scope) |
| flood × solar | Switchgear + transformer | 0.078 + 0.043 | substation 0.121 | match in total | Yes | Switchgear unit carries the 34.5–115 kV substation rollup row |
| flood × solar, wildfire × solar | Cable | 0.079 | 0.079 | match | Yes | Row includes a 2.4-mile transmission line; wildfire counts all cable as exposed |
| flood × solar | Coverage label | README ~66% | workbook 61.36% of physical / 48.09% of installed | label | — | Documentation |
| flood × wind, wildfire × wind | All units | no default share | only a mixed 72 $/kW electrical row (0.044) | n/a | Site value required | Both cells prohibit the mixed row |
| hail × real estate | Roofs; walls/windows | 3.75% / 12% / 2.7%; 6.07% / 0.57% / 5.34% of RCN | no shared part shares | n/a | Yes | Warehouse 12% is T4 judgment; Hazard divides partial losses by full building value |
