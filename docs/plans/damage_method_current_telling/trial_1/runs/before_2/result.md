# Still saltwater damage to one slab house, Gulf coast and Florida

Damage is the average repair cost divided by the full cost of rebuilding the same house. The floor is 0.75 ft above the ground, so 4 ft of water outside is 3.25 ft inside.

| Depth above ground (ft) | Low | **Best** | High | How sure (best) |
|---|---|---|---|---|
| 0.25 | 0.00 | **0.005** | 0.02 | T4 |
| 0.5 | 0.01 | **0.03** | 0.08 | T4 |
| 1 | 0.07 | **0.14** | 0.18 | T3 |
| 1.5 | 0.13 | **0.23** | 0.30 | T3 |
| 2 | 0.16 | **0.28** | 0.40 | T3 |
| 3 | 0.24 | **0.36** | 0.49 | T3 |
| 4 | 0.29 | **0.42** | 0.62 | T3 |
| 5 | 0.33 | **0.49** | 0.92 | T3 |
| 6 | 0.37 | **0.57** | 0.92 | T3 |
| 8 | 0.44 | **0.63** | 0.92 | T3, weaker |
| 10 | 0.50 | **0.69** | 1.00 | T3, weaker |

T1 is measured losses for this case; T2, tests or physics; T3, close evidence carried over; T4, judgement. Every low and high is T4: a plausible range, not a statistical interval.

## What the numbers rest on

**Best, 1 ft and up.** The plain average of three published coastal curves for a one-storey house without a basement, read between table points:

1. The Corps of Engineers' 2015 North Atlantic study, which keeps still water apart from waves. Its own site refused my download, so I read the reprint in the [South Padre Island appendix](https://files.library.northwestern.edu/transportation/online/unrestricted/EIS/2021/20210136/CTX_MR_Appendix%20E-2_South%20Padre%20Island%20Economics.pdf), Table 20, p. 20. It stops at 7 ft above the floor.
2. The Corps' New Orleans curve for slab houses, saltwater, short flood: [FEMA library](https://github.com/nhrap-hazus/FAST/blob/main/Lookuptables/flBldgStructDmgFn.csv), ID 147. Its shape in the first foot comes from Table 15a below.
3. FEMA's newer curve for saltwater, shallow foundation, waves under 1 ft: [table](https://github.com/fema-ffrd/inland-consequences/blob/main/src/inland_consequences/coastal/Building_DDF_LUT_CPFRAworking.csv), ID 1401. I found no account of how it was made, so it may not be independent of the first.

At 8 ft I held the first curve at its last value; at 10 ft I used only the other two.

**Best, below 1 ft.** Judgement, between the first curve and Table 15a, which puts slab damage at about 1% until water passes the floor.

**Low.** The lowest of the first curve's minimum, the Corps' Galveston and Wilmington curves (same library, IDs 139 and 179), and the New Orleans curve cut by 15% (see the first unknown).

**High.** The larger of the first curve's maximum and a Gulf expert panel's estimate for a week-long flood: 92% from 4 ft above the floor ([Coastal Texas appendix](https://files.library.northwestern.edu/transportation/online/unrestricted/EIS/2021/20210136/CTX_MR_Appendix%20E-1_CSRM%20Economics.pdf), Table 15a, p. 34). The panel steps up sharply there, so High jumps between 4 and 5 ft. At 10 ft water is above a normal ceiling, so I allow total loss. Below 1 ft, judgement.

**Checks.** The Corps' national curve, fitted to recorded flood losses, did not set the values. It gives 0.42 at 4 ft, 0.55 at 6 ft and 0.71 at 10 ft ([Table 1, p. 6](https://planning.erdc.dren.mil/toolbox/library/EGMs/egm01-03.pdf)). A rough parts count on [builders' 2024 cost shares](https://www.nahb.org/-/media/AB4EFC742624475A97A0A62189986FF8.ashx) (Table 1) gives 0.39 to 0.48 at 4 ft; its loss fractions are mine, so it is weak support.

## What I do not know

- **A percentage of what?** The Corps applies its curves to replacement cost less depreciation, 15% in the Coastal Texas study (p. 18). FEMA applies its curve to replacement value. If depreciated value was meant, the Corps-based values should be about 15% lower. Best is not adjusted; Low allows for it.
- **How long the water stays.** The New Orleans curve assumes about a day; the other two do not say. Behind levees or where drainage is poor, use High from 5 ft up.
- **This house.** Wall type, garage level, and the height of the air conditioner, water heater and electrical panel all matter.
- **Real Gulf losses.** I did not test the result against losses from actual Gulf or Florida surges.

## What must not be done with it

- **Do not get the raised house's damage only by sliding this curve up 3 ft.** On piers, water reaches the floor structure from below. With 4 ft of water outside, sliding gives 0.14 for the raised house; Table 15a's week-long pier column suggests about 0.32. FEMA's newer table shows no such difference. Sliding may overstate what raising is worth, so run both.
- Do not use it for waves, fast water, scour, river or rain flooding, a basement or a second storey.
- Do not read it as a yearly loss. That needs the chance of each depth at the site.
- Do not take it as the whole cost of a flood. Contents, debris removal and living costs are extra. So is any rebuilding to current rules, which can apply once repairs reach half the building's market value ([FEMA manual](https://newportbeachca.gov/home/showdocument?id=15510), glossary).
- Do not treat it as a forecast for one flood. It is an average.

## What would change it

- The original reports behind the first two curves, showing the denominator and half-foot values.
- Repair bills with measured indoor depths from Gulf surges, for slab houses.
- Flood duration at the site, and how the house would be raised.
