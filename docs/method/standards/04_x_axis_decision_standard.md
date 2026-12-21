# 04 · X-Axis Decision Standard

> **Contract** · called by [step 3](../building_a_curve/step_contracts.md#step-3) of the current telling.
> **Enter when** a failing part has its way of failing written down. **Takes** what the hazard data reports; what reaches the part. **Gives** one variable, its unit and datum, and the bridge to it. **Stop when** each part and pathway has one axis, or a written reason for the 2-D curve or state model allowed below, and each bridge has a formula or source and an owner. **No answer:** a bridge nobody can compute is *withheld* for that part.

Every curve must clearly answer:

```text
What is the hazard intensity variable on the x-axis?
Why this variable?
What alternatives were considered?
How do source-native units map into the model?
Is there a physics bridge or proxy transformation?
```

## 1. Required x-axis decision section

Each derivation dossier should include:

```text
1. selected x-axis
2. internal unit
3. source-native units accepted
4. source types that provide this variable
5. physical meaning
6. causal-chain position
7. rejected alternatives
8. bridge variables, if any
9. known limitations
```

## 2. Native hazard axis vs physics bridge

Sometimes the best operational x-axis is not the most physical variable.

```text
hazard catalog / provider data
      │
      ▼
source-native x-axis
      │
      ├─ used directly by damage code
      │
      └─ optionally mapped to physics bridge
             for derivation, calibration, sensitivity
```

Example:

```text
hail × solar
  primary operational x-axis: MESH-equivalent maximum hail diameter
  physics bridge: diameter → mass/velocity → per-stone impact kinetic energy proxy
```

This is preferable to forcing all providers to supply kinetic energy when most hail datasets provide size.

## 3. Causal-chain position

Declare where the x-axis sits in the hazard-to-damage chain.

| Chain position | Meaning | Example |
|---|---|---|
| Hazard source | Large-scale event parameter | hurricane category |
| Local hazard intensity | Site-level intensity | gust speed, flood depth, hail size |
| Contact intensity | Intensity at the component | water depth at inverter pad, effective hail impact angle |
| Damage state | Already a damage proxy | observed broken glass fraction |

Prefer local hazard intensity or contact intensity. Avoid x-axes that already include financial loss unless modeling a pure empirical loss curve.

## 4. Alternative x-axis table

Every cell should include a table like this:

| Candidate x-axis | Pros | Cons | Decision |
|---|---|---|---|
| `<axis>` | Why useful | Why not | selected / bridge / rejected / future |

Example for hail × solar:

| Candidate x-axis | Pros | Cons | Decision |
|---|---|---|---|
| MESH-equivalent hail diameter | Provider-native, operational, common in historical data | Proxy for actual impact energy | Selected primary x-axis |
| Per-stone kinetic energy | More physical for glass breakage | Requires mass/velocity assumptions rarely available from providers | Physics bridge |
| Contact-normal impact energy with event wind vector | Captures wind-driven hail trajectory and stow-orientation interaction | Requires event wind speed/direction plus tracker orientation; not generally provider-native | Future conditioner / contact-intensity bridge, not v1 primary axis |
| Kinetic energy flux J/m² | Captures aggregate storm exposure | Needs stone concentration and duration; not usually available | Future / not v1 |
| Hail reports by county/event | Easy to obtain | Too coarse for site overlay | Evidence/context, not curve x-axis |

## 5. Multivariate hazards

Do not jump to 2-D curves too early.

```text
apparent multivariate hazard
   │
   ├─ can variables be collapsed into one physical proxy?
   │      └─ yes → composite x-axis
   │
   ├─ do variables affect different failure-units?
   │      └─ yes → split into multiple univariate curves
   │
   └─ neither works
          └─ true 2-D curve or state model
```

Examples:

```text
hail size + velocity
  → diameter primary, KE proxy bridge for derivation

hail size + event wind vector + tracker orientation
  → keep diameter as source-native x-axis; document wind-driven impact angle as conditioner/contact-intensity seam until runtime data and calibration exist

flood depth + velocity
  → depth for electrical ingress, velocity for scour/foundation

wildfire intensity + duration
  → retain FSim conditional flame-length probability bins as source-native upstream inputs
  → do not call them continuous fireline intensity or equipment-level demand
  → select no runtime x-axis until site conditions map them to delivered heat/ember exposure and
    evidence determines whether duration requires a second axis
```

## 6. Unit handling

Every x-axis record must include:

```text
x_axis_id
x_axis_display_name
unit_internal
unit_source_allowed
unit_conversion_rule
axis_range_min
axis_range_max
extrapolation_policy
```

If extrapolation is allowed, it must be labeled. If extrapolation is not allowed, the damage code should clamp or return a warning flag.
