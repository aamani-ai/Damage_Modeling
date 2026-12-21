<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: active
scope: Give the damage curve method one current telling with a contract per step and per part, point every other telling at it, name what "no answer" means at the hand-off to Hazard, then try it on one real curve. Documentation and process only: no curve, artifact, schema, version or pin changes. Verified by the repository's own checks, an independent review, and one trial run.
-->

# One current telling of the damage curve method

> **Plan of record — one order of work, written so an agent can run it and a person can check it.** The method was
> told in at least fifteen places, with the evidence record at different steps and none marked current, so an agent
> followed whichever it opened first. It now has one home,
> [`docs/method/building_a_curve/`](../../method/building_a_curve/README.md). No number in any cell moves.

## Outcome first

```text
docs/method/building_a_curve/
├── README.md            the eight questions in order · the contract for the whole · fixed and free ·
│                        what every other telling now is · what is untested
├── step_contracts.md    one contract per step
└── checker_brief.md     what one independent checker is given, without the steps
docs/contracts/hazard_handoff/no_answer_states.md      five states; Hazard's half is a proposal
11 parts                 a three-line contract at the top of each part's own page
14 other tellings        a pointer each; no cell page is rewritten. The June document is history
```

## Scope and non-scope

| In scope | Out of scope |
|---|---|
| The order of work, its contracts, the pointers, the skill's entry point | Any curve, parameter, artifact, schema, capability, version or pin |
| The Damage half of the "no answer" rule | Hazard's half, until Hazard agrees (G2) |
| One trial on one real curve | Rewriting cell pages; promoting the December grade rulings into the tier guide, which are their owner's to write |

## Current state (measured 2026-12-21, on `main` at `26d8373`)

| Fact | Source |
|---|---|
| At least fifteen tellings; the evidence sits at different steps; none marked current. The repository's own front page put the form before the evidence | Each read at source; [the list](../../method/building_a_curve/README.md#what-the-other-tellings-are-now) |
| The method files did not change on `main` between 2026-10-23 and 2026-12-21 | `git diff --stat` over `docs/method`, the skill, the dashboard nodes and the FAQ |
| Recorded losses have been set against a curve three times: hail × solar (the whole chain), flood × buildings, wildfire × buildings. None settles whether a curve is right | [The table, with why](../../method/building_a_curve/README.md#what-this-does-not-know) |
| Beyond the stated range, three released files say *clamp or warn* and one says *warn*. The reference evaluator holds or runs on, with no flag | `extrapolation_policy` in the indexed artifacts; `scripts/reference_helpers/damage_curve_eval.py`, run on `hail_solar` and all eight `flood_solar` curves |
| `flood_solar` at the end of its range (2.0 m): cable 0.65, foundation 0.35 and still rising, the other six at 1.0 | The same run |

## Decisions fixed for this plan

| Decision | Contract | Register |
|---|---|---|
| The builder's order is the current telling | Eight questions, in node 08's order | [`DMT-D01`](decisions.md) |
| The evidence record is written in two halves | Sources registered and graded before the form; the source-to-parameter map after | [`DMT-D01`](decisions.md) |
| A contract lives at its part's own home | So every step that calls it reads the same one | [`DMT-D02`](decisions.md) |
| A gate line is read at the first step that can answer it | Gate C's axis lines at step 3, the rest at step 7 | [`DMT-D03`](decisions.md) |
| The checker never sees the steps | [`checker_brief.md`](../../method/building_a_curve/checker_brief.md) | [`DMT-D04`](decisions.md) |

## Execution sequence

### Phase 1 · Write it

- [x] The current telling, the step contracts, the checker's brief, the "no answer" states
- [x] A contract at each of the 11 parts; a pointer in each other telling found; the skill's entry point
- [x] Independent review against the sources, and one cold read by an agent that followed only these pages, on paper,
  for flood × solar. Together they changed most of the first draft: [what they found](#what-the-readers-found)
- [x] A second look by a reader who had not seen the first draft, following wildfire × battery on paper: the order and the
  contracts are ready for the trial; four errors in the "no answer" page and fourteen smaller points, now fixed
- [x] Gate: the owner accepted the contracts and all nine added rules (G1, 2026-12-21, `DMT-D07`)

### Phase 2 · Agree the hand-off

- [ ] Hazard reads [the states of "no answer"](../../contracts/hazard_handoff/no_answer_states.md) and agrees or changes its half (G2)
- [ ] The agreed half goes into Hazard's own contract; this repository's page then points to it

### Phase 3 · Try it on one real curve

- [x] [The trial's own sheet](trial_coastal_house.md): which curve, the marks and what counts as a difference, committed
  before the first run
- [x] Six builders, two in each of three arms, and three markers who did not know the arms (2026-12-21)
- [x] Gate: the result is written as separate answers: is it right (*cannot tell*), does the decision survive (*in all six
  as delivered, one of them only through a misread table*), does it reproduce (*most closely with these pages, though an
  old-pages run matched one of them exactly*), and [what each says about itself](trial_coastal_house.md#4--what-does-each-one-say-about-itself)
- [ ] The owner marks the unlabelled results, and says which would have changed a decision
- [ ] One harder case, where no published curve fits, before any page is added

## Validation gates

- `check_links.py`: 0 broken. Skill bundle validator and self-tests: pass. `pytest tests`: all pass, run with
  `PYTHONPATH=src` in a worktree, or the shared environment loads the publisher from another checkout.
- `git diff` touches nothing under `docs/cells/`, `docs/contracts/schemas/`, `data/`, or any `.json`.
- Every other telling carries a pointer, found by searching for the orders, not from memory.

## Done when

A person who has never seen the method, or an agent, can open one page, build or change a curve by it, and be
checked against it; the hand-off rule is in both repositories; and one real curve has been through it with the
result written down, whatever it shows.

## Owner gates (open)

| Gate | Question | Recommendation |
|---|---|---|
| **G2** | May the "no answer" page go to Hazard as a proposal? | Yes. The ruling it builds on (`FSS-1`) was made for one cell, and nothing yet stops the next one |
| **G3** | What should the four older files say beyond their range? Comes back when each is next revised | Hold the last value, with a flag, only where the curve stands at 1.0, or at a maximum a source gives, at the end of its stated range. Otherwise withhold |

Put to the owner on 2026-12-21 with [a picture of the eight steps](illustrations/2026-12-21_eight_steps_hail_on_solar.svg).
G1 was accepted the same day.

**G4, whether a curve may rest on a placeholder, was decided by the agent** under the owner's delegation the same day and
is open to the owner's veto (`DMT-D08`): only after the owner allows that number for that part, in new and revised
curves. It has the widest effect of the gates. Read the strict way, on paper, flood × solar kept 3 curves where the
released cell has 8, and wildfire × battery kept none where it has 2. Of 51 curve parts reviewed on 4 December, 38 have
a shape resting on judgment; how many of those rest on a pure placeholder is not recorded.

## What the readers found

| Finding | What changed |
|---|---|
| The "no answer" page read the status `conditional` as "waiting". Most live files use it on numbers they do deliver, so Hazard would have held those back | The first question is now "did a number come back?"; after that, states are decided by cause, not by status or code |
| It called every partial total a floor, and said to use a floor that is not in force | The conditions are listed; a floor is used only if the released file carries one |
| It said two older curves had already reached full damage. That is false for two of flood's eight | Corrected from a run of all eight |
| It named one place where a withheld response adds zero. There are three | All three listed |
| Nothing let a checker confirm that sources were graded before the shape was chosen, which is half the ruling | The register is dated, and every source needs a grade |
| Reuse, secondary parts and the choice of form were left to taste | Each now has a rule, or a pointer to the rule that already existed |
| Six other tellings had no pointer, the repository's front page among them | Pointed, and the front page put in the ruled order |
| The checker's brief linked to the method and handed over the parts | It now holds neither |
| Eight contract blocks said more or less than the page they sit on | Corrected against each page |

## Found on the way, not changed here

| Finding | Whose |
|---|---|
| The December grade rulings (four kinds of T4, the weakest-number rule, grading copied curves by their publisher's evidence) are in the review and the catalogue, and not yet in [the tier guide](../../extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) an agent reads. The guide's contract block points to them meanwhile | JL |
| `flood_solar`'s own review says the switchgear and transformer curves look the wrong way round, and that neither should be used alone until swapped ([its page](../../cells/flood_solar/SOURCES_TO_CURVES.md)) | The cell's owner |
| [Standard 04 §6](../../method/standards/04_x_axis_decision_standard.md) and the template in [standard 09](../../contracts/standards/09_damage_code_interface_standard.md) still say "clamp or warn"; the later cells withhold | With G3 |
| [Standard 14 §7](../../method/standards/14_coverage_role_taxonomy.md) lets near zero mean "not sourceable enough", which turned a gap into a zero | Changed on 2026-12-21, with G1 |
| **Wildfire's axis.** [Standard 04 §5](../../method/standards/04_x_axis_decision_standard.md) and foundations 02 say to choose none until heat at the part can be worked out; every released wildfire cell uses the flame-length class | The owner, before the next wildfire cell |
| Standard 07 stops the answer when the consumer omits a stow probability; two evaluators go on with "unknown" and a flag (`UNKNOWN_CONDITIONER_STATE`) | Each evaluator's owner |
| `AXIS_OUTSIDE_VALID_RANGE` is used both for a bad request and for a depth or speed beyond the curve | Each evaluator's owner |
| The flood × buildings pages say "paid claims"; the field compared is a damage amount, not a payment ([the November review](../../extra/discussion/curve_evidence_review_2026-11/flood_x_real_estate_review.md) already asks for this) | The cell's owner |
| The skill's README still says `skill_revision: 0.6` | The skill's next revision |
| Two proposed cells grade an expert panel above T4: convective wind × buildings (T3), which the December review names, and flood × buildings (T2, now only on its retail record), which falls under the same rule | Each cell's owner, at its next revision |
| An earlier version of this table said three publisher tests fail on `main`. They pass; the shared environment had loaded another checkout | Corrected 2026-12-21 |

## Connected work

- Reasoning: [dashboard node 08 §1](../../extra/discussion/damage_curve_dashboard/08_categories_and_construction.md) and [07 §1](../../extra/discussion/damage_curve_dashboard/07_derivation_chain.md)
- Registers: [`decisions.md`](decisions.md) · [`assumptions.md`](assumptions.md)
- General method: the Learning vault's frameworks pages (`Building/System Design/_cross_cutting/frameworks/`), 04 for contracts and 05 for the trial
- Standards this plan must not violate: 02, 13, 16, 17, 20, 21, 22 and the skill's change classifier. Its class is `DOCS_ONLY` plus a `SKILL_REVISION`
