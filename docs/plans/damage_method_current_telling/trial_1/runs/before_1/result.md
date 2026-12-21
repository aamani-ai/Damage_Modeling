# Still salt-water flood damage to a one-storey slab house, Gulf coast and Florida

**Use the "best" line below. At 4 ft of water above the ground, expect repairs to cost about 45% of rebuilding the house, plausibly 32% to 60%.**

Each ratio is the cost to repair the building, including drying-out and mould treatment, divided by the full cost of rebuilding the same house new. The sources measure water from the first floor, so I subtracted 0.75 ft from your depths.

| Water above ground (ft) | Low | Best | High | How sure |
|---|---|---|---|---|
| 0.25 | 0.00 | 0.01 | 0.08 | T4 |
| 0.5 | 0.01 | 0.05 | 0.12 | T4 |
| 1 | 0.06 | 0.19 | 0.30 | T3 |
| 1.5 | 0.14 | 0.30 | 0.40 | T3 |
| 2 | 0.21 | 0.33 | 0.45 | T3 |
| 3 | 0.29 | 0.39 | 0.52 | T3 |
| 4 | 0.32 | 0.45 | 0.60 | T3 |
| 5 | 0.37 | 0.55 | 0.72 | T3 |
| 6 | 0.44 | 0.59 | 0.78 | T3 |
| 8 | 0.48 | 0.62 | 0.85 | T3, weak |
| 10 | 0.56 | 0.72 | 0.92 | T3, weak |

T1 = fitted to field losses; T2 = tests or physics; T3 = expert estimates or near-match evidence; T4 = judgement.

Low to high is where I judge the **average** for such houses lies, at roughly 4 chances in 5 (T4, not a statistical interval). Single houses scatter wider.

## What the numbers rest on

**Best** is read from one table, chosen because it is regional and itemised: Louisiana builders, restorers and an insurance adjuster costed a 1,650 sq ft slab house for one day of salt water. Values between rows are straight-line. [Corps of Engineers, New Orleans, 2006](https://web.archive.org/web/2015/http://www.mvn.usace.army.mil/Portals/56/docs/PD/Donaldsv-Gulf.pdf), Table 11 (PDF p. 26). It divides by new construction value, although its introduction says "depreciated".

Checks, in % at 1 / 4 / 10 ft above ground (best: 19 / 45 / 72):

- **16 / 46 / 75:** FEMA 2020 expert curve, one-storey, shallow foundation, salt water without waves. [Workbook](https://github.com/fema-ffrd/inland-consequences/blob/main/data/source_data/OpenHazusDDFUpdates_2025.xlsx), sheet "STR DDF", ID 606. Built partly from earlier curves, so not independent.
- **16 / 42 / 71:** Corps national curve from post-flood surveys, clean-up excluded. [EGM 04-01](https://planning.erdc.dren.mil/toolbox/library/EGMs/egm04-01.pdf), p. 12.
- **6 / 34 / 63:** Corps North Atlantic panel after Hurricane Sandy. [2015 report](https://web.archive.org/web/20170126121258/http://www.nad.usace.army.mil/Portals/40/docs/NACCS/10A_PhysicalDepthDmgFxSummary_26Jan2015.pdf), Table 56, p. 82. The report says this curve may be too low (Attachment G, p. 38).
- **20 / 49 / none:** post-Sandy building inspections, one-storey, no basement. Attachment G, Figure 32, p. 39, trend read by eye; its Figure 3 (p. 16) reads higher.

**Low** is the lowest of three readings: the North Atlantic panel, a 1997 Louisiana panel (2006 report, Table 67, PDF p. 82), and the best line recalculated with today's building costs (below).

**High** is my judgement, set at or above a week of standing salt water (2006 report, Table 13, PDF p. 28: 21 / 53 / 81). It widens from 5 ft because the Corps' Texas study uses 92% once water is 4 ft over the floor: [Appendix E-1](https://files.library.northwestern.edu/transportation/online/unrestricted/EIS/2021/20210136/CTX_MR_Appendix%20E-1_CSRM%20Economics.pdf), pp. 31–34.

## What could move the best line

- **Site costs: probably down.** The panel's 2005 rebuild value has no line for design, permits or site work. With [2024 builder cost shares](https://nahb.org/-/media/AB4EFC742624475A97A0A62189986FF8.ashx) (Table 1) I get 16 / 39 / 61. Not adopted: only 41 builders, nationwide, and repair often costs more than new work.
- **Longer flooding: up.** A week instead of a day adds about 8 points at 4 ft. I found no measured durations.
- **Concrete-block walls, common in Florida: probably down.** I found no separate curve.

## What I do not know

- Damage below floor level (0.25 and 0.5 ft): it depends on where the air conditioner, garage and wiring sit.
- Damage at 8 and 10 ft: the panel had little experience there and assumed the house stays put.
- Whether repair is chosen. Damage is legally "substantial" once repair reaches 50% of the building's **market** value ([44 CFR 59.1](https://www.law.cornell.edu/cfr/text/44/59.1)). That can trigger rebuilding to current code, so the bill may jump. This curve leaves that out.

## Using it to value a 3 ft raise

- On a raised **solid** foundation, read the curve at depth minus 3 ft: 4 ft of water gives 0.45 unraised, 0.19 raised.
- On **open piers with a timber floor**, do not simply slide the curve: the same panel gives about 0.29 there, not 0.19 (Table 8, PDF p. 23).
- Compare low with low, best with best, high with high.
- Combine it with each depth's yearly chance at your site.

## Do not use it for

- Breaking waves, fast water, scour, river or rain flooding, wind, basements, two storeys or existing piers.
- Contents, cars, garden or temporary housing. Raising also protects contents, so this understates the benefit.
- Insurance pay-outs, market value, or one house's exact bill.
- Depths above 10 ft, or measured from the floor or sea level.

## What would change it

Repair bills matched to measured surge depths for Gulf or Florida slab houses; an itemised estimate for your house; how long surge stands at your site; a curve for concrete-block houses.
