# Hurricane × wind farm tower curves: wind-axis check

**Checked 2026-11-30. Result: average.** The 2020 *Wind Energy* paper labels its hazard, fragility and loss axis as a **3-second gust at 10 m**, but the wind levels used to *derive* its tower fragility and vulnerability curves are **10-minute mean wind speeds at 10 m**. The 2021 sister paper and the source thesis explicitly define the same kind of tower analysis on a 10 m mean axis. The thesis's no-damper collapse medians reproduce the 2020 Table 3 medians to within 0.8% on that unconverted axis. This resolves the operational reading of the tower response, while leaving a real error in the 2020 paper's printed axis label and hazard-to-vulnerability handoff. These are modeled turbine archetypes, not a field-calibrated population curve.

## 1. The 2020 paper: printed axis versus simulated input

**Verified directly** in the [DOI 10.1002/we.2436](https://doi.org/10.1002/we.2436) (official; read in an [unofficial copy on wind-watch.org](https://docs.wind-watch.org/Jaimes-2019.pdf)), §§2.1, 2.3.1–2.3.2, 3.3.2–3.3.5, Table 3, Figures 5–6:

- The declared intensity is exactly **“the 3-second gust wind speed at 10 m height”** (§2.1, PDF p. 3). Equation 1 calls V a 3-second peak gust at 10 m; the Figure 6 fragility/loss x-axis is also labelled as a 3 s gust at 10 m. Thus the *printed* axis is unequivocally gust.
- The structural calculations instead use **“20 intensity levels of wind speed measured at 10 m height”** (§3.3.2, PDF p. 11), from 108 to 252 km/h (30–70 m/s). Each level has 30 simulated wind fields, each lasting 10 minutes. The field starts with a semiempirical **mean** cyclone wind profile, with the 10 m value as its reference and a power-law exponent of 0.128 for open terrain; Veers simulation adds correlated Kaimal-spectrum turbulence. The fluctuating signal contains gusts, but the assigned intensity level is its reference mean. The paper gives no gust factor or calculation turning that level into a 3-second maximum before fitting the Table 3 fragilities or Figure 6 loss curves.
- The paper discusses a 1.15 factor from a different cited model that converts a **2-minute** mean to a 3-second gust at hub height (§2.3.2, PDF p. 5). It is not a conversion applied to these 10-minute simulations.

The paper's wording and its calculations therefore conflict. Ten-minute *simulation duration alone* would not prove a mean axis; the use of the assigned 10 m speed as the mean-profile reference does.

## 2. The 2021 sister paper and collapse medians

**Verified directly** in the [Wiley full text for DOI 10.1002/we.2600](https://onlinelibrary.wiley.com/doi/10.1002/we.2600), §§2.1, 3.1, 5 and Figure 7, using the built-in browser when the web reader could not open Wiley. Its Equation 5 definition says exactly: **“IM is the mean wind speed in m/s at a height of 10 m”** (§5). Section 2.1 identifies the same 1, 2.5 and 3.3 MW tower dimensions as the 2020 work. Section 3.1 builds fields from a semiempirical mean profile and Kaimal-spectrum turbulence; its 10 m simulated levels are 44–70 m/s. Figure 7 shows the no-damper collapse curves on this mean axis.

The 2021 Figure 7 medians are graphical, not printed as a numeric table. The 30 Nov review's research reading said they match the 2020 medians within 1–6%; **that figure-digitization claim is taken from the earlier review, not independently remeasured here**. The direct numeric cross-check below uses the thesis's Table 4.6 for the same no-damper three-tower analysis and the 2020 Table 3. It is stronger than a chart reading.

| Tower | 2020 Table 3 DS3 ln-median μ, ln(km/h) | exp(μ)/3.6, m/s | Thesis Table 4.6 DS3 LN ln-median μ, ln(m/s) | exp(μ), m/s | Thesis minus 2020 |
|---|---:|---:|---:|---:|---:|
| 1 MW, 44 m hub | 5.3165 | 56.575 | 4.0319 | 56.368 | −0.37% |
| 2.5 MW, 80 m hub | 5.2276 | 51.763 | 3.9540 | 52.144 | +0.74% |
| 3.3 MW, 100 m hub | 5.1642 | 48.583 | 3.8897 | 48.896 | +0.65% |

**Verified directly and recalculated:** the source table entries, `exp(μ)` conversions and differences. The near identity is incompatible with a 1.425 gust conversion between the two curves. It supports the conclusion that the 2020 fragility was fit against the mean-profile input and then labelled gust. The 2021 paper's Figure 7 is a new no-damper/TMD analysis, so an exact parameter match is not required.

## 3. The UNAM thesis and conversion

**Verified directly** in the [UNAM repository's 2022 doctoral thesis PDF](https://ru.dgb.unam.mx/bitstreams/eb6c38c1-46ef-4230-a075-89a52d949ce9/download), downloaded from the [repository record](https://ru.dgb.unam.mx/items/a398f715-5cf7-4afc-aa32-2460089c5977) and text-extracted locally. This is the same researcher's thesis and covers the three tower archetypes and the damping work.

- Chapter 4, §4.3.1 (PDF pp. 100–101), selects the **“mean wind speed measured at a height of 10 m”** for fragility. Its 20 levels are 30–70 m/s, with 30 wind-field seeds per level. Chapter 4, §4.4.2 (PDF p. 103), repeats the mean-at-10-m axis; each turbulent realization lasts 600 s. Table 4.6 (PDF p. 106) prints the lognormal DS3 medians used above.
- Chapter 3, §3.2.3 (PDF p. 72), gives the 10-minute-mean-to-3-second-gust equation exactly as **“U3 = 1.425U600”** at 10 m, citing the CFE Durst plot and a field-measurement consistency check. Chapter 5, §5.5.2 (PDF p. 130), explicitly says the 2020 work's **hazard curve** was originally in 3-second gusts and was transformed to 10-minute averages with that 1.425 factor when reused with the thesis's fragilities. This is particularly direct evidence that the paper's hazard and structural-response axes need a bridge.

For a 3-second 10 m gust input, the matching mean is `U600(10) = U3(10) / 1.425`; conversely `U3(10) = 1.425 × U600(10)`. Apply this only after matching height and exposure. The thesis's 1.425 is the explicit factor for this 3-second/10-minute comparison; the paper's 1.15 belongs to a 2-minute-to-3-second, hub-height comparison.

## Decision and review boundary

**Conclusion: average for the generated tower fragility and damage curves, despite the 2020 gust label.** The 2020 simulation method, the 2021 mean-axis definition, the thesis's mean-axis definition and explicit gust conversion, and the three matching collapse medians support that reading. THE TEAM's 30 Nov review found the farm counts fit far better under the average reading; **that field-fit result is taken from that review** and was not rerun for this axis check. Its report also found that some counts still contradict the modeled curves even on the mean reading, so the axis correction does not clear the cell's red confidence.

**Pages still to check:** none needed to settle the axis. For further audit, the 2021 Figure 7 no-damper medians could be digitized independently rather than relying on the earlier review's chart reading. Direct author confirmation would clarify how the 2020 gust-labelled vulnerability was used in its published risk calculations.
