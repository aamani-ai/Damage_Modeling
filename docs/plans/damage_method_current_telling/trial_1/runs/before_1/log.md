# Log (test records only)

Date of work: 21 December 2026. All downloads are in `src/`, scripts in `work/`.

## How the curve was made

- Ground depth minus 0.75 ft = depth over the first floor. Linear interpolation between source rows (`work/calc.py`).
- Best = Louisiana 2006 panel, one-storey slab, one day, "most likely" row (Table 11), rounded to 0.01. No blending.
- Low = lowest of: North Atlantic (NACCS) "most likely"; Louisiana 1997 panel, one-day slab; Table 11 re-weighted to 2024 builder cost shares.
- High = judgement. Set at or above the one-week Louisiana curve, and widened from 5 ft because of the 92% plateau in the 1997 long-duration curve used for coastal Texas. The 0.25 and 0.5 ft highs are judgement, guided by the Corps generic curve (8 and 11%) and FEMA (6 and 9%).
- The "4 chances in 5" label is judgement. No fit or sampling was done.
- No number was withheld. The two points below floor level are marked T4.

Percent at the required points:

| ft above ground | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Louisiana 2006, 1 day (best) | 1.0 | 5.5 | 18.5 | 29.8 | 33.2 | 38.5 | 45.0 | 55.0 | 59.1 | 62.5 | 71.5 |
| Louisiana 2006, 1 week, salt | 1.0 | 5.4 | 20.5 | 34.4 | 39.5 | 46.0 | 53.1 | 63.5 | 67.6 | 71.1 | 80.9 |
| Louisiana 1997, 1 day | 0.0 | 0.6 | 11.7 | 22.4 | 22.8 | 28.9 | 31.8 | 36.6 | 47.9 | 47.9 | 55.9 |
| FEMA 2020 salt, no waves | 5.9 | 8.6 | 15.7 | 24.5 | 31.3 | 39.9 | 46.0 | 52.3 | 57.9 | 67.4 | 75.1 |
| Corps generic | 8.0 | 10.7 | 15.9 | 20.8 | 25.5 | 34.1 | 41.9 | 48.6 | 54.6 | 64.2 | 71.2 |
| NACCS most likely | 0.0 | 0.5 | 5.5 | 14.0 | 20.5 | 29.2 | 34.1 | 38.6 | 43.6 | 55.8 | 62.5 |
| Table 11, 2024 cost shares | 1.3 | 5.4 | 16.1 | 25.0 | 28.1 | 32.9 | 38.7 | 47.3 | 50.6 | 53.4 | 60.5 |

Rebuild check: adding up the Table 11 components returns the printed totals (9.9, 27.1, 32.4 … 72.1%).

The FEMA curve is the closest match by title. It was not used as "best" because the Hazus manual says its salt-water version was estimated from a limited number of published salt-water curves plus judgement, and it does not separate slabs from crawl spaces or short piers. I had planned to use it as the main curve and changed after lining all curves up. The two differ by at most about 5 points (5.3 at 1.5 ft).

## Sources opened

| Source | Used for |
|---|---|
| Corps New Orleans District / G.E.C., Final Report, March 2006 (archive copy): Tables 2, 7, 8, 11, 13, 63, 67; p. 1; Appendices A and B | Best, low, high, pier warning |
| FEMA inland-consequences repository: `OpenHazusDDFUpdates_2025.xlsx` (sheet "STR DDF", ID 606), coastal curve table (row 1401), coastal methodology page, `flBldg.csv`, `fft.csv` | Check |
| Hazus 6.1 Flood Technical Manual (archive copy), pp. 5-3, 5-18, 5-19 | Where the FEMA curve comes from |
| Corps EGM 04-01 and EGM 01-03 | Check |
| Corps NACCS Physical Depth Damage Function Summary Report, January 2015 (archive copy): Table 56, p. 23, Figure 11, Attachment G pp. 14–40 | Check, low, inspection trend |
| Coastal Texas Study, Appendix E-1, pp. 30–34 | Which curve the Corps uses on this coast; 92% plateau |
| LACPR Economics Appendix, p. 14 | Same |
| NAHB Cost of Constructing a Home 2024, Table 1 | Denominator test |
| 44 CFR 59.1 | 50% rule |
| Hazus curve library on Zenodo (record 10027236) | Transcription check, context |
| FEMA inspection guidance, percent damage by element (`src/sde/e.txt`) | Read for depth markers; not used |

## Sources rejected, and why

- FEMA and Hazus curves with waves of 1 ft or more, and NACCS wave and erosion tables: wrong hazard.
- FIA curves in the Hazus library: insurance basis, limited or depreciated values. Published curves, so allowed, but not used.
- Corps Galveston and FEMA freshwater curves: not salt water.
- 1996 Louisiana panel: superseded. It shows how much panels disagree (56% at 0.5 ft over the floor for a week of salt water, against 23% in 1997 and 31% in 2005).
- FEMA `flBldg.csv` ID 606: its label ("USACE - New Orleans") and values do not match ID 606 in the 2025 workbook. Unresolved, not used.
- Hazus 2.1 manual (download cut short), a DTIC catalogue (returned a web page) and `haz_fl_occ.csv` (error page): unreadable.
- SFWMD-FIAT manual: no usable table found.
- Nofal and van de Lindt 2020: seen in search only, not opened.

## Weak points in the evidence

- The 2006 report calls its basis "depreciated replacement cost" on p. 1, but its tables divide by new value. I followed the tables.
- Repair permits are in the 2006 numerator, but the rebuild value has no permit, design or site line. This probably makes the ratios somewhat high.
- NACCS Figures 3 and 32 (Attachment G) show different trends for the same house type (about 33% against 28% at 1 ft over the floor, 82% against 56% at 4 ft). The report does not explain why. Both were read by eye. Inspected houses are a selected sample, and the inspections may use depreciated value.
- No measured surge duration was found for the Gulf coast. Two searches gave no figures; the USGS report on Hurricane Ike (OFR 2008-1365) was not opened. One day is an assumption.
- No curve was found for concrete-block houses.

## Questions I would have asked

| Question | What I did meanwhile |
|---|---|
| Will the house be raised on a solid foundation or on open piers? | Gave the reading rule for the first and a warning with one number for the second |
| Block or timber walls, and what age? | Assumed an ordinary mix; said block is probably lower |
| How long does surge water stand at the site? | Assumed one day; gave the one-week effect |
| Should low and high describe the average house or a single house? | The average; said so |
| Should damage past the 50% rule count as a full rebuild? | No; said the curve leaves it out |
| Do clean-up and mould treatment count? | Yes |
| Where do the outdoor air conditioner and electrical panel sit? | Assumed the air conditioner is at ground level, as the panel did |

## Kept-back material met

None was used. In each case I stopped reading there.

1. NACCS report, about p. 18: a text search showed a short passage saying FEMA flood-claim data were obtained but not used. No numbers seen.
2. Coastal Texas Appendix E-1: section and table headings on FEMA flood claims (Tables 7 and 8) appeared in a text search. Tables not read.
3. Hazus 6.1 manual, about pp. 5-12 to 5-16: a text search showed lines on how the FIA curves were built from claims, with counts of claims by house type. Pages skipped, figures not used.
4. Web search listed studies that compare curves with claims (Nature Communications 2020, s41467-020-15264-2; possibly npj s44304-024-00004-z, EGUsphere 2026-1475 and Florida Public Hurricane Loss Model documents). Not opened.
5. A FEMA workbook (`src/ffrd/deliv.xlsx`) has five cells that mention claims or NFIP. Counted by script, not read.

Published curves whose makers once used claims or flood-victim records (Corps generic, FIA) are allowed by the rules. Only the Corps generic curve was used, as a check.

Nothing from `aamani-ai` or InfraSure was opened. No other agents were started.

## Folder rule

Some long tool outputs were saved automatically outside this folder by the tool itself. I did not open those copies. I did read one status file of my own background download, which sits outside the folder; it held nothing of use.

## Instructions: unclear or skipped

- The guide is written for solar and wind library entries. I skipped versioning, JSON, schema, registry, multi-part assembly and hand-off steps, as the task allows.
- Links that lead to pages not in the folder: `foundations/questions/01–06`, `guides/damage_curve_skill_usage_guide.md`, `contracts/resiliency_handoff/README.md`.
- The tier labels do not say where a published expert-panel curve belongs. I used T3.
- The question does not define low and high, or say whether the 900 words include tables and links. I counted everything (`wc -w`).
- The guide asks for scope confirmation by the owner. The question says scope is accepted, so I went on.
