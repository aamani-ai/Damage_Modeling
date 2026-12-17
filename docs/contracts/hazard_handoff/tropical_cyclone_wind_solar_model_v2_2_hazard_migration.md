# Hazard migration — tropical-cyclone wind × Solar model v2.2/docs r1

Model v2.2 changes one rule of model v2.1: demand above the approved range, x > 2. Nothing at or below x = 2
changes. The reasoning is decision 8 in the
[decision log](../../cells/tropical_cyclone_wind_solar/current/DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md);
the release note is in the
[release decision](../../cells/tropical_cyclone_wind_solar/current/RELEASE_DECISION_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md).

## Exact consumer pin

```yaml
cell_id: tropical_cyclone_wind_solar
semantic_damage_model_version: model v2.2
documentation_revision: docs r1
artifact_schema_version: damage_curve_record_bundle.v3
damage_code_id: TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_2
sha256: 7d0b99f4d076300be7eecb6878931b22819b12907fe0bc8e5f32f5670044afa5
```

## Which Hazard runs are affected

Both hurricane × solar runs: the national grid and Deep (per-site). Deep uses the fixed-tilt curve at all
solar sites, trackers included, and its M3 page keeps out-of-range values withheld; that rule changes when
Deep adopts model v2.2.

**Until a run adopts model v2.2 it keeps current behaviour** on the model v2.1/docs r2 pin (archived
unchanged, SHA `2fbc34fbf8f91df408fe1b3c8d01d260d013119cbcba594b6a9a60044cd2113e`). One run uses one rule.

## Required consumer behaviour on model v2.2

| Demand x | Fixed-tilt array units | Site-facility units |
|---|---|---|
| 0 ≤ x ≤ 2 | DR(x), as in model v2.1 | DR(x), as in model v2.1 |
| x > 2 | DR(2), flagged; event kept with its real x and frequency | DR(2), flagged; event kept with its real x and frequency |
| x < 0 | rejected | rejected |

1. x is a pressure ratio. From two 3-second gusts it is (event gust ÷ design gust)²; the edge x = 2 is a gust
   of 1.41 × the design gust.
2. Do not remove events above x = 2 from the event frequency. Charge each one DR(2) in each resistance
   scenario (fixed-tilt plant, both axes held: lower-resistance 0.94, central 0.80, upper-resistance 0.58).
3. Carry `ABOVE_APPROVED_RANGE_HELD_AT_DR2` ("above approved range, held at DR(2)") on each such event.
4. Label EAL, PML and TVaR that include such events "lower bound under the approved curve"
   (`LOWER_BOUND_UNDER_APPROVED_CURVE`).
5. Do not extrapolate the formula above 2, and do not treat a held value as zero or as missing.
6. Tracker curves still withhold above 2. If a run starts evaluating them, tell Damage: that reopens the rule.
7. Replay the model v2.2 known-answer tests, including the six held-value tests and the gust-ratio tests at
   0.8 and 1.2, through the production loss path.

## Helpful, not required

- The hold-at-DR(2) result for all three scenarios (SJ's 14 Dec 2026 note covers central only).
- Per cell, the share of loss from events above x = 2.
- A ceiling beside the floor: the same loss with total loss assumed above x = 2.

## Known leftover

The hurricane × battery storage artifact (`tropical_cyclone_wind_bess`), and its proposal copy, receipts and inventory, still name the old `current/` path for hurricane × solar v2.1/docs r2. The path resolves by SHA (`2fbc34fb…`) to the archived file in `archive/model_v2_1__docs_r2/`. Fix the string in the next battery docs revision; no bytes of that artifact are changed here.

## Rollback

Return to the archived model v2.1/docs r2 pin, which withholds above 2. Never restore a withheld value as zero.
