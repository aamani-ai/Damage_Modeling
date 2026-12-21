# Value share trace: curve files vs dashboard vs Hazard

Report only. No repository, branch or published file was changed. Written for JL, 1 December 2026.

## Answer in one paragraph

After putting both sides on the same basis, **11 parts in 4 cells really differ**; every other cell sits exactly on the ledger's rows. (1) convective wind × wind farm: nacelle 0.345 vs 0.209, foundation 0.062 vs 0.074, power electronics 0.037 vs 0.084. Blade and tower match. (2) convective wind × solar: all five parts (modules 0.40 vs 0.332, tracker + racking 0.14 vs 0.125 hardware, foundation 0.08 vs 0.035, SCADA 0.02 vs 0.0015). (3) hurricane × wind farm: tower 0.16 of a flat $140M vs 0.170 of $162.3M. (4) flood × battery: enclosure 0.657 vs 0.765. The last two are **DECIDED** in writing (2026-08-14 with a replacement decided 2026-09-30; and 2026-10-18). The eight convective wind parts I class **OUTDATED**: no written decision keeps them, the solar cell itself calls them "illustrative", a Damage audit says to replace them, and a Hazard owner decision of 2026-09-30 (DD-G31) already replaces them with ledger dollars in Hazard's newer run. But two hints from the earlier review did not hold. First, these shares do **not** predate the ledger: the ledger is in the repository's first commit (2026-06-21) with the same bytes as today. Second, the older-NREL-edition idea for the nacelle's 0.345 is **not confirmed**: the 2019, 2022 and 2024 reviews give 0.340, 0.242 and 0.209 to 0.294; I could not find any source row that gives 0.345. One thing to know now: Hazard's Deep solar route and its issued Version 1 grid still multiply by the curve file's shares; only the Delivery-2 reference run uses ledger dollars. For the wind nacelle, the dashboard (0.209) and Hazard's reference run (0.163) also differ from each other, because Hazard counts only the named parts.

## How to read the tables

- **Curve file**: the share in the cell's current file. Paths, fields, versions and commits are in VALUE_SHARE_TRACE.xlsx.
- **Dashboard**: the share on the row of the Damage dashboard, read from `dashboard/data/assets/*.json` on branch dashboard-team-view (3308cc4). For solar and wind it comes from the ledger `docs/method/value_basis/solar_wind_value_breakdown.xlsx`.
- **Hazard uses**: the share on Hazard's Delivery-2 reference route on main (57f8d69). Other routes are named in the evidence section.
- **Gap** = curve file − dashboard.
- A part is marked different only if the gap stays after both are on the same basis.
- Where a quote names a person, I replaced the name with initials in square brackets. Nothing else in a quote is changed.


### convective wind × wind farm — `wind_tornado_wind` (model v1.0, docs r4)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Blade (WT_BLADE_STRUCT) | 0.1730 | 0.2076 | 0.1738 | Yes | -0.0346 | — | see evidence | not different |
| Tower (WT_TOWER_STRUCT) | 0.1690 | 0.1701 | 0.1701 | Yes | -0.0011 | — | see evidence | not different |
| Nacelle (WT_NACELLE_CONSEQ) | 0.3450 | 0.2095 | 0.1627 | Yes | +0.1355 | see evidence | see evidence | **OUTDATED** |
| Foundation (WT_FOUNDATION_OT) | 0.0620 | 0.0739 | 0.0739 | Yes | -0.0119 | see evidence | see evidence | **OUTDATED** |
| Power electronics (WT_POWER_ELEC_ACCEL), not in the default total | 0.0370 | 0.0844 | 0.0844 | Yes | -0.0474 | see evidence | see evidence | **OUTDATED** |

### convective wind × solar — `strong_wind_solar` (model v1.0, docs r3)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Tracker structure (SWS_TRACKER_STRUCT) | 0.0800 | 0.1746 | 0.0762 | Yes | -0.0946 | see evidence | see evidence | **OUTDATED** |
| Racking structure (SWS_RACKING_STRUCT) | 0.0600 | — | 0.0984 | Yes | — | see evidence | see evidence | **OUTDATED** |
| Module attachment (SWS_MODULE_ATTACH) | 0.4000 | 0.3318 | 0.3318 | Yes | +0.0682 | see evidence | see evidence | **OUTDATED** |
| Foundation uplift (SWS_FOUNDATION_UPLIFT) | 0.0800 | 0.0355 | 0.0355 | Yes | +0.0445 | see evidence | see evidence | **OUTDATED** |
| Exposed SCADA (SWS_SCADA_EXPOSED) | 0.0200 | 0.0015 | 0.0015 | Yes | +0.0185 | see evidence | see evidence | **OUTDATED** |

### hurricane × wind farm — `tropical_cyclone_wind_wind` (model v1.2, docs r2)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Tower (WT_JAIMES_TURBINE_TOWER_EXPOSURE_UNIT) | 0.1600 | 0.1701 | 0.1701 | No | -0.0101 | see evidence | see evidence | **DECIDED** |

### flood × battery — `flood_bess` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Battery enclosures (BESS_ACTIVE_ENCLOSURE) | 0.6567 | 0.7650 | 0.6567 | Yes | -0.1083 | see evidence | see evidence | **DECIDED** |
| PCS (BESS_SEPARATE_PCS) | 0.0947 | 0.0947 | 0.0947 | Yes | +0.0000 | — | ledger row | not different |

### hurricane × battery — `tropical_cyclone_wind_bess` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Battery enclosures (BESS_INTEGRATED_ENCLOSURE) | 0.7650 | 0.7650 | — | Yes | +0.0000 | — | ledger row | not different |
| PCS (BESS_SEPARATE_PCS) | 0.0947 | 0.0947 | — | Yes | +0.0000 | — | ledger row | not different |

### wildfire × battery — `wildfire_bess` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Battery enclosures (BESS_INTEGRATED_ENCLOSURE) | 0.7650 | 0.7650 | — | Yes | +0.0000 | — | ledger row | not different |
| PCS (BESS_SEPARATE_PCS) | 0.0947 | 0.0947 | — | Yes | +0.0000 | — | ledger row | not different |

### wildfire × solar — `wildfire_solar` (model v1.0, docs r3)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Modules (WSV1_MODULE_THERMAL) | 0.3318 | 0.3318 | 0.3318 | Yes | +0.0000 | — | ledger row | not different |
| Racking (WSV1_RACKING_THERMAL) | 0.1253 | 0.1746 | 0.1253 | Yes | -0.0493 | — | ledger row | not different |
| Foundation (WSV1_FOUNDATION_THERMAL) | 0.0355 | 0.0355 | 0.0355 | Yes | +0.0000 | — | ledger row | not different |
| Inverter (WSV1_INVERTER_THERMAL) | 0.0368 | 0.0446 | 0.0368 | Yes | -0.0078 | — | ledger row | not different |
| Combiner (WSV1_COMBINER_THERMAL) | 0.0078 | — | 0.0078 | Yes | — | — | ledger row | not different |
| Exposed cable (WSV1_CABLE_EXPOSED) | 0.0790 | 0.1239 | 0.0790 | Yes | -0.0449 | — | ledger row | not different |
| MV equipment (WSV1_MV_EQUIPMENT_THERMAL) | 0.1213 | 0.1213 | 0.1213 | Yes | +0.0000 | — | ledger row | not different |
| Grounding (WSV1_GROUNDING_THERMAL) | 0.0096 | 0.0096 | 0.0096 | Yes | +0.0000 | — | ledger row | not different |
| SCADA (WSV1_SCADA_THERMAL) | 0.0015 | 0.0015 | 0.0015 | Yes | +0.0000 | — | ledger row | not different |
| Civil (WSV1_CIVIL_DIRECT) | 0.0356 | 0.0356 | 0.0356 | Yes | +0.0000 | — | ledger row | not different |

### flood × solar — `flood_solar` (model v1.0, docs r4)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Inverter (FS_INV) | 0.0368 | 0.0446 | 0.0368 | Yes | -0.0078 | — | ledger row | not different |
| Switchgear (FS_SWG) | 0.0779 | 0.1213 | 0.0779 | Yes | -0.0434 | — | ledger row | not different |
| Main transformer (FS_XFMR) | 0.0434 | — | 0.0434 | Yes | — | — | ledger row | not different |
| Combiner (FS_COMB) | 0.0078 | — | 0.0078 | Yes | — | — | ledger row | not different |
| SCADA (FS_SCADA) | 0.0015 | 0.0015 | 0.0015 | Yes | +0.0000 | — | ledger row | not different |
| Cable (FS_CABLE) | 0.0790 | 0.1239 | 0.0790 | Yes | -0.0449 | — | ledger row | not different |
| Foundation (FS_FOUND), excluded by Hazard | 0.0355 | 0.0355 | 0.0355 | Yes | +0.0000 | — | ledger row | not different |
| Modules (FS_PVMOD) | 0.3318 | 0.3318 | 0.3318 | Yes | +0.0000 | — | ledger row | not different |

### hurricane × solar — `tropical_cyclone_wind_solar` (model v2.1, docs r2)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Module field (PV_FIXED_TILT_MODULE_FIELD or PV_TRACKER_MODULE_FIELD) | 0.3318 | 0.3318 | 0.3318 | Yes | +0.0000 | — | ledger row | not different |
| Support structure (PV_FIXED_TILT_SUPPORT_STRUCTURE or PV_TRACKER_SBOS_ASSEMBLY) | 0.1253 | 0.1746 | 0.1253 | Yes | -0.0493 | — | ledger row | not different |
| Foundation (PV_FOUNDATION) | 0.0355 | 0.0355 | 0.0355 | Yes | +0.0000 | — | ledger row | not different |
| Power conversion and collection (PV_POWER_CONVERSION_AND_COLLECTION) | 0.1331 | 0.1685 | 0.1331 | Yes | -0.0354 | — | ledger row | not different |
| GSU substation (PV_GSU_SUBSTATION) | 0.1213 | 0.1213 | 0.1213 | Yes | +0.0000 | — | ledger row | not different |
| SCADA (PV_SCADA_COMMUNICATIONS) | 0.0015 | 0.0015 | 0.0015 | Yes | +0.0000 | — | ledger row | not different |
| Civil (PV_CIVIL_INFRA) | 0.0356 | 0.0356 | 0.0356 | Yes | +0.0000 | — | ledger row | not different |
| Replacement support (PV_REPLACEMENT_SUPPORT) | 0.2160 | 0.1217 | 0.2160 | Yes | +0.0942 | — | ledger row | not different |

### hail × solar — `hail_solar` (model v1.0, docs r7)

Two current curve files: model v1.0 / docs r7; model v1.1 / docs r10. Same shares in both.

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| Module glass and cells (PV_MODULE_GLASS_CELL), hardware only | 0.3318 | 0.3318 | 0.4535 | Yes | +0.0000 | see evidence | ledger row | not different |

### flood × wind farm — `flood_wind` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| All parts | — | — | — | Not applicable | — | — | — | not applicable |

No share in the curve file. value_linkage says "implicit_default_profile": null and "full_project_tiv_allowed": false; the caller must give the unit's dollars.


### wildfire × wind farm — `wildfire_wind` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| All parts | — | — | — | Not applicable | — | — | — | not applicable |

No share in the curve file. value_linkage says "implicit_default_profile": null and "full_project_tiv_allowed": false; the caller must give the unit's dollars.


### flood × substation — `flood_substation` (model v1.0, docs r1)

| Part | Curve file | Dashboard | Hazard uses | Same basis? | Gap | Stated reason | Traced origin | Class |
|---|---:|---:|---:|---|---:|---|---|---|
| All parts | — | — | — | Not applicable | — | — | — | not applicable |

One curve for the whole fenced station; no per-part share. value_linkage.value_usd = "27353236.37". The dashboard's five rows come from Hazard's docs/plans/_cross_cutting/substation_conus/reference_budget.csv (sum 27,650,054.37; sha256 831a020a… matches the dashboard's pin). See open question 7.


## Evidence for each finding

### Finding 1. Convective wind × wind farm: nacelle, foundation, power electronics (OUTDATED)

**Where.** `docs/cells/wind_tornado_wind/current/wind_tornado_wind__model_v1_0__docs_r4__curve_artifact.json`, field `default_value_share_physical_base`: blade 0.173, tower 0.169, nacelle 0.345, foundation 0.062, power electronics 0.037. Verified.

**Same basis.** The curve file says physical replaceable base. The ledger's wind physical base is 1,623 USD/kW (sheet Inputs, B10). So the numbers compare directly.

- Blade: Ledger blade row Wind_Map!K2 = 282; 282/1623 = 0.17375. Dashboard row adds hub 42 and pitch 13: 337/1623 = 0.20764. Curve 0.173 = blade row cut to 3 digits.
- Tower: Ledger Wind_Map!K9 = 276; 276/1623 = 0.17006. Curve 0.169. Gap 0.001.
- Nacelle: Ledger nacelle rows Wind_Map!K5,K6,K8 = 76+236+28 = 340; 340/1623 = 0.20949. Adding nacelle electrical 137: 477/1623 = 0.29390. On installed capex: 477/1968 = 0.24238. None gives 0.345.
- Foundation: Ledger Wind_Map!K10 = 120; 120/1623 = 0.07394; on installed capex 120/1968 = 0.06098. Curve 0.062.
- Power electronics: Ledger Wind_Map!K7 = 137; 137/1623 = 0.08441. Curve 0.037.

**Stated reason.** I found no text that explains or defends 0.345, 0.062 or 0.037. What I did find:

- None found that explains the number. Related text: "Physical-base shares | Coarse and not row-complete for current value ledger | Replace with exact row crosswalk; do not create implicit full-base curve" — `docs/cells/wind_tornado_wind/proposed/LEGACY_NUMERICAL_AUDIT_wind_tornado_wind__model_v2_0__docs_r1.md:68 (added a448b29, 2026-07-11, DP).`
- "(2) The value shares cite the value breakdown workbook, but its current rows match …" — `docs/cells/wind_tornado_wind/SOURCES_TO_CURVES.md:142`, branch dashboard-team-view only (384912b, 2026-11-27, JL)
- "the 0.345 value share is not tiered by the cell" — `docs/cells/CATALOGUE.md:573`
- Hazard, Hazard docs/plans/_cross_cutting/conus_grid/decisions.md:220-241, DD-G31, dated 2026-09-30, status "selected by owner": "Convective Wind Wind uses the costs of the response's named components, rather than automatically …" The same entry says: "No new numerical release, database write, dashboard change or removal is implied."
- Hazard, `docs/hazards/convective_wind/implementation/strong_wind/wind_farm/conus_grid/version_1_2/m3.md:19`: "Replace illustrative fixed shares with source component dollars, preserving response shape and maximum damage ratios." and "Wind’s included budgets are blades $28.2M, tower $27.6M, nacelle $26.4M and foundation $12M; $13.7M power electronics remains outside the active aggregate."

**Traced origin.** Number first appears in commit 6388e89 (2026-06-21, DP), in the cell's dossier and workbook. The ledger workbook is in the same commit with the same bytes as today (git blob a89a5aa). The JSON curve file first carries it in abd3f3e (2026-06-25, DP, docs r3). Re-versioned to docs r4 in 282ab48 (2026-07-10, DP); shares not touched. In that first workbook, sheet Value_Link, only the blade row names a source: "Blade subshare of rotor; generic default from value workbook / NREL CWER mapping." The older v0.1 workbook (same commit, sheet Value_Link_Placeholder) has no numbers; it names "Wind valuation workbook" as the source for every bucket.

**Test of the older-NREL-edition idea for 0.345.**

| Source | Nacelle rows | Base | Share |
|---|---|---|---:|
| Cost of Wind Energy Review: 2024 Edition (the ledger's source; ledger Wind_Map) | structure 76 + drivetrain 236 + yaw 28 = 340 | physical 1,623 | 0.2095 |
| same | nacelle module 477 (adds nacelle electrical 137) | physical 1,623 | 0.2939 |
| same | nacelle module 477 | total CapEx 1,968 | 0.2424 |
| same | nacelle module 477 | turbine CapEx 1,091 | 0.4372 |
| 2019 Cost of Wind Energy Review, Table 4 (2.6 MW) | nacelle module 488 | total CapEx 1,436 | 0.3398 |
| 2022 Cost of Wind Energy Review (slides) | nacelle 424 | total CapEx 1,750 | 0.2423 |

Result: **not confirmed.** The closest is the 2019 review at 0.340, which is not 0.345, and that edition does not give the other four numbers either (blades 184/1436 = 0.128, tower 215/1436 = 0.150). I also tried every single row, pair and triple of rows of the 2024 and 2019 tables over each base; no nacelle-related combination gives 0.345. The 2020 and 2021 reviews were not checked (I could not open them). The 2024 figures (337 / 477 / 276 / 1,968) and the 2019 and 2022 figures were read from the NREL documents on the web; see Sources.

Two number coincidences, given only as leads, not as findings: 0.062 equals the ledger's assembly-and-installation row on the physical base (100/1623 = 0.0616), and 0.037 equals the ledger's plant electrical row on installed capex (72/1968 = 0.0366).

**Dates.** Ledger first committed 6388e89 (2026-06-21); never changed. Wind shares first written 6388e89 (2026-06-21), same commit. Curve file re-versioned to docs r4 in 282ab48 (2026-07-10), after the ledger existed; shares not touched. No later commit touches the curve file.

**What Hazard does.** Two routes on main. (1) Issued Version 1 grid: the curve file's share, read at perils/convective_wind/src/convective_wind/damage.py:68. (2) Delivery-2 reference v1.2 grid: Hazard replaces the share with ledger dollars of the named components divided by full physical TIV, at drivers/conus_grid/src/conus_grid/convective_wind/reference.py:117. (3) Deep per-asset wind: platform weight, curve share only recorded (drivers/deep/src/deep/convective_wind/product.py:482-498). So the Delivery-2 reference result does not depend on 0.345; the issued Version 1 grid does. Hazard's design note says of the old route: "The existing grid uses a fixed artifact blade share: **17.3% × $140M = $24.22M**." (`docs/plans/_cross_cutting/canonical_asset_profile/06_settled_reference_design.md:333`).

**Why OUTDATED and not DECIDED or UNCLEAR.** No written decision keeps these three numbers. A Damage audit says to replace them. A dated owner decision (DD-G31, 2026-09-30) replaces them in Hazard's newer run and Hazard's page calls them "illustrative fixed shares". The curve file was never updated. What does *not* hold: they do not predate the ledger, and I could not prove an older basis. If you want the strict test ("predates the ledger or proven older basis"), these three would be UNCLEAR on origin; DP is the person who can say where 0.345 came from.

### Finding 2. Convective wind × solar: all five parts (OUTDATED)

**Where.** `docs/cells/strong_wind_solar/current/strong_wind_solar__model_v1_0__docs_r3__curve_artifact.json`: tracker 0.08, racking 0.06, module attachment 0.40, foundation 0.08, SCADA 0.02 (sum 0.64). Verified.

**Same basis.** Workbook `damage_curve_records_model_v1_0_docs_r1_strong_wind_solar.xlsx`, sheet Value_Link, uses physical_base_$ 87,800,000 and TIV_$ 112,000,000. These are the ledger's own totals at 100 MWdc (877.796 and 1,120 USD/kWdc). So both sides are shares of the same physical base. Dossier §9 lines 236-237 confirm: "TIV / installed capex:     $112.0M" and "physical replaceable base: $87.8M".

- Tracker structure: Curve tracker 0.08 + racking 0.06 = 0.14. Ledger mounting hardware Solar_Map!K3 = 109.99; 109.99/877.80 = 0.12530. With mounting labour K12 = 43.27: 153.26/877.80 = 0.17460 (dashboard row).
- Racking structure: See tracker row. Hazard's split of the one ledger row uses Solar_Raw_NREL!E33:E36 (tracker) and E28,E30:E32,E38 (racking).
- Module attachment: Ledger Solar_Map!K2 = 291.215; 291.215/877.796 = 0.33176. Curve 0.40.
- Foundation uplift: Ledger Solar_Map!K4 = 31.124; 31.124/877.796 = 0.03546. Curve 0.08.
- Exposed SCADA: Ledger Solar_Map!K10 = 1.31; 1.31/877.796 = 0.00149. Curve 0.02.

**Stated reason.** The cell says they are placeholders. It does not say they are meant to differ from the ledger.

- "Default value-link shares are illustrative and should be replaced by asset-specific valuation data:" — `docs/cells/strong_wind_solar/current/strong_wind_solar_curve_derivation_dossier__model_v1_0__docs_r1.md:240`
- "Default value shares | `exposure_or_value` | `T4_placeholder_or_expert_judgment` | Illustrative default; replace with asset-specific valuation." — same file, line 341
- "Value shares do not reconcile to the current row-level ledger." — `docs/cells/strong_wind_solar/proposed/LEGACY_NUMERICAL_AUDIT_strong_wind_solar__model_v2_0__docs_r1.md:63` (f8b5ec3, 2026-07-12, DP)
- "the shares (40, 8, 6, 8, 2 % of physical value) are not the …" — `docs/cells/strong_wind_solar/SOURCES_TO_CURVES.md:139`, branch dashboard-team-view only (384912b, 2026-11-27, JL)
- Hazard: "This consumer replaces its illustrative default shares with explicit reference dollars." — `drivers/conus_grid/src/conus_grid/convective_wind/reference.py:3-4`
- Hazard, Hazard docs/plans/_cross_cutting/conus_grid/decisions.md:220-241, DD-G31, dated 2026-09-30, status "selected by owner": "Convective Wind Solar uses source tracker/racking hardware costs and one proportional split of the …"
- Hazard design note: "The earlier suggested 8:6 split of the entire mounting parent was superseded by the raw hardware lookup, not adopted." — `docs/plans/_cross_cutting/canonical_asset_profile/06_settled_reference_design.md` §8

**Traced origin.** Cell first appears in commit abd3f3e (2026-06-25, DP), four days after the ledger was first committed (6388e89, 2026-06-21). The shares are round numbers and were never ledger rows. The earlier v0.1 workbook (sheet Value_Link_Placeholder) has no numbers, only status "placeholder". Re-versioned docs r2 to r3 in 282ab48 (2026-07-10, DP); shares not touched.

**What Hazard does.** Three routes on main. (1) Issued Version 1 grid: the curve file's share, read at perils/convective_wind/src/convective_wind/solar_damage.py:65. (2) Delivery-2 reference v1.2 grid: replaced with ledger dollars at drivers/conus_grid/src/conus_grid/convective_wind/reference.py:117 (tracker and racking split at lines 81-103). (3) Deep per-asset solar: still the curve file's share, drivers/deep/src/deep/convective_wind/product.py:321, and line 343-344 checks the five shares add to 0.64. So the Deep per-asset solar result on main still depends on 0.40 / 0.08 / 0.06 / 0.08 / 0.02.

**Why OUTDATED.** Placeholders by the cell's own words, never moved to the ledger although the cell already used the ledger's totals; an audit and a dated owner decision replace them; no decision keeps them.

### Finding 3. Hurricane × wind farm: tower 0.16 vs 0.170 (DECIDED)

**Where.** `docs/cells/tropical_cyclone_wind_wind/current/tropical_cyclone_wind_wind__model_v1_2__docs_r2__curve_artifact.json`, field `failure_units[0].proxy_value_binding.covered_value_share_of_project_tiv` = 0.16, with `project_tiv_usd_at_activation` 140000000. Verified.

**Basis.** No. Curve: 16% of a flat $140M. Ledger: 276/1623 of $162.3M. Curve dollars: 0.16 × $140M = $22.4M. Ledger dollars: 276 USD/kW × 100,000 kW = $27.6M. On the ledger base: 22.4/162.3 = 0.138 vs 0.170. The gap stays after conversion.

**Decision 1 (keeps 0.16).** Hazard `docs/plans/hurricane/decisions.md:382-395`, JD-TC-16, "**Date:** 2026-08-14 · **Status:** decided; implemented as Damage model v1.2": "apply the farm-mean damage ratio only to tower value: 16% / $22.4M of the …" Damage side: "Apply the conditional damage ratio to 0.16 of project TIV. Explicitly withhold the other 0.84." (`current/DECISION_LOG_tropical_cyclone_wind_wind__model_v1_2__docs_r2.md:10`, TCWW12-D02). The cell README grade is `screening_owner_approved_target_mismatch_tower_only_proxy`.

**Decision 2 (replaces it with 0.170).** Hazard docs/plans/_cross_cutting/conus_grid/decisions.md:220-241, DD-G31, dated 2026-09-30, status "selected by owner": "Reconcile/version an explicit successor value binding for the $27.6M tower budget and $162.3M full TIV; preserve the remaining unmodeled value and complete cap/pair checks." Damage wrote that successor as model v1.3 / docs r1 in `proposed/` (71f633d, 2026-09-30, DP): "Tower share | 16% | 276/1623 = 17.005545%" and "The current v1.2 package and registry remain intact until the successor's consumer and release gates close." (`proposed/README_tropical_cyclone_wind_wind__model_v1_3__docs_r1.md`).

**Who.** The decision texts say "owner". The files' author line reads "owner-directed ([DP]) · agent-drafted".

**What Hazard does.** Two routes. Issued grid: requires exactly 0.16 and $22.4M. Delivery-2 reference (scientific version 2.1): tower/TIV = 27.6/162.3 = 0.17006, which is Damage model v1.3 (in proposed/, not current/). Issued: drivers/conus_grid/src/conus_grid/hurricane/wind_farm.py:78-83. Reference: drivers/conus_grid/src/conus_grid/hurricane/reference_values.py:69-70, 85-92. Delivery manifest docs/data_governance/delivery_manifest/current.delivery.yml:191 "screening_tower_only_17_00554529pct_modeled..."

**So.** The difference is intended and written down. The only open item is promotion: `current/` still holds v1.2 (0.16) while Hazard's Delivery-2 manifest already uses the v1.3 value.

### Finding 4. Flood × battery: enclosure 0.657 vs 0.765 (DECIDED)

**Where.** `docs/cells/flood_bess/current/value_binding.json`: units.battery_enclosures: count 80 × same_unit_value_usd 901380.0424628449. Verified.

**Basis.** Same ($109.8M). 80 × 901,380.04 = $72,110,403 = 0.6567. Dashboard row adds the unmodeled racks and fire suppression $11,889,597: $84,000,000 = 0.7650. Per enclosure: $1.05M × 121.3/141.3 = $901,380.04 (derivation.md:19).

**Decision.** `docs/extra/discussion/bess_damage/04_grouped_repair_and_value.md`: "Above it, assume the whole battery, management and cooling group requires replacement: about **$901,380 per affected enclosure**, not $1.05M." (:122-123); "Keep the container/racks/fire-suppression composite outside this first response until its own treatment is resolved. It is **unmodeled, not immune**." (:125-126); "**Ruling — owner, 2026-10-18:** “Use the conservative candidate for local testing (Recommended)”." (:172). The binding file records `"owner_ruling_date": "2026-10-18"`. The file's author line reads "owner-directed ([DP]) · agent-researched".

**What Hazard does.** Hazard multiplies the unit dollars from the same binding (901,380.04 each), so 0.657 of the plant. (`perils/flood/src/flood/bess_annual.py:62 and :80; perils/flood/src/flood/bess_candidate.py:91`).

### Cells with no real difference

- **wildfire × solar, flood × solar, hurricane × solar, hail × solar**: every stated share equals a ledger row divided by 877.796 USD/kWdc. Where the dashboard row is bigger (mounting 0.175 vs 0.125; collection 0.124 vs 0.079), the dashboard row also holds the labour line that the cell puts under replacement support. Same ledger, different grouping.
- **hail × solar**: curve 0.3318 = dashboard. Hazard uses 0.4535 (modules + all general fieldwork), an owner choice under DD-G30 (2026-09-29) that the curve file lists as its second profile.
- **hurricane × battery, wildfire × battery**: enclosure 0.765 and PCS 0.095 equal the dashboard.
- **flood × wind farm, wildfire × wind farm, flood × substation**: the curve files state no per-part share.
- The attached PDF (13 November 2026) shows the same ledger rows at 120 MWdc and 100 MW (for example nacelle 20.9%, tower 17.0%, foundations 7.4%, power electronics 8.4%, PV modules 33.2%). It agrees with the dashboard column here.

## Dates side by side

| Item | First written | Last changed | Commit |
|---|---|---|---|
| Ledger workbook (two copies, same bytes as today) | 2026-06-21 | never | 6388e89; moved to `docs/method/value_basis/` in 070d7b3 (2026-07-06) |
| Wind farm convective shares (dossier, workbook) | 2026-06-21 | never | 6388e89 |
| Wind farm convective JSON curve file | 2026-06-25 (docs r3) | re-versioned docs r4 2026-07-10, shares untouched | abd3f3e, 282ab48 |
| Solar convective shares | 2026-06-25 (docs r2) | re-versioned docs r3 2026-07-10, shares untouched | abd3f3e, 282ab48 |
| Hurricane wind tower 0.16 (model v1.2) | 2026-08-14 | — | 9009770 |
| Hurricane wind tower 0.170 (model v1.3, proposed) | 2026-09-30 | — | 71f633d |
| Hazard decision DD-G31 | 2026-09-30 | — | Hazard decisions.md:220 |
| Battery flood binding | 2026-10-18 | — | b3636b4 |
| Dashboard reads the ledger for solar and wind | 2026-11-04 | 2026-11-05 | d121d6b, bfed108 (JL) |

All commits above before November are by DP. Both convective wind curve files were re-versioned after the ledger existed, and nobody touched their shares then.

## Open questions

1. **DP**: where did the wind farm nacelle 0.345, foundation 0.062 and power electronics 0.037 come from? The first workbook names a source only for the blade row.
2. **DP / SJ**: should the two convective wind curve files now carry the DD-G31 ledger values, or stay as they are until the proposed v2 cells replace them? No written decision says either.
3. **DP / JL**: for the wind nacelle, which scope is right for the dashboard row: the whole nacelle subsystem (340 USD/kW, 0.209) or only the parts the curve names, as Hazard does (264 USD/kW, 0.163)?
4. **DP**: Hazard's Deep solar route (`drivers/deep/src/deep/convective_wind/product.py:321-344`) still uses the curve file's 0.64 of illustrative shares. Is that intended, or was DD-G31 meant to reach Deep too?
5. **DP / SJ**: when does hurricane × wind farm model v1.3 move from `proposed/` to `current/`? Hazard's Delivery-2 manifest already uses 17.005545%.
6. **JL**: the built dashboard data shows hurricane × solar PV modules at 0.6635 and mounting at 0.2506. That is twice the true share, because the fixed-tilt and tracker units (alternatives) are added together (`parts.py:590`). Display issue only; I did not change anything.
7. **DP**: flood × substation curve file value is $27,353,236.37 but Hazard's reference budget rows sum to $27,650,054.37. Not a per-part share, so outside this check; I did not look into why.
8. Not done in this pass: Hazard code for hurricane × battery, wildfire × battery, flood × substation, flood × wind farm and wildfire × wind farm was not traced; the 2020 and 2021 NREL reviews were not checked; the live dashboard was not opened (I read its built data files).

## Verified vs inferred

**Verified by me** (file read or command run at Damage main 646836a, dashboard-team-view 3308cc4, Hazard main 57f8d69):

- Every curve file share, field name, model version and docs revision in the tables.
- Ledger values: sheets Inputs, Summary, Solar_Map, Wind_Map (cells cited above); its sha256 and that its bytes never changed (same git blob a89a5aa in 6388e89, 070d7b3 and both branch heads).
- Dashboard shares: read from `dashboard/data/assets/solar.json`, `wind.json`, `bess.json` on dashboard-team-view; the code path `parts.py:87-110` and `:506-513`, `occurrence.py:102-118`.
- Main and dashboard-team-view have identical ledger, parts.py, curve files and battery binding (empty git diff).
- Hazard code lines quoted for convective wind, hurricane, hail, flood solar and flood battery; that Hazard's pinned workbook hash (`reference.py:22`) equals the Damage ledger's sha256.
- All quotes, with their paths and line numbers; all commit hashes and dates (git log, git log -S, git log --follow).
- Hazard's reference shares: recomputed by me from the ledger and matched to the dollars written in Hazard's docs ($28.2M, $27.6M, $26.4M, $12M, $13.7M; $8,022,949.24 and $10,368,694.60). I did not run Hazard's code.
- NREL figures for the 2019, 2022 and 2024 reviews: read from web copies of the NREL documents today.

**Inferred** (my reading, not a file statement):

- The class OUTDATED for the eight convective wind parts.
- That the commit author accounts are DP and JL.
- That "owner" in the decision texts is DP (the files say "owner-directed ([DP])").
- The two number coincidences for 0.062 and 0.037.
- Wildfire × solar: that Hazard's per-unit dollars come from the curve file's value profile (I read the use, not the loader).
- Which Hazard route is live on the Hazard dashboard. Hazard's AGENTS.md says "Dashboard adoption remains deferred"; I did not check the live service.

## Sources

- [2019 Cost of Wind Energy Review (NREL)](https://www.nrel.gov/docs/fy21osti/78471.pdf), Table 4
- [2022 Cost of Wind Energy Review (NREL)](https://docs.nrel.gov/docs/fy24osti/88335.pdf)
- [Cost of Wind Energy Review: 2024 Edition (NREL)](https://www.osti.gov/servlets/purl/2479271/) (the ledger cites https://www.nrel.gov/docs/fy25osti/91775.pdf)
- aamani-ai/Damage_Modeling, branches main and dashboard-team-view; aamani-ai/hazard_modeling, branch main
- Attached PDF `solar_wind_valuation_and_replacement_support_1.pdf` (13 November 2026)
