# Validation report — tropical-cyclone wind × solar model v2.2 / docs r1

## Result

```text
PASS_AS_CANONICAL_SCREENING_RELEASE_WITH_INTERIM_ABOVE_RANGE_RULE
release_checks=587
parity_comparisons_at_or_below_2=180
held_demand_values_checked=7
curve_records=10
runtime_kats=13   (5 carried over, 2 gust-ratio, 6 held-value)
rejection_kats=8
sources=71
claims=93
parameters=93
value_rows=18
old_vs_new_rows=16
full_plant_curve_table_rows=246
```

Run on Linux, Python 3.13, 16 Dec 2026, with
`scripts/reference_helpers/validate_tropical_cyclone_wind_solar_v2_2_release.py`.

## What changed, and what was checked not to change

| Gate | Result |
|---|---|
| archived model v2.1/docs r2 artifact bytes unchanged | PASS — `2fbc34fbf8f9…` |
| artifact diff against model v2.1/docs r2 | PASS — only the listed paths differ: identity, file paths, the range-rule text and flags, the capability's conditions, labels and promotion gate |
| curve records, failure units, value linkage, emit contract, tier summary | PASS — identical |
| approved range of every axis | PASS — still 0 to 2 |
| source register, value crosswalk, plant curve table | PASS — identical apart from the release name |
| claim register | PASS — 92 rows unchanged, one row added (`TCWS22-C001`) |
| parameter tier table | PASS — only row `TCWS2-P002` changed; new reason, interim status, seven triggers |
| outputs at or below x = 2 | PASS — 180 fixed, tracker, GSU and module requests equal model v2.1 exactly, release identity apart |

## The rule above x = 2

| Gate | Result |
|---|---|
| DR(2), fixed tilt, both axes | PASS — lower-resistance 0.9398654447, central 0.8034375623, upper-resistance 0.5767905098 |
| held exactly at DR(2) in every scenario | PASS — x = 2 + 1e-12, 2.0001, 2.25, 2.5, 3, 10 and 1,000,000 |
| unit damage ratios and state probabilities when held | PASS — equal to those at x = 2 |
| real x kept; `evaluated_axis_value` = 2.0 | PASS |
| flag and lower-bound label on the emit, each held unit and the plant assembly | PASS |
| x = 2 itself not flagged | PASS |
| one axis above 2, the other inside | PASS — only the held axis's units are flagged |
| site-facility hold at a tracker plant; direct GSU and direct module requests | PASS |
| gust mode above the edge (gust ratio 1.5, x = 2.25) | PASS |
| curve never decreases on 0 to 2 (step 0.05, three scenarios) | PASS — so a held value is a lower bound under the curve |
| tracker demand above 2 | still rejected, `AXIS_OUTSIDE_VALID_RANGE` |
| Perry route at 40.0 and 17.0 m/s | still rejected, `AXIS_OUTSIDE_VALID_RANGE` |
| negative and non-finite demand | still rejected |
| model v2.1 evaluator after a model v2.2 call | PASS — still rejects above 2 |

## Known-answer tests

| Group | Tests | Note |
|---|---:|---|
| carried over from model v2.1 | 5 | zero, central, edge (x = 2), tracker central, direct GSU |
| gust ratios 0.8 and 1.2 (HWS-2) | 2 | x must be the ratio squared: 0.64 and 1.44. An unsquared ratio gives a central plant DR of 0.0561 instead of 0.0183 at 0.8, and 0.2761 instead of 0.4623 at 1.2 |
| held above the range | 6 | both axes at 2.5; array only at 3.0; gust ratio 1.5; direct GSU at 2.1; direct module at 3.0; tracker plant with site at 2.5 |
| rejections | 8 | the model v2.1 test "reject site demand 2.1" is now the held test "direct GSU at 2.1" |

HWS-2 is from SJ's 2 Dec 2026 review: the earlier tests used only x = 0, 1 and 2, "where squaring changes
nothing". These two tests cover Damage's part. Hazard's part, a test through its production loss path, is
Hazard's.

## Schemas and pins

| Gate | Result |
|---|---|
| curve bundle v3, capability v3 | PASS |
| `damage_emit.v2` and `physical_damage_assembly.v1`, held and not held | PASS — 8 outputs |
| changelog v1 | PASS |
| artifact index entry: pin, path, SHA, known-answer test path | PASS |

## Regression

| Check | Result |
|---|---|
| archived model v2.1/docs r2 release validator | PASS — 214 checks, 171 dual reads |
| preserved model v2.1, v2.0, v1.0 and v0.1 proposal validators | PASS |

## Not checked here

- No Hazard run has used model v2.2. The Everglades M0→M4 experiment behind model v2.1 was not rerun.
- The loss figures in SJ's 14 Dec 2026 note (about 4% nationally, 53% in the worst cell, +4.3% under hold) are
  SJ's and were not rerun.
- The Ceferino, Lin & Xi 2023 figures quoted in that note were not checked for this validation. A separate
  check of the paper was made on 17 Dec 2026 (decision log, answer to question 3); it changes no parameter.
- Known-answer floats were written on Linux; the validator compares floats within 1e-9 relative, as the
  model v2.1 validator does, because macOS and Linux differ in the last digits.

## Machine hashes

| File | SHA-256 |
|---|---|
| curve artifact | `7d0b99f4d076300be7eecb6878931b22819b12907fe0bc8e5f32f5670044afa5` |
| capability | `3d30fac07079a7a6df6581fd86abd3df2e388b8a4d43601eace06185ab0f2b7e` |
| known-answer tests | `64cac62d5a00a28f9f879a1ac1758a22df8cb2f7da1d22ed84629a885487cbe5` |
| workbook | `fc10476f0ec1415d62797f1935ff8efcbce8527c8a23c74c2edb26a12c2dc0a8` |

## Interpretation

PASS means the release does what decision 8 says and changes nothing else. It does not mean the Tier-4
parameters are calibrated, or that DR(2) is the right damage above x = 2: it is a flagged lower bound under a
placeholder curve, on an interim rule.
