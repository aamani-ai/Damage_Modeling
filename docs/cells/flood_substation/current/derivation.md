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

**Rare depth and caps (revised 2026-12-16; FSS-1).** Do not extend the table beyond 10 ft or assume its 15% endpoint is a physical vulnerable-value ceiling. **Today, on model v1.0, the artifact still withholds above 10 ft:** a depth above 10 ft returns no damage ratio, with the code `DAMAGE_DEPTH_OUTSIDE_SOURCE_DOMAIN`. Withheld means unknown, not zero: a consumer keeps the year, its real depth and its probability mass, shows it as unavailable, and never scores it as $0. The earlier sentence here, "Above-domain draws are unknown-response contributions with a tag", let a consumer score those years as $0; it is withdrawn.

**Above 10 ft: the decided floor, and when it applies (decided by JL, 16 Dec 2026).** The rule below is decided but **not yet in force**. It applies once two things have happened, in this order: (1) Hazard's siting fix is in (FSS-2), and (2) a model v1.1 of this cell is released with the rule written into its artifact. Until then the artifact withholds above 10 ft, as stated above.

```text
                 model v1.0 (current)                    model v1.1 (after Hazard's siting fix)
d <= 10 ft       DR(d) = the Hazus table                 the same
d  > 10 ft       withheld: no DR, tagged, never $0       DR(d) >= DR(10 ft) = 0.15, counted, flagged "≥ lower bound"
missing depth    unavailable, tagged                     the same
```

| Symbol | Meaning | Unit |
|---|---|---|
| d | flood depth above station grade at the station point | ft |
| DR(d) | damage ratio: share of the station's replacement value lost | 0–1 |

- **Why count it.** A year deeper than 10 ft is the worst water the station sees. Scoring it as $0 says the deepest floods do no damage. Hazard's 2 Dec 2026 review (FSS-1) found that its branch run did exactly that, and that this page allowed it.
- **Why 15%.** The table never decreases, so damage above 10 ft is at least the 10 ft value. That is all the table supports, and it is a lower bound under this table, not a proved lower bound on real damage. Hazard's review cites Hazus 7.0's wording, "maximum damage at 10 feet", for the same floor (not re-opened here).
- **It is a floor, and probably a low one.** Outside estimates are much higher: Entergy's 2007 hardening study puts a typical substation at 58% at 12 ft and 110% at 16 ft of storm surge (source `SUB-S101`), against this table's 15% at 10 ft. Those are engineering estimates for salt-water surge, not measurements, and they use a different station.
- **Why the siting fix comes first.** Hazard's review found that most years deeper than 10 ft come from stand-in stations placed in river channels (FSS-2). Counting those years at 15% before the siting fix would add loss for stations that should not be there. SJ's order is the siting fix first, then this rule.
- **Why it needs model v1.1.** The floor changes what the damage code returns for the same depth, so under Standard 17 it is a model change, not a wording change. The artifact, capability and known answers of model v1.0/docs r1 are unchanged by this revision (same SHA), and Hazard needs no repin now. Model v1.1 will be a repin for Hazard.
- **Interim.** Even in model v1.1 the floor is interim. It is replaced when the curve is rebuilt from components (RC-D3 in Hazard's review) or qualified deeper-water evidence is adopted.

**Value basis and price year (FSS-11; rule decided by JL, 16 Dec 2026).** The station value, $27,353,236.37, is in 2024 US dollars from the MISO MTEP24 published cost tables, and it stays in 2024 US dollars. Price-year rule: all values in one result share one price year. If Hazard moves plant values to a newer price year, escalate the station value with the same index Hazard uses for the plant values, and state the index and the year beside the result. Until then no escalation is applied. This value is for the 345/138 kV transmission reference station only; it is not a wind farm substation value (FSS-10; see the [flood × wind farm page](../../flood_wind/README.md)).

**Update triggers:** qualified larger-depth or coastal economic response; equipment-local curves and elevations; observed replacement value; improved hazard fields. None is required to produce the owner-selected initial screening grid. The metadata flags travel with every output.

