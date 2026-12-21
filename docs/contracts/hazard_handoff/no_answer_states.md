<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: proposed
scope: What it means when a damage curve gives no number, in five states decided by cause, and what the receiver does with each when it totals, averages or ranks. The Damage half names what files and evaluators already do; the Hazard half is a proposal and binds nothing until Hazard agrees (plan gate G2). No schema, artifact, code or pin changes.
-->

# The states of "no answer"

**No number is never zero.** When a curve gives no number, one of a few different things has happened, and the
receiver should treat each differently. Zero is an answer: a part was reviewed and judged not to be damaged. Support
cost is not a gap either: it never has a curve of its own, and is shared out after the damage is known.

**Why this page exists.** Several cells' hand-off notes say "null is not zero", each in its own words, and no page says
it for all of them. In between, one consumer run scored withheld years as $0. For that one cell it was put right on
2026-12-16 (`FSS-1`, [flood × substation](../../cells/flood_substation/current/derivation.md)): *"Withheld means
unknown, not zero."* This page **proposes** the same rule for every cell. Where Hazard's half would live is
[its event and loss contract](https://github.com/aamani-ai/Hazard_Modeling/blob/main/docs/hazards/_framework/m0_m4_event_loss_contract.md).

## Which state is it? Ask in this order; the first yes wins

**First: did a number come back?** If so, it is an answer. Use it under its stated conditions. If it rests on a stand-in,
such as an assumed trait, an unknown condition, or the curve's last value held beyond its range, its state is
**default applied**. Only when no number came back, go on:

| | Ask | State | Codes in use today, for example |
|---|---|---|---|
| 1 | Did the file, its checksum or the code itself break? | **Failed** | `ARTIFACT_PIN_MISMATCH`, `CURVE_PAYLOAD_INVALID` |
| 2 | Is the request itself wrong: an identifier that does not exist, a negative depth, a wrong unit? | **Refused** | `PATHWAY_ID_UNKNOWN`, `FAILURE_UNIT_ID_UNKNOWN`, `AXIS_VALUE_INVALID` |
| 3 | Could the curve answer, if the consumer supplied something it left out? | **Waiting** | `PATHWAY_ID_REQUIRED`, `VERTICAL_DATUM_REQUIRED` |
| 4 | Otherwise: a good, complete request that the curve does not reach | **Withheld** | `NO_RUNTIME_CURVE_FOR_PATHWAY_UNIT`, `DAMAGE_DEPTH_OUTSIDE_SOURCE_DOMAIN`, `TURBINE_ARCHETYPE_UNSUPPORTED` |

With a number, the flags to look for include `DEFAULT_SELECTOR_USED`, `UNKNOWN_CONDITIONER_STATE` and
`ABOVE_APPROVED_RANGE_HELD_AT_DR2`.

**A real asset the curve was not built for is withheld, not refused.** Nothing is wrong with the request, and asking
again under a supported type would give a wrong number.

**Read the cause, not the code, the status or the way it arrived.** None of them settles the state today:

- `AXIS_OUTSIDE_VALID_RANGE` is used both for a negative input (refused) and for one beyond the curve (withheld),
  even inside one evaluator.
- A name ending in `_REQUIRED` usually means waiting. In some files it names a model nobody has built, such as
  `TRANSFORMER_MAIN_AUXILIARY_STATE_MODEL_REQUIRED`. The consumer cannot supply that, so it is withheld.
- The status `conditional` usually comes with a number, in most live files. It is not "waiting".
- Any of the four can arrive as an error raised by the code. Waiting and withheld can also arrive as the status
  `withheld` ([standard 21 §7](../standards/21_capability_and_cap_binding_standard.md)).

## What the receiver does — proposed for Hazard

| State | One event | A yearly total or average | A ranking or a map |
|---|---|---|---|
| **Failed** | Stop that cell and report the error; other cells go on | None until fixed | None |
| **Refused** | Fix the request and run again. It is a fault in the call, not a fact about the site | None until fixed | None |
| **Waiting** | Hold the event and ask for the named input | None until supplied | None |
| **Withheld: the event is beyond the curve** | Keep the event, its real intensity and its probability. Record the loss as unknown | The yearly figure is **withheld**. A partial total may be shown beside it (below), with the share of *probability* withheld | Never on the partial total alone. Rank only where the order holds both with the withheld losses at nothing and with them at the covered parts' full value |
| **Withheld: the part has no curve at all** | Answer for the parts that have one; name the part left out | Report it as the loss *of the covered parts*, with the share of *value* they make up | Only between sites with the same parts covered |
| **Default applied** | Use the number and keep its flag | Report it with the share of the *loss* that rests on a default, **and any label the cell requires**, such as "lower bound under the approved curve" | Rank, with the same share shown. **Where the label says lower bound, rank as for withheld** |

The two kinds of withheld are kept apart because nearly every plant has some part without a curve. Counted as one,
every event would be withheld and nothing could ever be compared.

### The partial total

[The reporting rule](../../extra/damage_curve_skill/04_validation_qc/REPORTABILITY_RULES.md) says not to replace a
withheld metric with a caveated number. So a partial total never takes the yearly figure's place or name. It is a
separate line, built one way: every simulated year stays in the denominator; a withheld *loss* adds nothing, while known
losses in the same year, or in the same event for other parts, still count; and the withheld share is printed with it.

**It may be written "≥" only when all of these hold:** no loss can be negative; no number in it could be too high,
whether set high on purpose or resting on an assumed trait; no refused, failed or waiting event is left in it. It is
then a floor *under this curve*, not a proved floor on real damage. It is never a floor for a difference, such as loss
before a measure minus loss after.

**An example, with invented numbers.** In 100 simulated years a site has 10 flood years. Six are inside the curve's
range and cost $1m each; four are deeper than the curve reaches.

| Written as | Reads | Right? |
|---|---|---|
| Withheld years scored as zero | "$60k a year" | No. It looks complete |
| Withheld years dropped | $6m ÷ 96 = "$62.5k a year" | No. The deepest years have vanished |
| **By this page** | "Yearly loss withheld. Partial total ≥ $60k a year; 4% of years withheld, all of them the deepest" | Yes |
| If the released file carries a floor | The four deeper years count at the curve's last value, here $1m: "≥ $100k a year" | Yes, and more useful |

Against a drier site at $70k with nothing withheld, the first two put this site second. The third says the order is
unknown. The fourth settles it. Against a site at $120k, even the fourth does not: a floor says how low, never how high.

**A floor is used only if the released file carries one.** For flood × substation one has been decided for later and
is not in force: the released file still withholds.

## Where a withheld response already adds zero

Three released arrangements do this openly, inside products marked as incomplete. This page changes none of them; it
asks that no fourth be added without the owner's ruling.

| Cell | What adds zero |
|---|---|
| [Flood × substation](../../cells/flood_substation/current/metadata.md) | A *missing source depth*, tagged `INCOMPLETE_SUPPORT_ZERO_CONTRIBUTION_TAGGED`. A depth beyond the curve does not |
| [Convective wind × substation screening](substation_convective_wind_screening_v1/README.md) | The responses it leaves out |
| [Hurricane × wind farm](../../cells/tropical_cyclone_wind_wind/current/README.md) | A band of wind speeds the source does not cover, flagged `SCREENING_TRANSITION_BAND_ASSIGNED_ZERO` |

## What is not settled

- **Hazard's half.** To be agreed with Hazard's owner, then written in Hazard's own contract. This page would then
  point to it.
- **Four older files beyond their range.** `hail_solar`, `flood_solar` and `strong_wind_solar` say *clamp or warn*, and
  `wind_tornado_wind` says *warn*. "Clamp" holds the last value; "warn" lets the formula run on. The reference
  evaluator does one or the other and raises no flag. It matters for flood: at the end of its stated range the cable
  curve is at 65% damage and the foundation curve at 35% and still rising. Until each cell is revised, treat a number
  beyond the stated range as *default applied* and flag it. The question is
  [G3 in the plan](../../plans/damage_method_current_telling/README.md#owner-gates-open).
