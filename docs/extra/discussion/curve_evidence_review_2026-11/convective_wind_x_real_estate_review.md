# Convective wind × real estate — evidence-completeness review

**Verdict: yellow.** THE TEAM's proposed v0.1/docs r1 package is traceable and unreleased, but its six structure-damage curves are an expert transfer from the Enhanced Fujita (EF) scale, not a fit to observed gusts and repair-cost ratios. The hard zero for straight-line wind through 96 mph conflicts qualitatively with documented lower-speed damage. No independent paired wind, building, and cost sample is available here to quantify the error or refit the curves.

## Sources found versus used

- **Used:** [Texas Tech EF report](https://www.depts.ttu.edu/nwi/pubs/fscale/efscale.pdf), FR12 house, MBS metal building, and LRB low-rise building damage indicators; [FEMA Hazus hurricane technical manual](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-hutm_06272025_0.pdf) 2/10/50/100% state-cost ladder; Hazard gust fields and reference building budgets described in [the cell's source map](../../../cells/convective_wind_real_estate/SOURCES_TO_CURVES.md). THE TEAM assigns the EF damage-to-cost mapping, a 90% lognormal reading of EF bounds, and the 96 mph straight-line onset.
- **Unused direct-source detail:** Texas Tech Appendix B gives the six experts' individual estimates and their SD for each EF degree of damage. These could inform epistemic spread, but they are not independent field observations or a sample of building losses.
- **Blind field evidence:** [NWS 2004 Iowa microburst survey](https://www.weather.gov/media/dmx/SigEvents/2004-05-17-Damage-survey.pdf) describes a brick house with window and displaced-roof damage under a maximum wind *estimated* around 80 mph. [NWS 2011 Alabama straight-line survey](https://www.weather.gov/bmx/event_04272011amstraightline) describes roof damage to apartments and homes at estimated 80–100 mph. Neither supplies matched instrument gusts or repair costs. [NWS's EF explanation](https://www.weather.gov/oun/efscale) states EF gusts are estimates inferred from damage and vary with height and exposure.
- The cell's own [NRI check](../../../cells/convective_wind_real_estate/proposed/NRI_CHECK_RECEIPT_convective_wind_real_estate__model_v0_1__docs_r1.json) reports storm-wind annual loss 13–35× NRI and tornado annual loss 0.11–0.26× NRI. Different exposure, frequency, and building bases prevent attribution to the curve alone.

## Labels and source meaning

I found no confirmed mistranscription of the governing EF tables. The EF report's expected, lower, and upper speeds are expert estimates, and the source-to-curve text should distinguish them from measured gusts and from observed damage ratios. Its phrase “every dot sits at a published gust” can mislead: published speeds define distribution locations; cost heights and shape are THE TEAM's choices. The EF LRB chart appears to differ by 1 mph from its table at DoD4 and DoD7 upper bound; the package follows the table. The tornado Hazard input uses an EF-category midpoint, itself inferred from damage, so using the resulting damage prediction as validation against EF-rated events risks circular reasoning. The source map documents the 10 m/open terrain versus EF point-of-damage exposure mismatch, but no conversion is applied.

## Fit and field check

The companion [CSV](convective_wind_x_real_estate_review.csv) compares each artifact curve with all 25 EF degrees of damage for both pathways, plus field/guidance examples. I independently interpolated the artifact's piecewise points. These are **internal mapping differences**, not residuals against independent repair observations: the assigned cost ratio is THE TEAM's translation of an EF description. At 80 mph all three straight-line curves return zero while the tornado curves return about 1.5–1.8% and the Iowa survey describes house damage at an estimated 80 mph. At 96 mph the straight-line curves are still zero while tornado outputs are about 4.5–7.1%. At 100 mph, straight-line outputs are about 1.3–2.7%. NWS field reports indicate the zero cutoff may be too high; their winds were mostly damage-inferred, and their building types and exposures do not provide a like-for-like quantitative fit.

## Actions

**Quick documentation fixes:** label EF gusts as damage-inferred expert estimates, label all cost mappings/spread/onset as THE TEAM assumptions, and describe the NRI discrepancy without assigning a single cause. State explicitly that no measured wind-plus-repair-cost validation exists. Keep the cell marked proposed/unreleased.

**Refits possible now:** a documented sensitivity curve can soften the 96 mph straight-line cutoff, and Appendix B's expert estimates can support a spread sensitivity. Such curves remain assumption-based; do not call them calibrated. Compare house, warehouse, and office sensitivities at the same 80–120 mph grid and at the relevant reference-building value basis.

**Research/data needed:** JL/DP/SJ can seek event-level measured gusts at buildings plus building attributes, repair scopes, and replacement costs; verify the Hazard wind-field height/exposure conversion and tornado EF midpoint use; reconcile NRI's peril, exposure, and frequency definitions before treating its annual-loss gap as a curve finding.

## Pages still to check

FEMA Hazus manual pp. 8-15 and building-state tables in a directly rendered PDF; Texas Tech Appendix B individual-expert chart/figures as a visual check; Hazard consumer's actual pinned inputs and reference budgets; NWS event photographs at full resolution; independent measured-gust/repair-cost field dataset if available. No archived yearly page was identified for this cell.

## Verification boundary

Coordinator read the cell's README and source map, NWS EF explanation and Iowa report, and independently interpolated all CSV artifact values. Researcher A checked the Texas Tech source tables and Appendix B, the Alabama survey, and package labels. Full FEMA PDF rendering and a consumer-run check remain open. The CSV's cost comparison is to THE TEAM's assignments, not observed losses.

## Follow-up, 2026-11-30

Fresh Researcher B subagents were started for all three types, but the shared subagent workspace rejected them for exhausted credits. The coordinator used the skill fallback and repeated blind primary-source searches before returning to the report.

| Building type | Confidence | Main issue |
|---|---|---|
| Residential (RE_RES_SFD_1S_SLAB) | red | FR12 gusts are expert, damage-inferred values reversed into repair ratios; the 96 mph zero misses lower-speed roof/window damage. |
| Industrial (RE_IND_WAREHOUSE) | red | MBS is broadly appropriate, but six-expert gusts plus assumed cost states do not measure warehouse repair/RCN. |
| Commercial (RE_COM_OFFICE_3S_SLAB) | red | LRB spans one to four storeys and is not office-specific; no measured gust-plus-office-cost sample supports the onset. |

Texas Tech Appendix B is verified as six individual expert estimates. First-visible-damage means are about 65 mph FR12, 66.7 mph MBS and 67.5 mph LRB. They are not instrument readings. The artifact maps qualitative DoDs to THE TEAM's 2/10/50/100% cost ladder, assigns spread, and forces straight-line zero through 96 mph. The existing CSV already checks every FR12/MBS/LRB DoD and the NWS lower-speed examples.

One onset is unsupported across the three types. It is an operational assumption placed after three different DoD sequences. A type-specific sensitivity is possible now, but no type is calibrated. Residential has more field descriptions; industrial and commercial have materially less evidence and no compatible repair-cost data.

Hazard serves strong-wind, tornado and combined views for all three profiles. The returned/current Damage identity is CONVECTIVE_WIND_REAL_ESTATE_EF_SCREENING_V0_1, so the named version aligns, although Damage still calls it unreleased and the consumer catalog does not expose the copied artifact hash. Open checks are the exact hash, 10 m/open-terrain conversion, and any independent measured-gust/repair-cost sample.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/convective_wind_real_estate/proposed/convective_wind_real_estate__model_v0_1__docs_r1__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| House (straight-line from 96 mph, tornado) | `CWRE_RES_EF_FR12_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | FR12 gusts are six-expert, damage-inferred values reversed into a 2/10/50/100% cost ladder; the 96 mph zero misses lower-speed NWS roof/window damage (first visible damage ~65 mph) (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Warehouse | `CWRE_IND_EF_MBS_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | MBS broadly fits, but expert gusts plus assumed cost states do not measure repair/RCN; same unsupported 96 mph onset (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |
| Office | `CWRE_OFF_EF_LRB_*` | 🔴 | 1.0 of structure RCN vs reference profiles: structure RCN; $/floor area still open | 🟡 | 🔴 | LRB spans 1–4 storeys, not office-specific; no measured gust-plus-cost sample (Follow-up table). Value: Share is 100% by definition; the per-area RCN budget is open/consumer-qualified, so dollars are not yet checked. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| One 96 mph straight-line onset across three different DoD sequences | Unsupported for every type | all types |
| Qualitative DoD mapped to THE TEAM's 2/10/50/100% cost ladder with assigned spread | Cost basis T4 | all types |
| 10 m / open-terrain gust conversion unverified; consumer hash not exposed | Input basis | all types |
| House shifted off foundation priced at 50% (100% adds 16 points at 120 mph) (catalogue) | Cost choice | house |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.
