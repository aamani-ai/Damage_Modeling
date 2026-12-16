---
author: "owner-directed (Divy) · agent-implemented"
created: 2026-10-16
updated: 2026-12-16
status: active
scope: Standalone Substation Flood assembly screening, using existing hazard methods.
---

# Derivation, scope and seven-step audit

**Change classification:** NEW_CELL_MODEL_RELEASE, model v1.0/docs r1; bundle/capability schema v3 unchanged; portable package remains unreleased. The existing `flood_wind` model and annual withholding are unchanged. This reuses qualified assembly evidence rather than undertaking deferred component research.

| Audit step | Decision / evidence |
|---|---|
| 1. Asset boundary | Existing 150×178 m 345/138 kV AIS reference, two 336 MVA transformers; hypothetical whole fenced station |
| 2. Failure unit | One mutually exclusive source assembly; component systems remain anatomy, never extra curves |
| 3. Denominator | Direct repair/replacement ratio of the same assembly, not outage or full power-plant TIV |
| 4. Value rows | Existing 31-row reviewed binding/crosswalk is inherited byte-for-byte |
| 5. Allocation | $27,353,236.37 fenced assembly; $3,061,823.44 outside/unmodeled; no invented component shares |
| 6. Site adapter | Facility-centre grade depth in ft; no equipment-height subtraction, area multiplier or protection credit |
| 7. Curve and annual use | Exact Table7.9 knots, linear interpolation on 0–10ft; missing/deeper demand remains null. Annual permission is conditional on the downstream consumer proof |

**Source pressure test.** FEMA Hazus-MH2.1 Table7.9 provides identical ESSL/ESSM/ESSH whole-assembly ratios [0,2,4,6,7,8,9,10,12,14,15]% at 0…10ft. The source embeds control-room/switchgear elevation assumptions. The inherited flood_wind dossier records source PDF SHA `476726f194ed7e0702e8d6b47ad62616c8ca78214e56e9efc848f3bd547ae669` and the current Hazus7 disabled-electric-loss warning. No inference of component fragility or current enabled FEMA implementation is made. Existing reviewed source evidence is reused; no new component-calibration search was needed for this scoped change.

**Coastal transfer (SUB-A02, Tier4).** For the first relative grid, apply the same legacy depth-response proxy to a Coastal facility depth within its tabulated range. This is an explicit engineering transfer, not evidence that fresh and saline water cause equal actual damage. Salinity/contamination corrosion, wave loading, scour and debris remain unquantified scope. The numerical output is a depth-only screening index expressed on the station replacement-value basis. It must not be called complete surge loss or a scientifically proved lower bound on real damage. Hazard/source-support zero contributions are an algebraic partial-model convention, not empirical assurance.

**Rare depth and caps (rule changed 2026-12-16, interim; FSS-1).** Do not extend the table beyond 10 ft or assume its 15% endpoint is a physical vulnerable-value ceiling. A depth above 10 ft is counted at the edge value: at least the damage at 10 ft, 15% of the station value. It is flagged as a lower bound ("≥"), never scored as $0 and never dropped. The consumer retains its probability mass and its real depth. The earlier sentence here, "Above-domain draws are unknown-response contributions with a tag", let a consumer score those years as $0; it is withdrawn. The rule is interim: it stands until the curve is rebuilt or its range is extended (see "Above 10 ft" below). Coastal annual occurrence sums are bounded by the station replacement value once; inland retains its existing single annual-maximum object. Use the current CONUS EAL-sum/tail-max composite with its existing non-joint meaning. Cross-hazard Total admission remains separate.

**Above 10 ft: why the edge value, and what it is not (decided by JL, 16 Dec 2026).**

```text
d <= 10 ft     DR(d)  = the Hazus table, linear between knots
d  > 10 ft     DR(d) >= DR(10 ft) = 0.15      counted, flagged "≥ lower bound"; never $0, never dropped
missing depth  unchanged: unavailable, tagged
```

| Symbol | Meaning | Unit |
|---|---|---|
| d | flood depth above station grade at the station point | ft |
| DR(d) | damage ratio: share of the station's replacement value lost | 0–1 |

- **Why count it.** A year deeper than 10 ft is the worst water the station sees. Scoring it as $0 says the deepest floods do no damage. Hazard's 2 Dec 2026 review (FSS-1) found that its branch run did exactly that, and that this page allowed it.
- **Why 15%.** The table never decreases, so damage above 10 ft is at least the 10 ft value. That is all the table supports, and it is a lower bound under this table, not a proved lower bound on real damage. Hazard's review cites Hazus 7.0's wording, "maximum damage at 10 feet", for the same floor (not re-opened here).
- **It is a floor, and probably a low one.** Outside estimates are much higher: Entergy's 2007 hardening study puts a typical substation at 58% at 12 ft and 110% at 16 ft of storm surge (source `SUB-S101`), against this table's 15% at 10 ft. Those are engineering estimates for salt-water surge, not measurements, and they use a different station.
- **Order of work.** Hazard's review puts its own siting fix first (FSS-2: most years deeper than 10 ft come from stand-in stations placed in river channels), then this rule. Until the siting fix, the count of deep years is itself inflated.
- **Machine contract.** The curve artifact is unchanged (model v1.0/docs r1, same SHA): for a single depth above 10 ft it still returns a null DR with `DAMAGE_DEPTH_OUTSIDE_SOURCE_DOMAIN`. This rule tells the consumer what to do with that null in a yearly sum. Writing the floor into the artifact itself is a model change (it would be model v1.1 and a repin for Hazard); it is left for the curve rebuild.
- **Reopen when:** the curve is rebuilt from components (RC-D3 in Hazard's review); qualified deeper-water evidence is adopted; or Hazard's siting screen changes how many deep years remain.

**Value basis and price year (FSS-11).** The station value, $27,353,236.37, is in 2024 US dollars from the MISO MTEP24 published cost tables, not escalated. No escalation rule is applied or implied; a consumer that reports in another price year must say so and state its own escalation.

**Update triggers:** qualified larger-depth or coastal economic response; equipment-local curves and elevations; observed replacement value; improved hazard fields. None is required to produce the owner-selected initial screening grid. The metadata flags travel with every output.

