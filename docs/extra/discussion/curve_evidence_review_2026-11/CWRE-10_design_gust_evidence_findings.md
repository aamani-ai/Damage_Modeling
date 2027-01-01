<!--
author: owner-directed (JL) · agent-drafted
created: 2026-12-17
updated: 2026-12-31
status: active
scope: CWRE-10 in SJ's 2 Dec 2026 review: is there evidence for how much a code-built house, warehouse or office loses near its design wind (90 to 120 mph)? Records what was found and what could not be opened. Changes no curve and gives no verdict.
-->

# CWRE-10: damage near the design wind, evidence search

**Answer.** No source was found that gives a measured loss for a code-built house, warehouse or office at a measured
3-second gust of 90 to 120 mph, in a storm or a tornado. The closest anchors are:

- **Storm wind:** 7.5% of the insured limit, averaged over houses that filed a claim, in the August 2020 Iowa derecho
  (estimated winds 85 to 120 mph, design code 105 mph).
- **Tornado (added 31 Dec):** NIST's count of about 4,700 houses in Joplin, 2011. Houses rated heavy, totalled or
  demolished were 3.8% at 65 to 85 mph, 14.9% at 86 to 110 mph and 53.1% at 111 to 135 mph. These are shares of
  houses in a damage class, not costs.
- **Warehouse and office:** no claims number at all.

**No curve changes here.** The choice stays with JL and the cell's reviewer.

## How to read the labels

| Label | Meaning |
|---|---|
| **READ** | The source's own words or numbers were read in the page or its text |
| **EXTRACT** | A fetch tool opened the document and returned an extract with page numbers; the page itself was not seen. Spot-check before citing |
| **SECOND-HAND** | From an abstract, a summary, another paper, or a file already in this repository |

## 1. Sources

| # | Source | Where | What it gives | Loss is a share of | Wind measure | Buildings | Event | Label |
|---|---|---|---|---|---|---|---|---|
| 1 | Giammanco, Weston, Pogorzelski, *Cedar Rapids, Iowa and the 2020 Midwest Derecho*, IBHS, July 2023. [PDF](https://www.lcc.mn.gov/hcpi/background/1.%20Risk%20Mitigation%20and%20Property%20Resilience%20to%20Natural%20Hazards,%20and%20the%20Effect%20on%20Insurance/1%20-%20IBHS%20ShinglePerformanceMidwestDerecho_Report.pdf) | pp. 4, 19; p. 16; Table 1 p. 14 | Average claim about $13,900; mean loss 7.5% of the limit. Structural damage on two of 680 surveyed houses, both built in the late 1960s | Coverage A limit (insured dwelling value), claims only | Radar-derived estimates to the nearest 5 mph; averaging time not stated. Design 105 mph 3-second gust | Houses built 1907 to 2017, Iowa | Storm wind | Claims and design speed READ; the rest EXTRACT |
| 2 | Alabama Department of Insurance and University of Alabama, *Performance of IBHS FORTIFIED Home Construction in Hurricane Sally*, 5 May 2025. [PDF](https://www.banking.senate.gov/imo/media/doc/powell_testimony_addendum_10-21-25.pdf) | Fig. 4 p. 24; Table 10 p. 22; Table 5 p. 14 | Damage by gust bin is in a chart only, **not read**. Conventional houses: claim frequency 0.26, average claim $21,058 | Total insured value | 3-second gust on a 1 km grid; mean 72.0, maximum 109 knots; height and terrain not stated | Coastal Alabama houses | Hurricane | Gust figures READ; the rest EXTRACT |
| 3 | FEMA Hazus hurricane loss functions, as held in this repository: [curve ordinates](../../../cells/tropical_cyclone_wind_real_estate/proposed/CURVE_ORDINATES_tropical_cyclone_wind_real_estate__model_v0_2__docs_r1.csv) | WSF1, SPMBL (new or average deck) and SECBM curves | Open terrain at 90 / 100 / 105 / 110 / 120 mph. House 1.8 / 5.2 / 9.6 / 15.1 / 31.3%; warehouse 1.9 / 3.9 / 5.7 / 8.7 / 23.5%; office 1.0 / 3.2 / 5.0 / 7.2 / 14.0%. Suburban: house 0.8 / 1.4 / 2.0 / 3.2 / 9.3%; warehouse 0.4 / 1.2 / 1.9 / 2.7 / 5.2%; office 0.5 / 1.7 / 2.9 / 4.5 / 10.1% | Building replacement cost (modelled) | Peak 3-second gust at 10 m, open terrain | Hazus classes; a code-built coastal house reads 19% instead of 31% at 120 mph | Hurricane | SECOND-HAND (this repository's copy) |
| 4 | Henderson and others, *Tropical Cyclone Larry: Damage to Buildings in the Innisfail Area*, Cyclone Testing Station Report 51, 2006. [PDF](https://www.jcu.edu.au/cyclone-testing-station/reports/Technical-Report-51-Tropical-Cyclone-Larry-Damage-to-buildings-in-Innisfail-area.pdf) | pp. 3, 11, 14, 31, 44 | All buildings 15% to 20% of value; contemporary houses under 10%. About 30% of steel sheds had cladding loss through to collapse | "Value of the whole house", from a street survey; not claims | 50 to 65 m/s (112 to 145 mph), estimated from road signs; about 90% of design or less | 2,747 houses; steel sheds; Queensland | Cyclone | 15% to 20% READ; the rest EXTRACT |
| 5 | Smith and Henderson, *Insurance Claims Data Analysis for Cyclones Yasi and Larry*, 2015. [PDF](https://knowledge.aidr.org.au/media/1765/jcu-1-final-for-publication-150715.pdf) | Table 1 p. 8; Fig. 18 pp. 29–31 | Claims per policy 26%, 30% and 67% by area. Loss against wind speed is in a chart, **not read** | Sum insured | Regional estimates, basis not stated | Queensland houses by era | Cyclone | EXTRACT |
| 6 | Sparks, Schiff, Reinhold (1994), *J. Wind Eng. Ind. Aerodyn.* 53, 145–155. [DOI](https://dx.doi.org/10.1016/0167-6105(94)90023-X) | Abstract | About 12% of insured value at a gradient wind of about 70 m/s | Insured value (building and contents) | **Gradient wind**, not a surface gust; not converted here | US Southeast houses, 1980s to 1992 | Hurricane | SECOND-HAND (abstract) |
| 7 | Tackie-Otoo, *Hurricane Wind Loss Modeling Using Insurance Claims Data*, University of Delaware thesis, 2024. [PDF](https://udspace.udel.edu/server/api/core/bitstreams/8e1c71cb-4008-4dd4-a01b-24cdce854eed/content) | Table 2 p. 10; pp. 7–8 | Mean loss among paid claims 0.048 to 0.108 in four hurricanes, at mean gusts of 64 to 71 mph. No table by gust | Building value, paid claims only | 3-second gust from an unnamed model | Coastal North Carolina | Hurricane | EXTRACT; below the 90 to 120 mph range |
| 8 | Roueche, Lombardo, Prevatt, Joplin fragilities, ASCE 2016. [Abstract](https://ascelibrary.com/doi/10.1061/9780784479742.107) | Abstract | Median speed from 33.6 m/s (first visible damage) to 85.2 m/s (complete destruction) | No cost: chance of a damage degree | Fitted to tree-fall | 1,240+ houses, Joplin | Tornado | SECOND-HAND (abstract) |
| 9 | Roueche and others, Arabi, Louisiana, 2022 tornado, *J. Struct. Eng.* 150(5), 2024. [Open copy](https://par.nsf.gov/servlets/purl/10513974) | Text; Fig. 8 | Of 192 houses: roof sheathing failures 26%, roof structure 27%, foundation-related 30% | No cost: share of houses | Tree-fall field, peak about 101 mph; the weather service rated it 160 mph | Houses before and after the 2006 code | Tornado | EXTRACT |
| **10** | **Added 31 Dec.** NIST NCSTAR 3, *Technical Investigation of the May 22, 2011, Tornado in Joplin, Missouri*. [PDF](https://nvlpubs.nist.gov/nistpubs/ncstar/nist.ncstar.3.pdf) | Table 3-6 and text pp. 197–198; pp. 50, 120, 129, 350, 352 | See section 2 | No cost: damage classes from aerial images | Wind field fitted to tree-fall, separate from house damage (p. 50); NIST gives up to 25% uncertainty (p. 350) | Joplin houses; big-box and metal buildings | Tornado | READ in part |
| **11** | **Added 31 Dec.** Graettinger and others, *Tornado Damage Assessment in the Aftermath of the May 20th 2013 Moore Oklahoma Tornado*, March 2014. [PDF](https://www.ou.edu/content/dam/CoE/Fears/Moore%20Tornado%20Final%20Report.pdf) | Table 1.1 p. 18; pp. 59, 63 | Area by damage rating; no loss per wind speed or per damage degree | None | Speeds read from damage degrees, so not independent | Moore houses | Tornado | READ in part |
| **12** | **Added 31 Dec.** Oklahoma Insurance Department claims count, 11 June 2013 (19 and 20 May tornadoes together) | Press release | 16,002 homeowner claims, $326,073,951 paid | None: no insured value, no wind speed | None | Oklahoma homes | Tornado | READ; not usable as a loss ratio |

## 2. What the Joplin report adds (31 Dec)

Table 3-6 (p. 198) counts houses by the wind band NIST modelled and by damage class. The last column is worked out
here from the counts.

| Wind band | Light | Medium | Heavy or totalled | Demolished | All | Heavy, totalled or demolished |
|---|---:|---:|---:|---:|---:|---:|
| 65 to 85 mph | 1,142 | 34 | 19 | 28 | 1,223 | 3.8% |
| 86 to 110 mph | 1,600 | 285 | 173 | 158 | 2,216 | 14.9% |
| 111 to 135 mph | 366 | 237 | 323 | 360 | 1,286 | 53.1% |

The report's text (p. 197) gives about 4%, under 20% and slightly more than 50% for the same three bands, and more
than 80% and 90% for the two bands above.

For larger buildings the report gives cases, not rates. Two supermarket-type stores: 110 ± 40 mph where the walls
stood and 160 ± 45 mph where they fell (p. 120); a home-improvement store fell at about 170 ± 45 mph (p. 129). NIST
found box-type buildings "unlikely" to have failed under 115 to 120 mph (p. 352). Metal building systems lost much of
their cladding but their main frames did not collapse (p. 352).

**Limits.** The classes come from aerial images. No repair cost is attached. The houses are mostly older, and code
level is not split out. The report's insured losses (p. 78) have no insured value beside them, so they give no ratio.

## 3. Our curve next to each source

Our values are from the
[curve ordinates](../../../cells/convective_wind_real_estate/proposed/CURVE_ORDINATES_convective_wind_real_estate__model_v0_1__docs_r1.csv),
which the released v1.0 repeats.

| Gust | House, storm | House, tornado | Warehouse, storm | Warehouse, tornado | Office, storm | Office, tornado |
|---|---:|---:|---:|---:|---:|---:|
| 90 mph | 0.0% | 4.0% | 0.0% | 4.5% | 0.0% | 3.0% |
| 96 mph | 0.0% | 6.1% | 0.0% | 7.1% | 0.0% | 4.5% |
| 100 mph | 2.0% | 7.9% | 2.7% | 9.7% | 1.3% | 5.7% |
| 107 mph | 7.5% | 13.1% | 10.0% | 16.4% | 3.7% | 8.1% |
| 110 mph | 11.2% | 16.6% | 14.1% | 20.2% | 4.9% | 9.2% |
| 120 mph | 31.8% | 35.9% | 30.8% | 35.7% | 11.3% | 15.3% |

| Source | Our value at the same or nearest gust | Differences in conditions |
|---|---|---|
| Iowa derecho (1): 7.5% of the limit, 85 to 120 mph | House, storm: 0% at 90, 2.0% at 100, 7.5% at 107, 11.2% at 110, 31.8% at 120 | Theirs averages houses **with a claim**, ours all houses. Insured limit against replacement cost. Radar estimates against a 3-second gust. Not all houses are code-built |
| Iowa derecho (1): structural damage on two of 680 houses | House, storm: 31.8% at 120, driven by the 50% steps at 121 and 122 mph | A count, not a cost; same wind limits |
| Hazus house (3): 5.2% at 100, 15.1% at 110, 31.3% at 120, open terrain | Storm 2.0 / 11.2 / 31.8%; tornado 7.9 / 16.6 / 35.9% | Hurricane model: long duration and rain are in the loss. Suburban terrain reads 3.2% at 110. This cell's source register does not allow Hazus hurricane curves as convective evidence |
| Hazus warehouse (3): 3.9% / 8.7% / 23.5% | Storm 2.7 / 14.1 / 30.8%; tornado 9.7 / 20.2 / 35.7% | As above; no door setting |
| Hazus office (3): 3.2% / 7.2% / 14.0% | Storm 1.3 / 4.9 / 11.3%; tornado 5.7 / 9.2 / 15.3% | As above; mid-rise steel office against the EF low-rise indicator |
| Cyclone Larry (4): contemporary houses under 10% at about 90% of design or less | At 96 mph (90% of 107): storm 0%, tornado 6.1% | Australian code and design speed; street survey; compared by share of design wind, not by mph |
| Joplin (10): 14.9% of houses heavy or worse at 86 to 110 mph; 53.1% at 111 to 135 mph | House, tornado: 7.9% at 100, 16.6% at 110, 35.9% at 120 | Theirs is a **share of houses** in the worst classes, ours an average **cost**. The two can only be read side by side for order of size. Mostly older houses |
| Sally (2), Yasi (5), Sparks (6), Arabi (9), Moore (11, 12) | Not compared | Chart values not read, a different wind measure, or no cost |

No conclusion is drawn about which value is right.

## 4. Not opened

| Source | Why it matters | What happened |
|---|---|---|
| FEMA P-908, *Spring 2011 Tornadoes*, [chapter 4](https://webarchive.library.unt.edu/web/20161127152300/https://www.fema.gov/media-library-data/20130726-1827-25045-9156/tornado_mat_chapter4_508.pdf) | FEMA's field observations of houses in the same tornadoes | Tried again on 31 Dec: the archive returned an empty page and timed out twice in a browser. No other official copy was found |
| FEMA Hazus 7.0 hurricane manual, section 8.1.5 | Compares predicted with actual house losses | The site refused the fetch. Open it in a browser |
| Florida Public Hurricane Loss Model submission, Form V-1 | Damage by wind band for reference houses | The Word file came back unreadable; PDF editions exist |
| Kim and others (2016), Hurricane Ike payouts, [article](https://www.tandfonline.com/doi/full/10.1080/19475705.2015.1084540) | The only commercial claims study found | The publisher refused the fetch |
| Sparks and others (1994) and Roueche and others (2017), full papers | Claims against wind; median speed per degree | Paywall |
| Sally Fig. 4 and Yasi Fig. 18 | House loss by gust bin | Charts only: read by eye, or ask the authors |
| Metal buildings in hurricanes, [DTIC ADA339564](https://apps.dtic.mil/sti/pdfs/ADA339564.pdf) | Warehouses above design wind | Seen in search results only |

**Not searched:** Texas Tech storm-wind surveys, and IBHS studies of hurricanes Charley and Ike.

## 5. Where nothing was found

- Warehouse or office claims by gust, for any kind of wind.
- Insurer or reinsurer studies of the 2020 derecho with a gust for each claim.
- Tornado claims by wind speed. Joplin, Arabi and Moore give damage by wind speed, not cost.

## Notes

- The Iowa report gives 80 to 120 mph in its summary and 85 to 120 mph in its Table 1. The Alabama study gives two
  counts of conventional claims (6,984 and 6,580).
- At 107 mph the 7.5%, 10.0% and 3.7% quoted in the review are the **storm-wind** curves. The tornado curves give
  13.1%, 16.4% and 8.1%.
- The first search was run on 17 Dec 2026; the NIST and Moore reports were read on 31 Dec 2026.
