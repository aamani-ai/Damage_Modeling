# Dashboard changes on `dashboard-team-view`, compared with `main`

This branch adds a fifth library lens for recorded Damage and Hazard agreement. It does not change the Status / Evidence, Field reports, Value covered, or Read by views. The sole hand-edited sign-off source is `dashboard/data/team_review.json`. It retains the six team-by-curve acceptances for the three hail × solar PV module curves, sourced to the 19 November 2026 Damage Curve Review transcript at 00:07:57 and 00:32:12. An owner-directed current-status override puts `HAIL_SOLAR_DEFAULT_3P2_GBS` back in review. Every other curve and call starts without an event.

## Run this branch locally

```bash
git switch dashboard-team-view
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd dashboard
npm ci
npm run data -- --source worktree
npm run typecheck
npm run lint
npm run build -- --webpack
npm run start
```

Open <http://localhost:3211/>. The built data are committed, so the Python setup and data rebuild are optional for viewing. The branch preview build may fail the existing `hazard_match` data check because Hazard's real estate releases differ from Damage's `main`; the Team view reports no new failed data check. The default Turbopack build hit a process-binding error in this environment. The webpack production build passed.

## What changed

- Team colors roll up from curve or call events to subsystems, then to cells: red if any child is red, green if all are green, white if all are white, otherwise yellow. A breakable part without a curve cannot become green. Replacement support and fieldwork appears as not counted.
- Tiles without a curve retain the existing gray appearance. Hail × solar is the only yellow tile. Its panel shows PV modules in review: the default curve is in review, while the two alternative curves remain agreed. The other listed rows are white except for replacement support. Because the PV module subsystem is not fully agreed, the tile now shows `0 of 9 agreed · 0% of value`.
- The Team panel reads the hail workbook sheet `Hail_Solar_Coverage` for collection cable and the combiner box treatment. It shows each subsystem's source. The existing coverage view and its colors are unchanged.
- In the Team lens, the tile body opens the cell page and a separate triangle opens the subsystem panel. Sourced statements link to the exact GitHub file, with a line anchor where available. The visible link text is concise; the full cell wording remains in its tooltip and accessible name. Rows without a source remain plain text.
- Real estate Team panels now follow their matrix row: Residential shows house subsystems, Commercial shows office subsystems, and Industrial shows warehouse subsystems. Each tile's Team rollup uses only those visible rows.
- Team view is the first and default library lens. Its panel leads each subsystem with a damage/curve call, then links the cell's own wording; gaps say possible or unknown unless the cell explicitly assumes no direct damage. Green says `agreed`. The Team color meanings appear in `What the words mean` while Team view is active. Building tiles say `No value budget` when a curve-value percentage cannot be computed.
- Team subsystem rows keep the damage/curve call and source link on one visible line. Long wording becomes a short rationale or note link; generic building words identify the whole-building curve and the part it covers. Hovering reveals the full cell statement.
- The yellow tile's percentage is explicitly `value agreed`: it counts only the value of subsystems whose entire curve or call set is agreed. The default hail × solar curve is in review, so PV modules contribute no agreed value even though their two alternative curves remain agreed. Regular cell pages now start with `Every subsystem, curve or gap` folded, matching the existing no-curve cell behavior.
- Screenshots are in `dashboard/screenshots/team-view/`: `matrix.jpg`, `hail-solar-subsystems.jpg`, `pv-module-curves.jpg`, `real-estate-residential.jpg`, `wording-and-colors.jpg`, `compact-subsystems.jpg`, `real-estate-evidence-labels.jpg`, `solar-in-review.jpg`, `agreed-value-label.jpg`, and `cell-subsystems-folded.jpg`.

## Review events and conditions (1 December 2026)

- `team_review.json` holds 102 Damage events dated 30 November 2026 from JL's evidence review (input: `curve_reviews/TEAM_VIEW_UPDATE_2026-11-30.md`) and 98 Hazard `review_started` events dated 19 November. Damage counts: 28 `accepted`, 59 `accepted_with_condition`, 3 `problem` (hurricane × battery storage) and 12 `wrong`.
- `accepted_with_condition` counts as agreement: once both teams accept, the curve is green with a ◆ marker. JL decided on 1 December that every such event must say what the condition is and why: each carries a `condition` and a `discussion`, the build stops if either is missing, and the review record shows them as "Condition" and "Why".
- `wrong` marks basis errors only: the hurricane × wind farm tower curve's wind type, and every convective wind value share that does not match the shared value list. On 1 December four more parts moved from `accepted_with_condition` to `wrong` for this reason: convective wind × solar modules, tracker and racking, and convective wind × wind farm power electronics. The curve shapes are not what is flagged; each discussion says so.
- `HAIL_SOLAR_HARDENED_THICKER`: Damage's latest event is `accepted_with_condition` (optional only, never the default; the hardened anchor is a pooled result that includes standard modules). With Hazard's 19 November acceptance it shows green with the ◆ marker.
- The eight convective wind value-share notes now say where each wrong share is still used: Hazard's current delivery (Hazard decision DD-G31, 30 September) already uses the value list's dollars, but its Version 1 grid, still shown on the Hazard dashboard, and its Deep solar route use the curve files' default shares. The earlier note that the nacelle's 0.345 came from an older NREL edition was removed; that origin is unconfirmed.
- Team view: red for hurricane × wind farm, convective wind × wind farm and convective wind × solar; every other reviewed cell yellow.
- Library data were updated by re-running only the Team step (`team.build`) on the committed data, so nothing else in `dashboard/data/` changed.

## Open points

- Hail × solar grounding is not mentioned in the cell's current dossier, workbook coverage sheet, or curve artifact. The Team panel says damage is unknown and no curve is present.
- The existing hail × solar coverage data say the DC harness, combiner boxes, collection cable, and collection feeders are not named. The workbook says `DR≈0 / optional secondary` for the inverter row containing `COMBINER_BOX`, and `DR≈0 for direct hail` for `CABLE_DC / CABLE_AC`. The coverage view was left unchanged as requested.
- Eight subsystem rows had the generic `Workbook mapping pending` label. Hurricane wind × solar grounding is named in its current value crosswalk and now links to that row. Four convective wind × solar rows link to the earlier r1 workbook, with the r3 artifact mapping explicitly left unverified. The remaining convective wind × solar grounding/support and convective wind × wind support rows have no row-specific treatment in the dashboard catalogue; this does not prove their workbooks are silent. These notes do not change Team review colors.
- A fuller sign-off system would need review scope tied to exact curve versions, durable evidence links, a workflow for proposed fixes and re-review, and validation of event provenance. This branch keeps the requested single hand-edited event file.

---

# Dashboard changes on `dashboard-traceability-completeness`, compared with `main`

This branch reworks the damage-curve dashboard so a reader can follow every number to its source and see what is
complete and what is still open, in plain words. Merged into `main` on 2026-11-05 as PR #13 (merge commit
`aaea050`) and deployed to the live dashboard from `deploy/damage-curves`.

## Run this branch locally and compare it with the live dashboard

You need Node 22 and access to `aamani-ai/Damage_Modeling`. The dashboard's data are committed on the branch, so
Python is only needed if you want to rebuild them.

1. Get the branch:

   ```bash
   git clone https://github.com/aamani-ai/Damage_Modeling.git
   cd Damage_Modeling
   git checkout dashboard-traceability-completeness
   ```

   In an existing checkout: `git fetch origin` then `git checkout dashboard-traceability-completeness`.

2. Start the dashboard:

   ```bash
   cd dashboard
   npm install
   npm run dev -- -p 3211
   ```

   If `npm install` fails with `EACCES` under `~/.npm`, use another cache: `npm install --cache /tmp/npm-cache`.

3. Open <http://localhost:3211>. A yellow strip at the top says it is a preview of this branch, not `main`.

4. Compare with the live dashboard, which shows `main`: <https://damage-curves-wsd6lcl64q-uc.a.run.app> (sign in
   with an aamani.ai Google account). Open the same page in both, for example the library, **Power plants › Solar
   farm**, or **Hail × Solar farm**.

Optional, to rebuild the data from this branch (needs the repository's `python3.12` venv, see `AGENTS.md`): from the
repository root, `.venv/bin/python scripts/dashboard/build_dashboard_data.py --source worktree`. It prints one
failed data check, `hazard_match`; that is expected (see "Hazard" below).

## What changed

### Since the 5 Nov deploy (SJ's checklist, round 2)

- **The line under each pair's title says what it means**: which hazard measures the curves read, what "our
  judgment" / "borrowed" / "published" means, and which subsystems could be damaged but have no curve (left out of
  the loss), with their shares.
- **Flood × wind** says its one curve is FEMA Hazus's standalone-substation curve ("whole facility" = the whole
  substation), that it prices only the GSU substation, and what the priced share is (checklist B2–B3).
- **Convective wind** on wind and solar says how Hazard uses the curves: strong-wind and tornado events added into one
  loss under one cap; on wind, tornado events use the same curves started at lower speeds (checklist D2).
- **References** on a curve built by reasoning say they are the evidence it was reasoned from, not the curve
  (checklist F5).
- **Every fold-out section** on a pair's page has the same box, arrow position and folded height.
- **Fixed: the three wind cells' labour was counted as priced.** They withhold it ("withheld_not_zero": the cost
  should be added once after the other damage, but is not added yet), so it is now not priced: flood × wind goes from
  18% priced to 0% (4% partly), hurricane × wind from 35% to 17%, wildfire × wind from 26% to 8%.
- **A subsystem row whose money is not where its word suggests says so**: labour with no curve whose cost follows
  the other damage (or is folded into the modules) is priced; wind's collection network shares one value line with
  the GSU substation, so it is partly priced; wind's control building has no value line. The rest of "no curve yet"
  is exactly the "not priced" share.

### Words and layout everywhere

- **Plain words.** Statuses read live · proposal · reused · no curve yet (was "gap"). Evidence reads field-calibrated
  · published · borrowed · our judgment. Codes and file names stay one click away, never in the main text.
- **One set of coverage words** across the subsystem table, the 3D model and its table: has a curve · partial · in
  the whole-building curve · no curve yet · no direct damage · changes another curve · outside this curve's value (renamed from "not priced by this curve", so "not priced" only ever means a gap).
  "What the words mean" explains each, and shows only the words on that page.
- **Release status is the curve's status.** Live and reused curves are released for Hazard; proposals are not. The
  separate "in production index" tag is gone.
- **Every fold looks the same** (small upper-case heading, larger arrow) and starts closed where it is secondary:
  What the words mean, the 3D model and its table, the written blocks on a curve page, How the names connect.
- **Sources are links to GitHub** at the commit the data were built from.

### Library (main page)

- Tiles are shaded by status (live white, proposal grey, reused dashed, no curve yet dark grey); one view shows status
  and evidence together; the other views are Value covered and Read by.
- **Value covered** (still in progress; open to review) now says, for every solar, wind, battery and substation tile, how the asset's value splits for
  that hazard, in parts that add up to all of it: *priced* (a curve, or a cost the cell adds in step with the other
  parts' damage) · *partly priced* · *no direct damage* · *not priced*. It is worked out from the profile's value
  budget and each subsystem's state. `main` showed a figure for only 4 tiles and "share not stated" elsewhere. Real
  estate says "no value budget for buildings yet". What the words mean on the library page explains each part.
  Its definition now says the value is split into subsystems, names each asset's budget, and says it measures
  coverage only (Hazard's loss uses each curve's own value on its own plant). On wind, the ledger's one figure for
  the collection network and the GSU substation together is said to have no split between them. The labour note
  says Damage has no shared rule for labour yet (each cell decided when it was written). The Twin colour words
  now say which are gaps: "no curve yet" is a gap; "no direct damage" and "outside this curve's value" are not.
- **Heat** has a column with the research so far. Icing and lightning are hidden (no curve, no research).
- The header counts the grid it shows, one tile per asset type × hazard with heat included (42 pairs), not catalogue
  entries; the KPI cards are gone.

### Asset pages (for example Power plants › Solar farm)

- **The header** names the plant in one tag: its value budget where it has one (solar, wind, battery, substation),
  otherwise its profile (the buildings). What the picture shows is said in View by Digital Twin part. Which parts have
  no curve under any hazard is left to View by subsystem.
- **The curves** (a fold, open by default): the library's own tiles, one per hazard including heat.
- **The plant behind the dollars** is Hazard's settled reference (`06_settled_reference_design.md`, linked from the
  page): solar 100 MWac / 120 MWdc single-axis tracker, $105.3M; wind twenty 5 MW turbines, $162.3M. The value
  ledger's per-kW prices are multiplied by that plant, not by the ledger's own default size (100 MWdc, 200 MW).
- **Value budgets for solar and wind** (still in progress, with Value covered): the subsystem shares come from the repository's value ledger
  (`docs/method/value_basis/solar_wind_value_breakdown.xlsx`, NREL benchmarks: a 100 MWdc solar plant, a 200 MW wind
  plant), grouped by subsystem with installation labour beside its hardware, as the battery and substation budgets
  are. Before, each row added up its cell's own value lines, so hurricane × solar counted the fixed-tilt and tracker
  lines together (PV modules 66%). A cell's own value lines are now in each row's hover, listed, not added up.
- **Replacement labour** is treated differently by each cell (hail adds it to the modules, hurricane and wildfire let
  it follow the other parts' damage, flood and convective wind leave it out); the subsystem view says so.
- **View by subsystem**: every subsystem (cost bucket) against the hazards. It opens on Hail and has an **All
  hazards** tab. An opened row gives its value share, the cell's own name for the part, its failure unit and subsystem
  code, and its curves in brief, with a link to them on the curve page. The old part-list grid is removed.
- **View by Digital Twin part**: the **3D model** and a **Table** of the twin's systems (folded until opened). The
  table lists the parts each system contains and counts mixed systems ("has a curve for 1 of 2 parts"). Links say
  where the Digital Twin repository defines each asset's breakdown.
- Parts a hazard does not damage by the cell's decision read **no direct damage**, not "no curve yet".
- The 3D model's colour key defines each word with an (i), and the Twin table lists the words it uses with their
  meanings above its rows, for example **changes another curve**: no curve of its own, but its condition (such as
  whether a protection is in place) changes another part's curve.
- In View by subsystem, a curve's **Used by Hazard** tag opens the curve page at its For Hazard footer.

### Curve pages (each hazard × asset, for example Hail × Solar farm)

- **One plain line under the title** (also the library tile's hover), written from the cell's own data: how many
  curves for which parts, what they are read against, how sure the numbers are, and how much of the plant's value is
  priced. For example: "Flood on batteries: 3 curves for 2 parts (battery enclosure (active hardware) and separate
  PCS); read against water depth above local grade (m); the numbers are our judgment; 75 % of the plant's value is
  priced." The catalogue's own method wording stays in the step panels.

- **The curve** picks subsystem → part → curve. Curves that share a name say what sets them apart (fixed tilt /
  tracker, fresh / salt water, module type, terrain). It folds (open by default); a "see the curve" link opens it if
  folded.
  - Its "How sure" names the two grades plainly: *damage at each hazard level* and *the dollar value it is applied
    to* (were "how damage rises" and "how it becomes dollars", renamed everywhere), with one line saying loss = damage
    ratio × value.
  - Its **References** line is only a link to the sources in step 3, so they are listed once.
- **How this curve was made**, four steps. The first three boxes say what each step holds; the fourth counts the
  outside checks (their names on hover and in the panel) and says who has read the entry. Each panel is complete on its own and ends with **Read from:** links to the
  GitHub files it was written from (folded), next to **Details** for reviewers (method checks, source IDs, file
  fingerprints). Each list starts with its count.
  - *What it covers*: scope, what it leaves out, open questions, each part as subsystem › part, withheld units named
    in words with their reasons.
  - *How it was derived*: each hazard measure with the parts read against it, the curve shapes, what Hazard has to
    supply; seven-step audits are found wherever the cell keeps them, or an earlier version's is named.
    Hurricane × solar adds an *Open question* line: its pressure-ratio axes do not say how to form them from gusts (the
    ratio or its square); this repository's substation bindings square it.
    Whether a site-condition adapter exists is said once, under the audit, with what one is.
  - *Where the numbers come from*: what we assumed (the cell's judgment calls; where Hazard multiplies a unit by a
    different share, that share is given beside them, as for hail × solar's 35.5% against the curve file's 26%), then the sources and the parameters,
    each list starting with its count ("21 sources (1 with no link…)", "8 parameters (4 published, 2 borrowed, 2 our
    judgment)"). Each parameter appears once with the parts it applies to; a number with no source says "our judgment,
    no source cited". The paragraph above only says where the sources are kept, so nothing is said twice.
  - *Has it been checked*: outside checks and who has read the entry.
- **Every subsystem, curve or gap**: an opened row gives the curve's name, form, axis and evidence, and jumps to The
  curve. Its **Used by Hazard** tag jumps to the For Hazard footer.
- **How the names connect** (folded): subsystem → the cell's part → failure unit and curves → Digital Twin system ›
  part, grouped by the twin's view (for solar: tracker block and solar plant), as the 3D model's side panel names them.
- What is covered, What is missing and Open questions are listed once, in the What it covers step. What we assumed is
  in Where the numbers come from.
- **For Hazard** (footer) says once whether Hazard's dashboard uses this exact file. A binding (the substation
  screening bindings) reports its own run in Hazard, with the branch and the release it pins, not its source cell's
  layer. Its **What it outputs** gives
  what the curve may be used for in plain words (once on the page), then the emit modes and limitation flags. Long
  file names wrap inside their column.
- A real-estate curve page opened for one building (`?building=residential`) is titled for it and shows only its
  parts, curves and 3D model.

### Pages for pairs with no curve

- Every no-curve pair (the four catalogue gaps and heat on each asset) opens the same page: each subsystem's row
  (folded, first), why there is no curve, the research so far with links, and the asset's other hazards.
- The research follows the no-curve research audit of 4 Nov 2026: hail × wind farm links its no-go decision and both
  evidence searches; hail × substation and the battery hail and convective-wind pages name the owner deferrals (on
  Hazard branches) and say no evidence search has been run.

### Hazard

- "Used by Hazard" compares each curve file with what Hazard's internal dashboard serves (a snapshot of
  `hazard-grid-resiliency-internal`, 3 Nov 2026): used · differs · not on Hazard's dashboard.
- Where only the version differs (the real-estate proposals: Hazard runs v1.0 from an unmerged Damage branch), the note
  says the loss is the same and the flag is the version gap. This is why the build's `hazard_match` check fails.

### Data build (`scripts/dashboard/`)

- Reads Hazard's `main` from GitHub, not a local checkout; a Hazard file only on a branch is linked to that branch.
- New research index entries for the no-curve pairs; plain words for the cells' reason codes; withheld units named.
- Seven-step audits matched by model version across `current/` and `proposed/`.
- `docs/contracts/twin_crosswalks/spine.json` records where the Digital Twin defines each asset (`twin_defined_in`).
- Reads the solar and wind value ledger (`parts.py`, `ledger_budget`) and works out each tile's value split
  (`value_split`): a subsystem whose cost follows the other parts' damage (replacement labour) counts as priced; a
  partly covered subsystem whose cell states its covered dollars on the same budget is split by them (flood × battery
  comes to 75%, the cell's own figure).

## Still open

- **Value covered and the solar and wind value budgets are still in progress**; they can be reviewed, but the figures
  and wording may change.
- The catalogue's part names were drafted per cell and are not one agreed vocabulary; the Twin crosswalks match on
  them by name.
- Real estate has no value budget, so its tiles give no value split.
- Whether a cell adds replacement labour in step with the other damage is read from its wording (phrases such as
  "allocated once"), because the cell files have no yes/no field for it. Right for today's cells; a cell that says it
  in other words would be counted "not priced". A field in the cell files would fix it. Damage also has no shared
  rule on labour yet: hurricane, wildfire and the wind cells add it; hail × solar folds it into the modules; flood ×
  solar and convective wind × solar leave it out.
- Wind's ledger prices collection and the GSU substation as one line (counted once, under Collection network) and has
  no line for the control building.
- The catalogue's "partial" flag and Value covered can disagree: wildfire × solar is flagged partial because its
  replacement labour has no curve of its own, yet it is 100% priced because that labour follows the other parts'
  damage.
- The solar ledger is a 100 MWdc plant; the profile is described as 100 MWac. The shares are unaffected, the dollar
  total is the ledger's.
