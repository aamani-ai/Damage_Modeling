<!--
author: owner-directed (DP) · agent-drafted
created: 2026-12-04
updated: 2026-12-31
status: active
scope: Reasoning node — what the evidence-tier system (T1–T4, in use since June 2026) gets right and wrong, and what to change so every curve and every hazard × asset box can say the nature of its support in one word. For JL to rule (J1–J5). Promotion target: docs/plans/damage_curve_dashboard/decisions.md (team view and words) and docs/extra/damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md (the tier rules).
-->

# Evidence tiers: what to keep, what to fix

> **Status: active.** Iteration 1, 4 December 2026, written for **JL** to read and rule. Nothing in the curves,
> catalogue or dashboard has changed. Every number below comes from the scripts in [`evidence/`](evidence/).
> Rulings added 10 December 2026: section 7, with the reasoning in section 8. DP's reply of 16 December 2026 is
> recorded at the end of section 8.

**Starting problem.** At the 3 December Risk Modeling Call the team asked for one plain category per damage curve
that says what its support is (taken from a study, derived, a proxy, or our own judgment). This repository has graded
every curve parameter T1–T4 since 25 June 2026, but nothing turns those grades into one word per hazard × asset box,
so the answer in the room was "everything is derived". The grades themselves say something sharper: **38 of the 51
live or reused curve parts are T4 (our judgment) on shape, one is T2 (published) and none is T1.**

So this is not a new framework. It is a review of the one we have: what to keep, what is weak, and the few changes
that would let it answer the question the team asked.

## The ask, from the 3 December call

Who asked for what (paraphrased from the [Gemini notes](https://docs.google.com/document/d/1JlS7XVlRdr9mQKAqa93rKdAAk0NfdIZUuVJqeLpd1HU),
00:21–00:42):

| Who | What they asked for |
|---|---|
| Prashant | Put each curve in one of about four plain buckets of support, even subjectively, as you work through it. Most will be "derived"; show what sits at each edge, for example a true proxy (a wood pole priced from a metal-pole curve). |
| Shruti | One shared vocabulary for every number we produce (damage, performance, hazard). The modeling team sets the internal categories; what clients see is translated later. |
| Colby | A box such as hail × solar holds many parts. Label it by the part that carries most of the value, and show that only the PV modules have a curve. |
| Sarasi | Two needs: a coarse category for clients, and the detailed internal grade the team uses to know what to fix. |
| Action item | Jung A and Sarasi map our process into the four-tier system. |

## 1. The system as it stands

```text
 parameter                   part                     cell (catalogue)         dashboard tile          box on the platform
 ─────────                   ────                     ────────────────         ──────────────          ───────────────────
 tier T1–T4                  shape tier               shape span / cost span   one word: the           ?  (no rule)
 + source IDs        ──►     cost tier        ──►     e.g. "T3–T4 / T3–T4"  ──► weaker half's   ──►
 + reasoning                 (catalogue rows)         + "partial"              (DCD-D28)
 + update trigger
 116 in 13 live files        51 live or reused        13 live + 3 reused
```

| Piece | Where it lives | Today | State |
|---|---|---|---|
| Four tiers, lower is stronger | [`PARAMETER_TIER_AND_RATIONALE.md`](../../damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md) | T1 claims or field calibrated · T2 public lab, standard or physics · T3 engineering proxy or adjacent evidence · T4 placeholder or expert judgment | in use since 25 Jun 2026 |
| Tier per load-bearing parameter | each curve file's `parameter_tier_table` | 116 parameters, every one tiered, with sources, reasoning and an update trigger | in use |
| Shape and cost graded apart | [`CATALOGUE.md`](../../../cells/CATALOGUE.md) | each part has a shape tier and a cost tier | in use |
| Plain words | [`plain.py`](../../../../scripts/dashboard/dashboard_build/plain.py) | field-calibrated · published · borrowed · our judgment | ruled, DCD-D28 |
| One word per part | [`decisions.md` DCD-D28](../../../plans/damage_curve_dashboard/decisions.md) | the weaker half's word; hover names both halves | ruled 21 Oct 2026, **not reopened here** |
| One word per hazard × asset box | — | the catalogue shows a span ("T3–T4 / T3–T4 · partial") | **missing (J1)** |
| Client-facing word | the platform's tags page | not read: it needs a Google sign-in | **open (J3)** |

## 2. What it gets right — keep

| | What | Why it matters |
|---|---|---|
| R1 | The tier sits on each load-bearing parameter, with its sources, reasoning and update trigger. None of the 116 live parameters is missing a tier. | This is the "detailed internal grade" Sarasi asked for. It already exists; nothing has to be built from scratch. |
| R2 | Shape and cost are graded apart. | They really differ. Wildfire × solar is T4 on shape but T2 on cost; hurricane wind × wind's tower is T3 on shape, T4 on cost. One grade would hide which half is weak. |
| R3 | T3 means "borrowed": a similar asset or a related study, with an engineering step to make it fit. | This is exactly Prashant's proxy bucket (the wood pole from the metal pole). |
| R4 | A T4 number must stay visible and never become a silent default. | The honesty rule the client wording needs. |
| R5 | Plain words already exist and one word per part is ruled (DCD-D28). | The translation for readers has begun. Only the box level and the platform words are left. |

## 3. What is weak — measured

![Damage curves by evidence tier, 4 December 2026](evidence/2026_12_04_evidence_tiers_figure.png)

*The figure as shown in chat on 4 December, built from [`2026_12_04_tier_measure.json`](evidence/2026_12_04_tier_measure.json)
([standalone page](evidence/2026_12_04_evidence_tiers_figure.html)). The bottom panel uses the weaker of the shape and
cost tiers, as DCD-D28 does for tiles.*

| | Weakness | Measured |
|---|---|---|
| W1 | **No word for a box.** Nothing rolls part words up to a hazard × asset box, so a box shows a span or its best part. | Hail × solar's box reads "published" while 33% of plant value is priced on that evidence, 41% is named with no curve and 26% is not named by the cell. |
| W2 | **The four levels collapse into one where the curves are.** | Parameters: T1 1, T2 14, T3 22, **T4 79** of 116. Parts (shape): T1 0, T2 1, T3 12, **T4 38** of 51. |
| W3 | **T4 lumps two different things**: a number we set inside a range a source gives, and a pure placeholder. Prashant's far edge cannot be seen. | 77 of the 79 T4 parameters cite at least one source; 2 cite none (both in flood × substation). Wind × tornado's blade and tower say why: "public sources support form/mechanism, not exact ratio". Splitting by "has a source" separates nothing. |
| W4 | **Coverage is not part of the grade.** A box's word ignores how much of the value has no curve. | Hurricane wind × wind: 17% of value priced (tower, T4); 83% has no curve. |
| W5 | **Recording gaps** that block any rule based on a parameter's role. | 41 of 116 parameters carry no `param_role` (7 of 13 curve files); 4 role names are not in the guide's list; some value shares are "not tiered by the cell" or "owner-approved (no tier code)". |
| W6 | **The grades are not yet read by a person.** | The catalogue says every entry "was drafted by an agent … and has not yet been read by the cell owner or the reviewer". |

## 4. One example, start to finish: hail × solar

| Part | Share of plant value | Shape / cost | What the box should say about it |
|---|---:|---|---|
| PV modules (default 3.2 mm glass, D50 51.6 mm from PVEL lab tests) | 33% | T2 / T2 | priced, published |
| Mounting, foundations, inverters, transformers and substation, SCADA, civil | 41% | — | named, no curve (team view, 1–2 Dec: withheld, or foundations judged no direct damage) |
| Collection cable, grounding, replacement support | 26% | — | not named by the cell's curve file (team view, 2 Dec: collection withheld, grounding no direct damage) |
| **Box today** | | span "T2 / T2 · partial" | reads as "published" |
| **Box under J1 (c)** | | | "33% of value priced on published evidence; 67% not priced" |

Contrast, wind × tornado (`wind_tornado_wind`): blade, tower, nacelle and foundation are T4 on shape, yet every one of
them cites NIST and DOE fragility sources for the *form*. Under J2 (c) the reader would see "our judgment, within a
published form" instead of the same word a placeholder gets.

## 5. Decisions for JL

### J1 · What one word does a hazard × asset box carry?

**In plain words.** Parts already get one word (DCD-D28). A box has several parts and part of its value may have no
curve. What should the box say?

| Box | (a) best part | (b) biggest priced part | (c) value profile |
|---|---|---|---|
| Hail × solar | published | published (modules, 33%) | 33% published · 67% not priced |
| Flood × solar | borrowed | borrowed (modules, 33%) | 62% borrowed · 4% our judgment · 34% not priced |
| Hurricane wind × wind | our judgment | our judgment (tower, 17%) | 17% our judgment · 83% not priced |

**Options**
- (a) The best part's word (close to today). Overstates whenever one strong part sits beside large gaps.
- (b) The word of the part with the largest value share (Colby's suggestion). One word, but hides the unpriced value.
- (c) **A value profile: the share of value under each word plus the share not priced, with (b)'s word as the one-word
  summary.**

**Recommendation:** (c). It is the only option that shows Colby's point (most of hail × solar has no curve) and
Prashant's (where the edges are) at once. Its cost: it depends on each part's value share being right. The value
shares you flagged for convective wind × solar (curve file against the repository) must be settled for that cell
first.

**If chosen:** the dashboard build adds a value-weighted rollup beside the part counts; the catalogue's coverage map
and the team view's box tile show the profile. No curve changes.

**Ruling:** (c), modified: split "not priced" into withheld · no damage expected · support cost. See §8. (JL, 10 Dec 2026)

### J2 · Should T4 be split so the far edge shows?

**In plain words.** T4 holds 79 of 116 parameters. Most are numbers we set where a source gives the form or a range
but not the value; a few are pure placeholders. Should a T4 say which kind it is?

**Options**
- (a) Keep T4 as one level.
- (b) Split by whether the row cites a source. Measured: 77 against 2. It separates nothing.
- (c) **Keep the codes T1–T4 and add one qualifier to each T4 parameter: *bounded* (a cited source gives a number,
  range or bound in the same units and ours sits inside it) or *placeholder* (sources give only the mechanism or the
  direction, or nothing).**

**Recommendation:** (c). It makes Prashant's edge visible without renumbering anything already published. Its cost:
someone reads the 79 T4 rows in 13 curve files. That is the "map our process into the four tiers" action item you
and Sarasi already hold. Not yet known: how many will come out *bounded*. Only that read can tell.

**If chosen:** one optional field on T4 rows in the curve-file schema and the tier guide; the catalogue builder and
`plain.py` gain two phrases ("our judgment, within a published range" and "our judgment, placeholder"). Curves keep
their numbers and versions.

**Ruling:** (c), modified: four kinds (bounded · form only · placeholder · owner rule). See §8. (JL, 10 Dec 2026)

### J3 · Which internal categories go forward for the shared vocabulary?

**In plain words.** Shruti asked the modeling team to propose its own categories; what clients see is translated
later. Our other documents tag numbers [S] sourced, [D] derived and [A] assumption. Which tiers map where?

| Tier | Our word | Proposed shared word |
|---|---|---|
| T1, T2 | field-calibrated, published | sourced |
| T3 | borrowed | derived (proxy) |
| T4 bounded (if J2 c) | our judgment, within a published range | assumed |
| T4 placeholder (if J2 c) | our judgment, placeholder | assumed |
| no curve | not priced | not priced |

**Options**
- (a) Three words only (sourced, derived, assumed); unpriced value is left out of the label.
- (b) **Four words: sourced, derived, assumed, not priced.**
- (c) As (b), but T4 *bounded* counts as derived.

**Recommendation:** (b). T4's own meaning is that no source gives the number, so calling it derived would overstate
it; the *bounded* qualifier carries that nuance inside "assumed". "Not priced" has to be a word of its own, or the
largest share of most boxes disappears. Before ruling, check the platform's tags page
(`asset-analysis-review…/docs/tags`, behind sign-in) for its current word list. Its final words are Shruti's review,
not ours.

**If chosen:** a crosswalk table added to the tier guide; nothing on the platform changes until Shruti's review.

**Ruling:** (b), provisional, with three notes for SM's review. See §8. (JL, 10 Dec 2026)

### J4 · Fix the recording gaps now, or as each cell is next revised?

**In plain words.** 41 parameters have no role, 4 roles are off the list, and some value shares carry no tier. J1–J3
do not need roles (they use the catalogue's part tiers), but a rule based on roles later would.

**Options**
- (a) Backfill all 13 curve files now.
- (b) **Backfill each cell when it is next revised, and list the gaps in the catalogue so they stay visible.**
- (c) Leave as is.

**Recommendation:** (b). Backfilling now means re-releasing 7 curve files with no change in any number. Revisit if a
role-based rule is ruled.

**Ruling:** (b). (JL, 10 Dec 2026)

### J5 · When does a grade count as read by a person?

**In plain words.** Every tier in the catalogue is agent-drafted and unread. Your team view already has one review
per part (green, yellow, red). Should the tier word be part of that review?

**Options**
- (a) Leave tier grades outside the review.
- (b) **A part turns green only once its word (and its T4 qualifier, if J2 c) has been read in the same review.**
- (c) A separate tier sign-off.

**Recommendation:** (b). One review, one colour, no new process; it also answers Sarasi's "where does each curve
stand" from the same screen.

**Ruling:** (b), with two notes: the colour still means "usable"; "read" means checked against written rules. See §8. (JL, 10 Dec 2026)

## 6. Not decided here

- **The platform's final words and where they appear**: Shruti's review of the tags, and Divy's point that the
  platform shows damage under an "under review" tag, with the damage catalogue later in the twin's resilience tab.
- **One meaning of "tier" across the platform**: Hazard uses Tier-O and Tier-P for observed or proxy asset facts, and
  the twin's depth tiers count upward (higher is better). A shared vocabulary may need a different word for ours.
- **The convective wind × solar value-share mismatch** you flagged: Divy's action item, and a prerequisite for J1
  on that cell.
- **Finding better evidence for curves that stay T4** (Sarasi's end goal, possibly with an engineering firm): future
  work, ranked by value at stake once J1 shows it.

## 7. Rulings

| ID | Question | Recommendation | Jung A's ruling | Date |
|---|---|---|---|---|
| J1 | One word per hazard × asset box | (c) value profile, (b) as the one-word summary | (c), modified: split "not priced" into withheld · no damage expected · support cost (see §8) | 2026-12-10 |
| J2 | Split T4 | (c) qualifier: bounded or placeholder | (c), modified: four kinds (bounded · form only · placeholder · owner rule) (see §8) | 2026-12-10 |
| J3 | Shared vocabulary | (b) sourced · derived · assumed · not priced | (b), provisional, with three notes for SM's review (see §8) | 2026-12-10 |
| J4 | Recording gaps | (b) as each cell is revised | (b) | 2026-12-10 |
| J5 | When a grade counts as read | (b) inside the team view's review | (b), with two notes (see §8) | 2026-12-10 |

## 8. JL's response (10 Dec 2026)

Thank you for this. The measurements and the diagnosis hold up, and I agree with R1–R5 and with leaving section 6
open. Below is where I'd draw the lines differently.

**J1 · Split "not priced".** It mixes three things that need different next steps: *withheld* (damage possible, no
curve yet → research), *no damage expected* (judged zero in the team view → nothing to do) and *support cost* (the
12% replacement-support share → DP's decision). Hail × solar would read: 33% published · 50% withheld · 5% no damage
expected · 12% support cost. Clients can see the simpler "not priced" vs "no damage expected". The profile measures
coverage, not loss. Value shares don't need a tier. They should match the value list or carry a written reason.

*Coverage note (added 16 Dec, from DP's reply).* Every coverage figure says whether replacement support is included,
and what assumption puts it there. Hail × solar shows why. Module hardware alone is 33.18% of physical replaceable
value. The hail artifact's Hazard-compatible profile adds 12.17% of replacement support, all charged to module damage
(a T4 allocation), for 45.35%. CONUS Delivery 2 uses the 45.35% profile; Deep uses the 33.18% module share alone. So
the same hail event touches a different share of value in the two runs, and neither figure is wrong as long as it says
which one it is. Sources: [standard 24](../../../contracts/standards/24_asset_to_artifact_mapping_standard.md) (its
hail × solar crosswalk) and the [hail × solar request guide](../../guides/hail_solar_curve_request_guide.md).
Wildfire × solar is a second case. Its curve does price the replacement-support share, on expert judgment (a T4 rule:
support is damaged in the same proportion as the direct and civil equipment, 189.59 of 877.80 $/kWdc of physical
replaceable value). The team view, and so the 4 Dec measure, counts that 12% share as "no curve". It should read
"support cost, priced on expert judgment".

**J2 · Four kinds of T4, not two.** Under bounded/placeholder, 77 of the 79 T4 numbers come out placeholder, and
section 4's wind × tornado example ("within a published form") fits neither. Proposed kinds and counts (updated
16 Dec, see below):

| Kind | Meaning | Count |
|---|---|---:|
| bounded | a source gives the number or a range around it | 2 |
| form only | a source about this asset or how it fails gives the shape, not the number | 20 |
| placeholder | nothing about this asset sets the number | 42 |
| owner rule | a decision by the owner, not a damage estimate (e.g. "freshwater only"); use rule 8 · grade shown 7 | 15 |

Wind × tornado counts as placeholder: its only shape source is a NIST note about buildings, which the 30 Nov review
found never mentions turbines. On 10 Dec this table read bounded 4 · placeholder 40. On DP's point (16 Dec), the two
hurricane × wind farm rows taken from Jaimes et al. (the 90 km/h no-damage speed and the damage-state cost ratios)
move to placeholder, with the note "assumed by the published author": a source states them, but nothing in the source
constrains them. The two bounded rows left are both hurricane × BESS repair costs taken from a related cost benchmark.
Owner rules split in two (DP's second distinction, 16 Dec). The 8 *use rules* decide where or how a curve is used;
they are listed beside the curve and don't count toward its evidence grade. The 7 *grade shown* rows are numbers the
owner chose that change damage or loss; they keep their T4 grade visible and count under the weakest-number rule.
When PR #32's hurricane × solar v2.2 merges, the split becomes 7 / 8. The 15 rows are listed at the end of section 8.

**J3 · Three notes for SM's review.**

1. The platform's measure library already uses T1–T4 with different meanings (its T2 is "observed loss data"; ours
   is lab tests, standards or physics). Our lab-based curves shouldn't end up labelled as loss data.
2. Use "expert judgment" rather than "assumed". It is already the platform's T4 word, and PM preferred it on 4 Dec.
3. "Derived" needs one meaning. PM uses it for anything worked out from sources ("most will be derived"); the
   mapping uses it for T3 proxies only.

**J5 · Two notes.**

1. The colour still means "usable". A low grade alone never stops a part turning green.
2. "Read" means checked against written rules (below). Greens will appear later until the grade pass is done,
   starting with the pilot cells. Today's three green curves (hail × solar modules) get checked when the rule
   starts, so nothing turns yellow.

**Two new rules for the tier guide.**

- **Weakest number.** A part's shape (or cost) grade is its weakest load-bearing number, taken from the default
  curve. Variants and add-ons carry their own grades, and owner rules about use are left out (owner-chosen numbers
  that change loss count, from 16 Dec). This is the same logic as DCD-D28, one level down, and it gives J5 something
  to check against. Example: flood × BESS separate PCS shows T3 because its depth points are borrowed from the solar
  inverter curve, but its entry depth, deep-water and salt-water pieces are all T4 and drive the result. Under the
  rule it becomes T4. On 10 Dec this was the only live part that changes; on 16 Dec it is two (see the tower finding
  below).
- **Copied published curves.** Grade them by the evidence the publisher used, not by the fact that they are
  published (unknown basis: say so, and no higher than T3). The EF-scale damage speeds in convective wind × real
  estate ("expert elicitation") would go from T3 to T4, and the Hazus copies need a check. These sit mostly in the
  real estate proposals, which the 51-part count doesn't include (applied on 31 Dec, section 9).

**How sure.** The T4 counts are a first pass from each row's written reasoning, spot-checked by opening the sources
for the bounded rows, convective wind × solar and wind × tornado. The full mapping with SJ may shift them slightly.
The weakest-number test checked part words only, since 41 numbers lack a shape/cost role (J4).

**DP's response, 16 Dec.** DP agrees with both grading rules (weakest number and the copy rule), with backfilling the
missing records as each cell is revised, with adding grades to the review, with "expert judgment" as the term, and
with leaving the shared terminology open for SM. DP prefers the four kinds of T4, with two distinctions:

1. An assumption made by a published author is not a number constrained by evidence. It counts as placeholder, not
   bounded (applied to the J2 table above).
2. An owner rule about eligibility or use can sit outside the evidence grade. But if an owner-selected number changes
   the estimated damage or loss (an onset depth or speed, a cut-off, a full-replacement choice), its evidence grade
   stays visible.

DP also asked that every coverage figure say whether support is included (the coverage note under J1).

**Tower finding (16 Dec).** The hurricane × wind farm tower showed shape T3 in the catalogue, but its 90 km/h
no-damage speed is a T4 shape number (now placeholder, see J2) on all four tower curve records, the default included. By
the weakest-number rule the tower's shape becomes T4. So the live parts that change under the rule are two, not one:
flood × BESS separate PCS and the hurricane × wind farm tower. Both are applied in the catalogue (17 Dec), whose
shape-and-cost rule now states the weakest-number rule. Applying DP's second distinction to the 15 owner-rule
rows (below) changes no other part, because the other parts those rows touch are already T4.

**The 15 owner-rule rows (16 Dec).** *Use rule* = a rule about eligibility or use, outside the grade. *Grade shown* =
an owner-chosen number that changes damage or loss, so its T4 grade stays visible. Rows are read from the live curve
files on `main` at `758669b`.

| # | Cell · row | What it does | Sort |
|---:|---|---|---|
| 1 | Flood × wind farm · freshwater only | numbers for fresh water only; salt water is withheld | use rule |
| 2 | Hurricane × wind farm · value quarantine | keeps the published value base from being mapped onto today's turbine value | use rule |
| 3 | Hurricane × wind farm · withheld, not zero | parts with no curve report "withheld", never $0 | use rule |
| 4 | Hurricane × solar · hard-zero treatment | zero only at zero wind, no "no damage" band; the low-wind damage comes from the medians, graded on their own row | use rule |
| 5 | Hurricane × solar · scenario loss withheld | loss withheld (main today); PR #32's v2.2 replaces it with the hold-at-DR(2) rule above x = 2, an owner-chosen number that changes loss (grade shown) | use rule |
| 6 | Hurricane × BESS · pressure axis (BW-P01) | x = (event gust ÷ design gust)², the physics definition of the input, not an owner-chosen number | use rule |
| 7 | Wildfire × wind farm · out-of-range input | inputs that are not whole classes, or are out of range, are rejected | use rule |
| 8 | Wildfire × BESS · limits (BWF-P10) | no blanket protection, no default exposed share, no random draw, no leftover zero | use rule |
| 9 | Flood × BESS · entry at 0.30 m | replace once water is above 0.30 m (an onset depth) | grade shown |
| 10 | Flood × BESS · salt water above 0.30 m | full replacement in the salt-water variant | grade shown |
| 11 | Hurricane × BESS · major damage = full replacement (BW-P05) | whole cabinet replaced | grade shown |
| 12 | Hurricane × BESS · destroyed = full replacement (BW-P06) | destroyed unit replaced once | grade shown |
| 13 | Hurricane × BESS · national wind reference (BW-P08) | which design-wind map sets x's denominator; none chosen yet, and the choice will change x | grade shown |
| 14 | Wildfire × BESS · full replacement (BWF-P08) | $1.05M chosen over the $334k and $204k repair options | grade shown |
| 15 | Wildfire × solar · support-cost allocation | support damaged in the same proportion as direct and civil equipment (see the J1 coverage note) | grade shown |

Use rule 8 · grade shown 7 on `main` today; 7 / 8 once v2.2 merges (row 5). The list was rebuilt on 16 Dec from the
10–14 Dec sort of the 79 rows, which was not saved as a file. That sort named "four hurricane × BESS policy choices"
without listing them; they were identified as BW-P01, P05, P06 and P08, the only reading that matches all four kind
counts (the cell's other rows are BW-P03 and P04, bounded, and BW-P02 and P07, placeholder).

## 9. Real estate rows regraded (31 Dec 2026, for DP's review)

The five real estate cells were outside the 51-part count in section 8. Both rules from section 8 are now applied to
their 19 catalogue rows. No curve, cost or binding changes: only the grades and the lines that explain them. Before,
the rows read T2 to T4 on shape and on cost. Now 16 rows read T4 / T4 and the three flood rows read T3 / T4.

| Cell · row | Shape | Cost | What sets the grade |
|---|---|---|---|
| Convective wind · house, warehouse, office | T3 → **T4** | T4 | the EF damage-step speeds are a published expert elicitation (copy rule); reading their bounds as a 90% range and the 96 mph storm-wind onset are T4 too |
| Hail · house roof, office roof | T3 → **T4** | T3 → **T4** | shape: threshold band read as 5% to 95%; cost: building value match |
| Hail · warehouse roof | T3 → **T4** | T4 | the same reading, and full failure at 3.5 in |
| Hail · walls and windows (3 rows) | T4 | T4 | no change |
| Wildfire · house | T3 → **T4** | T4 | the Forest Service response numbers are the publisher's stated assumption (copy rule); shrub as the default vegetation |
| Wildfire · warehouse, office | T3 → **T4** | T4 | they multiply the house response |
| Flood · warehouse, office | T2 → **T3** | T2 → **T4** | shape: Hazus copies of US Army Corps class averages, evidence behind them not found (copy rule: no higher than T3); cost: building value match |
| Flood · house | T2 → **T3** | T2 → **T4** | shape: the original Corps memorandum has not been opened (copy rule); cost: building value match |
| Hurricane · house, warehouse, office | T2 → **T4** | T2 → **T4** | shape: roof or surroundings settings the building profiles do not state are set to the national most-common value; cost: building value match |
| Hurricane · retail | T2 → **T4** | T2 → **T4** | same kind of settings; no Hazard building uses it |

**Two readings to confirm (DP).**

1. **Building value match.** The bindings grade the match between the fixed building value and the source's own value
   basis as T4. It is counted here as part of the cost grade, as flood × substation already does. If it should sit
   outside the grade, cost goes back to T3 for the hail house and office roofs and to T3 for flood (the grade of the
   copied loss ratio). The hurricane rows stay T4, because there the loss ratio carries the shape's grade.
2. **Hurricane settings.** The Hazus loss rows are still T2 (an engineering model by FEMA). What pulls the rows to T4
   is our choice of roof connections, deck fastening and debris surroundings. For the house this moves the answer a
   lot (31.3% against 19.0% at 120 mph in open terrain if code-built). For the warehouse and office its size has not
   been measured here. The office row is not in the curve file's tier table, so it is graded the way that table
   grades the same settings on the other buildings.

**"Old roof deck" on the warehouse.** The catalogue row already says "new or average roof deck", and the live curves use
it. The old wording is only in the released hurricane curve file's own tier table, which still is the v0.1 table and
has no office row. The flood curve file has the same leftover. Both files are pinned by checksum, so the tables wait
for each cell's next docs revision. The catalogue's open items now say so.

J4 (recording gaps), J5 (when a grade counts as read) and SM's wording review stay open.

## Evidence

| File | What |
|---|---|
| [`2026_12_04_tier_measure.py`](evidence/2026_12_04_tier_measure.py) | Read-only: counts parts by tier (catalogue), parameters by tier and role (live curve files), value shares by tier (team view data). |
| [`2026_12_04_tier_measure.txt`](evidence/2026_12_04_tier_measure.txt) · [`.json`](evidence/2026_12_04_tier_measure.json) | Its output on `main` at `5707858` plus the 3 value-basis docs commits. |
| [`2026_12_04_figure.py`](evidence/2026_12_04_figure.py) | Builds the figure fragment from the JSON. |
| [`2026_12_04_evidence_tiers_figure.html`](evidence/2026_12_04_evidence_tiers_figure.html) · [`.png`](evidence/2026_12_04_evidence_tiers_figure.png) | Standalone page (light and dark) and its screenshot. |

Rebuild:

```bash
python3 docs/extra/discussion/evidence_tier_review/evidence/2026_12_04_tier_measure.py
python3 docs/extra/discussion/evidence_tier_review/evidence/2026_12_04_figure.py
```

The standalone page wraps the fragment with the visual-recap skill's `keep_illustration.py`; the PNG is a headless
Chrome screenshot of that page at 760 px, 2× scale.

## Related

- Tier rules: [`PARAMETER_TIER_AND_RATIONALE.md`](../../damage_curve_skill/02_design_guides/PARAMETER_TIER_AND_RATIONALE.md)
- Tier words on the dashboard: [`08_categories_and_construction.md`](../damage_curve_dashboard/08_categories_and_construction.md) (G16) and DCD-D28 in [`decisions.md`](../../../plans/damage_curve_dashboard/decisions.md)
- The catalogue: [`CATALOGUE.md`](../../../cells/CATALOGUE.md)
