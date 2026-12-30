# docs/cells/

Shallow entrypoints for the current hazard x asset damage-curve cells.

Current versions below follow the [artifact index](../contracts/machine_readable_artifact_index.json) (18 cells, checked
2026-12-31). [`CATALOGUE.md`](CATALOGUE.md) is generated from it and shows every curve.

These pages are the current cell entrypoints. Current packages, archives, previews, and runtime JSON artifacts
live under each cell folder.

| Cell | Model / human docs / runtime docs | Damage code | Entry point |
|---|---|---|---|
| `flood_substation` | model v1.0 / human docs r2; runtime pin docs r1; depth-only screening | `FLOOD_SUBSTATION_DEPTH_SCREENING_V1` | [`flood_substation/`](flood_substation/README.md) |
| `hail_solar` | model v1.1 / docs r10 | `HAIL_SOLAR_PV_MODULE_V1` | [`hail_solar/`](hail_solar/README.md) |
| `flood_solar` | model v1.0 / human docs r5; runtime pin docs r4 | `FLOOD_SOLAR_ELECTRICAL_INUNDATION_V1` | [`flood_solar/`](flood_solar/README.md) |
| `wind_tornado_wind` | model v1.0 / human docs r5; runtime pin docs r4 | `WIND_TORNADO_WIND_V1` | [`wind_tornado_wind/`](wind_tornado_wind/README.md) |
| `strong_wind_solar` | model v1.0 / human docs r4; runtime pin docs r3 | `STRONG_WIND_SOLAR_V1` | [`strong_wind_solar/`](strong_wind_solar/README.md) |
| `wildfire_solar` | model v1.0 / human docs r4; runtime pin docs r3; screening engineering proxy | `WILDFIRE_SOLAR_FSIM_SCREENING_V1` | [`wildfire_solar/`](wildfire_solar/README.md) |
| `flood_wind` | model v1.0 / docs r1; partial screening | `FLOOD_WIND_FEMA_HAZUS_SUBSTATION_SCREENING_V1` | [`flood_wind/`](flood_wind/README.md) |
| `wildfire_wind` | model v1.0 / docs r1; Tier-4 partial screening | `WILDFIRE_WIND_PARTIAL_ELECTRICAL_SCREENING_V1` | [`wildfire_wind/`](wildfire_wind/README.md) |
| `tropical_cyclone_wind_wind` | model v1.2 / docs r2; owner-approved tower-only screening | `TROPICAL_CYCLONE_WIND_WIND_JAIMES_TOWER_SCREENING_V1_2` | [`tropical_cyclone_wind_wind/`](tropical_cyclone_wind_wind/README.md) |
| `tropical_cyclone_wind_solar` | model v2.2 / docs r1; coverage-complete screening | `TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_2` | [`tropical_cyclone_wind_solar/`](tropical_cyclone_wind_solar/README.md) |
| `flood_real_estate` | model v1.1 / docs r1; warehouse, office and house | `FLOOD_REAL_ESTATE_THREE_PROFILES_HAZUS_SCREENING_V1_1` | [`flood_real_estate/`](flood_real_estate/README.md) |
| `tropical_cyclone_wind_real_estate` | model v1.0 / docs r1; warehouse, office and house | `TC_WIND_REAL_ESTATE_HAZUS_SCREENING_V1` | [`tropical_cyclone_wind_real_estate/`](tropical_cyclone_wind_real_estate/README.md) |
| `convective_wind_real_estate` | model v1.0 / docs r2; warehouse, office and house | `CONVECTIVE_WIND_REAL_ESTATE_EF_SCREENING_V1` | [`convective_wind_real_estate/`](convective_wind_real_estate/README.md) |
| `hail_real_estate` | model v1.0 / docs r1; warehouse, office and house | `HAIL_REAL_ESTATE_MATERIAL_SCREENING_V1` | [`hail_real_estate/`](hail_real_estate/README.md) |
| `wildfire_real_estate` | model v1.0 / docs r1; warehouse, office and house | `WILDFIRE_REAL_ESTATE_WRC_FSIM_SCREENING_V1` | [`wildfire_real_estate/`](wildfire_real_estate/README.md) |
| `flood_bess` | model v1.0 / docs r1; partial-property screening | `BESS_FLOOD_INUNDATION_SCREENING_V1` | [`flood_bess/`](flood_bess/README.md) |
| `tropical_cyclone_wind_bess` | model v1.0 / docs r1; partial-property screening | `BESS_TC_WIND_SCREENING_V1` | [`tropical_cyclone_wind_bess/`](tropical_cyclone_wind_bess/README.md) |
| `wildfire_bess` | model v1.0 / docs r1; partial-property screening | `BESS_WILDFIRE_SCREENING_V1` | [`wildfire_bess/`](wildfire_bess/README.md) |

Active research proposal: `wind_tornado_wind` has a noncanonical
[`model v2.0 / docs r1` pathway-aware package](wind_tornado_wind/proposed/README_wind_tornado_wind__model_v2_0__docs_r1.md).
It does not change the current runtime pin, is absent from the artifact index, and excludes
hurricane/tropical-cyclone wind. Model v1.0/docs r4 remains the runtime pin; human docs r5 only add basics.

`strong_wind_solar` also has a noncanonical
[`model v2.0 / docs r1` convective-wind package](strong_wind_solar/proposed/README_strong_wind_solar__model_v2_0__docs_r1.md).
It separates fixed tilt from exact-system-qualified trackers, excludes hurricane/tornado/synoptic wind, and
leaves model v1.0/docs r3 as the canonical runtime pin; human docs r4 only add basics.

`tropical_cyclone_wind_wind` is current at
[`model v1.2 / docs r2`](tropical_cyclone_wind_wind/current/README.md), an owner-approved tower-only screening release.
It preserves the three source-native Jaimes selectors and one exact 3.3-MW-source → canonical-5-MW screening route with
no capacity scaling. The curve binds to tower value only, 16% of project TIV; the other 84% stays withheld. Models v1.1
and v1.0 are kept as exact archives.

`flood_wind` now has a canonical
[`model v1.0 / docs r1` partial-screening release](flood_wind/current/README.md). It preserves the exact legacy FEMA
Hazus-MH 2.1 whole-substation depth-damage table for one mutually exclusive source-native GSU/substation
assembly atom. All component and wind-specific units remain withheld; current Hazus 7.0 disables electric-
power loss results. Same-unit scenario loss requires explicit substation value and exposure. The model-v0.1
zero-curve scaffold remains the component-level evidence audit.

`tropical_cyclone_wind_solar` is current at [model v2.2 / docs r1](tropical_cyclone_wind_solar/current/README.md) (2026-12-16): model v2.1 with demand above x = 2 counted and held at DR(2), flagged, on the fixed-tilt and site-facility axes. The paragraph below is the earlier proposal history.

`tropical_cyclone_wind_solar` now leads with a noncanonical
[`model v2.1 / docs r1` coverage-complete screening candidate](tropical_cyclone_wind_solar/proposed/README_tropical_cyclone_wind_solar__model_v2_1__docs_r1.md). It preserves v2.0's Perry and four array records, adds five Tier-4 site-facility records, and reconciles a named 100%-physical-value profile into plant DR, loss per kWdc, and optional scenario dollars. The qualified fixed/tracker/site axes and attained-state controls remain; annual/tail metrics remain consumer-owned. Models v0.1, v1.0, and v2.0 remain preserved alternatives. The v2.1 candidate has no
artifact-index entry, `current/` package, changelog event, package release, or consumer cutover.

`hail_wind` is a new, noncanonical
[`model v0.1 / docs r2` research scaffold](hail_wind/README.md). It keeps source hail descriptors separate
from a future turbine-local contact-demand bridge, treats the blade assembly as the primary candidate without
pooling nacelle/BOP subjects, and rejects the mislabeled legacy real-estate curve. Independent deep curation
added seven sources and nine claims but found no source-native disposition/economic atom; the package
publishes zero runtime records and withholds every numeric output with `NO_RUNTIME_CURVE`.

`wildfire_wind` now has a canonical
[`model v1.0 / docs r1` Tier-4 partial-screening release](wildfire_wind/current/README.md). It publishes exact
FSim-class tables for `WT_PAD_ELECTRICAL` and `WT_GSU_PROTECTION_CONTROL_DC` only. Every other unit remains
withheld, source/assumption acknowledgement is mandatory, and whole-farm or annual defaults are prohibited.
The model-v0.1 zero-curve scaffold remains the strict evidence-earned alternative and audit history.

The five real estate cells were released for screening on 2026-10-25 and 26 and merged into `main` on 2026-12-21
(PR #12). They price the Hazard reference profiles r1: a one-storey house, a one-storey warehouse and a three-storey
office. Each cell's `current/` folder holds the release; its `proposed/` folder keeps the research packages it came from.
[`flood_real_estate`](flood_real_estate/README.md) also keeps model v1.0 (warehouse only) in its archive, because the
published warehouse grid still pins it. The history of the first intake is in
[intake and next work](../extra/discussion/real_estate_conus/03_junga_research_intake_and_next_work.md).

The three battery cells (`flood_bess`, `tropical_cyclone_wind_bess`, `wildfire_bess`) cover the battery enclosure and the
separate power conversion equipment only. The rest of the plant has no curve.

## Portable-package boundary

Only `hail_solar`, `flood_solar`, `wind_tornado_wind` and `strong_wind_solar` were in the preserved portable package v2.5.
Every other cell in the table above is repository-current and canonical but not in that package. Their proposal/scaffold packages remain as research and rejection audits.

Authoritative package registry:
[`VERSION_REGISTRY.md`](VERSION_REGISTRY.md).

Runtime artifact index:
[`MACHINE_READABLE_ARTIFACTS.md`](../contracts/MACHINE_READABLE_ARTIFACTS.md).

## Cell basics layer

Each hazard × asset cell owns a three-page reader layer under:

```text
docs/cells/<cell_id>/basics/
├── README.md                  understand the physical idea and terminology
├── HOW_THE_MODEL_IS_BUILT.md  follow evidence through SHIP
└── MODEL_REFERENCE.md         look up exact curves, fields, tests, and sources
```

This avoids a duplicate parallel basics hierarchy and keeps cell-specific terminology, physical/spatial
references, ASCII diagrams, worked examples, exact tables, and caveats with the cell that owns them.

| Cell | Basics status |
|---|---|
| `flood_solar` | [Complete](flood_solar/basics/README.md) — first reference implementation |
| `hail_solar` | [Complete](hail_solar/basics/README.md) |
| `wind_tornado_wind` | [Complete](wind_tornado_wind/basics/README.md) |
| `strong_wind_solar` | [Complete](strong_wind_solar/basics/README.md) |
| `wildfire_solar` | [Complete](wildfire_solar/basics/README.md) |
| `tropical_cyclone_wind_wind` | [Complete for current model v1.2](tropical_cyclone_wind_wind/basics/README.md) — canonical-Wind-Farm tower-only screening; 16% covered value |
| `flood_wind` | [Complete for current model v1.0](flood_wind/basics/README.md) — legacy source-native whole-substation partial-screening release |
| `tropical_cyclone_wind_solar` | [Complete, written for model v2.1](tropical_cyclone_wind_solar/basics/README.md) — ten records plus complete named-value plant physical-damage assembly; the page's opening note says what model v2.2 changes |
| `hail_wind` | [Complete for model v0.1/docs r2](hail_wind/basics/README.md) — independently deep-curated, fail-closed turbine/blade and BOP research scaffold |
| `wildfire_wind` | [Complete for current model v1.0/docs r1](wildfire_wind/basics/README.md) — two-unit Tier-4 electrical partial-screening release; v0.1 strict alternative preserved |
| `flood_substation` | [Complete](flood_substation/basics/README.md) |
| `flood_bess` | [Complete](flood_bess/basics/README.md) |
| `tropical_cyclone_wind_bess` | [Complete, written for the local candidate that became model v1.0](tropical_cyclone_wind_bess/basics/README.md) |
| `wildfire_bess`, the five real estate cells | No basics set. Start with `SOURCES_TO_CURVES.md` in the cell folder |

Reusable authoring templates:

- [`README`](../method/templates/TEMPLATE_cell_basics_README.md)
- [`HOW_THE_MODEL_IS_BUILT`](../method/templates/TEMPLATE_cell_basics_HOW_THE_MODEL_IS_BUILT.md)
- [`MODEL_REFERENCE`](../method/templates/TEMPLATE_cell_basics_MODEL_REFERENCE.md)

The basics set is the source manuscript for later reader-facing publication. A Google Drive document, DOCX,
presentation, or review note should be generated or curated as a subset; it is not a fourth technical source
of truth.
