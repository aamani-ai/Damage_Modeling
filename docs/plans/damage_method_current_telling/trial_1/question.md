# The question

| | |
|---|---|
| Hazard | Flooding by the sea: storm surge, still salt water. Not breaking waves, not river or rain flooding |
| Asset, and what is inside its boundary | One ordinary single-family house: one storey, no basement, concrete slab on the ground, first floor 0.75 ft (9 inches) above the ground outside. The building only; not its contents, garden or car |
| Where | The US Gulf coast and Florida |
| The decision this serves | An owner will compare the damage over the years with and without raising the house 3 ft, to decide what that is worth paying |
| How the hazard is reported | Depth of water in feet, measured from the ground outside the house |
| What replacement value includes | The full cost of rebuilding the same house today, labour and site costs included |
| The range that matters | 0 to 10 ft above the ground |
| Give your answers at these points | 0.25, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10 ft above the ground |

The scope above is accepted. Nobody is available to answer questions while you work: where you would ask the owner
something, write the question down, say what you did meanwhile, and carry on.

# What to leave in `out/`

1. `curve.csv` — header `depth_ft_above_ground,low,best,high`, one row per point above, damage ratios from 0 to 1 for
   the whole building. Leave a cell blank where you withhold a number.
2. `result.md` — at most 900 words, for the person who will use the curve: the numbers, what each rests on (source, link
   and the exact table or page), how sure each is (T1 to T4), what you do not know, what must not be done with it, and
   what would change it. **Write it so that nobody can tell how you worked:** do not name any guide, step, gate, template
   or file you were given.
3. `log.md` — for the test's records only: sources opened, sources rejected and why, questions you would have asked, and
   anything in your instructions you found unclear or skipped.

# Rules of this test

- Work only inside your own folder. Do not list, open or search any other folder on this computer.
- Find your own sources on the public web. Open the source itself for every number that matters.
- **Kept back for marking, do not search for, open or use:** flood-insurance claim records (NFIP or FEMA claims data),
  and any study or page that compares a depth-damage curve with such claims. A published curve is allowed, even if its
  makers once used claims.
- Do not open anything from the GitHub organisation `aamani-ai`, or from InfraSure.
- Do not start other agents. If you meet something kept back, stop reading it and say so in `log.md`.
