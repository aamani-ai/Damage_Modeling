# hail_solar

Current cell: **hail x solar**, semantic damage-model `model v1.1`, human documentation revision `docs r10`.
The default 3.2 mm glass-on-backsheet curve is the smooth logistic refit (`D50 = 51.5653 mm`, `k = 0.303422/mm`); the fragile and hardened parameters remain as published. The older model v1.0/docs r7 artifact remains available for consumers that still pin it.

## Start here

- [Sources to curves](SOURCES_TO_CURVES.md): which source gives which number on which curve, in plain words; the dashboard links to it above the Sources list.
- [`basics/README.md`](basics/README.md) — first-reader hail/MESH terminology, physical picture, logistic
  intuition, and a complete stow/exposure/value example.
- [`basics/HOW_THE_MODEL_IS_BUILT.md`](basics/HOW_THE_MODEL_IS_BUILT.md) — the seven-stage reasoning chain
  from evidence through failure-unit grain, axis, curve form, adjustments, emit, and SHIP.
- [`basics/MODEL_REFERENCE.md`](basics/MODEL_REFERENCE.md) — exact archetype parameters, known-answer values,
  fields, value profiles, capability limits, sources, and validation checks.

## Runtime artifact

- Damage code: `HAIL_SOLAR_PV_MODULE_V1`
- Hazard axis: MESH-equivalent hail diameter, `mm`
- Failure-unit grain: `PV_MODULE_GLASS_CELL`
- Curve form: logistic module-archetype curves
- Canonical JSON:
  [`hail_solar__model_v1_1__docs_r10__curve_artifact.json`](current/hail_solar__model_v1_1__docs_r10__curve_artifact.json)
  (24 Nov 2026: the standard 3.2 mm curve refit as a smooth logistic, D50 51.5653 mm, k 0.303422; see the
  [changelog](CHANGELOG.json))
- Known-answer tests:
  [`known_answer_tests_hail_solar__model_v1_1__docs_r10.json`](current/known_answer_tests_hail_solar__model_v1_1__docs_r10.json)
- Canonical runtime pin: `hail_solar@model_v1_1__docs_r10`. The previous pin `hail_solar@model_v1_0__docs_r7`
  ([artifact](current/hail_solar__model_v1_0__docs_r7__curve_artifact.json)) stays published and active for Hazard
  Deep Versions 1–1.5 and the CONUS grid until their own versioned rerun

- Pollable cell changelog:
  [`CHANGELOG.json`](CHANGELOG.json)

**For the next docs revision:** The immutable r10 artifact's parameter tier table still describes the default as a two-anchor IEC/PVEL 2023 fit, while its derivation rationale describes the multi-year maximum-likelihood refit. The rationale also says it replaces "docs r9"; that was an unpublished Hazard-side candidate, not a published revision of this cell. These artifact strings must be corrected only in a newly published revision with new pins.

## Current package docs

- Cell README:
  [`README_hail_solar_v1_3.md`](current/README_hail_solar_v1_3.md)
- Derivation dossier:
  [`hail_solar_curve_derivation_dossier_v1_3.md`](current/hail_solar_curve_derivation_dossier_v1_3.md)
- Metadata spec:
  [`damage_code_metadata_spec_hail_solar_v1_3.md`](current/damage_code_metadata_spec_hail_solar_v1_3.md)
- Workbook/audit view:
  [`damage_curve_records_v1_3_hail_solar_derivation_audit.xlsx`](current/damage_curve_records_v1_3_hail_solar_derivation_audit.xlsx)
- Evidence update memo:
  [`hail_solar_evidence_update_memo__model_v1_0__docs_r4.md`](../../evidence/ingestion/hail_solar_evidence_update_memo__model_v1_0__docs_r4.md)
- Wind-driven hail evidence memo:
  [`hail_solar_wind_driven_hail_evidence_update_memo__model_v1_0__docs_r6.md`](../../evidence/ingestion/hail_solar_wind_driven_hail_evidence_update_memo__model_v1_0__docs_r6.md)

## Companion notebooks

- [`00_curve_curation_walkthrough.ipynb`](../../../notebooks/hail/solar/00_curve_curation_walkthrough.ipynb)
- [`01_runtime_curve_walkthrough.ipynb`](../../../notebooks/hail/solar/01_runtime_curve_walkthrough.ipynb)

## Capability

The repository-current artifact supports deterministic failure-unit DR and scenario loss with an explicitly
selected value profile/exposure basis. It does not carry curve-intrinsic vulnerability spread. A downstream
consumer may still compute EAL/PML/VaR/TVaR from a validated frequency-driven annual loss distribution and
must label the result as conditional on deterministic vulnerability.
