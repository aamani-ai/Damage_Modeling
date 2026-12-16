# tropical_cyclone_wind × wind: evidence-completeness review

**Cell in repo:** `docs/cells/tropical_cyclone_wind_wind` (catalogue hazard "Hurricane wind"; asset: onshore wind farm).

**Live curve reviewed:** model v1.2 docs r2, released. Artifact: `current/tropical_cyclone_wind_wind__model_v1_2__docs_r2__curve_artifact.json`. A v1.3 value-binding proposal exists in `proposed/`.

**Run:** track wind, 30 Nov 2026. Coordinator, plus Researcher A (full review, one rework round) and Researcher B (blind search).

**Data file:** `tropical_cyclone_wind_x_wind_review.xlsx` (Fit, Data, Sources_A, Sources_B, Label_mismatches, Coordinator_checks, Pages_to_check).

**Naming:** the repo's curve IDs contain the source paper's author surname. Here the paper is "the Wind Energy 2020 tower paper" and the live curve is "the v1.2 tower curve".

**Search limit:** the shared web-search budget ran out for both researchers. Some events were not searched (listed in §7). Rework used direct page fetches only.

---

## 1. Verdict: red

**What the cell gets right:**
- The v1.2 tower curve is an exact copy of the paper's printed parameters.
- Its form matches the repo evaluator.
- It reproduces its 33 known-answer tests.
- It is honest about what it leaves out.

**What fails on meaning and fit:**

1. **The curve is far too steep for real turbine populations.**
   - It reaches 50% tower damage at 163 km/h (45 m/s) 10 m gust, and about 1.0 by 205 km/h.
   - Every typhoon or hurricane farm count with a stated wind had only a minority of towers collapse:

     | Event | Towers collapsed | Wind |
     |---|---|---|
     | Usagi 2013 | 8 of 25 | 205 km/h |
     | Soudelor 2015 | 6 of 18 | — |
     | Maemi 2003 | 3 of 7 | at much higher gusts |
     | Saomai 2006 | 5 of 28 | — |
     | Rammasun 2014 | 1 of 33 and 13–15 of 33 | — |
     | Punta Lima 2017 | 1 of 13 | — |

   - The curve's own collapse probability (from the paper's Table 3) is ≥ 0.94 at these winds.
   - The published 5 MW tower fragility (PNAS 2012) puts collapse at about 2× the wind speed of this curve.

2. **The damage ratio means the wrong thing.**
   - The paper defines loss as "a percentage of the total cost of the turbine" (coordinator verified).
   - v1.2 applies it to tower value only (0.16 of project value).
   - Observed farm losses were far above 0.16: Punta Lima about 0.61 of investment, Usagi about 0.8 (estimated).
   - These losses came mostly from blades and nacelles, which have no curve.

3. **The neighbouring wind_tornado × wind cell disagrees with this one by 10–100× at the same physical wind.** At a 70 m/s hub gust this cell gives about 0.99 tower damage. That cell gives 0.005 / 0.034 / 0.17 for IEC Classes I / II / III. Field data sit between the two, closer to a flatter curve.

## 2. Sources found vs sources used (gap list)

The cell uses one numeric source: the Wind Energy 2020 tower paper. Everything else is context or value basis. The researchers logged 38 sources (A, after rework) and 64 (B).

Most important unused sources (grep-confirmed):

| Source | What it gives | Status | Why it matters |
|---|---|---|---|
| Usagi 2013 post-mortem (DTU/EWEA 2015) [A, abstract; earlier review] | 8 of 25 towers, 11 of 75 blades at 57 m/s 3-s 10 m (205 km/h); ~$16M | Mentioned in docs; no number used | Curve gives 0.999 |
| Soudelor 2015, Taiwan (NCDR; Taipower figures) [A, B] | Gaomei 6 of 18 collapsed; Shimen 2 of 6 | Not in cell | Partial collapse at high wind |
| Maemi 2003, Miyakojima (Kyoto DPRI, BRI Japan) [B; earlier review] | All 7 damaged, 3 collapsed; gusts 74–87 m/s | Not in cell | Even at extreme gusts, collapse is less than half |
| Rammasun 2014, Hainan/Guangdong (CEEIA, CNESA) [A, rework] | Wenchang 1 of 33; Xuwen 13 or 15 of 33 | Not in cell | Two farms, one storm, very different outcomes |
| Hi-no-Misaki, Jebi 2018 (METI WG 2019) [A, rework] | One 2 MW Class IIA tower buckled after grid loss stopped yaw; hub 10-min ≈ 52 m/s vs Vref 42.5 | Not in cell | Control loss as a failure path |
| Punta Lima and Santa Isabel, Maria 2017 (Primera Hora; Weather Underground; NREL 2022; NHC) [A] | Punta Lima: 13 of 13 badly damaged, 1 tower snapped, $50M of $82M. Santa Isabel: 44 turbines, no significant damage | Punta Lima in docs, described as "nearly a total loss" | Loss share is 0.61, not ~1. Winds are category-based, not measured |
| Zero-damage points: Lekima 2019 (25 × 2 MW at 48 m/s "instantaneous"), Papalote Creek / Harvey 2017 (196 turbines), Danas 2025 (offshore, ~400) [A, B] | No damage | Not in cell | Lekima contradicts the curve if 48 m/s is a 10 m gust. More likely it is hub-height (needs a human look) |
| PNAS 2012 offshore hurricane risk + Carnegie Mellon CEIC-12-01 [A, B] | NREL 5 MW tower buckling medians 174 / 140 kt (10-min hub), yaw / no-yaw | Dropped from v1.2 (only in v0.1 register) | The canonical 5 MW stand-in ignores a published 5 MW fragility |
| Wind Energy 2021 sister paper (same towers, same method) [A] | Says its axis is the 10 m mean wind. Collapse medians match the 2020 "gust" medians within 1–6% | Dropped from v1.2 | Raises doubt about whether the 2020 axis is really a gust (see §3) |
| EPRI 2014 tropical cyclone and tornado turbine risk | — | Only in v0.1 register; not read | Possible fragility source |
| The empirical damage-ratio curve the 2020 paper cites as its ref. 13 [A, from the paper] | Damage ratio vs 3-s hub gust: 0 at 90 km/h, 100% at 270 km/h, from Chinese typhoon data | Not cited at all | The only empirical whole-turbine curve in the chain |
| NREL Cost of Wind Energy Review 2024 [A, B] | Rotor 337, nacelle 477, tower 276 of 1,968 $/kW CapEx | Cited (tower 17.0% in dashboard) | Basis for any whole-turbine value binding |
| Accident and claims statistics (Caithness / Scotland Against Spin, IMIA via BSEE, Gujarat 1998: 130 of 315 machines) [earlier review, B] | Counts; no winds | Not in cell | Frequency context only |

## 3. Label errors

20 items are in the Label_mismatches sheet. The main ones:

1. **The parameters are cited to the wrong place.** `SOURCES_TO_CURVES.md` (lines 42, 50 and 91) says the curve numbers are "printed in Table 3". They are printed in the text describing Fig. 6 (§3.3.5): "Vh50 = 73.30 km/h, ρ = 4.99, Vmax = 0.09". Table 3 holds the lognormal damage-state parameters. [coordinator confirmed]
2. **The damage ratio's denominator.** The paper defines losses as "a percentage of the total cost of the turbine". v1.2 (decision log TCWW12-D01/D02) binds the curve to tower value only. [coordinator confirmed]
   - The archived v1.1 binding (rotor + nacelle + tower, 0.63) was closer to the paper's meaning.
   - It was narrowed because the annual loss looked high (7.5% of TIV per year at most). That is a consequence argument, not a source argument.
3. **The wind axis is in doubt.**
   - The 2020 paper states the axis is "the 3-second gust wind speed at 10 m height" [coordinator confirmed].
   - But its simulated levels are built from a mean-wind profile, and the 2021 sister paper calls the same quantity the 10 m mean wind [A].
   - If the axis is really a mean, every gust input overstates damage by roughly the gust factor (about 1.3–1.5× in speed).
   - Needs a human look; ask the authors.
4. **Field facts described wrongly in `SOURCES_TO_CURVES.md`.**
   - Punta Lima is called "nearly a total loss" (lines 83, 115). The loss source says $50M of $82M, about 0.61.
   - Santa Isabel "matches the curve" (line 95), but no site wind is given. The nearest NHC gauge (103 kt) gives the curve 0.82–0.97 against no damage.
   - The design-gust statement (line 103) runs the wrong way.
5. **Withheld value shown as zero.**
   - The validation report's "maximum EAL 1.890796% of full TIV/year" is tower-only, yet is stated against full TIV.
   - The dashboard says 17% priced and 83% left out, while the artifact says 16% and 84%.
   - The 0.16 tower share traces back to a legacy cost split the repo itself rejected elsewhere.
6. **Spread not carried.** The paper gives a Beta spread (Vmax = 0.09 maximum variance for 3.3 MW), and the artifact leaves it out. That is acceptable as a deterministic choice, but the capability block should say so explicitly.

## 4. Contradictions from the fit check

The Fit sheet has 126 rows. The coordinator recomputed all 99 numeric rows, both the curve DR and the paper's Table 3 collapse probability: 99 of 99 match. The other 27 rows have no numeric wind or are cross-cell comparisons and were not recomputed. All winds are converted to a 3-s gust at 10 m in km/h, and each row states its conversion.

| Point | Wind on this axis | Observed | v1.2 tower curve (3.3 MW) | Paper P(collapse) | Verdict |
|---|---|---|---|---|---|
| Usagi 2013 | 205 km/h (57 m/s, as stated) | 8 of 25 towers | 0.999 | ≥ 0.94 | Contradicts. Only the paper's 1 MW curve (0.75) comes near |
| Soudelor 2015 | 202–220 km/h (estimated) | 6 of 18 | ≈ 1.0 | ≥ 0.94 | Contradicts (p < 1e-11) |
| Maemi 2003 | 267–313 km/h | 3 of 7 | 1.0 | 1.0 | Contradicts |
| Saomai 2006 | ≥ 288 km/h | 5 of 28 (count disputed) | 1.0 | 1.0 | Contradicts unless the count is 27 |
| Rammasun 2014 | ≤ 261–283 km/h (storm max; upper bound) | 1 of 33; 13–15 of 33 | 1.0 | 1.0 | Contradicts |
| Punta Lima 2017 | ~310 km/h (category-based) | 1 tower of 13; farm loss 0.61 | Tower 1.0; project 0.16 | 1.0 | Tower over-predicted; farm loss under-predicted |
| Hi-no-Misaki 2018 | 180–214 km/h | 1 buckled (yaw lost) | 0.86–1.0 | 0.69–1.0 | Consistent, n = 1 |
| Santa Isabel 2017 | 146–221 km/h (category-based) | No damage | 0.17–1.0 | 0.001–1.0 | Consistent only at the low end |
| Lekima 2019 | 173 km/h if 48 m/s is a 10 m gust | 0 of 25 | 0.72 | 0.42 | Contradicts if a 10 m gust; consistent if hub height |
| Danas 2025 (offshore) | 148 km/h (land station) | ~400 undamaged | 0.19 | 0.002 | Consistent on collapse; expected-damage value is not small |
| PNAS 2012, 5 MW tower | Median ≈ 291–362 km/h | 50% buckling | 1.0 | — | The curve is ~2× weaker in wind speed |

**Reading the misses.**
- The curve behaves like a single deterministic tower, which fails completely once wind passes a narrow band.
- Real farms show partial collapse over a wide band. Some towers survived winds that toppled their neighbours.
- That points to a much wider spread: site exposure, turbine class, control state (yaw lost after grid failure), build quality.
- At the farm level, tower-only binding then under-states the observed whole-farm losses. Those were driven by blades and nacelles, which this curve does not price.

## 5. Field check

- **Cross-cell consistency.** At the same physical wind (70 m/s hub gust):

  | Cell | Tower DR |
  |---|---|
  | This cell | ≈ 0.99 |
  | wind_tornado × wind | 0.005 (Class I) / 0.034 (Class II) / 0.17 (Class III) |

  The two cells describe the same steel towers. Field evidence across both reviews (Greenfield, the ESSL table, Usagi, Maemi) points to a midpoint between them. It is around 65–75 m/s hub gust for an average turbine, with a wide spread. The two cells should not be refitted separately.
- **Control state.** Hi-no-Misaki, Usagi (bad parked position) and the Carnegie Mellon no-yaw fragility (−20% median) all point to loss of grid or yaw as a first-order driver. v1.2 withholds output when the known operating state differs from the source assumption, but it has no numeric effect.
- **Value binding.** NREL 2024 gives tower 14% of total CapEx (276 of 1,968 $/kW), or 17% of physical turbine plus balance-of-system value as the repo states. The rotor and nacelle hold 41%. Farm losses in Maria and Usagi came mostly from those parts.
- **v1.3 proposal (value binding).** The researchers only read its README. It moves the tower share to 17%. It does not address steepness, the axis basis or the blade and nacelle gap.

## 6. Findings sorted

**(a) Quick documentation fixes**

1. Correct "Table 3" to the §3.3.5 / Fig. 6 text in `SOURCES_TO_CURVES.md`, and state that Table 3 holds the damage-state parameters.
2. State that the paper's damage ratio is against **total turbine cost**, and that v1.2 re-binds it to tower value by THE TEAM's choice.
3. Correct the Punta Lima loss share (about 0.61, $50M of $82M). Remove "Santa Isabel matches the curve". Fix the design-gust statement.
4. Label every EAL and loss figure as "tower-only, 84% withheld". Make the dashboard and artifact agree on 16/84 vs 17/83.
5. Flag the open question on the axis (gust vs mean) in the cell README and request guide.
6. Restore the dropped sources (2021 sister paper, PNAS 2012, EPRI 2014) to the register as audit sources, with their disagreement recorded.

**(b) Refits possible now (described only, not done)**

1. **Widen the curve to a population fragility.** Fit the collapse share across the farm counts (Usagi, Soudelor, Maemi, Rammasun, Punta Lima), keeping the paper's median as one input. Use binomial likelihood and carry the disputed counts as alternatives. This would also bring the curve towards the PNAS 5 MW fragility.
2. **Use one turbine fragility for both wind cells**, on a hub-height 3-s gust with explicit bridges. Add a hazard-specific modifier only where evidence supports one (duration and direction change for TC; little evidence for a tornado shift).
3. **Add a blade (rotor) curve**, using Usagi (11 of 75 blades), Punta Lima (most blades lost) and the ESSL blade damage degrees. Bind tower plus rotor plus nacelle where the paper's whole-turbine meaning is kept.
4. **Add a numeric control-loss state** (yaw or grid lost), using the Carnegie Mellon no-yaw median and Hi-no-Misaki.

**(c) Questions needing more research or data**

1. Is the 2020 paper's axis a 3-s gust or a 10 m mean? Ask the authors, or check the UNAM thesis behind the 2021 paper.
2. The ref. 13 empirical damage-ratio paper (Chinese typhoon data). Get it from the 2020 paper's reference list.
3. Primary Chinese surveys for Saomai and Rammasun (counts and site winds), and the WES 2026 Table 1 xlsx.
4. Punta Lima component loss breakdown and reconstructed site wind. Check the PREB filings and the ARA or NIST Maria wind-field studies.
5. A follow-up search pass for the events not reached (§7) once the search budget allows.
6. Share of THE TEAM's modelled loss from this pair. Ask DP or SJ.

## 7. Pages still to check

All are in the Pages_to_check sheet. The main ones:

- **Not searched (budget ran out):** Hato, Mangkhut, Mujigae, Doksuri, Ian, Beryl (Texas), Korea, Okinawa after 2003, Australia, Mauritius/Réunion/New Caledonia, the Philippines, Chinese insurers, Munich Re/IMIA, Japan's NEDO accident database.
- **Paywalled:**
  - JWEIA 2015 Dujuan/Usagi forensic study
  - Engineering Failure Analysis 2016 (Usagi) and 2011 (Jangmi)
  - EPRI 3002004460
  - SCMP article on Yagi 2024
- **Data not opened:**
  - WES 2026 Table 1 xlsx
  - UNAM thesis
  - Taipower Soudelor report
  - PREB Punta Lima filings
- **Needs a human look:**
  - The Saomai count (2/3/5/27).
  - The Usagi 54 m/s value (no stated basis).
  - The basis of Lekima's 48 m/s.

## 8. What the coordinator verified vs what was taken from researchers

**Verified by the coordinator:**
- **The Wind Energy 2020 tower paper (Wiley full text, read in the browser):**
  - the axis statement
  - the printed parameters and their location
  - Table 3 values
  - the "total cost of the turbine" loss definition
  - Vmax as maximum variance
- **The repo:**
  - evaluator formula
  - `SOURCES_TO_CURVES.md` lines on Table 3 and Punta Lima
  - grep confirming unused or dropped sources
- **Recomputation:** all 99 numeric fit rows.

**Taken from Researcher A** (A reports reading the source; the coordinator did not re-open):
- the 2021 sister paper and its chart readings (estimated)
- PNAS 2012 Table 1
- NHC Maria report
- Primera Hora and Weather Underground loss figures
- METI Hi-no-Misaki report
- Rammasun, Soudelor and Lekima news figures
- NREL 2024 shares
- all wind conversions (estimated)

**Reused from the wind_tornado × wind review, not re-opened here:** Maemi, Saomai and Usagi counts and the Usagi hub estimate.

**Researcher B:** a blind list of 64 sources. Quotes come through a summarising fetch tool, and some pages were machine-translated.

---

**Reuse for later cells in this track.** For tropical_cyclone_wind × BESS:
- the gust-basis and design-basis findings (from this cell and tropical_cyclone_wind × solar)
- the site-facility findings (equipment damage rarer than module damage; much of it water)

The web-search budget is a constraint for the remaining cells.

---

## Follow-up, 30 Nov 2026

**Run:** follow-up on the done cell (state kept "done", not re-claimed). Coordinator plus one Researcher A (event search). No blind Researcher B this time. Web search worked; the researcher used about 40 searches and the coordinator about 15. Repo read at commit 646836a (read-only).

**Verdict: still red (unchanged).** The follow-up confirms all three red reasons, now on better evidence. It also withdraws one first-run label error (Punta Lima).

### What changed

1. **The fit now has measured turbine winds.** Japanese government (METI working-group) accident reports give per-turbine counts and nacelle anemometer winds. The coordinator read Kimotsuki and Azuchi-Oshima in full on the METI site. 17 new fit points (FU01 to FU10; 51 rows, one per curve record 1a, 1c and the live 2a, below the "Follow-up" marker in the Fit sheet) test the data two ways:
   - **Reading A:** the axis as labelled (3-s gust at 10 m). Hub gusts are brought down with a power law, exponent 0.10 (an assumption).
   - **Reading B:** the axis as the paper simulates it (10-min mean at 10 m; see point 3). Hub means are brought down with exponent 0.128, the paper's own value.

   All 10 m values are estimates.

   | Point | Turbines | Observed | Wind on axis (km/h) | Live curve (2a): DR / P(collapse) | Result |
   |---|---|---|---|---|---|
   | Kimotsuki 2016 (Malakas), reading A | 15 × 2 MW, hub 65 m | 2 towers buckled; 2 more lost blades | 213–275 (hub 3-s 71–92 m/s) | 1.00 / 1.00; expects 15 collapses | Contradicts (p ≈ 1e-123) |
   | Kimotsuki 2016, reading B | same | 2 of 15 towers | 143–218 (hub 10-min 50–77 m/s) | 0.81 / 0.70; expects 10.5 | Contradicts (p ≈ 2e-11) |
   | Azuchi-Oshima 2020 (Maysak), reading B | 16 × 2 MW, hub 67 m | 0 towers; blades on 3 | 91–138 | 0.01 / 0.00 | Consistent |
   | Azuchi-Oshima, operator gust estimate (>73 m/s) | same | 0 towers | 217 | 1.00 / 1.00; expects 16 | Contradicts |
   | Hakuba 2018 (Jebi), reading A (LES ~70 m/s 3-s at hub) | 20 × 1.5 MW | 0 towers; 1 blade | 210 | 1.00 / 1.00; expects 20 | Contradicts |
   | Hakuba 2018, reading B (41.9 m/s 10-min measured) | same | 0 towers | 120 | 0.01 / 0.00 | Consistent |
   | Banya 2020 (Haishen), reading B | 10 × 1.75 MW | 0 towers; 1 turbine's blades | 114–140 | ≤ 0.10 / 0.00 | Consistent |
   | Saomai 2006, operator count, reading A (81.1 m/s gust at 45 m) | 28 × 250–750 kW | 5 collapsed; 33 blades | 251 | 1.00 / 1.00; expects 28 | Contradicts |
   | Saomai 2006, reading B (65.9 m/s sustained at 50 m) | same | 5 of 28 | 193 | 0.98 / 0.96; expects 27 | Contradicts (p ≈ 8e-28) |
   | Dujuan 2003, same farm as Usagi (57 m/s instantaneous) | 25 × 660 kW | 0 towers; 9 blades | 205 | 1.00 / 1.00; expects 25 | Contradicts |
   | Ragasa 2025, Dongping (station gusts 54.5–60.2 m/s, not at farm) | 109 | "at least 5" snapped | 196–217 | 0.99–1.00; expects 107–109 | Contradicts |
   | Lekima 2019, re-read (48 m/s recorded by the turbines, hub assumed 80 m) | 25 × 2 MW | 0 | 140 | 0.10 / 0.00 | Consistent |

   - **Reading B helps but does not rescue the live curve.** It makes the low-wind Japanese farms fit, but Kimotsuki and Saomai still contradict the 3.3 MW (live) record. The paper's flatter 1 MW / 44 m record (1a) does fit both under reading B (expected 2.4 of 15 and 3.8 of 28).
   - **The axis question decides most of the misfit.** That makes it the first thing to settle before any refit.
   - **Kimotsuki is the strongest single point.** Its site wind had an estimated 1,000–2,000-year return period. 13 of 15 towers survived it. Both towers that buckled did so after the pitch left feather and the rotor sped up, with grid power still on.

2. **Counts settled or added.**
   - **Saomai:** 5 of 28 collapsed, from the operating company's own survey (2007). The secondary sources' 4, and the review's "27", are not collapse counts.
   - **Soudelor:** the NCDR survey confirms Gaomei 6 of 18 and Shimen 2 of 6 (1 tower snapped, 1 burned). No site wind.
   - **New low collapse shares without site wind:** Megi 2010 (1 of 85), Usagi's second farm (1 of 33), Maysak 2020 in Korea (1 turbine, farm total unknown), Yagi 2024 (5–6 snapped at a farm under construction with controls unpowered), Beryl 2024 at Wigton (0 of 44 towers; nacelle covers only).
   - **Usagi wind basis:** the Energies 2023 "54 m/s" has no averaging, height or citation. The post-mortem's 57 m/s (3-s, 10 m) remains the only value with a stated basis. The WES 2026 review gives 75.8 m/s instead, so which value belongs to which storm (Dujuan or Usagi) is still open.
   - **Lekima wind basis:** "机组测得瞬时最大风速" means the turbines recorded it, so 48 m/s is a nacelle (hub-height) reading, not a 10 m gust. The point is consistent with the curve.

3. **The paper, read in full by the coordinator (Wiley full text, 30 Nov).**
   - **Damage-ratio definition.** The paper uses three wordings:
     - §3.3.5: loss per damage state is "a percentage of the total cost of the turbine". DS1/DS2/DS3 are about 5% / 50% / 100% at 100 m hub.
     - §2.3.2: "the ratio of the expected repair cost to the replacement cost of the structure".
     - Earlier in §2.3: damage is "the ratio of the expected repair cost to the replacement cost of the selected structure", not the share of turbines damaged.

     The exposure value settles it. Table 1 note b gives a "replacement cost ... for a single turbine tower" of Ct(h) = 1307.9 h^1.82 USD. That is $1.28M for a 0.85 MW unit at 44 m and $6.35M for a 2.1 MW unit at 106 m, or $1.5–3.6M per MW. The coordinator reproduced Table 1's farm costs exactly. That is the cost of a whole installed turbine, not of a steel tower.
   - **Wind measure.**
     - The intensity is stated as "the 3-second gust wind speed at 10 m height" (§2.3.1, Eq. 1, Fig. 6).
     - But the simulations use "20 intensity levels of wind speed measured at 10 m height from 108 to 252 km/h". Each run has a "time duration of 10 minutes", is built on a mean-wind power-law profile (exponent 0.128) and gets Kaimal turbulence added.
     - No gust factor appears anywhere between the simulated level and V. The simulated level behaves as a 10-min mean at 10 m.
     - All simulations assume wind along the rotor axis and no yawing.
     - This was researcher-only in the first run; it is now coordinator-verified.
   - The paper's ref. 13 (the empirical whole-turbine curve) is the 2012 *Renewable Energy* paper on tropical cyclone risk to offshore wind farms (vol. 44, pp. 180–192). It is paywalled and was not read.

4. **Tower-only scope: an owner decision, recorded.** JL verified this on 30 Nov (README; VALUE_CROSSWALK; DECISION_LOG TCWW12-D01/D02; source register OWNER_SCOPE_CORRECTION_2026_08_14; claims TCWW12-C01/C03 "owner-approved"). The 0.16 tower-only binding was THE TEAM's owner choice, not a source error.
   - **Is applying the paper's ratio to tower value still a mismatch? Yes.** The damage *states* are tower states (DS3 = 75% of plastic curvature), so D01's wording is true. The *loss fractions* are shares of total turbine cost: DS3 costs 100% of the turbine, because a collapsed tower brings down the nacelle and rotor.
   - On tower value alone, a full collapse is charged 0.16 of project value. The paper's own meaning gives the turbine share (about 0.55 of project CapEx from NREL 2024; the archived v1.1 used 0.63).
   - The CHANGELOG's "source-aligned 0.16 tower-only value scope" is therefore not supported (new LM21). It should read "owner-selected scope (TCWW12-D02)".
   - The two errors (too steep; too small a denominator) partly cancel in EAL. That is a coincidence, not a calibration.
   - The PREB filings below show whole-turbine loss with only one tower down, which neither binding can see.

5. **Punta Lima: first-run LM06 withdrawn.**
   - The operator's own filing to the Puerto Rico Energy Bureau says Maria "destruyó la totalidad de los aerogeneradores del Proyecto" (13 turbines, 26 MW; PREB resolution of 9 Sep 2021, p.24).
   - The power authority's 2025 petition says the storm caused damage "resulting in a total loss".
   - Both were coordinator-read on the PREB site. The repo's "nearly a total loss" is supported. The first run's 0.61 ($50M of $82M) is a news figure and does not override the filings. Fit row F02 and red reason 2 should read: observed farm loss about 1.0 (Punta Lima) and about 0.8 (Usagi, estimated).

6. **Surveys still to check: what was reached.**
   - **EPRI 3002004460:** read via fetch, about the first two-thirds. No tabulated fragility; the tower damage functions are graphs on a 10-min axis (Figs 3-4, 3-5).
   - **JWEIA 2015 and EFA 2016/2011:** still paywalled; abstracts only.
   - **Taipower's own Soudelor report:** not found. The NCDR survey was read instead.
   - **PREB filings:** read (point 5).
   - **Saomai count:** settled (point 2).

7. **Events searched with nothing found at turbine level** (queries in the researcher log; summary in Pages_to_check):
   - Hato, Mangkhut, Mujigae, Doksuri, Ian, Beryl in Texas.
   - Korean storms other than Maysak.
   - Nanmadol, Shanshan, Kong-rey.
   - Yasi, Larry, Debbie; Mauritius and Réunion (Sainte-Rose has run tilt-down turbines since 2004 with no cyclone damage reported); New Caledonia (turbines laid down before cyclones).
   - The Philippines (one unverified secondary claim of blade damage in Haima 2016).
   - Chinese insurers and CWEA statistics; Munich Re and IMIA; the NEDO database.
   - Seroja 2021 gives a weak zero point: no turbine damage was reported, but the nearest gust was only 120 km/h.

### Now verified by the coordinator
- **The paper:** loss definitions, exposure Ct(h), simulation wind basis, ref. 13 identity.
- **METI reports:** Kimotsuki in full (per-turbine winds, counts, cause, return period); Azuchi-Oshima pp. 3–8; Hakuba and Banya site and design pages.
- **Puerto Rico filings:** PREB p.3 and p.24; PREPA 2025 ¶2.
- **Repo:** the tower-only decision records (re-read).
- **Fit:** recomputation of all follow-up rows. The first-run F01 values also reproduce (0.745 / 0.561; 0.957 / 0.969; p = 1.3e-2).

**Read through a summarising fetch by the coordinator:** Saomai operator abstract, NCDR Soudelor §4.2.1, Jiemian (Lekima), Energies 2023 (Usagi), EPRI 3002004460 (partial).

### Still unverified (taken from Researcher A)
- The Hakuba and Banya wind values.
- The Azuchi-Oshima sensor range and operator gust estimate.
- The WES 2026 Table 1 rows (Dujuan, Megi, Usagi second farm, Jangmi, Ragasa).
- Yagi, Ragasa, Maysak (Korea) and Wigton news figures.
- All hub-to-10 m conversions are estimates (power-law exponents as stated).

### Pages still to check (updated)
- **Axis question:** ask the authors whether the curve is a 3-s gust or a 10-min mean; UNAM thesis.
- **Ref. 13:** the 2012 Renewable Energy offshore typhoon-risk paper (paywall).
- **Paywalled surveys:** JWEIA 2015, EFA 2016 and EFA 2011.
- **Primary papers behind WES 2026 Table 1:** Megi, Rammasun, Jangmi; WES Table 1 xlsx.
- **Usagi:** 57 vs 75.8 m/s.
- **Taipower Soudelor investigation report.**
- **EPRI 3002004460:** Figs 3-4 and 3-5 (chart values) and the rest of the text.
- **Azuchi-Oshima:** WG26 doc 1 (operator gust estimate).
- **Not searched:** Mayotte (Chido).

---

## Per-part grades, 2026-11-30

Grading pass only: no new research. Graded from this report, its data file and the repo (Damage_Modeling main @ 646836a (24 Nov 2026)); artifact: `docs/cells/tropical_cyclone_wind_wind/current/tropical_cyclone_wind_wind__model_v1_2__docs_r2__curve_artifact.json`. The damage ratio and the value share are graded separately; the part colour is the worse of the two. A part the report says nothing about is yellow (untested), never green. Value green means the share matches the shared list and a review compared that list row with its public source; yellow means it matches but the basis or scope is unproven, or there is no shared share to compare; red means it does not reproduce.

| Part | Curve(s) | Damage | Value share used vs list | Value | Part | Reason (damage; value) |
|---|---|---|---|---|---|---|
| Turbine tower (3 source archetypes + canonical 5 MW proxy) | `TCWW_JAIMES_* (4 records)` | 🔴 | 0.16 of project TIV vs tower 0.170 of physical / 0.140 of installed (CWER 2024) | 🔴 | 🔴 | Far too steep: every farm count shows minority collapse (Usagi 8/25 vs 0.999; Kimotsuki 2/15 at measured hub winds vs 10.5–15 expected; Saomai 5/28; Dujuan 0/25; Ragasa ≥5/109) (§4; Follow-up item 1). Value: Does not reproduce (legacy split, §3.5); and the paper's loss fractions are shares of total turbine cost (Ct(h)), so a tower-only base understates collapse loss (Follow-up item 4). |

**Cell-wide issues** (defaults, input conversions and shared shifts that act on every part):

| Issue | Effect | Parts affected |
|---|---|---|
| Wind axis: labelled 3-s gust at 10 m, but simulations behave as a 10-min mean (Follow-up item 3) | Gust inputs overstate damage by the gust factor (~1.3–1.5× in speed) | tower |
| 3.3 MW curve reused unchanged for the 5 MW turbine | No capacity scaling | tower |
| Control state (yaw/grid loss) withheld, no numeric effect | First-order driver missing | tower |
| 84% of TIV withheld (rotor, nacelle, foundation, electrical, civil) | Whole-farm loss unknown; Punta Lima total loss came mostly from blades/nacelles | ⬜ rows |
| Disagrees 10–100× with wind_tornado × wind at the same hub wind (§5) | Two cells, same towers | tower (both cells) |

**Cell confidence:** stays red; the worst part is red.

**Verified in this pass vs taken from the report:** value shares were read directly from the artifact, value crosswalk or binding and compared with `docs/method/value_basis/solar_wind_value_breakdown.xlsx`, the BESS budget in the catalogue and doc 04, `dashboard/data/substation_reference_budget.csv`, or the real-estate value crosswalks (my arithmetic). Damage colours rest on the findings and section numbers of this report; no source was re-opened.

---

## Follow-up web search (1 Dec 2026)

**Run:** follow-up search only, on the done cell (state kept "done", not re-claimed, no other file changed). One agent, about 20 web searches and 20 page fetches. Goal: the searches the first run could not do (§7), with extra weight on the axis question (3-s gust vs 10-min mean) settled by the two 30 Nov axis checks.

**How pages were read.** Direct PDF downloads were blocked by the network proxy (HTTP 403) from both workspaces. Every page below was read through a summarising fetch tool, not on the page image. Quotes are as that tool returned them. Arithmetic is mine (verified by rerunning it). Nothing here was re-checked by a second agent.

### What was searched

- The paper's ref. 13 (the empirical whole-turbine curve) and ref. 18 (the hazard model).
- Any correction notice for the Wind Energy 2020 tower paper, and later papers that reuse it.
- Field surveys with a stated wind basis: Usagi 2013, Dujuan 2003, Maemi 2003, Saomai 2006, Soudelor 2015, Rammasun 2014, Jangmi 2008.
- Events not reached before: Mujigae 2015, Hato 2017, Mangkhut 2018, Saola 2023, Doksuri 2023, Maria 2017 (site wind), Chido 2024 (Mayotte).
- The WES 2026 review's Table 1 and its xlsx.

### What was found

1. **Ref. 13 identified and read (open preprint).** It is the 2012 *Renewable Energy* paper on tropical cyclone risk to offshore wind farms in China ([IDEAS record](https://ideas.repec.org/a/eee/renene/v44y2012icp180-192.html)); its 2011 Dubrovnik conference preprint is open ([AAU PDF](https://vbn.aau.dk/files/59402879/Typhoon_Dubrovnik.pdf)).
   - Its damage curve runs on a **hub-height 3-s gust**: 0 below the 25 m/s cut-out, 100% at 75 m/s. The hub value is taken as "1.2 times of 3-s gust wind speed at 10m height". The 10 m gust comes from a 2-min storm wind via a 1.15 gust factor.
   - The damage ratio applies to the turbine plus part of the grid system, said to be about 55% of total investment.
   - Its Table 2 gives field points on a "3-s gust" column with no height: Dujuan 2003 at the Shanwei farm 57 m/s (13 of 25 turbines stopped, "damage ratio" 52%), Maemi 2003 74.1 and 87.6 m/s, Saomai 2006 68 m/s (20 of 28 damaged, 5 collapsed, 71.4%), Gujarat 1998 67 m/s.
   - **New label issue (estimated, my arithmetic).** 52% = 13/25 and 71.4% = 20/28 exactly. So for these rows the "damage ratio" is the share of turbines stopped or damaged, not a repair-cost ratio. The 2020 paper says its own ratio is a cost ratio, not a share of turbines.
   - **What it means for the axis.** This is where the 2020 paper's gust wording comes from: ref. 13 argues gust is the better damage measure. It does not show that the 2020 simulations were run on a gust. The 30 Nov "average" reading stands.

2. **Ref. 18 (hazard model) checked, abstract only.** The 2018 *Natural Hazards Review* paper on hurricane wind risk to Mexican households ([Loughborough catalogue record](https://vufind.lboro.ac.uk/PrimoRecord/cdi_proquest_journals_2044369522)). The abstract does not say which wind measure or height the hazard uses. So the independent check's open point (is the hazard really a gust?) stays open. No correction notice for the 2020 paper was found.

3. **Usagi 2013: the wind basis is now verified on the label, and the "57 vs 75.8" question is likely solved.** The EWEA 2015 post-mortem ([DTU Orbit PDF](https://orbit.dtu.dk/files/139273197/Post_mortem_study_on_structural_failure_of_a_wind_farm_impacted_by_super_typhoon_Usagi.pdf)) gives "a maximum wind speed (3s average) of 57 m/s at a 10-m elevation". It says 8 of 25 towers collapsed and 11 of 75 blades broke, with the turbines in an emergency stop. It also gives 76 m/s at hub height as an analysis result for the same 57 m/s.
   - The WES 2026 review's 75.8 m/s for Usagi is most likely that hub value (estimated: the review's citation for that row was not seen).
   - The 2015 forensic study of the same farm ([JWEIA record](https://orbit.dtu.dk/en/publications/failure-investigation-on-a-coastal-wind-farm-damaged-by-super-typ/)) blames stop position, wind direction change and a sharp drop in tower wall thickness (possible design defect). Abstract only; full text still paywalled.
   - Ref. 13's preprint gives the same 57 m/s (3-s gust) for **Dujuan 2003** at the same farm. Two storms ten years apart carry the same number. It may be a coincidence or a reused value; needs a human look.

4. **Maemi 2003: a station gust factor of about 1.9.** The Kyoto DPRI 2004 damage report ([PDF](https://www.dpri.kyoto-u.ac.jp/nenpo/no47/47b0/a47b0t41.pdf)) gives the Miyakojima observatory's maximum instantaneous gust as 74.1 m/s and a maximum wind of 38.4 m/s. The report does not state the averaging time of the 38.4 m/s; in Japanese weather practice it is normally a 10-min mean (my reading, not in the report). Other site gusts were 83 and 87 m/s. All 7 turbines were damaged and 3 collapsed (some by foundation pull-out). The report gives no wind at the turbine sites (turbine records were not public).

5. **WES 2026 review: its field table mixes averaging times.** The preprint's Table 1 footnote says speeds are "10-minute averaged measurements where available; otherwise peak gust information is used" ([preprint PDF](https://wes.copernicus.org/preprints/wes-2026-32/wes-2026-32.pdf); [final article](https://wes.copernicus.org/articles/11/2749/2026/)). For Saomai the text gives a 10-min maximum above 60 m/s and 3-s gusts above 80 m/s. Ref. 13 gives 68 m/s "3-s gust" for the same storm. The xlsx could not be downloaded (403; the fetch tool returned binary). The review does not discuss the 2020 paper or any gust-vs-mean question for fragility.

6. **A published precedent for a mislabelled averaging time.** A 2012 *PNAS* letter ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3421164)) says the PNAS 2012 offshore hurricane-risk paper (used in §2 and §4 as a comparison) fitted its hazard on 1-min winds while calling them 10-min, and overstated risk by about 10×. It concerns that paper's hazard side, not its tower buckling medians. It shows this kind of label error does happen in this literature.

7. **Searched, nothing found at turbine level:** Mujigae 2015, Hato 2017, Mangkhut 2018 and Saola 2023 (the hits were meteorology papers: [NHESS 2025](https://nhess.copernicus.org/articles/25/2255/2025/), [JAMC 2024](https://tethys.pnnl.gov/sites/default/files/publications/Zhang_et_al_2024.pdf)); Doksuri 2023; Chido 2024 in Mayotte (no wind turbine damage found in WMO, NASA, ReliefWeb or EDF pages); Maria site wind for Punta Lima (no reconstructed site wind found). Soudelor news gives 7 of 18 toppled ([Eye On Taiwan](https://www.eyeontaiwan.com/taipower-to-investigate-toppled-wind-turbines)) against 6 in the [Taipei Times](https://www.taipeitimes.com/News/front/archives/2015/08/09/2003624920); the NCDR survey's 6 of 18 stays. Gusts of 202–220 km/h are quoted with no averaging time.

### New fit points (my arithmetic; curve parameters from the live artifact; collapse from the paper's Table 3 DS3)

The axis checks' factor is used: mean at 10 m = 3-s gust at 10 m ÷ 1.425.

| Point | Observed | Wind on curve axis (km/h) | 1 MW / 44 m record (1a): DR / P(collapse) | 3.3 MW live record (2a): DR / P(collapse) |
|---|---|---|---|---|
| Usagi, as fed now (gust) | 8 of 25 towers | 205 | 0.745 / 0.56 | 0.999 / 1.00 |
| Usagi, mean reading | same | 144 | 0.002 / 0.00 | 0.14 / 0.00 |
| Maemi, station gust as fed | 3 of 7 | 267 | 1.0 / 1.0 | 1.0 / 1.0 |
| Maemi, station gust ÷ 1.425 | same | 187 | 0.26 / 0.04 | 0.94 / 0.89 |
| Maemi, station 38.4 m/s as a mean | same | 138 | 0.001 / 0.00 | 0.08 / 0.00 |
| Saomai, ref. 13's 68 m/s gust ÷ 1.425 | 5 of 28 collapsed | 172 | 0.06 / 0.00 | 0.70 / 0.38 |

The Usagi gust-reading row reproduces the first run's F01 (0.745 / 0.561), which checks the code. The Usagi farm used about 660 kW turbines (ref. 13: 16.5 MW, 25 units), so the 1 MW record is the nearest.

### What this confirms or changes

- **The axis finding holds.** Nothing found says the 2020 curves are on a 3-s gust. Ref. 13 explains where the gust wording came from without showing a gust step in the simulations. No correction notice exists. Axis confidence stays about 85% as in the independent check.
- **The Team view entry ("wrong": wind-type mismatch, tower collapse overstated) still holds, with one caveat to add.**
  - The mismatch stands: the curves are fed a gust on an axis built as a mean.
  - "Overstated" holds against the curve's own meaning and against most farm counts (§4 and the 30 Nov follow-up).
  - Caveat: Usagi (8 of 25, gust basis now verified) and Maemi (3 of 7) had **more** collapses than the curves give once the input is corrected to a mean (about 0 expected). Usagi had a suspected wall-thickness defect and bad stop positions; Maemi's machines were small and older, with foundation pull-outs. So the corrected-axis curve is not a fix on its own. The field points still call for a wider population curve (refit (b)1), not just an axis shift.
- **Cell confidence: red, unchanged.** No part grade changes.
- **New small label items** (for the next doc pass, not raised in the Label_mismatches sheet by this run): ref. 13's "damage ratio" is a share of turbines, not a cost ratio; the WES 2026 table and ref. 13 mix gust and mean bases, so field points must be re-based one by one before any refit.

### Remaining gaps

- Ref. 13 journal version (paywall): check that the 2012 curve and Table 2 match the 2011 preprint.
- Ref. 18 full text: the hazard's wind measure and height.
- Authors' confirmation of the 2020 axis.
- JWEIA 2015, EFA 2016 and EFA 2011 full texts (paywall); a City, University of London 2017 open-access paper on cyclone turbine failures was blocked by a bot check ([link](https://openaccess.city.ac.uk/id/eprint/17878/1/WS_cyclone_wind_turbine_2017OA.pdf)).
- WES 2026 Table 1 xlsx and the citations behind its rows (Usagi 75.8, Jangmi 53.4 m/s).
- Dujuan vs Usagi: same 57 m/s at the same farm (needs a human look).
- Maemi: the averaging time of the 38.4 m/s value, and winds at the turbine sites.
- Taipower Soudelor investigation report; Punta Lima reconstructed site wind.
- Everything here was read through a summarising fetch tool; key pages (ref. 13 preprint Table 2, Usagi post-mortem, DPRI Maemi report) should be opened on the page image.
