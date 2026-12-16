# tropical_cyclone_wind × wind: tower curve wind-speed axis, independent check

Date: 30 Nov 2026. Report only. Written for JL. Sections 1 to 6 were finished before the earlier file `tropical_cyclone_wind_x_wind_axis_check.md` was opened. Section 7 was added afterwards.

**Question.** In the 2020 Wind Energy tower paper (DOI 10.1002/we.2436), is the wind speed on the tower fragility and loss curves (Table 3, Fig. 5, Fig. 6) a 3-second gust at 10 m or a 10-minute average at 10 m?

**Answer.** The paper labels it a 3-second gust at 10 m. The numbers behave like a mean (10-minute average) wind speed at 10 m. My conclusion is **average, with the gust label most likely wrong**. Confidence about 85%.

**Note on quoting.** The house rule is to quote exactly. I am limited to one short exact quote per source, so each source below has one exact quote and the other sentences are described in my own words with a page pointer so they can be opened and read. Table numbers are copied exactly.

How to read the "checked" column: **V** = I read it myself on the page image or page text. **H** = taken from an automated text-extraction helper's summary of the same PDF, not seen by me on the page.

---

## 1. What the 2020 paper says the wind speed is

Source: [DOI 10.1002/we.2436](https://doi.org/10.1002/we.2436) (official), read in an unofficial copy, https://docs.wind-watch.org/Jaimes-2019.pdf (18 pages; printed page numbers below).

The one exact quote from this paper (Section 3.3.2, p. 10, V): "20 intensity levels of wind speed measured at 10 m height". That sentence gives no averaging time and does not say gust or mean.

| Item | Where | What it says (my words) | Checked |
|---|---|---|---|
| Hazard measure | Sec. 2.1, p. 3 | States that the chosen intensity is the 3-second gust at 10 m, including ground friction and local topography. The same paragraph notes that other studies used a 10-minute mean or a hub-height gust. | V |
| Hazard file | Fig. 1, p. 3 | The hazard file header gives the intensity only as maximum wind speed in km/h, with a mean and variance per event. | V |
| Hazard curves | Fig. 3, p. 8 (the caption printed under it is the Fig. 4 caption) | Two site hazard curves. X-axis is labelled 3 s gust at 10 m height, km/h. | V |
| Earlier literature | Sec. 2.3.1 to 2.3.2, p. 5 | Says ref. 13 argued gust is a better damage measure than mean, and that ref. 13's formula uses a gust factor of 1.15 (2-minute mean to 3-second gust) and a hub-height gust equal to 1.2 times the 10 m gust. These are descriptions of ref. 13, not steps in this paper's own simulation. | H |
| Loss curve formula | Eq. 1, p. 5 | Defines V as the 3-second peak gust at 10 m in km/h. No-damage limit is 90 km/h at 10 m (p. 6, V). | H (Eq. 1 text), V (p. 6) |
| The 20 levels | Sec. 3.3.2, p. 10 | 20 levels from 108 to 252 km/h (30 to 70 m/s) at 10 m; 30 simulated wind fields per level; each simulation lasts 10 minutes. | V |
| Fragility axis | Fig. 5, p. 12 | X-axis labelled 3 s gust at 10 m height, km/h. | V |
| Fragility fit | Sec. 3.3.4, p. 13, Eq. 11 | The largest value of each response history is fitted to a lognormal at each simulated level; im = V. | V |
| Fragility numbers | Table 3, p. 12 | µ and σ per turbine and damage state. No unit printed. Values in Section 4 below. | V |
| Loss axis | Fig. 6, p. 13 | Both panels' x-axes labelled 3 s gust at 10 m height, km/h. | V |
| Loss text | Sec. 3.3.5, p. 15 | Says the fitted loss curves are shown against peak gust at 10 m. Fitted V50 values: 106.77, 82.52 and 73.30 km/h for 44, 80 and 100 m hub heights. | V |

So every label in the 2020 paper says gust. The only place with no label is the sentence that actually defines the simulated levels.

## 2. How each simulated level is really defined

All read by me on pp. 10 to 13 of the 2020 paper (V).

- The wind field is built from a **mean** wind speed profile (the ref. 39 tropical-cyclone model), written as Eq. 8: U(z) = U10 × [(z/10)^η + η1·sin(z/δ)·exp(−z/δ)], with η = 0.128.
- U10 is the only wind-speed input to Eq. 8. The paper never defines U10 in words. In a mean-profile formula, the 10 m scaling value is the mean speed at 10 m. This is my reading, not a statement in the paper.
- Turbulence is then added with a standard simulation method and the IEC 61400-1 spectrum and coherence. The paper says the mean force on the structure follows the mean profile of Eq. 8.
- Each simulation is 10 minutes long.
- The fragility step takes the maximum of the **structural response** in each run, not the maximum of the wind record.

**Search for a gust step.** I looked for any step that reads a 3-second maximum from the simulated wind record, or divides or multiplies by a gust factor, before the curves are fitted. I found none in Section 3.3. The helper's word search of Section 3 reported no occurrence of "3-second", "gust factor" or "averaging" (H). The only gust factor in the paper (1.15) sits in the literature review and belongs to ref. 13.

**Best case for the gust label** (I tried to make it):
1. Stated five or more times: Sec. 2.1, Eq. 1, Fig. 3, Fig. 5, Fig. 6, Sec. 3.3.5, and the Fig. 7 map legend.
2. The paper explains why gust was chosen (ref. 13) and says gust matches the Mexican hazard model it uses.
3. U10 is not defined in words, so the paper does not openly contradict itself.

**Why that case is weak.** All of it is labelling. Nothing in the method produces a gust number. A 10-minute simulation scaled by a mean-profile formula produces a 10-minute mean at 10 m. If the authors had set each level as a gust, they would have needed a gust factor to get the mean for Eq. 8, and none is given.

## 3. The 2021 sister paper (DOI 10.1002/we.2600)

Source: https://onlinelibrary.wiley.com/doi/full/10.1002/we.2600 (open access; full page text read in the built-in browser, V).

- Same three turbines (1, 2.5, 3.3 MW; 44, 80, 100 m), same mean-profile model, same latitude, same damage states, and it says the set-up follows the 2020 paper.
- Exact quote, from the definition under its Eq. 5: "IM is the mean wind speed in m/s at a height of 10 m".
- Simulated levels are 44 to 70 m/s at 10 m in 2 m/s steps, 15 simulations per level. Figure captions give the level as U10 (for example U10 = 50 m/s).
- It does not state "10-minute" or any averaging time, and has no gust factor.
- Not checked: the axis labels inside its figure images (Fig. 7 fragility curves). I read the text only.

## 4. The 2022 UNAM thesis

Source: https://ru.dgb.unam.mx/items/a398f715-5cf7-4afc-aa32-2460089c5977 (PDF 0830031.pdf, 200 PDF pages; printed page = PDF page − 30). The author is a co-author of the 2020 paper. Pages 42, 70, 71, 76, 100 and 101 read by me on the page image (V).

**Axis definition.**
- Sec. 4.3.1, p. 70: the mean wind speed at 10 m is chosen as the intensity measure for the fragility analyses. (V)
- p. 71: 20 levels of mean wind speed at 10 m, from 30 to 70 m/s in 2 m/s steps, 30 simulations per level and turbine. Fig. 4.4 plots the simulated mean profiles against U(z=10). (V) This is the same range, level count and simulation count as the 2020 paper.
- p. 76, Eq. 4.2: the fragility is a lognormal in ln(IM), with IM given as Ū(10). (V)
- p. 76, Sec. 4.5: says the chapter's results were used for the fragility, vulnerability and risk analysis in the published paper (its ref. 4, which the helper identified as the 2020 paper, H).

**Gust-to-average factor.**
- Sec. 3.2.3, p. 42: a gust factor of 1.425, written as Ū3 = 1.425·Ū600 (subscripts are averaging seconds), taken from the Durst plot in the Mexican CFE standard. Example: 41.91 and 59.17 m/s gusts become 29.42 and 41.54 m/s 10-minute means. (V)

**How the 2020 hazard and the curves were combined in the thesis.**
- Sec. 5.5.2, p. 100: the hazard curve for the Oaxaca site is taken from the 2020 paper. The thesis says the original curve is in 3-second gust, km/h. Exact quote: "These values have been transformed to 10-min averaged values in m/s." The factor used is 1.425. (V)
- Fig. 5.11, p. 101: the converted hazard curve; x-axis labelled U600(10) in m/s. (V)
- Eq. 5.19, p. 100: the fragility is then integrated against this converted hazard. (V)

So the thesis author treats the fragility axis as a 10-minute mean and converts the gust hazard before combining. The 2020 paper did not do this (Section 5).

**Table 4.6 (p. 76) against 2020 Table 3.** Thesis values are ln(m/s); 2020 values are ln(km/h). Both tables read by me (V). Arithmetic run in code by me: median = exp(µ); km/h ÷ 3.6 = m/s.

| Turbine | State | 2020 µ | 2020 median km/h | 2020 median m/s | Thesis LN µ | Thesis median m/s | 2020 ÷ thesis | 2020 median ÷ 1.425, m/s |
|---|---|---|---|---|---|---|---|---|
| 1 MW | DS1 | 5.0567 | 157.1 | 43.63 | 3.7706 | 43.41 | 1.005 | 30.62 |
| 1 MW | DS2 | 5.2239 | 185.7 | 51.57 | 3.9476 | 51.81 | 0.995 | 36.19 |
| 1 MW | DS3 collapse | 5.3165 | 203.7 | 56.57 | 4.0319 | 56.37 | 1.004 | 39.70 |
| 2.5 MW | DS1 | 4.9838 | 146.0 | 40.56 | 3.7038 | 40.60 | 0.999 | 28.47 |
| 2.5 MW | DS2 | 5.0619 | 157.9 | 43.86 | 3.7884 | 44.19 | 0.993 | 30.78 |
| 2.5 MW | DS3 collapse | 5.2276 | 186.3 | 51.76 | 3.9540 | 52.14 | 0.993 | 36.32 |
| 3.3 MW | DS1 | 4.9284 | 138.2 | 38.38 | 3.6527 | 38.58 | 0.995 | 26.93 |
| 3.3 MW | DS2 | 5.0328 | 153.4 | 42.60 | 3.7584 | 42.88 | 0.993 | 29.90 |
| 3.3 MW | DS3 collapse | 5.1642 | 174.9 | 48.58 | 3.8897 | 48.90 | 0.994 | 34.09 |

Other Table 4.6 values (V): LN σ = 0.0421, 0.0420, 0.0449 (1 MW); 0.0498, 0.0471, 0.0478 (2.5 MW); 0.0521, 0.0499, 0.0505 (3.3 MW). GEV µ = 3.7653, 3.9411, 4.0293; 3.6799, 3.7603, 3.9327; 3.6286, 3.7258, 3.8486. 2020 Table 3 σ = 0.0462, 0.0455, 0.0485; 0.0517, 0.0491, 0.0516; 0.0556, 0.0540, 0.0567.

Result: all nine 2020 medians match the thesis medians within 0.8% after only a km/h to m/s change. If the 2020 axis were a real 3-second gust and the thesis axis a 10-minute mean, the 2020 medians would be about 1.425 times higher (a gap of 0.354 in µ). The gap found is at most about 0.007. The two sets of curves are the same curves, and the thesis calls their axis a mean wind speed at 10 m.

## 5. Did the 2020 paper combine a gust hazard with these curves directly?

Yes, as far as the paper shows.
- The hazard is defined as 3-second gust at 10 m (Sec. 2.1) and its curves and event maps are labelled that way (Fig. 3; Fig. 7 legend). (V)
- Sec. 3.3.5 to 3.4, p. 15: the loss curves are attached to each turbine and the hazard is convolved with them in the CAPRA-GIS software to get event losses, average annual loss and the loss exceedance curve. (V)
- No conversion between gust and mean is described anywhere between the hazard and the curves. (V for pp. 3, 6, 8, 10 to 15; H for the rest.)
- The thesis later says that the paper's hazard curve is in gust and needs the 1.425 conversion before use with the fragility (Section 4 above). (V)

Effect, estimated by me and not stated in any source: if the hazard really is gust and the curves really are on a mean axis, the 2020 losses are too low, because a hazard gust of, say, 204 km/h is only about 143 km/h as a 10-minute mean, which is below the 1 MW collapse median.

## 6. Conclusion

**Average.** The wind speed on the 2020 Table 3, Fig. 5 and Fig. 6 curves is, by how it was produced, the mean wind speed at 10 m of a 10-minute simulated record. The "3 s gust" label is most likely a labelling error carried over from the hazard side of the paper.

**Confidence: about 85%.**
- High confidence that the axis is a mean and not a gust: the method (mean-profile input, no gust step), the 2021 paper's definition, and the thesis medians matching within 0.8%.
- Lower confidence on "10-minute" exactly: the 2020 and 2021 papers never state the averaging time. It comes from the 10-minute simulation length and from the thesis using U600 for the hazard it pairs with the curves.

**What would overturn it.**
1. The authors' code, or a statement from them, showing that each level's U10 was set so that the simulated 3-second peak at 10 m (or mean × a gust factor) equals the level.
2. A correction notice for the 2020 paper, or the thesis author saying the Chapter 4 "mean" wording is the error.
3. Evidence that the Mexican hazard model the 2020 paper relies on (its ref. 18) is in fact a mean wind speed, which would make hazard and curves consistent again (though under a different label).
4. A rerun of the simulation showing a tower collapse median near 57 m/s gust rather than 57 m/s mean for the 1 MW model.

Who could settle it: the corresponding author of the 2020 paper or the thesis author.

**For THE TEAM's curve (describe only, no change made).** If the repository records this source's anchors as 3-second gust at 10 m, they should be treated as 10-minute mean at 10 m. On a gust axis the same damage would sit at roughly 1.425 times higher speed (thesis factor; other gust factors exist and I did not compare them).

### Not checked
- 2020 paper pp. 1, 2, 4, 5, 7, 9, 16 to 18 were not read on the page image. Sec. 2.3.1 to 2.3.2 and the Eq. 1 definition (p. 5) come from the helper (H).
- 2021 paper: figure images (axis labels).
- Thesis: Sec. 3.2.1 (the wind model), p. 73 (Sec. 4.4.2), Fig. 4.8 axis label, Table 5.4, and all pages other than 42, 70, 71, 76, 100, 101.
- The 2020 paper's ref. 18 (the hazard model) was not opened.
- A direct download of the 2020 PDF from my own workspace was blocked (network 403), and a script to extract its text inside the browser was not permitted. I read page images in the built-in browser instead.
- DOI links https://doi.org/10.1002/we.2436 and https://doi.org/10.1002/we.2600 failed to load through the fetch tool; the open copy and the Wiley page were used.

### Verified by me vs taken from elsewhere
- Verified by me: every row marked V; both parameter tables; the median arithmetic.
- Taken from the helper (H): word-search results for Section 3 of the 2020 paper; Sec. 2.3 content; the identity of thesis ref. 4.
- Estimated by me: the reading of U10 as the 10 m mean; the direction of the loss effect in Section 5.

---

## 7. Comparison with `tropical_cyclone_wind_x_wind_axis_check.md`

Read only after Sections 1 to 6 were written. The earlier file was not edited.

**Same result.** Both checks conclude "average", for the same four reasons: mean-profile input with no gust step in the 2020 paper, the 2021 paper's mean definition, the thesis's mean definition and 1.425 conversion of the 2020 hazard, and matching collapse medians. The three DS3 rows in the earlier table equal mine (56.575 / 56.368, 51.763 / 52.144, 48.583 / 48.896 m/s; differences −0.37%, +0.74%, +0.65%). Thesis PDF page numbers (72, 100 to 101, 106, 130) and the 2020 Sec. 2.1 wording also agree with what I saw.

**Points where I disagree or differ.**

| # | Earlier file | This check | Size |
|---|---|---|---|
| 1 | Puts the Sec. 3.3.2 sentence on the 20 levels on PDF p. 11. | The Sec. 3.3.2 heading and that sentence are on p. 10; the section runs on to p. 11. | Small (page pointer) |
| 2 | States as fact that the assigned level is the reference mean of the profile, and that this proves a mean axis. | The paper never defines U10 in words and never says the level is U10. That link is a reading, a strong one, but not a printed statement. I would write "inferred", not "proves". | Medium (strength of wording) |
| 3 | Headline says the levels are 10-minute means. | Neither the 2020 nor the 2021 paper states an averaging time. "10-minute" rests on the simulation length and on the thesis. I hold "mean" firmly and "10-minute" less firmly. The earlier file cites thesis p. 103 for a 600 s record length; I did not check that page. | Medium |
| 4 | Gives no confidence figure. | About 85%, with four things that would overturn it. | Addition |
| 5 | "Pages still to check: none needed to settle the axis." | I would keep two open: the 2020 paper's hazard source (its ref. 18), to confirm the hazard really is gust, and the authors' own confirmation. Neither is likely to flip the answer, but "none" is too strong. | Small |
| 6 | Says author confirmation would clarify how the gust-labelled curve was used in the 2020 risk calculation. | The paper already shows it: Sec. 3.3.5 to 3.4 convolve the gust hazard with these curves in CAPRA-GIS with no conversion step. What is unknown is only whether an unreported conversion happened inside the software. | Small |
| 7 | Describes the 1.15 factor as a 2-minute mean to 3-second gust conversion at hub height. | As the helper reported p. 5, 1.15 is the 2-minute to 3-second factor, and the hub-height step is a separate 1.2 multiplier on the 10 m gust for a 90 m hub. I did not read p. 5 on the page, so this one is unresolved, not a firm disagreement. | Small, unverified by me |
| 8 | Compares collapse (DS3) medians only, "within 0.8%". | All nine medians (DS1 to DS3) compared; all within 0.8%. Same finding, wider base. | Addition |
| 9 | Says the 2021 Fig. 7 curves were verified on the mean axis. | I read the 2021 text only, not its figure images, so I can neither confirm nor dispute that. I also note the 2021 runs differ from 2020 (44 to 70 m/s, 15 simulations per level), which the earlier file treats correctly as a new analysis. | Coverage gap on my side |
| 10 | Calls the thesis the "source thesis". | The thesis is dated 2022, after the paper. Its p. 76 says the Chapter 4 results were used in the published paper, so "same underlying analysis" is fair, but "source" could mislead on dates. | Wording |
| 11 | Not mentioned. | Three extra label facts from the 2020 paper: the hazard file header says only maximum wind speed (Fig. 1); the hazard-curve figure on p. 8 carries the Fig. 4 caption by mistake; the event-loss maps (Fig. 7) carry a 3 s gust legend. | Addition |
| 12 | Uses the farm-count field fit from the 30 Nov review as support. | Not checked here. Taken from someone else in both files. | Not checked |

No disagreement on the main answer, the numbers, or the 1.425 factor.

