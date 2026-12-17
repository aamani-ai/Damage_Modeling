# Derivation dossier — tropical-cyclone wind × solar model v2.2

## Purpose

Deliver a coverage-complete, screening-grade physical damage curve that Hazard can actually call. Model v2.2
is a minor, behavior-changing successor to model v2.1: it keeps every curve, parameter and value and changes
one rule, the treatment of demand above the approved range (x > 2). It is canonical at labeled screening
grade; it is not calibrated, claims-calibrated or bankable.

## Curve architecture

```text
array architecture axis
  fixed tilt: qualified event/design net-pressure ratio
  tracker:    attained-state Vnormal / exact-system Ucrit

site-facility axis
  preferred: qualified event/design wind-pressure ratio
  proxy:     (10 m event 3-s gust / qualified design 3-s gust)^2

failure-unit response
  DR_u(x) = sum_s P(exact state s | x) × same-unit cost_ratio_s

plant assembly
  direct/civil loss = sum_u value_u × DR_u
  support DR        = direct/civil loss / direct/civil value
  physical loss     = direct/civil loss + support value × support DR
  physical DR       = physical loss / 877.7957023626668
```

State probability is never relabeled as damage ratio. Every cost ratio is separately explicit.

## Failure-unit coverage

| Failure unit | Treatment (unchanged from v2.1) | Axis |
|---|---|---|
| fixed/tracker module field | Tier-4 ordered states | architecture-specific |
| fixed structure/tracker SBOS | Tier-4 ordered states | architecture-specific |
| foundation | Tier-4 screening ordered states | site facility |
| power conversion and collection | Tier-4 screening ordered states | site facility |
| GSU and substation | Tier-4 screening ordered states | site facility |
| SCADA and communications | Tier-4 screening ordered states | site facility |
| civil infrastructure | Tier-4 screening ordered states | site facility |
| replacement support | derived once in assembly; no intrinsic curve | assembled direct/civil DR |

The five site-facility records use `beta_ln=0.35`, four exact states, and unweighted lower/central/upper resistance
scenarios. Their full parameters are machine truth in the curve artifact and parameter-tier CSV.

## Value basis

| Bucket | 2024 USD/kWdc |
|---|---:|
| modules | 291.21485143992487 |
| mounting | 109.98972602739727 |
| foundation | 31.12448715327472 |
| power conversion and collection | 116.83772835067089 |
| GSU/substation | 106.50466417910448 |
| SCADA | 1.31 |
| civil | 31.223744292237445 |
| replacement support | 189.59050092005714 |
| **physical replacement total** | **877.7957023626668** |
| installed CAPEX reporting denominator | 1120.0 |

The 242.20429763733296 USD/kWdc difference between installed CAPEX and physical replacement value is labeled
soft/sunk/nonphysical for this physical-destruction calculation. It is not called wind-immune and does not
cap the physical replacement DR.

## Representative outputs

For fixed tilt with both array and site-facility ratios equal to 1.0:

| Scenario | Physical DR | Physical loss (2024 USD/kWdc) |
|---|---:|---:|
| lower resistance / higher damage | 0.3335660993 | 292.8028884 |
| central screening | 0.1441695907 | 126.5514471 |
| upper resistance / lower damage | 0.0562454851 | 49.3720451 |

At ratio 2.0 the central physical DR is 0.8034375623, so there is no legacy 48% ceiling.

The [full-plant screening curve table](FULL_PLANT_SCREENING_CURVE_TABLE_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv)
contains 246 evaluated points: fixed and tracker architectures, all three resistance scenarios, and demand
ratios from 0.00 through 2.00 in 0.05 increments. The same table is included as `Plant_Curve_Table` in the
governed workbook.

## Above the approved range (new in model v2.2)

```text
x <= 2                         DR_u(x) as above
x  > 2, fixed-tilt array axis  DR_u(2), flagged     real x kept
x  > 2, site-facility axis     DR_u(2), flagged     real x kept
x  > 2, tracker axis           withheld             (unchanged)
Perry route outside 17.4-39.1  withheld             (unchanged)
x  < 0                         rejected             (unchanged)
```

| Symbol | Meaning |
|---|---|
| x | demand index: event wind pressure divided by design wind pressure; from two 3-second gusts it is (event gust ÷ design gust)² |
| DR_u(x) | damage ratio of failure unit u at demand x, share of the unit's value |
| DR_u(2) | the same curve read at x = 2, the end of the approved range |

Each resistance scenario is held at its own value. For a fixed-tilt plant with both axes above 2:

| Scenario | Plant physical DR held above x = 2 |
|---|---:|
| lower resistance / higher damage | 0.9398654447 (0.94) |
| central screening | 0.8034375623 (0.80) |
| upper resistance / lower damage | 0.5767905098 (0.58) |

**Why x = 2 is the edge.** It is where the approved Tier-4 placeholder ends. It is not a physical limit and not
an evidence limit: the range came from DP's 12 Jul 2026 `strong_wind_solar` model v2.0 proposal (commit
`f8b5ec3`), was adopted here on 29 Jul 2026 (commit `4f595e5`), and no elicitation is on record.

**Why hold.** The curve never decreases, so the damage at the real x is at least DR(2). Holding uses only that
fact. It counts the event without stretching the placeholder beyond the range that was approved, and it is
continuous at x = 2, so a small change in wind no longer moves a whole band of events in or out of a result.

**What the label means.** A held value is a lower bound under the approved curve, not a measured lower bound
on real damage. The same formula continued above 2 would give a central plant DR of about 0.93 at x = 2.5 and
0.98 at x = 3 (recomputed from the curve records; SJ's 14 Dec 2026 note gives the same); those values are not
used. The floor is loosest in the upper-resistance scenario, whose curve is still rising at x = 2 (0.58 at 2,
0.80 at 2.5, 0.92 at 3 if continued).

**Status.** Interim, reviewed at the next model version. Row `TCWS2-P002` of the
[parameter tier table](PARAMETER_TIER_TABLE_tropical_cyclone_wind_solar__model_v2_2__docs_r1.csv) lists the
seven triggers that reopen it; [decision 8](DECISION_LOG_tropical_cyclone_wind_solar__model_v2_2__docs_r1.md)
gives the reasoning and the answers to SJ's five questions.

## Honest limitations

- The common-unit medians and costs are Tier-4 screening assumptions, not TC claims calibration.
- One representative array-zone curve is applied to the full array value in the reference convenience view.
- The reference value profile is not a substitute for site-specific replacement values.
- The three resistance scenarios are not probabilities, percentiles, or a frequency distribution.
- Wind-only output excludes rain, debris, surge/flood, and tornado loss.
- Above x = 2 the fixed-tilt and site-facility results are held at DR(2): a flagged lower bound under the
  approved curve, on an interim rule. Tracker demand above 2 is still withheld.
