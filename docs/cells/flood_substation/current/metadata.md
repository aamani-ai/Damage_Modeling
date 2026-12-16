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

A downstream annual object may use deterministic DR. It must preserve location selection, native event/year clock, incomplete response/support probability, once-only value caps and fixed-mass TVaR. A depth above 10 ft is counted at the edge value, at least DR(10 ft) = 15% of the station value, flagged as a lower bound ("≥"); it is never scored as $0 and never dropped (interim rule, 2026-12-16; see derivation, "Above 10 ft"). A missing source depth is a different case: it stays unavailable, and can contribute zero only in the explicitly tagged partial screening product; raw state stays inspectable. No fake kWp normalization is valid for a station. Annual or compound metrics are not emitted by Damage itself.

The station value is in 2024 US dollars from MISO MTEP24, not escalated.
