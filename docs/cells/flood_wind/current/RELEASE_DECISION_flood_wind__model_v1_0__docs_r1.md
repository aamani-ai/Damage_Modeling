# Release decision — flood_wind model v1.0 / docs r1

```yaml
decision_date: 2026-08-08
decision: promote_as_canonical_partial_screening_model
runtime_schema: damage_curve_record_bundle.v3
portable_package: unchanged_at_library_v2.5
```

The owner accepted a useful, transparently limited version-one result without waiting for field/claims
calibration or complete wind-farm coverage. The released response is the exact legacy FEMA Hazus-MH 2.1
whole-substation table, quarantined to one facility-level GSU/substation atom and conditioned on source-class,
freshwater, protection/depth-basis, axis-range, and exact artifact-pin checks.

This decision does not claim that current Hazus enables electric-power loss functions, that NEMA supplies the
curve, or that one assembly ordinate can be decomposed into component curves. The unresolved current NEMA
guide review and independent applicability/calibration work remain model-improvement items. They are accepted
limitations for screening use, not hidden evidence.

Promotion is safe at this scope because unsupported units and conditioners fail closed, the denominator is
explicit, the whole assembly is mutually exclusive with future components, KATs exercise interpolation and
withholding, and the common Hazard loader validates bundle-v3 before use.

## Decision added 2026-12-16: no reference station value for wind farm substations (FSS-10)

*Decided by JL (damage-curve owner), answering FSS-10 in Hazard's 2 Dec 2026 review ("May Flood × Wind farm use
the reference station value until site values exist?"). Documentation only: model v1.0/docs r1, its artifact
and its SHA are unchanged.*

| Point | Decision |
|---|---|
| Reference station value ($27.35M; one 345/138 kV transmission substation; MISO MTEP24) | **Not used** for wind farm substations. It prices a different kind of station. |
| Wind farm substation flood loss | **Stays withheld** until a site substation value exists. Withheld means unknown, not zero. |
| Showing the reference value anyway | Allowed only as a **clearly labelled sensitivity**, outside any reported loss or total. |
| Yearly metrics for this cell | Still withheld; flood × substation's yearly rules are not applied to this cell. |

What reopens it: Hazard's wind-farm profile carries a substation value per site, or a governed reference value
for wind farm collector/GSU substations is built.
