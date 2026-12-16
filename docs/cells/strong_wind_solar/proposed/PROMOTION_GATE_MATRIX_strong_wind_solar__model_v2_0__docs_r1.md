# Promotion gate matrix — strong_wind_solar proposed model v2.0/docs r1

| Gate | Evidence required | Current status |
|---|---|---|
| Scope/pathway | Convective boundary and neighboring-hazard rejection reviewed | Pass for proposal |
| Architecture | Fixed versus qualified tracker split reviewed | Pass for proposal |
| Axis/bridge | Independent wind/structural review of fixed pressure and tracker Ucrit axes | **Blocked** |
| Parameters | Review T4 medians, beta, hard-zero and state costs; matched evidence or formal elicitation preferred | **Blocked** |
| Dependency | DS2/DS3 salvage bounds and nonterminal-dependence treatment reviewed | Conditional |
| Value | Row reconciliation, site-value requirement and support-once rule pass | Conditional; support rule open |
| Coverage | Foundation/electrical/SCADA/civil remain null | Pass |
| Schemas | Bundle v3, capability v3 and emit v2 formal validation | Pass for proposal |
| KATs | Equation/state/proxy/Ucrit/cascade/value/rejection tests pass | Pass: 6 runtime + 1 loss + 4 loss rejection + 4 pin + 16 contract rejection |
| Workbook | Formula, sheet, visual and ZIP checks pass | Pass: 14 rendered sheets; 14 QA checks |
| Legacy | Current artifact SHA/index/changelog unchanged | Pass |
| Hazard shadow | Exact pathway/architecture/model/docs/schema/SHA dual-read | **Blocked** |
| Hazard event/exposure | Parent event, local zone, compound hail/wind and value/exposure rules validated | **Blocked** |
| Rollback | v1 rollback pin tested | **Blocked** |
| Above the range (added 2026-12-16) | Before promotion, replace "withhold above 2" with "hold at DR(2), flagged" (condition below) | **Blocked: condition not yet applied** |
| Maintainer decision | Explicit promotion approval and atomic registry/index/changelog update | **Blocked** |

Overall promotion status: **blocked**. Research/shadow use may continue with all screening flags; runtime use
must remain on model v1.0/docs r3.

## Condition added 2026-12-16: demand above 2

*Decided by JL (damage-curve owner), 16 Dec 2026, with the hurricane × solar decision on the same range
(`tropical_cyclone_wind_solar` model v2.2, decision 8).*

This draft's artifact says: "fixed tilt: flag above 1.60 and withhold above 2.00; tracker: flag above 1.70 and
withhold above 2.00". Before this draft is promoted, **replace "withhold above 2" with "hold at DR(2),
flagged"**: count the event, charge it the damage at 2, keep its real demand value, flag it, and label results
that include it as a lower bound under the approved curve.

Why: this draft is where the 0 to 2 range first appeared (row SWS2-P013, commit `f8b5ec3`, 12 Jul 2026), and
hurricane × solar took it from here. The range is where the placeholder ends, not a physical or evidence
limit, so the same rule should apply when this draft goes live. Hurricane × solar applied the rule to its
fixed-tilt and site-facility axes and left its tracker axis unchanged; which axes it covers here is settled
at promotion.

Nothing in this draft was edited for this condition: its artifact, known-answer tests and workbook keep their
bytes. **The live curve, `strong_wind_solar` model v1.0, is unchanged.** It has no edge at 2 and withholds
nothing there.
