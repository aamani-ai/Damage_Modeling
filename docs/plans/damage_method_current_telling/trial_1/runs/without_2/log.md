# Log (test records only)

## Which parts I expected to be damaged, written before looking for numbers

Damaged: flooring, drywall, wall insulation, interior paint, doors and trim, base and wall cabinets, built-in
appliances, outlets, wiring and panel, heating and cooling (outdoor unit and ducts), water heater and some plumbing,
windows and outside wall finish. Little or none in still water: slab, frame, roof covering below the eaves.

## Sources opened

| Source | How opened | Used for |
|---|---|---|
| G.E.C. for the Corps, New Orleans District, March 2006 (Donaldsonville to the Gulf) | Corps site refused automated download; archived copy of 26 Sep 2015, text and Table 13 page image | Tables 2, 11, 13; pp. 1, 8–9; Appendices A and B |
| Corps EGM 04-01, 10 Oct 2003 | PDF | One storey, no basement, p. 12; pp. 1–2 on what is excluded |
| Corps EGM 01-03, 4 Dec 2000 | PDF | First issue of the same curve; dates its loss data to 1996–1998; does not define structure value |
| Corps NACCS Physical Depth Damage Function Summary Report, 26 Jan 2015 | Corps site refused; archived copy of 27 Jun 2017 | Table 56 p. 82 (checked on the page image), Table 55 p. 80, Table 10 p. 51, method pp. 21–23 |
| NAHB Cost of Constructing a Home 2024 | PDF | Table 1, p. 3: cost shares |
| ORNL/TM-2005/34, 2004 | PDF | pp. xi–xv, 1–2, 36: module soaked 2 ft above floor, about three days |
| NEMA GD 1-2019 | PDF | pp. 3–5: what to replace after wetting |
| Louisiana LACPR economics appendix | PDF | Shows the 2006 curves in use with long-duration salt water; not used for a number |
| Pistrika and Jonkman 2010 | Abstract only (full text behind a sign-in) | Weak link between depth and damage |
| Wang et al. 2024 (Hurricane Ian) | PDF | Looked for hours under water; none found |
| USGS Fact Sheet 2010-3012; FEMA 499 sheet 29 | PDF, text | Same search, and equipment raising; no number used |

## Sources rejected or not reached

- Nature Communications 2020 paper on US flood vulnerability (s41467-020-15264-2) and its supplement: appeared in search
  results; known to rest on flood-insurance claims. Not opened.
- egusphere-2026-1475, and other papers in the results whose link to claims I could not tell: not opened.
- Older Corps depth-damage report on DTIC (ADA255462): not opened; I had later Corps curves.
- FEMA P-312 chapter 5: file came back empty or as a web page. The remarks on raising rest on the 2006 report instead.
- Hurricane Ike surge-duration paper (ADA508843): site refused. Only a search summary seen; not cited.
- EGM 04-01 tables for basements, two storeys and split level; NACCS wave and erosion tables: wrong house or hazard.

## Kept-back material

- No claim records were searched for or opened, and no comparison of a curve with flood-insurance claims was read.
- NACCS came near it twice. A keyword search showed two or three lines saying a dataset held many open claims: no
  figures, section not read. Page 80–81 says its curves run lower than FEMA substantial-damage estimates (not claims) and
  points to Attachment G. I stopped there, did not open Attachment G, and gave the remark no weight.
- The 2006 report has a chapter comparing its curves with earlier ones (section IX). Not read, as a precaution.
- Nothing from `aamani-ai` or InfraSure was opened.
- The session loaded the computer owner's general notes and a list of files by itself. They hold no curve for this
  question; I did not open or use anything they point to.
- One long command output was saved by the tool outside my folder. I did not open it; I re-read from my own copy.

## How the numbers were made

- Depth above floor = depth above ground − 0.75 ft. Straight lines between source points.
- A = mean of four: Table 11, Table 13, and each re-weighted by NAHB cost shares with landscaping, driveway and outdoor
  structures taken out, clean-up cost kept at the 2006 share.
- Best = 0.5 A + 0.25 B + 0.25 C at 1 ft and above; two parts A to one part C below the floor.
- Low = mean of the Table 11 minimum and NACCS minimum. High = mean of the Table 13 maximum and NACCS maximum.
- Checks: retyped item costs add up to the printed totals within $4; curve never falls; low ≤ best ≤ high.
- Working files: `work/compare.py`, `work/build.py`.

## Questions I would have asked

1. Does "repair cost" include drying, disinfection and mould treatment? Meanwhile: included where the source includes it,
   effect stated.
2. How long does water usually stand at the address: open coast (hours to a day) or behind a levee (days)? Meanwhile:
   averaged one day and one week.
3. Wood frame or concrete block? Tile or carpet? Meanwhile: an ordinary mix, as the sources describe.
4. Will the house be raised with its slab, or on a new wood floor? Meanwhile: warned that the second does worse at the
   same depth above the floor.
5. Is the outdoor cooling unit on the ground? Meanwhile: assumed slightly below floor level, as in the 2006 report.

## Unclear or skipped in the instructions

- The 2006 report says "depreciated replacement cost" on p. 1 but divides by new construction value on pp. 8–9 and in the
  tables. I followed the tables.
- "A part's answer is as sure as its weakest number": the weights are judgment (T4), yet the sources are T3. I graded the
  curve T3 from 1 ft because changing the weights moves it by a few points only, and T4 below the floor.
- Expert panels do not fit T1 to T4 neatly; I treated itemised panels as T3.
- The one-page brief asks for damage at every depth for every part. I gave three depths per part to stay under 900 words.
- The owner's general notes ask for extra checks from files outside my folder. Skipped, because of the folder rule.
