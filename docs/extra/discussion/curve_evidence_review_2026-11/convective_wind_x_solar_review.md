# convective_wind × solar: evidence-completeness review

**Cell in repo:** `docs/cells/strong_wind_solar` (catalogue entry `strong_wind_solar`, hazard "Convective wind")
**Live curve reviewed:** model v1.0, docs r3, artifact `current/strong_wind_solar__model_v1_0__docs_r3__curve_artifact.json` (SHA `832f47…f1855ca`). The non-canonical v2.0 proposal in `proposed/` was checked briefly.
**Run:** track wind, 30 Nov 2026. Coordinator plus Researcher A (full review, one rework round) and Researcher B (blind search).
**Data file:** `convective_wind_x_solar_review.xlsx` (sheets Fit, Data, Sources_A, Sources_B, Label_mismatches, Coordinator_checks, Pages_to_check).

---

## 1. Verdict: red

The live curve has no empirical anchors. Every threshold, midpoint, slope and cap is a T4 judgment, and the repo says so. That alone would be yellow. It is red because the curve's hard zero (no damage below a demand ratio of 0.70) **contradicts the cell's own cited sources and every documented convective failure we found**:

- Two of v1's own sources report failures below design wind. The CPP 2015 paper says failures happened "in code-compliant structures" at wind "significantly less than design". The Feb 2023 storm-resilience report (v1's `NREL_STORM_RESILIENCE`) records a total loss at 104 mph against a 145 mph design.
- In field cases, plants failed at gusts of 21–31 m/s (46–70 mph): Oakey 2, Prescott, the 2022 tracker failure case and (doubtfully) Lamar County. At the default 120 mph design gust these sit at a demand ratio of 0.15–0.35, where v1 returns exactly zero for every part.
- At the default inputs, the onset is about 98 mph for trackers and 100 mph for fixed tilt.

The one convective loss with a damage share is the Descartes Texas derecho: over 100 mph, 20% of panels broken, 20% of insured value. v1 gives 0.8% of value unless the plant's design gust was 95–111 mph or lower. The curve does not have the shape the evidence shows. Damage is not near zero until about design speed and then steep. It is a low, real chance of failure well below design, mainly from flexible trackers, galloping and weak fasteners.

## 2. Sources found vs sources used (gap list)

The live curve uses 6 source IDs in the artifact (9 rows in the workbook Sources sheet). All of them are qualitative: mechanisms, axis physics, standards and scope. None supplies a number the curve uses. The researchers found 50 (A) and 75 (B) sources, with large overlap.

**Unused sources that matter most.** Grep confirmed none of these appears in v1. Those marked † appear only in the v2 proposal register.

| Source | What it gives | Why it matters |
|---|---|---|
| IEA PVPS T13-33:2025 §3.2.2 † [verified] | Straight-line 22–28 m/s damaged fixed-tilt and tracker plants, "notably lower than typical project design wind speeds"; Oakey 2 at 21 m/s; GCube 2018–2023: non-hail severe weather < 10% of incurred losses | Contradicts the hard zero; gives an insurer scale check |
| LBNL/NREL/Sandia 2021 weather-impacts report p.24, p.35 [verified] | Prescott AZ ground array "completely destroyed" at 70 mph recorded within feet; back-of-module clamps failed at 70 mph | Clean fixed-tilt convective failure point with on-site wind |
| Descartes straight-line wind case study [verified text] | TX derecho > 100 mph; 20% panels shattered; $30M on $150M insured value; output −40% for 3 months | Only convective loss with a damage share. Caution: labelled "case study example" on a sales page, no year or place |
| 2022 tracker failure case (Eng. Failure Analysis 135) † [repo summary; paywalled] | One flat tracker destroyed by torsional galloping, nearby station ~16.7 m/s | Galloping failure far below design |
| RELX/SDG page on the same Queensland storm [A verified] | 1P tracker in stow had no damage; 2P tracker failed at ~74 km/h | 1P/2P split matters more than stow credit |
| FM DS 7-106 (2026) † [repo summary] | Stow trigger 25% below the tested instability speed | Gives a per-system reference speed that v1 lacks |
| AXIS solar claims page (2019–2025) [A verified text; charts are images] | Strong wind 23% of solar nat-cat claims by count, 45% by value. Pools named storms, convective storms and sandstorms, globally | Scale check only; conflicts with GCube's < 10% |
| NREL TP-78588 (2020) insurance report [A, B verified] | Wind 32% of 15,128 claims; mostly residential | Not utility scale; context only |
| LBNL 2026 bolted-joint report p.6 [A verified] | "nearly all PV bolted joint failures occurred at less than the design wind and snow loads". Based on interviews (17,000 systems, 80 failures) | Supports a below-design failure tail; weak (attributed, not measured) |
| DOE/FEMP–GSA Feb 2023 storm-resilience report [verified] | St Croix total loss at 104 mph vs 145 mph design; perimeter loads about 2× interior | Cited by v1, but its numbers are not used. Hurricane |
| Hurricane fragilities and surveys: Princeton 2023 fragility paper, NREL Guam 2024, RMI Solar Under Storm III 2025, kWh Analytics Resilient Power Report 2025 [A/B] | Ground-mount median ~90 m/s; Guam 0.18–0.25% of modules; Mayreau ~69% of modules damaged though "built to 180 mph" | v1's scope text includes hurricane, so these are fair checks. Reuse them for tropical_cyclone_wind × solar |
| Tracker aeroelastic studies (CPP 2015 torsional, 2024–2025 wind-tunnel and field papers, 2025 downburst-on-tracker test) † | Critical speeds by system and tilt; downburst load histories | v2 uses them for its axis; v1 uses only the mechanism |

**Search gap in both versions.** The v2 search log lists labs, standards and journals but no insurer or claims sources. That is why kWh Analytics, GCube, AXIS, Descartes and the NREL insurance report are missing from both v1 and v2.

## 3. Label errors

17 items are in the Label_mismatches sheet. The main ones:

1. **Source IDs don't link (LM04).** The artifact cites `WIND_PRESSURE_PHYSICS`, `CPP_PV_WIND_LOAD`, `SOLAR_WIND_VALUE_BREAKDOWN`, `CPP_TORSIONAL_TRACKER`, `DOE_FEMP_SEVERE_WEATHER_PV` and `NREL_STORM_RESILIENCE`. The workbook uses other IDs (`SRC_…`), and two of the artifact IDs have no source row at all. [coordinator confirmed]
2. **Scope label conflict (LM07).** The v1 README and dossier say "straight-line / hurricane / derecho-style gust loading". The catalogue says "Convective wind", and a separate tropical_cyclone_wind × solar cell exists, so hurricane wind could be priced twice or by the wrong cell.
3. **v1 source described wrongly (LM06, LM17).** The source is described as general high-wind mechanism evidence published by "NREL / OSTI". It is actually the Feb 2023 DOE/FEMP–GSA hurricane case study by NREL, LBNL, Jacobs and HDR. The link works (coordinator opened it). Its one hard number, failure at 104 vs 145 mph, is not used.
4. **The V² bridge is tagged T2 on a source that warns against it (LM08).** The artifact tags the speed-squared bridge T2 and cites the CPP 2015 paper. That paper says dynamic loads can be "2–10 times greater than the static loads" for low-damping trackers. [coordinator verified]
5. **Any stow gets credit (LM09).** v1 gives a 0.80 multiplier for any stow. The CPP 2015 torsional paper finds instability "below 40 m/s if stowed flat". [A verified]
6. **Height and averaging basis not stated (LM15).** The event gust is labelled "at array height". The design gust has no stated basis, and ASCE 7 design speeds are 3-s gusts at 10 m, Exposure C. Nothing in v1 stops the two from being mixed. The CPP paper's own example shows the gap is large: 50 m/s at 10 m is about 25 m/s hourly mean at panel height. [coordinator]
7. **Workbook mounting and stow logic (LM11, LM14).**
   - Dashboard!G7 reads mounting type instead of stow state. This is already known, but it also gives fixed-tilt plants stow credit.
   - Total loss always adds both the tracker (8%) and racking (6%) buckets, so mounting type changes nothing else.
   - Workbook only: the runtime evaluator takes the multiplier from the caller. [coordinator]
8. **v2 register errors (LM01–LM03, LM13).**
   - The LBNL 2021 report's first author and subtitle are wrong.
   - "22–28 m/s cases" should read Oakey 21 m/s and Lamar ~22 m/s; 22–28 m/s is IEA's general range sentence.
   - The Lamar $30M figure is cited by IEA to reference [56], which is a Texas *hail* loss article. The repo already flags it as uncertain, and this confirms why. [coordinator verified in the PDF]
9. **Minor.** Workbook notes say "below modeled onset" below R 0.75, but the module and SCADA curves start at 0.70 (LM16). The DOE/FEMP living page is cited with no access date (LM12).

## 4. Contradictions from the fit check

Fit sheet: 21 data points × design gusts × variants = 150 rows. The coordinator recomputed all 150 from the artifact parameters, and all match.

| Point | Wind (as reported) | Observed | v1 at 120 mph design | Verdict |
|---|---|---|---|---|
| Oakey 2, 2P tracker, Oct 2018 | ~21 m/s (46 mph) gust | ~2,000 modules on damaged trackers | 0 | Contradicts the hard zero |
| Prescott AZ fixed array | 70 mph, on-site | Array destroyed | 0 (R ≈ 0.34–0.39) | Contradicts |
| 2022 galloping case | ~16.7 m/s, nearby station | One tracker destroyed | 0 | Contradicts (wind value unverified) |
| Lamar Co. TX, Mar 2023 | ~22 m/s | ~$30M (source doubtful) | 0 | Contradicts if real; needs a human look |
| Descartes TX derecho | > 100 mph | 20% of panels; 20% of insured value | 0.8% of TIV (default stow); 9.4% unstowed at edge; 0 stowed | Under-predicts unless design ≤ 95–111 mph |
| St Croix fixed (hurricane) | ~104 mph vs 145 design | Total loss | 0 at its own design | Contradicts |
| Mayreau (hurricane) | ~165 mph (from category) vs 180 design | ~69% of modules damaged | module DR 0.07–0.20 | Under-predicts (n=1) |
| Guam ground (typhoon) | 140–180 mph | 0.18% of modules | 0 at site design; 62% if the 120 mph default is used | The default design gust can grossly over-predict |
| Queensland 1P in stow; Canastota EF1 at 100 mph | as reported | No or nearly no damage | 0 / small | Consistent (no-damage checks) |

**Reading the misses.** Each point is a single site, so no one point proves a slope. But several independent below-design failures, including one from the cell's own source, are enough to reject an exact zero. The pattern is two-sided:

- The curve misses low-wind failures of vulnerable systems (2P trackers, weak fasteners).
- With an unsuitable default design gust it can over-predict for robust plants (Guam).

## 5. Field check

- **Insurer scale.** GCube's 2018–2023 data, via IEA, put all non-hail severe weather below 10% of incurred solar losses. AXIS puts strong wind at 45% of value, but that pools hurricanes, convective storms and sandstorms worldwide. Neither gives a convective share for utility plants, and the two disagree, so they can only bound plausibility.
- **Default case.** v1 loses 16% of the physical base at a gust equal to the design gust (120 mph, default stow and edge multipliers). That is high for a code-designed plant at design wind, but low for vulnerable trackers at much lower winds. The default is not calibrated in either direction.
- **Default design gust.** The v1 cited CPP 2015 paper says ground mounts are usually designed to Risk Category I, which means lower design speeds than many sites' 120 mph. So the default inflates the denominator for many plants and pushes onset even higher.
- **Variants.**
  - Stowed vs unstowed changes R by a factor of 1.56 (0.80 vs 1.25). The field evidence points instead to 1P vs 2P and stow angle, which v1 lacks.
  - Edge vs interior uses 1.15. The St Croix modelling shows perimeter loads about 2× interior, more than 1.15 allows.
  - Fixed tilt gets the same curves plus a tracker bucket in the workbook (LM14).
- **v2.0 proposal.** Its separate tracker axis (local gust over the system's own critical speed) can reach low-wind galloping failures, and it is the right direction. It still uses no insurer, claims or module-test outcome data. All its numbers are T4, and it carries the register errors in §3.

## 6. Findings sorted

**(a) Quick documentation fixes**

1. Make artifact source IDs match the workbook. Add source rows for `WIND_PRESSURE_PHYSICS` and `SOLAR_WIND_VALUE_BREAKDOWN`.
2. State the hazard scope in one place. Either convective only (matching the catalogue) or convective plus hurricane, and if the latter, say how overlap with tropical_cyclone_wind × solar is avoided.
3. Re-describe `NREL_STORM_RESILIENCE` correctly: Feb 2023, DOE/FEMP–GSA, multi-organisation, hurricane case study. Note its 104 vs 145 mph failure.
4. Add a plain caveat to the dossier: v1's own sources report failures below design wind, and the v1 hard zero does not represent them.
5. State the height and averaging basis for both `gust_3s_mph` and `design_gust_mph` (10 m, Exposure C, 3-s), and forbid mixing them.
6. Retag the V² bridge from T2 to T3. Its source warns that dynamic loads can be 2–10× static.
7. Workbook fixes:
   - Dashboard!G7 should read B8.
   - Fixed tilt should get stow multiplier 1.0.
   - Make mounting type switch the tracker and racking buckets, or document that both are always added.
   - Change the onset note to 0.70.
8. v2 register: correct the LBNL 2021 author and subtitle, the Oakey value, and the Lamar citation.
9. Add access dates or snapshots for living pages (the DOE/FEMP page).

**(b) Refits possible now (described only, not done)**

1. **Replace the hard zero with a below-design tail.** For example, a small, separately named "vulnerable-system" share of plants (2P trackers, flat-stow trackers, weak clamps or fasteners) that fails at R ≈ 0.15–0.4. Use the Oakey, Prescott and 2022 cases as existence points. They are not enough to fit a share, so the share stays T4.
2. **Remove stow credit for flat stow or unknown stow angle.** Use the FM rule (stow 25% below tested instability speed) as a per-system reference where the critical speed is known. This is the v2 direction.
3. **Use the Descartes point as an anchor check.** It means v1 reaches about 20% of value at > 100 mph only if design ≤ 95–111 mph. Hold this until the event is confirmed real.
4. **Set the default design gust to a Risk Category I value** for the region, or require it as an input with no default. This stops the Guam-type over-prediction and the inflated onset.
5. **Raise or justify the edge multiplier** against the St Croix 2× perimeter modelling.

**(c) Questions needing more research or data**

1. Is the Descartes derecho a real loss, and is it the Lamar County event? What were its year, county, MW, design gust and tracker type? Ask Descartes or the tracker vendor.
2. Convective-wind solar losses split by mounting type (1P/2P/fixed), with site gusts. Ask insurers: GCube, AXIS, kWh Analytics, which may hold this in report charts.
3. Critical speeds for common US tracker models, by stow angle. Ask the tracker vendors or their wind labs (CPP, RWDI).
4. Damage vs gust for ~1,500 hurricane sites (kWh Analytics Resilient Power Report Fig. 1; NREL satellite dataset). This mainly serves the tropical-cyclone cell but tests curve shape.
5. Share of THE TEAM's modelled loss from this pair, to set how much effort a refit deserves. Ask DP or SJ.

## 7. Pages still to check

All are in the Pages_to_check sheet. The main ones:

- **web.archive.org (blocked for the researchers; each load needs JL's approval in the built-in browser):**
  - kWh Analytics Solar Risk Assessment 2023, 2024 and 2025 full editions, and the Resilient Power Report.
  - Kiwa PVEL 2023 and 2025 mechanical-stress scorecard pages. The current page doesn't state its data year, and its test setup changed after 2024.
  - RETC PV Module Index mechanical sections.
  - The DOE/FEMP living page as of v1's build date.
- **Chart only:**
  - kWh Analytics Resilient Power Report 2025 Fig. 1.
  - AXIS claims charts.
  - CPP 2015 torsional paper Fig. 6 (critical speeds).
  - Verisk ECSS 2025 peril chart.
- **Paywalled or blocked:**
  - The 2022 failure-analysis paper (16.7 m/s is unverified).
  - The 2025 downburst-on-tracker chapter.
  - The Insurance Insider article (IEA ref [56]).
  - pv-magazine "What broke at Oakey".
  - ASCE 7-22 §29.4.5, SEAOC PV2, IEC 61215-2 / 62817, FM DS 7-106 (values only from secondary sources).
- **Not on the page:** the Descartes event's date and place.

## 8. What the coordinator verified vs what was taken from researchers

**Verified by the coordinator:**

- **Sources re-opened in the browser, with PDF text extracted:**
  - IEA PVPS T13-33:2025 §3.2.2 and its reference list.
  - The CPP 2015 SEAOC paper.
  - The Descartes case study.
  - The LBNL/NREL/Sandia 2021 report, pp. 24 and 35.
  - The Feb 2023 storm-resilience report at both OSTI links.
- **Recomputation:**
  - The dossier's default loss table, reproduced exactly from the artifact.
  - All 150 fit rows.
- **Repo checks:**
  - Workbook formulas (G7, Curve_Data).
  - Artifact vs workbook source IDs.
  - A repo-wide grep confirming the unused sources are unused.
  - The v2 search log scope.

**Taken from Researcher A (A says it verified the text; the coordinator did not re-open):**

- RELX/SDG 1P/2P page; AXIS figures; NREL TP-78588; LBNL 2026 bolted-joint quote.
- RMI III Mayreau; Guam; the Princeton 2023 fragility values; the 2026 analytical fragility.
- PVEL percentages; the Porth Wen storm point.
- The CPP torsional "40 m/s if stowed flat" quote.

**Repo summary only, not checked against a source:**

- The 2022 galloping case (16.7 m/s).
- FM DS 7-106 stow rule.
- The 2025 downburst-on-tracker chapter.

**Researcher B:** blind source list, used to send A 18 missed sources. B's quotes were not re-checked by the coordinator.

**Needs a human look (unresolved after one rework round):**

1. Lamar County $30M: does any primary source exist?
2. Is Descartes the same event as Lamar, and is it real or illustrative?
3. The hazard type of the Oct 2018 Oakey storm: IEA says thunderstorm, and a news source disagrees.

---

**Reuse for later cells in this track.** IEA PVPS §3.2.2, the CPP 2015 papers, the Feb 2023 storm-resilience report, the Princeton fragility paper, Guam, RMI III and the kWh Resilient Power Report should be reused for tropical_cyclone_wind × solar, re-checked against that cell's components. The galloping and stow evidence also bears on wind_tornado × wind only as method, not values.


---

## Charts and archives pass, 2026-11-30

Scope: only chart and table images, and older copies of pages that are replaced every year. No new field-event searches and no new outside checks. All values below are in the Data sheet under the "Charts and archives pass" marker (rows CA01–CA15), with links and saved images in `evidence/charts_archives_2026-11-30/convective_wind_x_solar/`. Everything here was read by the coordinator in the built-in browser unless marked otherwise.

**Result in one line:** nothing found gives a curve anchor, but four findings matter: a hurricane damage-vs-gust chart that shows small, non-zero damage well below v1's onset; insurer charts that put US convective straight-line wind at only ~2–4% of solar loss dollars (tornado is separate and larger); a wrong year label on the PVEL 30%; and a v1 source page that has since dropped the content v1 cites. Confidence stays **red**. Nothing here changes the reasons for red.

### What was opened

| Item | Opened | How |
|---|---|---|
| Kiwa PVEL MSS pages, 2021–2026 | 2021 and 2022 year sites (live); 2023 (archive, 4 Dec 2023); 2025 (archive, 12 Dec 2025); 2026 (current) | Page text, including hidden carousel slides read from the page source. The 2024 page was already read in the first run |
| kWh Analytics Solar Risk Assessment 2023, 2024, 2025 | Archive index used to find all PDFs; PDFs read live on kwhanalytics.com | Contents and kWh articles; 2025 Fig. 1 measured |
| kWh Resilient Power Report 2025 Fig. 1 | Live PDF p.8, then the original figure in the source paper (Perry, Jordan, Nguyen 2025, Prog. Photovolt., doi:10.1002/pip.70001, Fig. 4a) | Points measured |
| AXIS claims charts | Live page; pie charts are CSS background images, opened directly | Labels read; unlabelled slices measured |
| CPP 2015 torsional paper Fig. 6 | Live PDF | Points measured |
| RETC PV Module Index | 2025 report p.30 (third-party copy of the PDF) | Text and key-takeaways box |
| DOE/FEMP page | Archive, 18 Oct 2022 (only copy at the old address); live page via fetch summary | Text compared |
| FM DS 7-106 (sweep) | Archive index only | Two different versions exist (20 Jun 2025, 12 Oct 2026) |

### Values found

**Lab tests (module breakage at a test load; none maps to a wind speed)**

- PVEL MSS failure share by Scorecard year:
  - 2022: 72% of BOMs were Top Performers, with "a significant number of failures", mostly broken glass. Large-format designs did better (81% Top Performers vs 68% for designs under 2,100 mm).
  - 2023: 7% of BOMs had an MSS failure. Tracker mounting was optional, and some modules broke at 1,800 Pa (one large glass//glass module at < 1,600 Pa). Glass in glass//glass modules was "over twice as likely to break".
  - 2024: 7% (first run).
  - 2025: 20%. From this edition the static load is done on a tracker mount at ±1,800 Pa, not two-rail at ±2,400 Pa.
  - 2026: 30% (26% broken module).
  - Sample sizes are not stated in any year, glass types are pooled, and BOMs are entered by manufacturers.
- **The jump from 7% to 20–30% follows the test change, so the years cannot be read as a trend.**
- RETC 2025: 72% (box) or "nearly 74%" (text) of models were high achievers in static/dynamic load, with 0% red flags (down from 6%). The metric is power loss, not breakage.

**Field: hurricane site damage vs gust (Perry et al. 2025 Fig. 4a = Resilient Power Report Fig. 1)**

- I measured about 29 points from a hand-labelled set of 48 sites across six hurricane events (US mainland, Puerto Rico, USVI). Gusts are the storm maximum from a station-based weather service, with height and averaging not stated.
- Calibration: the printed axis ticks (60–180 km/h; 0.01–100% on a log scale). Reading error about ±3 km/h and ±15% relative.
- Ground fixed sites at 74–140 km/h (46–87 mph) had 0.007–3.9% of the site damaged, median about 0.25%.
- Two tracked sites 2 km apart in Hurricane Michael had about 0.035% and 2.4% at about 93 km/h. The authors blame "known mounting issues".
- The paper's fit line runs from about 0.04% at 60 km/h to about 7.5% at 180 km/h, i.e. ×10 per about 53 km/h. The authors call the correlation "weak".
- The ~45% point at ~174 km/h was a site "still under construction".
- Separately, Table 2 covers 1,534 Puerto Rico/USVI sites, mostly residential and commercial. 83% had no damage, and the average maximum gust differs little between damage classes (137 km/h for none vs 147 km/h for > 50%).

**Insurer loss shares (scale checks only)**

- kWh SRA 2025 Fig. 1 (measured; calibrated on the printed hail 73% and 6%, which measured 72.7 and 6.3):
  - Severe convective storm excluding hail ≈ **4% of loss dollars** and ≈ 11% of loss incidents.
  - Hurricane ≈ 4% of dollars and ≈ 9% of incidents.
- AXIS, global (printed labels): strong wind 45%, hail 27%, wildfire 11%, **tornado 9% (a separate slice)**, earthquake 6%.
- AXIS, US and Canada: hail 55%, wildfire 23%, **tornado 18%**, and strong wind **≈ 2%** (measured; printed slices measured within 2 points of their labels).
- GCube 2023, as cited by Perry et al.: high wind and hurricane are < 10% of claims **by count** and about 5% of costs. The repo's S24 (via IEA) reads the same report as "< 10% of incurred losses".
- kWh SRA 2023 and 2024 have no wind-specific number.

**Tracker instability (CPP 2015 Fig. 6, measured)**

- Critical wind speed falls from about 60 m/s to about 20 m/s as "participation fraction" rises from 0.02 to 0.25 (CFD).
- Wind-tunnel points: about 47, 31, 24 and 25 m/s.
- The pages I opened define neither "participation fraction" nor the wind basis.

**Source page changes**

- The DOE/FEMP page in Oct 2022 had a Table 1 of 13 storm-hardening measures with cost premia, including "Standard modules (2400 Pa uplift)" vs "Highest rated modules (≥ 3600 Pa uplift)".
- The live page (updated 11 May 2026) no longer has that table. This last point is from a fetch summary, not read by eye.

### Label errors found in this pass

1. **PVEL 30% year label.** The repo's review data (S19) labels the 30% MSS failure share "2025/2026 … 2025 data". The 2025 Scorecard says 20%; the 30% is the 2026 Scorecard. The same year-label slip was found in hail × solar. *Why missed:* replaced page.
2. **Resilient Power Report Fig. 1 described wrongly.** The repo pages-to-check and R1-C8 call it "site damage vs max gust, ~1,500 PR/USVI sites" at 180 km/h. It is the 48-site, multi-hurricane set (about 29 points shown). The 1,534-site Puerto Rico/USVI set appears only in Table 2, by damage class. 180 km/h is one site's gust. *Why missed:* chart only, plus a pooled description.
3. **GCube count vs cost.** S24's "< 10% of incurred losses" may be a count share. The original GCube report is a listed item for wildfire × solar and is left for that cell. *Why missed:* pooled number via a secondary citation.
4. **AXIS "strong wind 45%" used as the wind share.** It is global and pools named storms. In the US and Canada strong wind is about 2%, and tornado (18%) is counted separately. *Why missed:* chart only (CSS images).
5. **v1's DOE/FEMP citation has no date, and the cited content is gone.** Cite the 18 Oct 2022 snapshot. *Why missed:* page updated in place.

### Could any of this move the curve? (described only, nothing fitted)

- **Below-design tail (refit (b)1 in §6).** The Perry ground-fixed points give the first multi-site shape for the tail: about 0.01–1% of a site at gusts of 46–87 mph, rising roughly ten-fold per 33 mph, and a few sites at 2–4%.
  - At v1's 120 mph default design these sit at R ≈ 0.15–0.53, where v1 returns exactly 0.
  - A tail of that order (e.g. log-linear in gust, about 0.1–1% of modules at R 0.2–0.5) would fit these points without changing v1's behaviour near design.
  - Limits: hurricane not convective; site design speeds unknown (Puerto Rico codes are well above 120 mph, which would push R lower); mixed site types; zero-damage sites not on the chart (so the chart over-states typical damage); a station gust that may not be the site gust.
  - Use the points as shape and order-of-magnitude checks, not anchors.
- **Loss-share check.** In both insurer books (kWh, AXIS US/Canada) convective straight-line wind is about 2–4% of solar loss dollars, roughly one-twentieth of hail. If THE TEAM's modelled annual loss for this pair is a much larger fraction of hail × solar, that is a sign of over-prediction. No curve value changes; DP or SJ could run the comparison.
- **Tornado scope.** AXIS shows tornado at 18% of US/Canada solar natcat dollars, far more than straight-line wind. The cell's scope text names "straight-line / hurricane / derecho" and does not say where tornado sits for solar. A question for JL, not a refit.
- **v2 only.** CPP Fig. 6 shows critical speeds from about 20 to about 60 m/s. v2's assumed 40 m/s is mid-range. A system near 20 m/s would put Oakey (21 m/s) at the instability speed. If v2 is promoted, its default should be a range, or a required input.
- **Lab results.** No curve change. The PVEL and RETC numbers are shares of designs that fail at a fixed test load, with no wind-speed axis and pooled glass types.

### Still could not be opened, and why

- PVEL MSS power-degradation box plots (2021–2026): drawn by page script, not images, and power loss is not this curve's metric. Low priority.
- RETC PVMI 2024 and 2026 static/dynamic load pages: not opened (2024 values here are from pv magazine). 2026 reportedly shows more red flags.
- FM DS 7-106: the June 2025 and Oct 2026 versions were not compared clause by clause (v2 only).
- CPP 2015: the definition of "participation fraction" and the wind basis (§2 of the paper) were not re-read.
- kWh SRA 2026 (GameChange/CPP article on hurricane cyclic loading: > 8,000 cycles up to 1,400 Pa, IEC test 8× too light) was seen only in press. It belongs to tropical_cyclone_wind × solar.
- The original GCube 2023 report (left for wildfire × solar).
- Perry et al. data on the DuraMAT data hub (site-level gust and damage): not opened. It would replace the measured points with exact ones.

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/strong_wind_solar/current/strong_wind_solar__model_v1_0__docs_r3__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Tracker structure | `SWS_TRACKER_STRUCT` | 🔴 | 0.08 vs 0.055 (tracker hardware rows) of the 0.175 mounting subsystem | 🔴 | 🔴 | Hard zero below R 0.75 contradicted by tracker failures far below design: Oakey 2 2P tracker at ~21 m/s, 2022 galloping case at ~16.7 m/s (§4 fit table; §1). Value: Does not reproduce; cell splits mounting 0.08/0.06 tracker/racking, list is 0.055/0.071 (hardware) plus 0.049 SBOS labour. |
| Racking structure | `SWS_RACKING_STRUCT` | 🔴 | 0.06 vs 0.071 (racking hardware rows) | 🔴 | 🔴 | Prescott fixed array "completely destroyed" at 70 mph on site (R ≈ 0.34–0.39, v1 = 0); St Croix fixed total loss at 104 vs 145 mph (§4). Value: Does not reproduce (see tracker row). |
| PV module attachment | `SWS_MODULE_ATTACH` | 🔴 | 0.40 vs 0.332 (PV module row) | 🔴 | 🔴 | Back-of-module clamps failed at 70 mph (Prescott); Descartes derecho 20% of panels vs 0.8% of TIV; Mayreau 69% vs 0.07–0.20 (§2, §4). Value: +21% vs list; does not reproduce. |
| Foundations (uplift) | `SWS_FOUNDATION_UPLIFT` | 🟡 | 0.08 vs 0.035 (driven piers + EBOS pad) | 🔴 | 🔴 | Untested: no foundation outcome in the report; T4 placeholder (catalogue). Cell-wide hard zero applies (R0 0.90). Value: ×2.3 the list; does not reproduce. |
| Exposed SCADA and met station | `SWS_SCADA_EXPOSED` | 🟡 | 0.02 vs 0.0015 (system monitor) | 🔴 | 🔴 | Untested: report has no SCADA outcome; T4. Value: ×13 the list; does not reproduce. |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Hard zero below demand ratio 0.70–0.90 (R0) on every part | Rejected by below-design failures from the cell's own sources and field cases (§1, §4) | all five |
| Default design gust 120 mph with no risk-category basis | Inflates the denominator for Risk Category I plants and over-predicts robust ones (Guam 62% vs 0.18%) (§4, §5) | all five |
| Height and averaging basis of event vs design gust not stated (LM15) | Event and ASCE 10 m 3-s gusts can be mixed | all five |
| V² pressure bridge tagged T2 on a source warning dynamic loads are 2–10× static (LM08) | Shape for flexible trackers | tracker, module attachment |
| Stow credit 0.80 for any stow; edge multiplier 1.15 (St Croix suggests ~2×) (LM09, §5) | Multiplies R | all five |
| Scope says "straight-line / hurricane / derecho" (LM07) while tropical_cyclone_wind × solar prices hurricane | Possible double count of hurricane loss | all five |
| Cell value shares sum to 0.64; the other 36% of the physical base has no curve (catalogue) | Coverage, not zero | value colours |
| Workbook always adds tracker and racking buckets (LM14) | Fixed-tilt plants charged tracker value | tracker, racking |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened. The value findings for this cell were first checked by JL on 30 Nov; I re-read the same files and confirm them, with the corrections noted in the table.
