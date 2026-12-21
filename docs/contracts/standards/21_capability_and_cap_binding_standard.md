# 21 · Capability Declaration and Cap-Binding Standard

> **Contract** · called by [step 7](../../method/building_a_curve/step_contracts.md#step-7) of the current telling.
> **Enter when** the curve records and the value crosswalk are done. **Takes** the curves, their weakest grade, and what the consumer will supply. **Gives** a declaration: each output supported, conditional or withheld, with a reason code. **Stop when** every output has a status, and none claims more than the records behind it allow. **No answer:** *withheld* or *waiting*, by cause; see [the states of "no answer"](../hazard_handoff/no_answer_states.md).

## 1. Purpose

Every runtime cell must state what its damage emit contains and what a downstream consumer must supply. The
declaration prevents two opposite errors:

```text
unsupported metric -> emitted with a footnote
valid consumer-built metric -> blocked because the curve itself has no annual distribution
```

Capability schema v2 separates the curve's intrinsic vulnerability information from the annual loss
distribution built by Hazard or another consumer.

## 2. The boundary that v1 blurred

A scalar damage curve cannot create a tail distribution by itself. That statement remains true.

It does not follow that a consumer must withhold every PML, VaR, or TVaR. A consumer can build a valid annual
loss distribution by sampling hazard frequency, event intensity, coupling, and exposure, then applying the
deterministic curve to each sampled event.

```text
curve-intrinsic vulnerability spread
  DR | fixed intensity, asset state
  -> carried only if the damage emit contains bounds, states, parameters, or an ensemble

frequency-driven annual loss distribution
  sampled event count + intensity + coupling + deterministic DR + value + caps
  -> built and owned by the downstream consumer
```

The second distribution is conditional on deterministic vulnerability when the first is absent. It may support
annual tail metrics, but it must carry a limitation flag saying vulnerability spread was not modeled.

## 3. Required capability block

```yaml
capability_declaration:
  schema_version: capability_declaration.v2
  cell_id: <cell_id>

  vulnerability_emit:
    failure_unit_scalar_dr: supported | withheld
    scenario_loss_given_value_basis: supported_with_explicit_value_and_exposure_basis | withheld
    curve_intrinsic_spread: carried | not_carried | not_applicable_no_runtime_curve
    populated_emit_modes:
      - scalar_mean

  consumer_annual_metrics:
    computation_owner: downstream_consumer
    frequency_driven_annual_loss_distribution: supported_if_consumer_samples_frequency_intensity_coupling_and_applies_caps | withheld_no_runtime_curve
    vulnerability_uncertainty_distribution: supported_by_curve_emit | not_supported_curve_intrinsic_spread_not_carried | withheld_no_runtime_curve
    eal: consumer_computable_with_prerequisites | withheld
    pml: consumer_computable_from_validated_annual_loss_distribution | withheld
    var: consumer_computable_from_validated_annual_loss_distribution | withheld
    tvar: consumer_computable_from_validated_annual_loss_distribution | withheld
    prerequisites: [...]
    limitation_flags: [...]

  cap_binding:
    policy: consumer_enforced_fail_closed | not_applicable
    enforcement_owner: downstream_consumer | not_applicable
    status: not_evaluated_by_damage_artifact | consumer_pass | consumer_fail | not_applicable
    checks_required: [...]
    action_if_fail: <rule>
```

## 4. Metric support matrix

| Available objects | EAL | PML / VaR / TVaR | Required interpretation |
|---|---|---|---|
| Damage artifact alone; no frequency object | Withhold | Withhold | The damage repo does not own annual frequency or metrics. |
| One scalar expected loss with no event/annual distribution | Mean only if its probability weighting is explicit and the path is linear | Withhold | Never assume a tail shape around one mean. |
| Sampled hazard count/intensity/coupling + deterministic curve + value/exposure | Consumer-computable | Consumer-computable from the resulting annual vector | Flag `CURVE_INTRINSIC_SPREAD_NOT_CARRIED`. |
| Same consumer distribution + curve-intrinsic states/spread | Consumer-computable | Consumer-computable with vulnerability spread represented | State which uncertainty sources were sampled. |
| No runtime curve | Withhold | Withhold | `NO_RUNTIME_CURVE` remains load-bearing. |

The damage declaration authorizes or withholds inputs to consumer computation. It does not compute EAL, PML,
VaR, or TVaR.

## 5. Minimum consumer prerequisites

For frequency-driven annual metrics, the consumer must bind:

```text
- a hazard occurrence/count model;
- an event-intensity or state distribution;
- a coupling/exposure model;
- a pinned damage artifact and passing known-answer tests;
- an explicit value basis and loss denominator;
- any failure-unit, occurrence, annual, or TIV cap inside the simulation;
- enough simulated or analytical support for the requested return period;
- provenance for every approximation and limitation flag.
```

If any load-bearing item is missing, the affected metric is withheld. The absence of curve-intrinsic spread by
itself does not veto a tail that is honestly generated by the other sampled dimensions.

## 6. Cap-binding rule

Caps must act at their actual grain:

```text
failure-unit cap -> apply to each failure-unit event loss
occurrence cap   -> apply to each occurrence
annual/TIV cap   -> apply to the simulated annual aggregate
financial terms -> consumer layer, applied at the policy-defined grain
```

Do not replace a capped simulation with a calculation that applies a cap after averaging. If a consumer uses
an analytic or scalar shortcut, it must compare that shortcut with the fully capped event/annual calculation.

```text
shortcut_mean  = shortcut calculation
capped_mean    = mean of losses with caps applied at the correct grain
relative_bias  = (shortcut_mean - capped_mean) / capped_mean
```

The tolerance is consumer- and use-case-specific. A legacy 2.5% screening tolerance may be retained only when
declared; it is no longer an implicit universal standard.

Failure action:

```text
withhold the affected shortcut metric or use the full capped simulation
```

## 7. Withhold-not-caveat rule

Withholding remains mandatory when the requested number is structurally unsupported:

```text
NO_RUNTIME_CURVE
MISSING_VALUE_BASIS
MISSING_EXPOSURE_OR_COUPLING
MISSING_HAZARD_FREQUENCY_OR_INTENSITY_DISTRIBUTION
CAPS_NOT_APPLIED_AT_CORRECT_GRAIN
RETURN_PERIOD_NOT_RESOLVED
```

A limitation is different from a structural absence. For example:

```text
CURVE_INTRINSIC_SPREAD_NOT_CARRIED
  -> annual tail may still be computed from sampled hazard events
  -> label it conditional on deterministic vulnerability
  -> do not claim it represents vulnerability uncertainty
```

This keeps the reliability principle without blocking a valid downstream compound-Poisson or event-catalog
simulation.

## 8. Schema v1 migration

`capability_declaration.v1` used `metrics_supportable.pml/var/tvar = withheld_no_tail_distribution`. Read
literally, that field blocked a consumer even when the consumer had a full annual loss distribution from
frequency and event severity.

Migration:

```text
v1 spread_carried=false
  -> v2 vulnerability_emit.curve_intrinsic_spread=not_carried

v1 pml/var/tvar=withheld_no_tail_distribution
  -> v2 consumer metric is allowed only from a validated consumer-built annual loss distribution
  -> attach CURVE_INTRINSIC_SPREAD_NOT_CARRIED
```

Proposed cells with no runtime curve remain withheld in v2; this migration does not weaken
`NO_RUNTIME_CURVE`.
