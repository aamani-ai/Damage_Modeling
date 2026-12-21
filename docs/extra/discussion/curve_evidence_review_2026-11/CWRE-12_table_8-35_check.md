# CWRE-12 — Hazus Table 8-35 check

**Verdict.** Hazus 5.1 Table 8-35 is good **supporting evidence for a positive cost step** between office damage degrees 5 and 6: exterior walls, windows, and doors have a published 12.6% share of two-storey office replacement cost, and degree 6 adds wall damage. It does **not** establish that degree 5 costs 50%, that all 12.6 points are newly lost at degree 6, or that degree 6 costs 60%. Holding the current 50% degree-5 choice fixed, I would test **55–62%** for degree 6, with **60% a reasonable provisional centre**, and grade the chosen degree costs **T4 (THE TEAM's judgment)**. The Hazus shares themselves are **T3 (published proxy)**. Before adopting a number, THE TEAM should check Table 8-36 and justify the degree-5 interior and cooling assumptions for its three-storey steel office.

## 1. Table reading and building height

I read the two images supplied as [Hazus 5.1 Hurricane Technical Manual, Table 8-35, p. 8-55](https://www.fema.gov/sites/default/files/documents/fema_hazus-hurricane-model-technical-manual-5-1.pdf); I could not independently compare their numeric rows against the PDF. The stated shares are read correctly from those images as **percentages of total new building cost**, subject to rounding: roof covering 2.1% + insulation 1.3% + roof decking/framing 1.7% = **5.1%**; exterior walls 8.8% + doors 0.4% + windows/glazing 3.4% = **12.6%**; interior construction **23.0%**; cooling **22.1%**; lighting and power **12.6%**. The printed roofing group is 3.3% although its two nonzero rounded entries sum to 3.4%. Its 1.7% roof structure is listed under *superstructure*, so “roof about 5%” is an analytical grouping, not a printed group total. “Cooling” covers that subassembly's cost allocation; the table does not say that it is all a rooftop plant.

The reference profile in [D-CWRE-01 and -04](../../../cells/convective_wind_real_estate/proposed/DECISION_LOG_convective_wind_real_estate__model_v0_1__docs_r1.md) is **three storeys**, so the two-storey table is only a proxy. The manual's index identifies [Table 8-36 as the five-storey office split, p. 8-56](https://www.fema.gov/sites/default/files/documents/fema_hazus-hurricane-model-technical-manual-5-1.pdf), but I could not open its numeric rows in this session. I therefore cannot honestly give a verified five-storey roof or interior percentage. Geometry suggests roof cost per dollar of whole-building value falls as floors are added, while the aggregate interior remains a large share; those are **inferences, not Table 8-36 figures**. A three-storey check should compare both tables before treating 5.1%, 23.0%, or 12.6% as its own shares.

## 2. How Hazus uses the shares

Hazus's manual index identifies §8.1.7.1 as “Subassembly Cost Ratios” and §8.1.7.2 as “Building Loss Model,” with separate [explicit and implicit building-loss influence matrices, Tables 8-12 and 8-13](https://www.fema.gov/sites/default/files/documents/fema_hazus-hurricane-model-technical-manual-5-1.pdf). Its accessible model overview says: “A majority of the hurricane damage to the interior and contents of buildings results …” It says rain effects are included in the combined damage and loss functions. These are **not** a rule to add every listed cost share at full value whenever a roof lifts. The model links envelope damage to possible interior loss; extent, location, and rain matter. Full 23.0% interior plus full 22.1% cooling after degree-5 roof uplift is an especially strong assumption for a three-storey office. Contents and interruption must also stay outside this structure-only curve.

## 3. Hurricane costs for tornado damage

Using a hurricane-model **replacement-cost split** as a tornado proxy is fair for screening: the value of a wall or ceiling does not depend on the peril. Transferring the **pattern and extent of damage** is less secure. The [EF low-rise-building description](https://www.spc.noaa.gov/efscale/17.html) says degree 5 is “Uplift of lightweight roof structure” and degree 6 is “Significant damage to exterior walls and some interior walls”; neither specifies a percentage of the roof, walls, interior, or mechanical system lost. Hurricane rain can magnify interior loss, but a tornado can also bring rain and debris. [NIST's Joplin tornado investigation](https://nvlpubs.nist.gov/nistpubs/ncstar/nist.ncstar.3.pdf) documents roof, glazing, interior, and water damage together in a large institutional building. That is qualitative support for linked losses, **not an office repair-cost calibration**.

## 4. Degree costs and defensible range

The proposal's [office degree table](../../../cells/convective_wind_real_estate/proposed/EF_DEGREE_OF_DAMAGE_TABLE_convective_wind_real_estate__model_v0_1__docs_r1.csv) assigns 50% to both degrees. [D-CWRE-07](../../../cells/convective_wind_real_estate/proposed/DECISION_LOG_convective_wind_real_estate__model_v0_1__docs_r1.md) takes the **50% Extensive** rung from [Hazus 7.0 §8.1.4.3](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-hutm_06272025_0.pdf); matching an EF description to that rung is THE TEAM's judgment. Table 8-35 gives no event-level 50% estimate. Roof 5.1 + all interior 23.0 + all cooling 22.1 = **50.2%**, but degree 5 does not say all interior and cooling are destroyed. Thus 50% is **plausible as an extensive-damage scenario, but likely high as a direct reading of roof uplift alone**. I cannot decide from these sources whether its expected cost is 50%, too high, or too low across actual buildings.

At degree 6, the new wall damage makes an unchanged 50% hard to defend. A full 12.6-point addition to 50 gives 62.6%, but some windows can already fail at degree 4, some envelope loss may overlap with degree 5, and “significant” does not mean all walls fail. **55–62%** is a conditional sensitivity range if degree 5 remains 50%; **60%** is a judgmental centre, not a FEMA estimate. I would not defend a narrower range or a final value without a three-storey cost split and a documented affected-area assumption. A later degree-5 repricing should prompt a joint degree-5/degree-6 review.

Using the [derivation dossier §9](../../../cells/convective_wind_real_estate/proposed/convective_wind_real_estate_curve_derivation_dossier__model_v0_1__docs_r1.md) formula and the proposed EF speeds and bounds, I independently recalculated the **tornado** curve (percent of structure value; rounded to 0.1 point):

| Gust | Current: degree 6 = 50% | Low: 55% | Centre: 60% | High: 62% |
|---|---:|---:|---:|---:|
| 150 mph | 46.2% | 49.6% | 53.0% | 54.3% |
| 160 mph | 51.2% | 55.4% | 59.5% | 61.2% |
| 175 mph | 61.3% | 65.1% | 68.9% | 70.4% |

## 5. Other public evidence

I found **no public three-storey steel-office dataset** in this check that prices each EF degree by repair part. The [Hazus 7.0 state ladder](https://www.fema.gov/sites/default/files/documents/fema_rsl_hazus-7-hutm_06272025_0.pdf) supports 50% as a broad *Extensive* proxy, not as a roof-uplift observation. [NIST's Joplin investigation](https://nvlpubs.nist.gov/nistpubs/ncstar/nist.ncstar.3.pdf) supports the physical possibility of roof/envelope failure accompanied by interior and water damage, but supplies no comparable office cost ratio. Neither independently confirms 60%.

## 6. Evidence grade and provenance

**T3** applies to Hazus's published subassembly shares and broad damage-state proxy. **T4** applies to transferring those shares from two-storey hurricane offices to this three-storey tornado office, deciding how much of each part fails at EF degrees 5 and 6, keeping degree 5 at 50%, and choosing 55–62% or 60%. This preserves the distinction already stated in [SOURCES_TO_CURVES, “Curves 3a and 3b: office”](../../../cells/convective_wind_real_estate/SOURCES_TO_CURVES.md): “speeds borrowed (T3), costs and onset our judgment (T4).”

**What I verified myself:** the two attached Table 8-35 images and their arithmetic; the local proposal CSV, decision log, source note, and dossier formula; and the recalculated curve points. **What I took from an accessible manual extract or summary:** the Hazus 5.1 index entries for Table 8-36 and the economic-loss sections, and its overview statement about rain entering through roof/opening damage. I did **not** independently inspect Table 8-36's numeric rows or a claims-based office cost dataset.

**Two sentences for SJ.** “JL's 50%-to-50% office plateau omits a cost step for the exterior-wall damage at EF …”
