<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: active
scope: One contract for each of the eight steps of building a damage curve — when to enter, what it takes, calls and gives, when it stops, what it hands on — written so an agent can run a step and a person can check it. The order is README.md. The rules this page adds to the standards are listed at its end; the owner accepted them on 2026-12-21 (DMT-D07).
-->

# The eight step contracts

One contract per step of [the current telling](README.md). Read the step you are on and the one after it. The words
are explained in [the README](README.md#words).

**How to read a stop test.** Each line can be answered yes or no from the files the step leaves. A step ends **done**,
**sent back** (to the named step), or **stopped** with a reason. Where a step gives nothing for a part, it hands on
one of [the states of "no answer"](../../contracts/hazard_handoff/no_answer_states.md), never a blank and never zero.
A line marked ◆ is new here ([the list](#what-this-page-adds)); one marked ◇ was added after
[the first trial](#added-after-the-first-trial).

**Running example.** Hail on a solar farm, in *italics*. The cell's own files hold the numbers:
[`hail_solar`](../../cells/hail_solar/README.md).

---

<a id="step-1"></a>
## 1 · What are we answering?

| | |
|---|---|
| **Enter when** | The whole method's entry condition holds ([README](README.md#the-contract-for-the-method-as-a-whole)) |
| **Takes** | The request; the consumer's use; the catalogue, for anything already built |
| **Calls** | [Review gates](../../extra/damage_curve_skill/00_governance/REVIEW_GATES.md) (A) · for a hazard with several mechanisms, [pathway splitting](../standards/18_hazard_pathway_scope_splitting_standard.md) · for a new kind of asset, [intake and reuse](../../extra/damage_curve_skill/02_design_guides/ILLUSTRATIVE_ASSET_INTAKE_AND_REUSE.md) |
| **Gives** | A scope note: the cell's name; the damage it measures and does not; each mechanism marked in, deferred or out; pathway IDs if more than one; the use it must serve; the asset's boundary and what its replacement value includes; **the hazard range the consumer uses, a few points in it to compare answers at, and what Hazard reports, with its unit and reference height** ◆; **where the decision compares two states of the asset (as it stands, and after a change), both states** ◇; when the search for sources stops to be reviewed |
| **Stop when** | Gate A passes: every mechanism has one of the three marks, and no yearly or financial figure is in the scope · the consumer's range is written · the point at which searching stops is written · where two states are compared, both are written ◇ · **the owner has accepted the scope** ◆ |
| **Sent back or stopped** | Stopped if a qualified response already answers the whole request: point to that cell |
| **Hands on** | The scope note, to step 2 and to the checker (step 8). Until the owner accepts it, the step is not done |

*Hail breaks modules; latent cell cracking is deferred by name; yearly loss is Hazard's.*

<a id="step-2"></a>
## 2 · What breaks?

| | |
|---|---|
| **Enter when** | The scope is accepted and the asset's part list is in hand |
| **Takes** | The scope note; the part list, in the repository's own part names. For solar and wind it is in [the substrate decomposition](../../source_drops/context/v2_5/substrate_decomposition.md); [substrate mapping](../../extra/damage_curve_skill/02_design_guides/ENGINEERING_SUBSTRATE_MAPPING.md) says how to use it. For any other asset, step 1's intake makes it |
| **Calls** | [Coverage roles](../standards/14_coverage_role_taxonomy.md) · [shared components](../standards/20_shared_component_substrate_standard.md) |
| **Gives** | A table: every part with one role in this cell and a reason. For each **failing part** (primary, or secondary): how it fails, what counts as fully damaged, and **any existing curve for the same equipment and mechanism**, in another cell or in [shared components](../shared_components/README.md), to weigh at step 4 ◆ |
| **Stop when** | Gate A still holds for the parts found · every part on the list appears once · every role has a reason · no part has a curve only because it exists · each failing part has a line saying where an existing curve was looked for · **where the scope names two states, each has its own list, or a line saying nothing new breaks** ◇ · a whole-asset response is used only where the source itself is at that grain, with its repair denominator |
| **Sent back or stopped** | To step 1, if a part fails by a mechanism the scope left out |
| **Hands on** | Every failing part, primary and secondary, to step 3. Each ends with a curve or *withheld* ◆. **Near zero** is an answer, and only where the part was judged undamaged or too small to matter; "we found no source" is *withheld* ◆ |

*Module glass and cells carry the curve; the tracker changes it; the inverter is reviewed as near zero.*

A part put off for later (the skill's table calls it `out_of_scope_deferred`) is handed on as *withheld*, with what would
reopen it.

<a id="step-3"></a>
## 3 · How is the hazard measured?

| | |
|---|---|
| **Enter when** | Each failing part has its way of failing written down |
| **Takes** | The failing parts; what the hazard data reports (step 1) |
| **Calls** | [X-axis decision](../standards/04_x_axis_decision_standard.md), with the [chain-position rule](../foundations/questions/02_x_axis_intensity_variable.md): measure at the point nearest the damage **that Hazard can actually deliver** |
| **Gives** | For each failing part (and pathway): the variable, its unit, its height or datum, and the bridge from what Hazard reports to it, with who computes the bridge |
| **Stop when** | Each part and pathway has one axis, or a written reason for the two-measure or state model standard 04 allows · unit and datum stated · every bridge written as a formula or a named source, with its owner · alternatives set aside are named · Gate C's line on pathway axes and bridges passes |
| **Sent back or stopped** | To step 2, if two ways of failing need two measures: split the part |
| **Hands on** | The axes, to step 4. A bridge nobody can compute is *withheld* for that part. A height that turns the reported hazard into what the part feels is settled here, as the bridge, and not counted again at step 6 |

*Hail diameter, as the radar product estimates it, not the radar signal itself.*

**Wildfire is unsettled.** Both pages above say to choose no axis until heat at the part can be worked out; the released
wildfire cells use the flame-length class. Ask the owner which holds before starting a wildfire cell
([the plan](../../plans/damage_method_current_telling/README.md#found-on-the-way-not-changed-here)).

<a id="step-4"></a>
## 4 · What shape does damage take?

**First act: register and grade the sources.** Only then choose a shape. This is the ruling of 2026-12-21.

| | |
|---|---|
| **Enter when** | Axes are set, so a source can be judged by whether it speaks to this part on this measure |
| **Takes** | The failing parts, their axes, and any existing curves found at step 2; candidate sources |
| **Calls** | [Reference ingestion](../standards/16_reference_ingestion_and_curve_update_protocol.md) (§2 intake, §3 what each class supports, §5 axis fit) · [evidence grades](../../extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) · [curve form](../standards/06_curve_form_and_adjustment_standard.md) · [the form rule](../foundations/questions/04_curation_derivation.md) |
| **Gives** | **(a) The source register**, in [its template](../../extra/damage_curve_skill/templates/TEMPLATE_SOURCE_REGISTER.csv): each source with its ID, exact locator, role (the template's words), grade for that role, what it cannot support, and its decision. An existing curve for the same part is one of the sources, and brings its own grade: a judged table stays T4 when borrowed, and **a published expert panel is judgment, so T4, however official its publisher** ◇; say whether it is bounded or a placeholder, as for any T4. **Each table is read in the original.** One known only from a reprint is marked so, and carries no number until its building, hazard and place are confirmed from the original ◇. **(b) The form** for each part: the one chosen, the alternatives set aside and why, and the ranges where no source pins the curve, so the shape alone decides |
| **Stop when** | Every source has a locator and a grade · the register is dated, or committed, before the form decision ◆ · every table is marked original or reprint ◇ · Gate B's lines on the register, on the chosen spine and on rejected sources pass · each form is the **simplest its registered sources support**, or says what evidence earned a richer one · at least one alternative has a written reason · the unpinned ranges are named |
| **Sent back or stopped** | To step 3, if the evidence is all on another measure and no bridge holds. To step 2, if it speaks only to a larger assembly. Stopped for that part, if nothing can carry a shape: *withheld*, `NO_RUNTIME_CURVE_FOR_PATHWAY_UNIT` |
| **Hands on** | The register and the form, to step 5 |

*A qualification test bounds the low end; laboratory breakage tests shape the middle; above the largest size
tested, the S-curve decides on its own. That last range is what this step must name.*

**Which form is simplest?** The [form rule](../foundations/questions/04_curation_derivation.md) decides, not the pros
and cons in standard 06: a lone limit gives a step, a published average-damage curve gives a smooth one, observed
damage states give states.

<a id="step-5"></a>
## 5 · Where do the numbers come from?

| | |
|---|---|
| **Enter when** | A form is chosen, so the list of numbers it needs is known |
| **Takes** | The source register; the form; the consumer's range |
| **Calls** | [Evidence grades](../../extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) · [reference ingestion](../standards/16_reference_ingestion_and_curve_update_protocol.md) (§4 the map, §9 conflicts) · [the evidence pressure test](../../extra/damage_curve_skill/02_design_guides/EVIDENCE_PRESSURE_TEST_AND_FAIL_CLOSED_CHECKLIST.md) |
| **Gives** | **The source-to-parameter map:** each load-bearing number and each rule (a cut-off, a default, a cap) with its value, role, source IDs, grade, reason and what would change it · for each curve, the range it is valid over and its one behaviour beyond it: withhold, reject, or give a number with a flag · how each conflict between sources was settled · where another form fits the same points, how far apart the two read over the consumer's range ◆ · **where a number is an average of several sources, or includes the builder's own estimate, each one's value beside it at the brief's points, and why they were averaged** ◇ · where every number has the same grade, which points are surest and which weakest, in words ◇ |
| **Stop when** | The rest of Gate B passes · no number and no rule lacks a row · every equation, table and repair-or-replace category taken from a source was reproduced · every T4 number says which kind it is: bounded, form only, placeholder or owner rule · every averaged number shows its parts ◇ · a part's shape grade, and its cost grade, is its weakest load-bearing number |
| **Sent back or stopped** | To step 4, if the numbers will not hold the form, or a new source changes what is pinned |
| **Hands on** | The map, to step 6 |

*The near-zero point is a judgment set from a standard; the middle point is a measured breakage share. They get
different grades.*

**A curve does not rest on a placeholder unasked.** A placeholder is a number nothing about this asset sets. In a new or
revised curve the builder writes each one down and asks the owner, number by number: what it is, which part it
carries, how far the answer moves if it is wrong, and what would replace it. Until the owner allows it, the part is
*withheld*. A released curve keeps its numbers until its next revision. *(Decided by the agent under the owner's
delegation, 2026-12-21, and open to the owner's veto: `DMT-D08`.)*

**One rule here is the owner's and still open. Until it is ruled, work by "Today":**

| Question | Today | Proposed |
|---|---|---|
| **When may the last value be held beyond the range?** (G3) | Each cell decides, and may hold the last value or run on, with a flag | Only where the curve's value *at the end of its stated range* is 1.0, or a maximum a source gives. Otherwise withhold |

<a id="step-6"></a>
## 6 · What is it worth, and does it add up?

| | |
|---|---|
| **Enter when** | Every failing part has a curve, or a reason it has none |
| **Takes** | The coverage table (2); the map with its grades (5); the asset's value rows, for solar and wind in [value basis](../value_basis/README.md), for any other asset from step 1's intake; the site conditions that change what reaches a part |
| **Calls** | [The seven-step audit](../../extra/damage_curve_skill/templates/TEMPLATE_SEVEN_STEP_AUDIT.md) · [selector, conditioner, exposure](../standards/07_selector_conditioner_exposure_standard.md) · [value crosswalk](../../extra/damage_curve_skill/02_design_guides/VALUE_CROSSWALK_GUIDE.md) · where the site changes the hazard, [the site adapter](../../extra/damage_curve_skill/templates/TEMPLATE_SITE_CONDITION_ADAPTER.md) |
| **Gives** | A row-by-row crosswalk. Every dollar under one heading: priced (by grade), withheld, no damage expected, support cost, or excluded from the total. A row that mixes two is split, and the split is a number with its own grade; with nothing to split it by, the whole row is withheld · each site condition placed once, with a double-count check · the audit table |
| **Stop when** | Gate B2 passes · the rows sum to the stated total · no unknown share was set to one · every coverage figure says whether support cost is in it ◆ |
| **Sent back or stopped** | To step 2, if a value row belongs to a part with no role. To step 5, if a site condition needs a number nobody has |
| **Hands on** | The crosswalk, to step 7. A part with a curve and no value is *waiting*: its damage share stands, its dollars do not |

*The damage share applies to the modules' value, never to the whole plant's.*

<a id="step-7"></a>
## 7 · What does Hazard receive?

| | |
|---|---|
| **Enter when** | The map (5) and the crosswalk (6) are done |
| **Takes** | The scope (1), roles (2), axes and bridges (3), forms (4), map (5) and crosswalk (6) |
| **Calls** | [Capability](../../contracts/standards/21_capability_and_cap_binding_standard.md) · [review gates](../../extra/damage_curve_skill/00_governance/REVIEW_GATES.md) (C, D) · the [artifact](../../contracts/standards/20_machine_readable_artifact_standard.md) and [interface](../../contracts/standards/09_damage_code_interface_standard.md) standards · with more than one pathway, [the pathway standard](../../contracts/standards/22_pathway_aware_artifact_and_emit_standard.md) |
| **Gives** | One runtime file (JSON) with a capability declaration: each output supported, conditional or withheld, with a reason code · what the consumer must supply · known answers to test it by, no-number cases included · the exact pin (model, docs, schema, checksum) |
| **Stop when** | Gates C and D pass · every part and pathway has a status · every way of getting no number returns a reason and not a number · each curve's behaviour beyond its range is the one set at step 5, and a known answer covers it |
| **Sent back or stopped** | To step 5 or 6, if the file needs something they did not settle. `NO_RUNTIME_CURVE` when no part has a curve: the file still ships its scope, evidence and reasons |
| **Hands on** | The file, to step 8 |

*Average loss may be computed from it; what the consumer must supply first is named.*

<a id="step-8"></a>
## 8 · Is it right, and released?

| | |
|---|---|
| **Enter when** | The file exists and its declaration is complete |
| **Takes** | The file; every record above; the checker's answer |
| **Calls** | [Known answers](../../extra/damage_curve_skill/04_validation_qc/KNOWN_ANSWER_TESTS.md) · [release decision tree](../../extra/damage_curve_skill/00_governance/RELEASE_DECISION_TREE.md) · [review gates](../../extra/damage_curve_skill/00_governance/REVIEW_GATES.md) (E) |
| **Gives** | **Three answers, kept apart** ◆. *Does it reproduce?* The known answers. *Is the result right?* Any comparison with recorded losses, naming what it compares (this curve alone, or the whole chain from hazard to loss) and whether the same losses helped choose the curve; or "not checked against an outcome". *Does the decision survive?* What changed when the checker, or another form, read the same case · then the release decision and its registry rows |
| **Stop when** | Every known answer reproduces · the second answer is written even when it is "no" · each of the checker's differences is settled or listed ◆ · Hazard has tried the proposed file without using it (the shadow test on [the front page](../../../README.md)) · Gate E passes · **the owner releases** |
| **Sent back or stopped** | To the step a difference points at. A failed known answer goes back to step 7 |
| **Hands on** | The pin, to Hazard. Until the owner releases, the cell is *proposed* and nothing consumes it |

*Known answers prove the file computes the curve as written. They do not show the curve is right.*

**The checker** ◆. Send [the brief](checker_brief.md) once the owner has accepted the scope, so the two run side by
side. The builder fills in its first table **from the scope note only**, and leaves out the parts, the curve, the
sources and these contracts. Someone other than the builder then compares the two answers at the brief's points. For
each difference they say which it is: a different part, measure, source, reading of one source, or judgment. The
owner says whether a difference would change the decision; one that would goes back to the step it points at. Agreement is weak evidence when
both rest on the same source.

**Releasing without an outcome check is allowed**, provided the second answer says so and no output claims more than
its grade. The lifecycle state `calibrated` needs more
([cell lifecycle](../../extra/damage_curve_skill/00_governance/CELL_LIFECYCLE.md)).

---

## A small change

| The change | Enter at | Stop after |
|---|---|---|
| Wording only | Not here: the [change classifier](../../extra/damage_curve_skill/00_governance/CHANGE_CLASSIFIER.md) names the workflow | |
| A new source for an existing number, which stays the same | Step 4: register and grade it | Step 5: update that number's row, its grade and its reason. The docs revision changes; the model does not |
| A new source that moves a number, a rule or a form | Step 4 | Step 8 |

## What this page adds

These ◆ were not in a standard, gate or guide before 2026-12-21. The owner accepted all nine that day (`DMT-D07`):

1. The scope note records what the consumer will ask: the hazard range, and the points to compare answers at (step 1).
2. The *owner* accepts the scope; the lifecycle page says only that it is accepted (step 1).
3. Existing curves for the same part are looked for, part by part (step 2).
4. Every secondary part ends with a curve or *withheld*; standard 14 leaves it "maybe" (step 2).
5. "No source found" is *withheld*, not near zero. [Standard 14 §7](../standards/14_coverage_role_taxonomy.md) allowed
   near zero to mean "not sourceable enough" until then (step 2).
6. The register is dated before the form, so the ruled order can be checked (step 4).
7. Where two forms fit the same points, the gap between them is written down (step 5).
8. Every coverage figure says whether support cost is in it (step 6).
9. Three separate answers about rightness, and a checker who has not seen the method (step 8).

### Added after the first trial

These ◇ were added on 2026-12-21 after [trial 1](../../plans/damage_method_current_telling/trial_coastal_house.md): the
first three for errors seen, the last two for gaps the runs reported. The agent decided them under the owner's
delegation, and they are open to the owner's veto (`DMT-D09`):

1. A decision that compares two states of the asset names both, and asks what breaks in each (steps 1 and 2). *A house
   raised on piers does not flood like the same house lifted on its slab.*
2. A table known only from a reprint carries no number until the original confirms what it is about (step 4). *One run took
   an apartment building's rows for a house's.*
3. An average shows its parts, and why it was averaged (step 5).
4. A published expert panel is judgment, T4 (step 4). This spells out the December review's rule on copied curves.
5. Where every number has one grade, the surest and weakest points are named (step 5).

## Which skill phase is which step

| Step | [Workflow](../../extra/damage_curve_skill/01_workflows/ADD_NEW_CELL_WORKFLOW.md) phase | Section of the [cell's reasoning page](../standards/02_cell_package_standard.md) |
|---|---|---|
| 1 | 0, 1 | QUESTION |
| 2 | 2 | GRAIN |
| 3 | 3 (axis) | AXIS |
| 4 | 4 (source register), then 3 (form) | EVIDENCE, FORM |
| 5 | 4 (parameter grades, map, pressure test) | EVIDENCE |
| 6 | 5, 5A | ADJUSTMENTS |
| 7 | 6, 7 | EMIT |
| 8 | 8 | SHIP |
