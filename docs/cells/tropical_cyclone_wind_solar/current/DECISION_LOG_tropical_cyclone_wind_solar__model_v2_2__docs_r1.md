# Decision log — tropical-cyclone wind × solar model v2.2

## Decision 1 — a screening curve must produce the requested screening output

Model v2.0 was technically careful but operationally incomplete: five units were numeric, five direct/civil
units were withheld, replacement support had no assembly rule, and full-plant DR and scenario loss were
prohibited. That is not an acceptable end-to-end screening product.

Model v2.1 therefore uses labeled Tier-4 engineering proxies where direct calibration is unavailable. Proxy
grade is carried in every record and output; it is not used as a reason to suppress the result.

## Decision 2 — preserve the correct v2.0 array work

The Perry compatibility record and the four fixed/tracker ordered-state records remain numerically unchanged.
V2.1 adds five site-facility records for foundation, power conversion/collection, GSU/substation, SCADA, and
civil infrastructure.

## Decision 3 — assemble a complete named physical value profile

The caller must explicitly request
`NLR_Q1_2025_UPV_PV_ONLY_2024_USD_PHYSICAL_V1`. It contains 877.7957023626668 2024 USD/kWdc of physical
replacement value. Every direct/civil dollar is attached to a numeric failure-unit DR. Replacement-support
value is allocated once using the value-weighted direct/civil DR.

The output reports:

- physical loss per kWdc;
- physical replacement DR;
- installed-capex physical loss fraction;
- scenario physical dollars when positive `capacity_kwdc` is supplied.

## Decision 4 — retain the real tier boundary

The damage cell still does not compute frequency, EAL, PML, VaR, TVaR, insurance, BI, or downtime. These are
not missing curve outputs; they require Hazard-tier frequency/aggregation or a separate disruption model.

## Decision 5 — keep compound mechanisms separate

V2.1 is tropical-cyclone **wind-only** physical damage. Rain ingress, debris, surge/flood, and tornado loss
remain separate pathways. Their indicators may be carried with a no-double-count acknowledgement, but they
do not silently modify this curve.

## Decision 6 — do not confuse the annual-metric gate with curve availability

Capability schema v3 requires `consumer_annual_metrics.status_before_promotion` to read
`withheld_noncanonical_proposal`. That field governs annual/tail metrics in the downstream consumer; it does
not withhold v2.1 event physical-damage outputs. The capability carries
`EVENT_PHYSICAL_DAMAGE_OUTPUTS_AVAILABLE_BEFORE_PROMOTION` to make that distinction machine-visible. A future
capability-schema revision should replace the promotion-timed name with a clearer consumer-readiness field.

## Decision 7 — promote the tested screening bytes without changing physics

The owner accepted the labeled screening result after the Everglades
current-STORM M0→M4 experiment passed `18 / 18` checks. Promotion changes
governance identity, package paths and the canonical damage-code ID, but not any
curve record, parameter, value composition, scenario calculation or numerical
output. The proposal remains immutable rollback evidence. The current package,
artifact index, changelog, publication manifest and Hazard registry become the
only canonical route.

## Decision 8 — above the approved range, count the event and hold it at DR(2)

*Decided by JL (damage-curve owner), 16 Dec 2026, in answer to SJ's 14 Dec 2026 note "What should happen
above x = 2?". Released as model v2.2. Decisions 1 to 7 above are unchanged from model v2.1.*

### The rule

For demand above the approved range, x > 2:

1. **Count the event.** It is no longer withheld.
2. **Charge it the damage at x = 2** ("hold at DR(2)"). The event keeps its real x.
3. **Each resistance scenario is held at its own DR(2).** Fixed-tilt plant, both axes held:
   lower-resistance 0.94, central 0.80, upper-resistance 0.58.
4. **Flag it:** `ABOVE_APPROVED_RANGE_HELD_AT_DR2`, "above approved range, held at DR(2)".
5. **Label what includes it:** EAL, PML and TVaR that include such events are a "lower bound under the
   approved curve" (`LOWER_BOUND_UNDER_APPROVED_CURVE`).

The rule applies to the fixed-tilt array curves and to the site-facility curves. The tracker curves and the
Perry compatibility curve are unchanged.

### Reasons

| Choice | Reason |
|---|---|
| Count, not withhold | The edge is where the approved range ends, not a physical limit. Each dropped event is worth at least 0.80 of plant value under the curve, so dropping it acts like counting it as zero. It also causes the knife edge SJ found (229 cells). |
| Hold at DR(2), not continue the formula | Above 2, the one thing we can say without a new review is that damage does not fall as wind rises. Holding uses only that. If it is wrong, it is too low, and the label says so. Continuing the formula would stretch a placeholder beyond what was approved, up to near-total loss, and present it as a best estimate. Holding is also continuous at x = 2, which removes the knife edge. |
| Same rule in all three scenarios | One rule keeps the scenarios comparable and continuous at x = 2. Known weakness: the floor is loosest for upper-resistance, whose curve is still rising at 2. |
| Site-facility curves follow | Five of the seven plant units sit on that axis, so the plant figure would still fail above 2 without it. |
| Tracker curves unchanged | SJ did not ask about them and no Hazard run evaluates them, so a change could not be checked. Their axis is a speed ratio, a different quantity. |
| Perry compatibility curve unchanged | Its limits (17.4–39.1 m/s) are where its source data ends, and Hazard does not use it. |
| Interim, not permanent | The rule rests on a placeholder curve. Calling it permanent would suggest something is settled that is not. |

"Lower bound under the approved curve" means a lower bound under our own curve. It is not a measured lower
bound on real damage: every parameter of the curve is a Tier-4 placeholder, inside 0 to 2 as well as above.

### Where the edge at 2 came from

The 0 to 2 range is where the approved, Tier-4 placeholder ends. It is not a physical limit and not an
evidence limit. It came from DP's 12 Jul 2026 `strong_wind_solar` model v2.0 proposal (commit `f8b5ec3`, row
SWS2-P013) and was adopted for this cell on 29 Jul 2026 (commit `4f595e5`) as row `TCWS2-P002`. The word
"elicited" appears in SWS2-P013's reason text, but no elicitation is on record.

### What reopens the rule

The rule is interim and is reviewed at the next model version of this cell, whatever the reason for that
version. Any of these reopens it sooner (also written on row `TCWS2-P002`):

1. field or claims evidence mapped onto x, for example a checked reading of Ceferino, Lin & Xi 2023;
   (looked at on 17 Dec 2026, see the answer to question 3 below: the rule stays for v2.2, and
   upper-resistance is the first scenario to revisit, after the design-wind decision)
2. a formal elicitation;
3. any change to the curve at or near x = 2;
4. PML or TVaR delivered to a client;
5. above-edge loss share beyond the levels in SJ's 14 Dec note (about 4% nationally, 53% in the worst cell);
6. a consumer starts using the tracker curve;
7. SJ's three-scenario run shows a surprise.

### Answers to SJ's five questions (14 Dec 2026)

1. **What is the edge, and where did it come from?** The end of the approved range of a placeholder curve; see
   "Where the edge at 2 came from". Decision `TCWS2-D006` ("unsupported values are null, never zero") is about
   plant units with no curve; it never governed x above 2.
2. **What should a consumer do with events above the edge?** Count them at DR(2), keep their real x and
   frequency, flag them, and label EAL, PML and TVaR that include them. Dropping them is no longer intended.
   This takes effect when a consumer adopts model v2.2; until then it keeps current behaviour.
3. **Is there evidence above 2, and is extending the range worth doing?** Not in this release. Extending
   means reviewing the placeholder parameters, not only the edge. *Updated 17 Dec 2026, replacing the answer of
   16 Dec, which had not checked the paper.* Ceferino, Lin & Xi 2023 was read against the curve on 17 Dec
   ([check](../../../extra/discussion/curve_evidence_review_2026-11/ceferino_2023_check.md)):
   - **Below x = 2** the paper sits between our central and upper-resistance scenarios. Central matches it if
     the sites' design gust is 72 m/s, and is somewhat fragile if it is 63 m/s.
   - **Above x = 2** the paper's failure chance keeps rising. So the hold fits the central scenario, which is
     already at 0.80, but looks too low for upper-resistance, which is held at 0.58.
   - **What it is.** A check only (claim register `TCWS-C006`, `TCWS-C010`): 14 sites, modelled winds, a
     chance of site failure, not a damage ratio. No curve parameter rests on it; all stay Tier 4.
   - **Reopen trigger 1** (a checked mapping onto x) has therefore been looked at. The rule stays for model
     v2.2. Upper-resistance is the first scenario to revisit, after the design-wind decision (HWS-5), because
     that choice alone moves the paper's x by about 30%.
4. **Does the same answer apply to `strong_wind_solar`?** The live convective wind × solar curve (model v1.0)
   has no edge at 2 and is not affected. The unused model v2.0 draft, which has the 0 to 2 range, now carries
   a condition: before promotion, replace "withhold above 2" with "hold at DR(2), flagged".
5. **What would help from Hazard?** The hold-at-DR(2) run for all three scenarios (the note covers central
   only); the share of loss from above-edge events per cell, to watch trigger 5; and a ceiling figure (total
   loss above 2) beside the floor.

### Sources for this decision

- SJ (Hazard), "Hurricane × Solar damage curve: what should happen above x = 2?", 14 Dec 2026, internal note,
  3 pages. Quoted: "every removed event is a near-total loss"; "These are sensitivity runs, not proposals".
  Its loss figures are SJ's and were not rerun here.
- SJ's 2 Dec 2026 review, `aamani-ai/Hazard_Modeling` commit `a367db21`,
  `docs/reviews/2026-11-24_damage_curve_review/2026-12-02_damage_curve_review_pt1.md`, root cause RC-H3:
  "unknowns become lower bounds or unavailable, never $0" (written for flood × substation; JL takes it as
  supporting the hold), and issue HWS-2.
- This repository: commits `f8b5ec3` and `4f595e5`; the model v2.1/docs r2 artifact, from which the DR(2)
  values were recomputed.
- Ceferino, Lin & Xi (2023), *Reliability Engineering & System Safety* 229, 108896 (source `TCWS-S002`), as
  read in the 17 Dec 2026 check linked above. That check read the main text; it did not open the paper's
  supplementary site table.
