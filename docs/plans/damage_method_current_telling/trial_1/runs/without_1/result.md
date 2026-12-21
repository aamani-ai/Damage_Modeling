# Still salt water damage to a one-storey slab house, US Gulf coast and Florida

Damage ratio = cost to repair the building ÷ full cost of rebuilding it today. Repair includes drying, cleaning and
mould treatment, not contents. The floor is 0.75 ft above the ground.

| Depth above ground (ft) | Low | **Best** | High | Sureness |
|---|---|---|---|---|
| 0.25 | 0 | **0.01** | 0.05 | T4 |
| 0.5 | 0 | **0.02** | 0.12 | T4 |
| 1 | 0.04 | **0.16** | 0.32 | T3 |
| 1.5 | 0.11 | **0.25** | 0.42 | T3 |
| 2 | 0.16 | **0.30** | 0.45 | T3 |
| 3 | 0.23 | **0.37** | 0.51 | T3 |
| 4 | 0.28 | **0.45** | 0.58 | T3 |
| 5 | 0.32 | **0.52** | 0.75 | T3 |
| 6 | 0.38 | **0.57** | 0.78 | T3 |
| 8 | 0.47 | **0.65** | 0.90 | T3 |
| 10 | 0.55 | **0.73** | 0.95 | T4 |

T1 = fitted to field losses; T2 = tests, standards or physics; T3 = engineering stand-in or data from something close;
T4 = judgment. Low to high is a plausible range for one house, not a statistical interval.

**Measure your floor height.** Damage jumps once water passes the floor; three inches of error there can move the answer
by 0.1 or more.

## What is damaged

| Part | In still salt water |
|---|---|
| Flooring, lower drywall, wall insulation, doors, trim, base cabinets | Mostly lost within the first foot above the floor |
| Wiring and outlets | Replaced where wetted; main panel about 5 ft above the floor |
| Heating and cooling | Outdoor unit from about 0.5 ft; attic equipment near 10 ft |
| Windows, outside walls, wall cabinets | Partial, growing with depth |
| Ceiling, attic, roof | Little until water nears the ceiling |
| Wood frame | Mostly cleaned and dried |
| Concrete slab | Near zero |

In tests with 2 ft of water indoors (not salt), the slab was undamaged, studs were drying, and interior doors were not
worth restoring ([Oak Ridge, pp. xiv–xv](https://www.osti.gov/servlets/purl/885989)). Wetted indoor cable and
outlets are listed "replace" ([NEMA GD 1-2019, §3](https://www.nj.gov/dca/codes/publications/pdf_other/NEMA_GD_1__2019.pdf)).

## What the numbers rest on

From 1 ft up, **best** is the plain average of four estimates, shifted to depth above ground:

1. **Louisiana repair experts, 2006** (T3). Closest match: this house type, salt water, share of new-build cost. Weighted
   70% one-day and 30% one-week flooding.
   [Tables 11 and 13, pp. 14, 16](https://web.archive.org/web/2018/http://www.mvn.usace.army.mil/Portals/56/docs/PD/Donaldsv-Gulf.pdf).
2. **Corps national curve, 2000** (T3 here). Fitted to actual losses, but not Gulf salt water.
   [EGM 01-03, Table 1, p. 6](https://planning.erdc.dren.mil/toolbox/library/EGMs/egm01-03.pdf). It omits cleanup, so I
   added it. Corps practice uses depreciated value
   ([manual, pp. 30, 46](https://planning.erdc.dren.mil/toolbox/library/IWRServer/NEDManual_FRM_2013R05.pdf)), so I
   multiplied by 0.8 (T4, assumed).
3. **Corps coastal panel, 2015** (T3). Salt water, slab house, Northeast.
   [Table 56, p. 82](https://web.archive.org/web/20150420130909/http://www.nad.usace.army.mil/Portals/40/docs/NACCS/10A_PhysicalDepthDmgFxSummary_26Jan2015.pdf).
   I added half the cleanup cost, because it already counts mould.
4. **Part-by-part estimate** (T4). Cost shares from source 1 and the
   [2024 builders' survey, Table 1](https://nahb.org/-/media/AB4EFC742624475A97A0A62189986FF8.ashx); fractions lost are
   my judgment, guided by source 1.

They agree within 0.15 throughout. Changing the 0.8, the flood-length weights or my 20% repair premium moves best by
0.04 at most; dropping the added cleanup, by up to 0.07.

**Low** is midway between the lowest of these sources and the coastal panel's minimum case (masonry, under six hours of
water). **High**, to 4 ft, is midway between the 2006 one-week estimate and its maximum; from 5 ft it averages three
severe estimates, including a 1997 panel's 0.92 (2006 report, Table 63, p. 69).

**Why mostly one-day water:** at six of seven Gulf storm records checked, [NOAA gauges](https://tidesandcurrents.noaa.gov/)
stayed 3 ft above normal high tide for 17 hours or less; Ike at Galveston lasted 40. Behind levees water can stay longer:
lean towards high.

## What I do not know

- Your walls. Concrete block, common in Florida, may fall towards low.
- How soon the house can be opened and dried. Delay pushes towards high.
- Whether the garage or ducts sit below the floor.
- Real repair bills at 8 to 10 ft.
- Why an older [Galveston curve](https://zenodo.org/records/10027236) (number 139) gives only 0.28 at 3 ft and 0.59 at
  10 ft.

## What must not be done with it

- **Do not simply slide this curve up 3 ft for the raised house** unless the slab is lifted too and nothing vulnerable
  stays below. On piers, the 2006 experts put damage at 0.41 half a foot above the floor, against 0.27 on a slab (Tables
  8, 11). Use a pier-house curve.
- Not for waves, fast water, wind, river or rain flooding, basements or two storeys.
- Not a yearly loss, which needs the chance of each depth at your address.
- Do not apply it to market value, insured limits, contents, or beyond 10 ft.
- It leaves out upgrades rules may require once repairs reach
  [50% of market value](https://www.law.cornell.edu/cfr/text/44/59.1).

## What would change it

Itemised repair bills from salt-flooded Gulf slab houses with measured depths; local contractors' prices at 1, 3 and 6 ft;
your wall type and surveyed floor height; evidence of longer flooding.
