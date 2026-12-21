# Log (test records only)

Run date 21 December 2026. Working files, downloads and the calculation script are in `work/` in this folder.

## Kept-back material

Nothing kept back was opened, and no claims number entered the result. What I met:

- A search result listed a preprint on Chatham County, Georgia (egusphere-2026-1475). Its summary said it infers depth-damage from flood-insurance claims and compares it with Corps curves. I read only that summary, which held no numbers, and did not open the paper.
- Search results listed Wing et al. 2020 (Nature Communications, s41467-020-15264-2), built on flood-insurance data; not opened. I also left closed two items that may lean on it or on claims: Frontiers in Water 2022 (919726) and npj Natural Hazards 2024 (s44304-024-00004-z).
- A search result listed a FEMA Hurricane Ian claims case study, and Florida's public flood loss model submissions, which I expected to contain claims comparisons; not opened.
- The Louisiana LACPR economics appendix (opened for its damage-curve section) lists a "Table 1, FEMA Flood Claims" in its contents. I saw the title only and did not go to the table.
- FEMA's inland-consequences pages were searched for the words "claim" and "NFIP" before reading (none). I did not open its Excel source workbooks.
- FEMA's curve library also holds the old FIA curves, which rest on past claims. They are a published curve, so allowed; I looked at them and did not use them.

## Sources opened

| Source | Where | Used for |
|---|---|---|
| Coastal Texas Appendix E-2, South Padre Island | Table 20, printed p. 20 (PDF p. 23) | 2015 North Atlantic curve, one storey, no basement, inundation: best, low, high |
| Coastal Texas Appendix E-1, economics | Table 15a, printed p. 34 (PDF p. 39); depreciation p. 18; one day and one week definitions pp. 31-32 | High; first-foot shape; pier comparison; denominator |
| FEMA FAST library, flBldgStructDmgFn.csv (commit 8e285a9) | IDs 147, 148, 139, 179; also 105, 129, 143, 144, 156, 658 | Best (147), Low (139, 179), comparisons |
| FEMA inland-consequences, Building_DDF_LUT_CPFRAworking.csv (commit 757a286) | ID 1401; 1901 for deep foundations | Best |
| Same repository, flBldgDmgFn.csv | IDs 605, 606 | Comparison only |
| Corps EGM 01-03 | Table 1, p. 6 | Independent check |
| Corps EGM 04-01 | whole | Background; basement curves, not used |
| NAHB 2024 construction cost survey | Table 1, PDF p. 3 | Parts-count check |
| FEMA Substantial Damage Estimator manual (Newport Beach copy) | Glossary p. vii; Fig. 3-31, p. 3-27 | 50% test; cost shares seen, NAHB used instead |
| ORNL/TM-2005/34 flood tests | pp. xiii-xv | Mechanism: slab, windows and framing largely recover; carpet, interior doors and some wallboard do not. Fresh water, 2 ft for 72 hours, so not used as a number |
| SDE Appendix E (NC copy), Nebraska damage tables, LACPR economics appendix, CPRA 2023 risk report | damage sections | Read, no number taken |

## Sources rejected or not reached

- **FEMA "BCAR Jan 2011" coastal slab curve (ID 658), 75% at 3 ft and 100% at 4 ft over the floor.** Labelled for Coastal A or V zones, so waves are likely mixed in.
- **New Orleans IDs 151, 152 (one storey, no foundation given) and 156 (a second slab, long-duration version).** Foundation unstated, or a different study's version. 156 gives 56% at 1 ft and 66% at 5 ft, so the New Orleans panels disagree with each other.
- **FEMA ID 606 (assigned to slab houses, coastal still water).** 0% at floor level and 80% at 9 ft; origin unclear, and lower than its own river curve (605) at most depths. Not used.
- **FIA A-zone curve (ID 105).** General flooding, not saltwater; 31% at 5 ft over the floor, below my Low at that depth. A reviewer may want this weighed.
- **Refused automated download, not retried by another route:** the original 2015 study (nad.usace.army.mil; also refused the page fetcher), Zenodo's copy, the 2006 New Orleans panel report (mvn.usace.army.mil), DTIC ADA255462, Corps digital library. The Hazus 2.1 manual on fema.gov refused the shell download and was too large for the page fetcher.
- San Juan economic appendix: page not found.

## How the values were made

- Depth above floor = depth above ground minus 0.75 ft; straight lines between table points.
- Best at 1 to 6 ft: mean of three curves. At 8 ft: (68 + 53 + 67.25) / 3 = 62.75, holding the 2015 curve at its last point. At 10 ft: (62 + 75.5) / 2 = 68.75.
- Worked by hand, 2 ft above ground (1.25 ft over the floor): 27.5, 25 and 31.25, mean 27.9, so 0.28.
- Parts count: NAHB shares without landscaping, deck and driveway (94.7% left). At 4 ft it gives 39% with no repair premium and 2 points for tear-out, 48% with a 1.2 premium and 3 points. I set the loss fractions after seeing the curves, so it is not blind.
- Checks run: 11 points in order, values between 0 and 1, low <= best <= high, none falling with depth, table in the result equal to the CSV.
- Averaging was accepted only because the three share the house type, the hazard and the depth reference. Whether they share a denominator is not confirmed.

## Questions I would have asked

1. How would the house be raised: piers, solid walls or fill? Meanwhile: slab curve only, with a warning about sliding it.
2. How long does surge water stand at the site, and is it behind a levee? Meanwhile: Best assumes about a day, High covers a week.
3. Timber or block walls, and where are the air conditioner, water heater and panel? Meanwhile: ordinary mix, wide range.
4. Should the ratio include the cost of being made to rebuild to current rules once damage passes half the market value? Meanwhile: excluded and said so.
5. Should debris removal count as part of rebuilding cost? Meanwhile: excluded from damage; the Gulf study counts it separately.
6. Does replacement value include builder's overhead and profit? Meanwhile: assumed the same treatment in repair and rebuild.

## Instructions found unclear or skipped

- The guide wants one curve per failing part. I used whole-house curves because the sources are whole-house and the question asks for the whole building; the parts count is a check only.
- The guide prefers withholding to caveating. Nothing was withheld: each point has at least two published curves over it, except 0.25 and 0.5 ft, which are marked as judgement.
- The guide's tiers do not say where an expert panel's published curve sits. I used T3.
- Links to `foundations/questions/`, `foundations/principles/`, `guides/`, `contracts/resiliency_handoff/` and `docs/cells/` lead to pages not in the folder.
- Skipped as release work: JSON, schema, version records, registers as separate files, workbook, capability declaration, release checks.
- Three long command outputs were saved by the tool to a place outside this folder. I did not open those copies and re-read the pages from here in smaller pieces.
