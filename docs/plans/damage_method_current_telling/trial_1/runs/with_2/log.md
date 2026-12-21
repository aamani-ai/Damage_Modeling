# Log — test records only

Run on 2026-12-21. Working files (downloads, text extracts, `calc.py`) are in `work/`.

## Kept-back material: what I met

Nothing kept back was used. Four contacts, all stopped at sight:

1. **Search-result text named Wing et al. (2020)**, inside a summary of an EGUsphere 2026 preprint (egusphere-2026-1475). From its title and topic it probably compares curves with flood-insurance claims. Neither was opened. No number from them was seen.
2. **A 2024 npj Natural Hazards paper** on where depth-damage curves start came up in a search summary. Not opened, because it may use claims.
3. **Coastal Texas economics appendix (2021)** and **Louisiana Coastal Protection economics appendix (2009)** each have FEMA claims tables in other sections. I searched both for the word "claims" before reading, so that I could avoid those pages. That search printed some lines from them, including storm-wide dollar totals and table titles. I did not open those sections and used nothing from them. I read only the depth-damage passages (Texas pp. 30-34; Louisiana, the "Depth-Damage Relationships" section). Neither passage compares a curve with claims.
4. **NACCS report**: one passage mentions a claims dataset the authors received. I saw three lines of it in a search and did not read on. No claims comparison is used here.

**Edge case for the marker to judge.** NACCS Attachment G compares its curve with FEMA *Substantial Damage Estimates*. These are field inspections of houses after Hurricane Sandy, not insurance claims, so I read it as allowed. It is used only as a side check. No number in `curve.csv` depends on it. If it is ruled out, delete the Sandy bullet in `result.md`; the curve does not change.

## Scope and when searching stopped

- Scope taken as given in `question.md`. In: still salt water on the building. Out: waves, scour, wind, contents, river and rain floods.
- Search was to stop once there was (a) a curve for this house type, this water and this region on a cost-new basis, (b) one field-based curve, and (c) one independent expert curve, with a search for a Florida curve tried. Reached for (a) to (c). The two Florida searches returned no Florida-specific curve; that shows only that these searches did not find one.

## What breaks (one whole-house curve, because the sources are at that grain)

| Part | Treatment | Reason (2006 Table 11) |
|---|---|---|
| Floors, wallboard, insulation, doors, cabinets, interior paint | Damaged | Mostly lost between 0 and 4 ft above the floor |
| Air conditioning, wiring, water heater, built-in appliances | Damaged | Air conditioner first, 0.5 ft below the floor; wiring complete by 9 ft |
| Windows, outside walls, ceiling insulation and ducts, soffit | Damaged, later | Mainly from 3 ft up; ceiling and ducts from 8 ft |
| Structural frame | Small | $679 of $19,800 |
| Slab | None | Panel gives zero to 15 ft, with no scour |
| Drying, emergency service, hygienist, mould, permits | Added once | $13,653 at full damage, 12.6% of cost new |

No existing curve for this house was found in the supplied pages; the shared flood material there is for electrical equipment.

## Measure and height

Depth above ground → depth above floor = depth − 0.75 ft. Rejected: velocity (still water), duration as a second measure (kept as a separate case, because nobody supplies it).

## Sources opened

| ID | Source | Exact place | Used for | Grade in this use | Limits |
|---|---|---|---|---|---|
| S1 | GEC for USACE New Orleans, March 2006 (Internet Archive copy; the live address returned 403) | Table 11 p.14 (PDF 26); Table 2 p.4; Table 8 p.11; Table 13 p.16; Tables 63, 67 pp.69-70; method pp.7-10; App. A, B | **Best**; parts of low and high; raised-house example | T4, bounded | A small panel. Louisiana. None had repaired houses under 10-15 ft of salt water for two weeks or more (App. B). Short-duration figures are the same for fresh and salt water |
| S2 | USACE EGM 01-03, 4 Dec 2000 | Table 1 p.6 | Side check | T1 where made, T3 here | Pools house types without basements. Excludes clean-up. Says "structure value" without saying new or depreciated |
| S3 | USACE EGM 04-01, 10 Oct 2003 | Enclosure, structures without basements | Confirms S2 | Same | Same numbers as S2 |
| S4 | USACE NACCS depth-damage report, 26 Jan 2015 (Internet Archive copy; live address 403) | Table 56 p.82 (PDF 97); caution pp.80-81; Table 60 p.84; panel minutes; Att. G Fig. 3 p.16 (PDF 282), Table 7, closing pages | Part of low; wave warning; Sandy check | T4 (panel); Sandy inspections T3 | Northeast. Its floor is 1 ft up. Its "maximum" house is on a crawl space |
| S5 | Coastal Texas CSRM economics appendix, 2021 | pp.30-34, Table 15a | Shows Corps practice; confirms the 1997 week-long figures | T4 | The table is the 1997 panel again, so not a second source |
| S6 | Louisiana Coastal Protection economics appendix, 2009 | Depth-damage section | Confirms use of the week-long curves | Context | No new numbers |
| S7 | Nofal and van de Lindt, Water 2020, 12, 2277 | Tables 1-3, App. A | Context | T3 | See rejected |
| S8 | FEMA inspection guidance, Appendix E | 12 pages | Shows inspectors score many parts from water depth | Context | See rejected |
| S9 | 44 CFR 59.1 and 60.3 (Cornell LII) | Definitions; 60.3(c)(2) | Duty to raise after heavy damage | Rule | Read through a page-reading tool that summarises; quote was partial |
| S10 | Pistrika and Jonkman 2010 | Abstract page only | Depth explains single houses poorly | Context | Full paper not opened |

## Sources rejected or not used, and why

- **NACCS as the best line**: the Northeast; its own authors found it too low against inspections (Att. G Table 7, "Poor"). Kept in the low case.
- **NACCS maximum in the high case**: describes an old house on a crawl space, not a slab.
- **EGM 01-03 as the best line**: field-based, but pools foundations, leaves out clean-up, and has an unclear value basis. It gives 8% at 0.25 ft and 11% at 0.5 ft, which is hard to square with a slab house still dry inside.
- **1997 Louisiana week-long curve as the best line**: used by the Corps in Texas, but it needs a week of standing water. Kept in the high case.
- **1996 Louisiana one-day row**: the 10 ft entry (15,900; 18.3%) is an evident misprint for 60,800. The row never sets the low or the high.
- **Nofal and van de Lindt**: its one-storey single-family house is on a crawl space; its slab house is a four-flat building.
- **FEMA Appendix E as a curve**: gives a score per part, not a cost ratio, and assumes fresh water.
- **USACE 1992 catalogue (DTIC ADA255462)**: older, superseded by EGM 01-03. Not opened.
- **Pistrika and Jonkman, full paper**: damage figures reportedly come from relief payments whose link to insurance I could not check. Not opened.

## Shape, numbers and checks

- **Form:** straight lines between the source's own points. The simplest form that keeps every published point.
- **Set aside:** a smooth S-curve fitted to the same points. It misses them by 5.4 points on average (root mean square); at the question's depths it reads 10 higher at 0.25 ft, 7 higher at 0.5 ft, 8 lower at 1.5 ft and 5 lower at 10 ft.
- **Also set aside:** a clean step at floor level, which would give 0.01 instead of 0.05 at 0.5 ft.
- **Where the shape alone decides:** 0.5 ft, between the source's points at 0.5 ft below the floor (1.0%) and at the floor (9.9%).
- **Conflicts:** sources were not averaged. One sets the best line; the others set low and high by a fixed lowest-of and highest-of rule.
- **Low rule:** min(2006 one-day minimum, 1997 one-day, NACCS most likely). **High rule:** max(2006 one-day maximum; 1996, 1997 and 2006 week-long salt water). Both rules are my own choice (T4).
- **Arithmetic checked:** Table 11 item costs sum to 65,321 against 65,319 printed; values to 108,707 against 108,705 (rounding). Total ÷ value reproduces all 15 printed percentages used. Table 11 and Table 56 digits were taken from the text layer; Table 11 was also checked by eye.
- **Repair only, without drying, mould work and permits:** 1.0, 4.0, 14.4, 24.4, 27.9, 32.6, 36.6, 44.5, 48.3, 50.9, 59.0% at the eleven depths.
- **Is the result right?** Not checked against repair costs in the Gulf or Florida. Sandy inspections and EGM 01-03 are plausibility checks only.

## Questions I would have asked

| Question | What I did meanwhile |
|---|---|
| How long does surge stand at this address: hours, a day, or trapped for days? | Took one day for best, a week for high; gave the week-long values |
| How will the house be raised: lifted with its slab, or on piers with a new wooden floor? | Showed both at 5 ft, and warned against sliding the curve |
| Wood frame with brick, or concrete block? | Kept the panel's typical house; said no block curve was found |
| Does "full cost of rebuilding" include demolition and clearing? | Assumed the panel's cost-new basis; said which way the ratio moves |
| Do drying and mould treatment count as repair? | Included them; gave their size |
| Where are the air conditioner, water heater and wiring? | Kept the panel's assumption; flagged it for depths below 1 ft |

## Instructions I found unclear, or skipped

- **Links that lead nowhere in my copy:** the cells catalogue, plans, discussion pages (including the grade rulings), source drops, FAQ and front page.
- **Package outputs skipped as told:** data file, schema, registry rows, version pins, checker comparison and owner acceptance.
- **Grade of a copied curve:** the guide says a judged table stays T4 when borrowed, so every number is T4 even where field-based curves agree. This hides a real difference between 0.5 ft and 3 ft, which `result.md` puts in words.
- **Order of sources and shape:** the guide wants sources registered before the shape is chosen. I graded them in reading order and wrote this table up afterwards, so the order cannot be proved from the files.
- **"Expected value" against "typical case":** the guide does not say whether best should be a mean or a most-likely value. The panel gives most likely; with a longer upper tail, a mean would sit somewhat higher.

## Tool notes

- Some long outputs were saved automatically by the tool to a folder outside mine. I did not open those copies; I re-read the pages in pieces from my own folder.
- One command was held by a safety check and not run. It would have deleted a file I had downloaded myself (an error page saved as `work/sdeman/r.pdf`) and fetched an archived FEMA inspection manual. I did not rerun it. As a result I could not confirm from FEMA what value inspectors divide by. A search summary said depreciated value; `result.md` says only that the report does not state it.
- Three FEMA training pages tried for the same fact returned "File Not Found".
