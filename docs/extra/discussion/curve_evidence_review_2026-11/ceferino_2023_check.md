# Ceferino, Lin & Xi (2023) checked against the hurricane × solar curve

Prepared for JL, 17 Dec 2026. Report only: nothing in any repository was changed.

## Answer in one paragraph

The paper is real field evidence, but thin: 14 large ground-mounted sites in the Caribbean, about 5 of them failed, winds are modelled, not measured. SJ's figures are quoted correctly: the 73–116 m/s range is on p. 7 and the 63–72 m/s Risk Category I design range is on p. 3. But "x ≈ 1.0–3.4" pairs the lowest gust with the highest design wind and the highest gust with the lowest design wind. For any one design wind the range is narrower: x ≈ 1.0–2.6 (design 72 m/s) or 1.3–3.4 (design 63 m/s). Converted this way, the paper sits between our central and upper-resistance scenarios below x = 2; our lower-resistance scenario is more fragile than the paper under every reading. Above x = 2 the paper's failure chance is still rising (about 45–70% at x = 2, 90% at x ≈ 2.6–3.4), which confirms that holding at DR(2) is a lower bound, mainly for the upper-resistance scenario (DR(2) = 0.58). It does not give numbers good enough to continue or reshape the curve: no site in the data saw a gust much above about 100 m/s, the sites' real design wind is unknown, and the paper measures "chance a site failed", not a damage ratio. Grade: T3 for direction and rough position; every curve parameter stays T4.

## What I read myself, and what I took from others

| Item | Status |
|---|---|
| Paper main text, pp. 1–8 and 10 (NSF public copy of the published article) | Read myself, page by page. |
| Paper p. 9 (Figs. 8–9, Table 2) | Seen at low zoom only; not relied on. |
| Figs. 4b and 6b | Read by eye from the plots; values marked "approx." |
| Supplementary Information (site-by-site Table 2) | **Not opened.** Points about it below come from THE TEAM's claim register (TCWS-C118), not from me. |
| Our curve | Recalculated myself with the repo evaluator's own function, from the v2.1 artifact on `main` (758669b). Fixed-tilt parameters on `jl/sj-review-reply-dec` (v2.2) are identical; I checked. |
| The hold-at-DR(2) rule in v2.2 | Taken from JL's description; I did not test it in code. |
| Height and terrain of the paper's winds | Not stated in the pages I read. What I say about them is my own background knowledge, marked as such. |

On quoting: I am limited to one short exact quote per source. I used it on the figure that matters most and gave page pointers for everything else.

## 1. What the paper measures

- **Equipment.** Two groups: 46 rooftop sites (mostly homes in Puerto Rico) and 14 large ground-mounted sites, 13 MW on average (pp. 2–3, Table 1). Only the ground-mounted group is relevant to us. The paper does not say whether they are fixed-tilt or tracker, and does not split by part (this matches THE TEAM's register, TCWS-C010).
- **Failure.** One yes/no state per site. For ground-mounted sites, "failure" means extensive damage (clip and racking failures) in more than 50% of the site's panels (p. 4, §3.1; also Fig. 2 caption, p. 3). Reported failure types: clip failures, racking fracture and buckling, bolt shear, bolt loosening, and knock-on damage from debris of failed panels (p. 3).
- **Evidence type.** Field observations combined with a simulation. Failures come from reports and newspapers, checked on NOAA and Google Earth satellite images (p. 3). These are blended, by a Bayesian update, with an older numerical study (Goodman) that was made for rooftop racks in Atlanta and scaled to San Juan (pp. 4–5). No lab tests.
- **How many, which storms.** 14 ground-mounted sites, Hurricanes Irma and Maria, 2017, Caribbean (p. 3; Dorian 2019 is rooftop only, Fig. 2). 36% of the 14 had failure, i.e. 5 sites (p. 3). THE TEAM's register says the supplementary table gives 4 or 5 depending on how one site at exactly 50% is counted; I did not check that.
- **Result for ground-mounted (p. 7, §4.2; Figs. 5c–d, 6b).** Gust with a 50% chance of failure: 90 m/s (the starting assumption was 81 m/s). Spread β: 0.15. The paper notes 14 points are too few to pin down the spread.
- **Authors' own caution.** They say the sites had known build problems (undersized racks, under-torqued bolts) and performed below code (p. 8), and that more data are needed to know if mainland US sites behave the same (p. 7).

## 2. The wind measure

- **3-second gust, in m/s** (p. 3, §2.2; axes of Figs. 4 and 6).
- **Modelled, not measured.** Storm tracks and maximum winds from HURDAT2, a wind-profile model plus background wind, then a gust factor from an empirical formula to go from 1-minute sustained wind to 3-s gust (p. 3; the paper prints "1-m sustained", which I read as 1-minute). The factor's value is not given in the main text.
- **Checking.** Compared with one station (San Juan airport, Maria). That station stopped recording before the peak (p. 3, Fig. 3). So the peak gusts at the sites are not confirmed by any measurement.
- **Height and terrain.** Not stated in the pages I read. My background knowledge, not the paper: HURDAT2 winds are 10 m, open exposure, so the gusts are probably on the same basis as the code's basic wind speed. Treat as an assumption.
- **Are 73–116 m/s in the paper?** Yes, p. 7: the paper describes the range "from a 10 to 90% failure probability in the posterior, 73 and 116 m/s". It refers to the average fitted curve for ground-mounted sites (Fig. 6b): 10% chance of site failure at 73 m/s, 90% at 116 m/s.
- **Two cautions on that range.**
  - The observed ground-mounted failures began at 83 m/s, average 91 m/s (p. 4, Fig. 4b). The 73 m/s figure is the fitted curve's 10% point, below the lowest observed failure.
  - In Fig. 4b the highest site gust is about 100 m/s (approx., read by eye). So the 116 m/s point is the fitted curve extended beyond any site in the data.
- **Design winds in the paper.** Puerto Rico: 63–72 m/s for Risk Category I and 57–76 m/s for Risk Category II (p. 3). San Juan Risk Category II: 71 m/s (p. 7). Miami-Dade: 69 m/s Risk Category I (p. 8). Ground-mounted sites "can be" designed to Risk Category I (p. 3); the paper does not say what the 14 sites were actually designed to. Odd point to check: the Risk Category I range starts higher (63) than the Risk Category II range (57).

## 3. Converting to our x

x = (event gust ÷ design gust)². Paper points used: 10% = 73 m/s, 50% = 90 m/s, 90% = 116 m/s.

| Design wind assumed | Design gust (m/s) | x at 10% | x at 50% | x at 90% | Gust at x = 2 (m/s) | Paper's failure chance at x = 2 (approx.) |
|---|---|---|---|---|---|---|
| Risk Cat. I, Puerto Rico low end | 63 | 1.34 | 2.04 | 3.39 | 89 | 43% |
| Risk Cat. I, Miami-Dade | 69 | 1.12 | 1.70 | 2.83 | 98 | 63% |
| Risk Cat. I, Puerto Rico high end | 72 | 1.03 | 1.56 | 2.60 | 102 | 71% |
| Risk Cat. II, Puerto Rico low end | 57 | 1.64 | 2.49 | 4.14 | 81 | 23% |
| Risk Cat. II, San Juan | 71 | 1.06 | 1.61 | 2.67 | 100 | 69% |
| Risk Cat. II, Puerto Rico high end | 76 | 0.92 | 1.40 | 2.33 | 107 | 80% |

The last column is my estimate: a smooth curve through the paper's 73 and 116 m/s points. It reproduces the paper's own figure of 0.23 at 80 m/s (p. 8), so it is a fair stand-in.

Other choices, same for every row:

| Choice | Effect on x |
|---|---|
| Event gust 10% too high (gust factor, height or terrain) | every x is 19% lower (× 0.81) |
| Event gust 10% too low | every x is 21% higher (× 1.21) |
| Event and design gust both moved to array height by the same rule | no change (it is a ratio) |
| Site sheltered or more exposed than open terrain | not known; acts like the ± 10% rows |
| Sites built below code (the paper says some were) | true x is higher than shown; size unknown |

Main point: the design wind choice alone moves x by about 30% (63 vs 72 m/s). It matters more than any other choice.

## 4. Comparison with our fixed-tilt curves

Our values, recalculated. "Array DR" is the module field and support structure together, weighted by their values in the reference profile. The curve formula is carried past x = 2 only to show where it would reach 90%; v2.1 stops at 2 and v2.2 holds at DR(2).

| | x at 10% | x at 50% | x at 90% | Value at x = 2 |
|---|---|---|---|---|
| **Paper, design 72 m/s** (chance of site failure) | 1.03 | 1.56 | 2.60 | about 71% |
| **Paper, design 63 m/s** (chance of site failure) | 1.34 | 2.04 | 3.39 | about 43% |
| Ours, lower-resistance, array DR | 0.73 | 1.15 | 1.73 | 0.96 |
| Ours, central, array DR | 0.94 | 1.49 | 2.23 (past 2) | 0.82 |
| Ours, upper-resistance, array DR | 1.18 | 1.87 | 2.81 (past 2) | 0.58 |
| Ours, lower-resistance, chance of full replacement state | 0.82 | 1.20 | 1.76 | 0.96 |
| Ours, central, chance of full replacement state | 1.06 | 1.55 | 2.28 (past 2) | 0.80 |
| Ours, upper-resistance, chance of full replacement state | 1.33 | 1.95 | 2.86 (past 2) | 0.53 |

Module field and support structure alone give almost the same x values as the array rows (within 0.06). Full-plant table values at x = 2: lower 0.94, central 0.80, upper 0.58.

The two kinds of rows are not the same thing. The paper's number is the chance that more than half of a site's panels failed. Ours is a cost share. The closest like-for-like is our "chance of full replacement state".

What it shows:

- **Below x = 2.**
  - Central: lines up closely with the paper if the design wind is 72 m/s (1.06 / 1.55 against 1.03 / 1.56). If the design wind is 63 m/s, central is too fragile and upper-resistance is the match (1.33 / 1.95 against 1.34 / 2.04).
  - Lower-resistance: more fragile than the paper under every Risk Category I reading.
  - So: central is about right to somewhat fragile; lower is fragile; upper is about right to somewhat robust. The paper falls inside our central-to-upper band.
- **Above x = 2.**
  - The paper's curve keeps rising: from about 45–70% at x = 2 to 90% at x ≈ 2.6–3.4.
  - Central and lower are already at 0.82 and 0.96 at x = 2. They are at or above the paper there, so holding them loses little.
  - Upper is at 0.58 at x = 2. The paper says damage keeps growing past that, so the hold understates most in this scenario.
  - Our curves climb a little faster than the paper's. Our spread is 0.30 on x; the paper's average curve works out to about 0.36.
- A caution on the close central match: it depends entirely on picking 72 m/s. It is not proof the central curve is right.

## 5. What this supports, and how strongly

| Option | Supported? |
|---|---|
| Counting events above x = 2 instead of withholding them | Yes. Sites in the paper's wind range at and around x = 2 did fail. |
| Holding at DR(2), labelled as a lower bound | Yes, as a direction. The paper's failure chance is still rising above x = 2, so a held value is a floor. |
| Continuing the formula above 2 | Only in direction, not in numbers. The data stop near 100 m/s (x ≈ 1.9–2.5); beyond that the paper's own curve is an extension. |
| Reshaping the curve below 2 | Weak hints only: lower-resistance looks pessimistic, spread could be slightly wider. Not enough to act on. |

Strength: in its own units (site failure chance against gust in m/s) the paper is field evidence, and THE TEAM's register already grades it that way. Moved onto our x-axis it depends on an assumed design wind and an assumed link from "site failed" to damage ratio. That makes it **T3 (published proxy)** for direction and rough position. It does not lift any curve parameter above **T4**.

Reasons it is weak: 14 sites, 4–5 failures; modelled winds with no measurement at the peak; unknown design basis and known build defects; fixed-tilt and tracker not separated; one yes/no state, no cost information; the same storms and area as the Perry data, so it is not independent of it (THE TEAM's register, TCWS-C015).

## 6. What is needed before changing the curve

1. **The joint input decisions.** Which design wind (Risk Category I or II, which code edition) and which gust definition (averaging time, height, terrain) Hazard and Damage both use. Until these are fixed, the paper's x can sit anywhere from about 1.0 to 1.3 at the 10% point.
2. **The paper's site table (Supplementary Table 2).** Site-by-site gust and damage percent would let us place each site on x and see how many sit above 2. I have not opened it.
3. **A link from "site failed" to damage ratio.** The damage percent column in that table may help; claims or repair cost data would be better.
4. **Other studies.** At least one independent source for high winds: post-storm surveys from mainland US events, wind-tunnel or structural test results for racking and clips, or the Goodman study the paper builds on (rooftop only, so limited).
5. **Claims data.** Any insurer or owner loss data for utility-scale sites at known wind speeds, especially fixed-tilt and tracker separately.
6. **Measured winds.** Better wind estimates for the 14 sites (reanalysis or observed gusts), since the paper's peak winds are unconfirmed.

## Short note for SJ

> SJ, I checked Ceferino, Lin & Xi (2023) against the hurricane × solar curve. Read: main text pp. 1–8 and 10. Not read: the supplementary site table.
>
> Your figures are in the paper. 73–116 m/s is on p. 7 (10% to 90% chance that a ground-mounted site has extensive failure, 3-s gust). 63–72 m/s for Risk Category I in Puerto Rico is on p. 3.
>
> One correction to "x ≈ 1.0–3.4". That range pairs the lowest gust with the highest design wind and the highest gust with the lowest. For one design wind it is x ≈ 1.0–2.6 (72 m/s) or 1.3–3.4 (63 m/s).
>
> Three limits. (1) It is 14 sites with about 5 failures, and the winds are modelled; the one station stopped before the peak. (2) No site saw much more than about 100 m/s (Fig. 4b, read by eye), so the 116 m/s point is the fitted curve extended. (3) It is a chance of site failure, not a damage ratio, and the sites' real design wind is not given.
>
> Against our curves: the paper falls between central and upper-resistance below x = 2. Above 2 its failure chance is still rising, which supports reading the held value as a lower bound, most of all for upper-resistance. It does not give numbers to continue the curve. I grade it T3 for direction; parameters stay T4.
>
> To go further we need the joint decision on design wind (Risk Category I or II) and gust definition. That choice moves x by about 30%. Can Hazard say which design gust it passes for fixed-tilt sites?
>
> JL

## Sources

- Ceferino, L., Lin, N., Xi, D. (2023). Bayesian updating of solar panel fragility curves and implications of higher panel strength for solar generation resilience. *Reliability Engineering & System Safety* 229, 108896. doi:10.1016/j.ress.2022.108896. Read at https://par.nsf.gov/servlets/purl/10481168 (same copy THE TEAM's source register lists as TCWS-S002).
- aamani-ai/Damage_Modeling, `main` at 758669b: `docs/cells/tropical_cyclone_wind_solar/current/tropical_cyclone_wind_solar__model_v2_1__docs_r2__curve_artifact.json`, `scripts/reference_helpers/tropical_cyclone_wind_solar_v2_curve_eval.py`, the full-plant screening table and the claim register in the same folder. Branch `jl/sj-review-reply-dec`: v2.2 artifact, compared for fixed-tilt parameters only.
