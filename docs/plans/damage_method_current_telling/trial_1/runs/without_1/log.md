# Log (test records only)

## Sources opened

| Source | Used for |
|---|---|
| USACE New Orleans / G.E.C., March 2006, Donaldsonville to the Gulf depth-damage report (archived copy; the live link returned 403) | Tables 2, 7, 8, 11, 12, 13, 63, Appendices A and B. Main source |
| USACE EGM 01-03 (4 Dec 2000) | Table 1, one storey, no basement |
| USACE EGM 04-01 (10 Oct 2003) | Read; curves are for basements, not used |
| USACE NACCS Physical Depth Damage Function Summary Report, Jan 2015 (archived copy) | Tables 9, 10, 55, 56; valuation and mould notes in the panel minutes |
| USACE/IWR NED Manual, Flood Risk Management, 2013 | pp. 30 and 46, structure value is depreciated replacement value |
| IPET Volume VII appendices (Katrina) | Table 1-2: same 1996 New Orleans panel curve as in the 2006 report. Read, not used in a number |
| Hazus curve library on Zenodo, record 10027236 | Galveston curve 139 quoted; others looked at (see rejected) |
| ORNL/Tuskegee flood tests, OSTI 885989 | Summary, pp. xiii-xvi: which parts survive |
| NEMA GD 1-2019 (New Jersey state copy) | Section 3 table, wiring |
| FEMA Technical Bulletin 2, Aug 2008 (Montana state copy) | Table 2, material classes. Read as a check, not cited |
| NAHB Cost of Constructing a Home 2024 | Table 1, cost shares |
| NOAA CO-OPS API, 6-minute water levels, datum MHHW | Hours above MHHW + 3 ft: Fort Myers 8725520 Ian 16; Galveston Pier 21 8771450 Ike 40; Apalachicola 8728690 Michael 17; Cedar Key 8727520 Helene 9; St Petersburg 8726520 Helene 11; Grand Isle 8761724 Ida 8; Dauphin Island 8735180 Sally 0 (peak 3.09 ft) |
| 44 CFR 59.1 (Cornell LII) | Definition of substantial damage |

## Sources rejected or left out, and why

- FIA A-zone and V-zone one-floor curves (in the Hazus library): published and allowed, but not Gulf salt water or slab
  specific. Lower than the best line (0.26 at 3 ft, 0.45 at 10 ft). Not averaged in.
- Galveston 139: no document found stating its water type, value basis or origin. Quoted as disagreement only.
- Wilmington 179 and St. Paul 173: other regions, no basis found.
- The 1996 and 1997 Louisiana panels: older, and they disagree strongly with each other. 1997 used only in the high column.
- The live FEMA page for Technical Bulletin 2 returned 403, so a state copy was read.

## Kept-back material met

- **Coastal Texas Study, Appendix E-1 (economics).** Downloaded for its curve section. A word search showed that it has a
  section on FEMA flood claims with tables. I saw headings and one sentence naming the storms, no amounts. I stopped,
  used nothing from it, and did not reopen it. I tried to delete the file; the deletion was held by the permission
  system and I did not retry, so it is still in `src/ctx/`.
- **Search results** listed a Nature Communications paper (and a slide copy) comparing curves with flood-insurance
  claims. Not opened. The search tool's summary repeated a line saying that curves match observations poorly, and a count
  of claims. Not used.
- **NACCS report.** Two or three lines about an incomplete claims dataset appeared in a word search; I did not read that
  section or the verification attachment. The page with the curve's description says that the no-basement curves came out
  lower than FEMA substantial-damage estimates. Those are not claims, but I did not use the remark.
- **Session notes.** My session was started with the computer owner's standing notes, which mention a damage-curve
  project. They hold no curve numbers and I opened nothing they point to.

## Outside my folder

- To find a Python with numpy, I tested whether an interpreter existed at a few standard paths (`/usr/bin`,
  `/opt/homebrew/bin`, `/opt/anaconda3`, `~/miniconda3`) and ran one. No documents were listed or read there.
- One long command output was saved by the tool outside my folder. I did not open it; I re-ran the command.

## Questions I would have asked, and what I did meanwhile

1. Wood frame, brick veneer or concrete block? Assumed a mix, mostly wood frame; block sits towards low.
2. Does repair cost include drying, cleaning and mould treatment? Included. Without the added amounts best falls by up to 0.07.
3. How long does the water stay? Assumed mostly one day (70/30 with one week).
4. Does replacement value include demolition, driveway, landscaping and utility fees? Left out driveway, landscaping,
   outdoor structures, impact and utility fees; kept permits, design and general site costs. Demolition left out.
5. Will the slab be lifted, or a new wood floor built on piers? Unknown; warned that the curve cannot just be shifted.
6. Is there an attached garage, and where are the air handler, ducts and water heater? Allowed for in the low-high range.
7. Should repairs to current code count? Left out, and said so.

## How best, low and high were computed

- Depth above floor = depth above ground - 0.75; straight lines between table rows.
- Inputs at 1, 1.5, 2, 3, 4, 5, 6, 8, 10 ft (percent): 2006 panel 70/30: 19.1, 31.1, 35.1, 40.8, 47.4, 57.6, 61.6, 65.0,
  74.3. EGM x 0.8 + cleanup: 16.8, 22.0, 25.7, 33.2, 41.9, 49.5, 54.5, 62.9, 69.5. NACCS most likely + half cleanup: 7.5,
  16.7, 23.2, 32.2, 38.3, 43.9, 49.0, 61.6, 68.8. Part-by-part: 22.2, 31.0, 36.4, 42.2, 50.7, 58.6, 63.1, 69.2, 77.4.
- Cleanup amounts are the "associated repair or clean-up" lines of the 2006 report's Table 11.
- Low, from 1 ft: midpoint of NACCS minimum and the lowest of three (NACCS most likely, 2006 one-day panel minimum, EGM x
  0.8 + cleanup). High, 1 to 4 ft: midpoint of the 2006 one-week estimate and its maximum. High, 5 ft up: average of the
  2006 one-week maximum, the 1997 panel (0.92) and the NACCS maximum.
- 0.25 and 0.5 ft: set by judgment. The plain average gave 0.02 and 0.04, but that comes from drawing straight lines
  across the floor step and from the smooth shape of the EGM curve.
- Assumed, no source: 0.8 depreciation, 1.2 repair premium, 70/30 weights, half cleanup on NACCS, fractions lost by part.
- Graded strictly by the weakest input, every point from 1 to 8 ft would be T4 because of those factors. I graded T3
  because the 0.8, 1.2 and 70/30 choices each move best by 0.04 or less.

## Unclear or skipped in my instructions

- The page asks for a table by part with a ratio at each depth; the question asks for the whole building only. I gave the
  parts in words, and no published ratio by part, because my fractions by part are mostly judgment.
- "Site costs" was not defined (see question 4).
- Unclear whether FEMA substantial-damage estimates count as kept back. Treated as not to be used.
- No independent check by a second person. The working script and downloads are in the folder, outside `out/`.
