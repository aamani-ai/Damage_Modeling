---
author: "owner-directed (Divy) · agent-implemented"
created: 2026-10-16
updated: 2026-12-16
status: active
scope: Standalone Substation Flood assembly screening, using existing hazard methods.
---

# Inputs, outputs and consumer qualification

The consumer pins `flood_substation`, `model v1.0`, `docs r1`, bundle-v3 and exact JSON SHA. Supply `sub_peril` and direct `flood_depth_above_substation_grade_ft`. Negative/nonfinite ordinary inputs reject; explicitly missing source values remain unavailable. Supported 0…10 ft demands return the source PWL DR. Above 10 ft the artifact returns null with `DAMAGE_DEPTH_OUTSIDE_SOURCE_DOMAIN`; it does not return a clamped DR.

Use the fixed, separately pinned same-station value. Physical reference, datum and value are not selected by a power-capacity alias. The source-unit identifier retains its historical `FW_` prefix for traceability, not a Wind-only physical restriction.

A downstream annual object may use deterministic DR. It must preserve location selection, native event/year clock, incomplete response/support probability, once-only value caps and fixed-mass TVaR. **The artifact still withholds above 10 ft (model v1.0):** it returns no damage ratio there. Withheld means unknown, not zero: keep the year and its real depth, show it as unavailable, and never score it as $0. A floor has been decided for later (2026-12-16; see derivation, "Above 10 ft"): a depth above 10 ft counted at DR(10 ft) = 15% or more, flagged as a lower bound ("≥"). That floor applies only once Hazard's siting fix is in and a model v1.1 of this cell is released; it is not in force on model v1.0. A missing source depth is a different case: it stays unavailable, and can contribute zero only in the explicitly tagged partial screening product; raw state stays inspectable. No fake kWp normalization is valid for a station. Annual or compound metrics are not emitted by Damage itself.

The station value stays in 2024 US dollars (MISO MTEP24). Price-year rule: if Hazard moves plant values to a newer price year, escalate the station value with the same index, so all values share one year; until then it is not escalated. The value is for the transmission reference station only, not for wind farm substations.
