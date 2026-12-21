<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: active
scope: The current telling of the damage curve method — the one order of work a person or an agent follows to build a curve — with its contract as a whole, what is fixed and free, what every other telling now is, and what is untested. The order was ruled by Divy on 2026-12-21; the contracts and the nine rules they add were accepted by Divy on 2026-12-21 (plan gate G1).
-->

# Building a damage curve — the current telling

**Follow this page to build or change a damage curve.** It is the one current order of work. Every other place in
this repository that tells the method points here, or is a view of it, or is history
([the list](#what-the-other-tellings-are-now)). The step contracts are in
[`step_contracts.md`](step_contracts.md); the checker's brief is in [`checker_brief.md`](checker_brief.md).

*Ruled by Divy, 2026-12-21: the builder's order is the current telling, and the evidence record's timing is settled
in the step contracts (`DMT-D01`); the nine rules the contracts add were accepted the same day (`DMT-D07`) ([plan](../../plans/damage_method_current_telling/decisions.md)). The eight
questions were first set out in
[dashboard node 08 §1](../../extra/discussion/damage_curve_dashboard/08_categories_and_construction.md).*

## The eight questions, in order

```text
  FRAME IT                         BUILD IT                               RELEASE IT
  1 What are we answering?         4 What shape does damage take?         7 What does Hazard receive?
  2 What breaks?                       └ first: register and grade        8 Is it right, and released?
  3 How is the hazard measured?          the sources
                                   5 Where do the numbers come from?
                                   6 What is it worth, and does it
                                     add up?
      owner accepts the scope                                              owner releases
```

| # | Question | It gives | Parts it calls | Gate |
|---|---|---|---|---|
| 1 | [What are we answering?](step_contracts.md#step-1) | An accepted scope: hazard, asset, use, what is in, deferred and out | [Review gates](../../extra/damage_curve_skill/00_governance/REVIEW_GATES.md) | A |
| 2 | [What breaks?](step_contracts.md#step-2) | One role and a reason for every part of the asset, and any existing curve to reuse | [Coverage roles](../standards/14_coverage_role_taxonomy.md) · [shared components](../standards/20_shared_component_substrate_standard.md) | A, again |
| 3 | [How is the hazard measured?](step_contracts.md#step-3) | One axis per failing part, with its unit, datum and bridge | [X-axis decision](../standards/04_x_axis_decision_standard.md) | C (axis lines) |
| 4 | [What shape does damage take?](step_contracts.md#step-4) | **The source register, graded**; then the form, the alternatives set aside, and where the shape alone decides | [Reference ingestion](../standards/16_reference_ingestion_and_curve_update_protocol.md) · [evidence grades](../../extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) · [curve form](../standards/06_curve_form_and_adjustment_standard.md) | B (sources) |
| 5 | [Where do the numbers come from?](step_contracts.md#step-5) | **The source-to-parameter map**: every number with its source, grade and update trigger | [Evidence grades](../../extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) · [reference ingestion](../standards/16_reference_ingestion_and_curve_update_protocol.md) | B |
| 6 | [What is it worth, and does it add up?](step_contracts.md#step-6) | Each dollar of the asset in one place; site conditions without double credit | [Seven-step audit](../../extra/damage_curve_skill/templates/TEMPLATE_SEVEN_STEP_AUDIT.md) · [selector, conditioner, exposure](../standards/07_selector_conditioner_exposure_standard.md) | B2 |
| 7 | [What does Hazard receive?](step_contracts.md#step-7) | One versioned file, and what may be computed from it | [Capability](../../contracts/standards/21_capability_and_cap_binding_standard.md) · [review gates](../../extra/damage_curve_skill/00_governance/REVIEW_GATES.md) | C · D |
| 8 | [Is it right, and released?](step_contracts.md#step-8) | Three separate answers about rightness, and a release decision | [Known answers](../../extra/damage_curve_skill/04_validation_qc/KNOWN_ANSWER_TESTS.md) · [release decision tree](../../extra/damage_curve_skill/00_governance/RELEASE_DECISION_TREE.md) | E |

**The evidence record is written in two halves.** The tellings disagreed on whether it comes before or after the
curve's shape. It is both: the sources are registered and graded *before* the shape is chosen (step 4), and the map
from source to parameter is written *after* it (step 5), because a parameter exists only once a form does.

**A step is not a part.** The eight questions are the order of work. A part of the method is a named piece with its
own home that steps call. Eleven of them carry a short contract at the top of their own page: coverage roles, the
x-axis decision, reference ingestion, evidence grades, curve form, selector-conditioner-exposure, the seven-step
audit, capability, the review gates, known answers and the release tree. The other pages a step links to have none yet;
read the page itself.

## Words

| Word | Meaning |
|---|---|
| **Cell** | One hazard on one kind of asset, such as hail × solar |
| **Failing part** | A piece of the asset that fails and is repaired as one. The repository's term is *failure unit* |
| **Axis** | The one measure of the hazard a curve is read against, such as water depth |
| **Datum** | The height or point that measure is taken from |
| **Bridge** | The step from what Hazard reports to what the axis needs |
| **Form** | The curve's shape: a step, joined points, an S-curve |
| **Grade** | What a number rests on: T1 claims or field losses, T2 public tests, standards or physics, T3 a stand-in, T4 judgment |
| **Known answer** | An input whose right output was worked out beforehand, used to test the file |
| **Pin** | The exact version and checksum of a released file |
| **M3** | The step in Hazard's pipeline where a curve is used |

## The contract for the method as a whole

| | |
|---|---|
| **Enter when** | Someone names a hazard, a kind of asset and a use for the answer, and the [change classifier](../../extra/damage_curve_skill/00_governance/CHANGE_CLASSIFIER.md) returns a new cell, a model behaviour change or new evidence |
| **Do not enter when** | The change is wording, schema or packaging (the classifier names the workflow); or a qualified existing response already covers the whole case ([reuse first](../../extra/damage_curve_skill/02_design_guides/BOUNDED_CURATION_AND_FUTURE_WORK.md)) |
| **Takes** | The request; the asset's part list; what the hazard data reports; the asset's value rows; the existing catalogue |
| **Gives** | One cell: a curve record for each failing part it can support, a named reason for each it cannot, one runtime file, its capability declaration, its registers, its audit and its tests |
| **Stop when** | It reaches one of three ends, each a finished result: **released** (all supported parts), **released in part** (some parts withheld by name), or **no curve** (`NO_RUNTIME_CURVE`, with the evidence that would change it) |
| **Hand off to** | Hazard, at its damage step (M3), by an exact pin. What each missing answer means there: [the states of "no answer"](../../contracts/hazard_handoff/no_answer_states.md) |

**Going back.** A later step may send the work back to any earlier one. When it does, every step between runs again;
nothing is patched in place. The runs that were replaced stay in the cell's record.

**A small change enters at the step it touches** and runs forward from there. A new source that moves nothing is
registered (step 4), written into its number's row (step 5), and stops: [the table](step_contracts.md#a-small-change).

## What is fixed, and what is free

| Fixed in every run | Why |
|---|---|
| The definition of damage: physical repair cost ÷ replacement value, per failing part | Otherwise two curves cannot be compared or added |
| The rules a part applies: the coverage roles, the grades, the audit's reconciliation, the gate lists | The same word must mean the same thing in every cell |
| What each step gives, with its states | The next step and the checker read it |
| Each step's stop test | Otherwise each run stops where it likes |
| What may be claimed, and withholding the rest | It is the claim the cell defends |
| Two owner decisions: accepting the scope (step 1) and releasing (step 8). Whether a number that nothing about the asset sets also needs the owner is [open](step_contracts.md#step-5) | A run can neither supply them nor undo them |
| The order, where a step needs an earlier step's output | You cannot choose a shape before the measure, or a number before the shape |

**Free:** where to look first; which sources to try; which alternative form or check comes first; tools; how much
extra work a question deserves; working two parts of the asset side by side; a better route nobody foresaw. A run
that leaves the usual route says so and why.

## What the other tellings are now

| Telling | What it is now | Why |
|---|---|---|
| Dashboard nodes [07](../../extra/discussion/damage_curve_dashboard/07_derivation_chain.md) and [08](../../extra/discussion/damage_curve_dashboard/08_categories_and_construction.md) | The reasoning behind this order | Where the eight questions were set out and lined up with the rest |
| [FAQ, "How is a curve built"](../../faq.md) | A short view of it | One paragraph for a first reader |
| [The skill's add-new-cell workflow](../../extra/damage_curve_skill/01_workflows/ADD_NEW_CELL_WORKFLOW.md) | The checklist that carries it | Its phases map to the eight questions; its sources are now registered before the form |
| [Standard 02 §7](../standards/02_cell_package_standard.md), QUESTION → … → SHIP, and the cells' "how the model is built" pages | A layout for a cell's reasoning page | It says how a finished cell is explained, not the order it is built in. No cell page needs rewriting |
| [Standard 13](../standards/13_end_to_end_damage_work_architecture.md) | The architecture and its worked examples | Its §8 order is superseded by this page |
| [Foundations 04 §3](../foundations/questions/04_curation_derivation.md), steps A to I | The reasoning behind steps 4 and 5 | Still the reason standards bound a curve and do not draw it |
| [The assembled curve record §4](../foundations/00_assembled_curve_record.md), "the build checklist" | The order a finished record's fields depend on each other | It fills a record; it does not say how to do the work |
| [The repository's front page](../../../README.md), "how a governed response is built" | A picture of the wider flow, with its build line now in this order | It had the form before the evidence |
| [The skill's design guides](../../extra/damage_curve_skill/02_design_guides/README.md), reading order | A reading list | The guides are called by the steps, not read in sequence |
| [The August architecture discussion](../../extra/discussion/2026-08-18_damage_modeling_architecture_and_flow.md) | History | It mirrors the skill's phases as they then stood |
| [The Damage Core operating map](../../extra/learning_logs/damage_core/how.md) | A map of the whole lifecycle, publishing and consumption included | A wider job; non-canonical by its own stamp |
| The June build methodology (`docs/google_drive_docs/damage_curve_build_methodology.docx`) and [its guide](../../google_drive_docs/damage_foundation_README.md) | History | The first full telling, evidence first. Its rule on going back is kept above |

## What this does not know

- **Whether following it gives better curves. Tried once, on 2026-12-21: cannot tell.** Six agents each built a curve for
  one house flooded by the sea, two with these pages, two with the checker's brief only, two with the older pages. No
  arm was nearer to recorded damage by more than the noise ([trial 1](../../plans/damage_method_current_telling/trial_coastal_house.md)).
  The two runs with these pages agreed with each other most closely, but one run with the older pages gave the same best
  line as one of them. Every arm could find a ready curve; a case that must be built from tests has not been tried.

  Recorded losses had been set against a curve three times before that, and none settles it:

  | Cell | Compared with | Why it does not settle it |
  |---|---|---|
  | `hail_solar` | Known plant losses, in Hazard's repository, [November 2026](https://github.com/aamani-ai/Hazard_Modeling/blob/main/docs/hazards/hail/implementation/solar/deep/evidence/2026-11-24_damage_band/README.md) | It tests the whole chain, from radar to dollars, not the curve alone, and it was read while the curve was being chosen |
  | `flood_real_estate` (proposed) | [Flood-insurance damage amounts](../../cells/flood_real_estate/proposed/NFIP_CLAIMS_CHECK_flood_real_estate__model_v0_1__docs_r1.md), October 2026 | The curves are published ones, adopted whole |
  | `wildfire_real_estate` (proposed) | [Fire inspections](../../cells/wildfire_real_estate/proposed/VALIDATION_REPORT_wildfire_real_estate__model_v0_1__docs_r1.md) | The same inspections set some of its numbers, and they do not record how strong the fire was |

  Several cells are also compared with published or modelled industry figures. Those are ranges to sit inside, not
  outcomes.
- **Whether these contracts help an agent.** Two agents have followed them cold, on paper (2026-12-21): the first draft for
  flood × solar, the corrected pages for wildfire × battery. Both found the order sound, and both found places where two
  careful readers would have built different curves. Those are fixed here. In trial 1 both runs
  with these pages missed a stop test: they wrote the source register up after choosing the curve. One gave advice that
  its own source contradicts for a house raised on piers. [Five lines](step_contracts.md#added-after-the-first-trial) were
  added afterwards, and have not been run.
- **Whether a checker who has not seen the method catches more** than one who has. Never tried here.
