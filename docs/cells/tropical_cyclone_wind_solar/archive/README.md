# Archived canonical releases — tropical-cyclone wind × solar

Exact repository bytes of earlier canonical releases, kept for audit, rollback and for consumers that have not
yet moved to the current release. Archived releases are not current pointers and are never selected by
globbing. Paths written inside an archived file still read `current/`; that is how the file was published and
the bytes are not edited.

| Folder | Release | Curve artifact SHA-256 | Superseded by |
|---|---|---|---|
| [`model_v2_1__docs_r2/`](model_v2_1__docs_r2/README.md) | model v2.1 / docs r2 (2026-08-30) | `2fbc34fbf8f91df408fe1b3c8d01d260d013119cbcba594b6a9a60044cd2113e` | model v2.2 / docs r1 (2026-12-16): demand above x = 2 is counted and held at DR(2) |
| [`model_v2_1__docs_r1/`](model_v2_1__docs_r1/README.md) | model v2.1 / docs r1 (2026-08-30) | see the folder | model v2.1 / docs r2: result-status label only |

**Model v2.1/docs r2 is still in use.** Hazard's national grid and Deep hurricane × solar runs keep this pin
until they adopt model v2.2. Three other files in this repository pin the same bytes by SHA: the
`tropical_cyclone_wind_bess` current artifact (its `derivation_rationale.source_artifact_path` still reads
the old `current/` path, because editing it would change that cell's own pinned bytes) and the hurricane and
convective-wind substation screening bindings. The file moved here unchanged, so every SHA still matches.
