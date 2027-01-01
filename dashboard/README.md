# dashboard/ — the damage-curve dashboard (iteration 3, local)

An internal instrument that shows every damage curve in this repository with where it came from: the library by
asset category and type, an asset page per type with the Digital Twin's own 3D model coloured by what each curve
covers, a cell page that opens on the curve and why we believe it, a curve page, the "does it happen?" page, one
Review page, the FAQ and a `/code/` resolver. It **reads**
the catalogue and the cell artifacts through a checked build step and **never writes** to `docs/`. Plan of
record: [`docs/plans/damage_curve_dashboard/`](../docs/plans/damage_curve_dashboard/README.md); reasoning:
[`docs/extra/discussion/damage_curve_dashboard/`](../docs/extra/discussion/damage_curve_dashboard/README.md).

**Status: iteration 3 (2026-10-21), built on the owner's rulings G13–G23** (`DCD-D20`–`D32`, discussion
[`08`](../docs/extra/discussion/damage_curve_dashboard/08_categories_and_construction.md) and
[`09`](../docs/extra/discussion/damage_curve_dashboard/09_asset_spine_coverage_and_faq.md)), on the one `dashboard`
branch ([PR #8](https://github.com/aamani-ai/Damage_Modeling/pull/8)). The owner reviewed it on the running app and it
was revised the same day (`DCD-D33`, `D34`); it was accepted and merged into `main` on 2026-10-22 (`DCD-D35`):

- **The spine.** The top bar is *Library · Power plants ▾ · Real estate ▾ · Grid infrastructure ▾ · Review*, from the
  Digital Twin's taxonomy ([`spine.json`](../docs/contracts/twin_crosswalks/spine.json)); the library has one row
  per type under its category; real estate has one row per building type.
- **What each curve covers, in 3D.** Every type's page shows the twin's reference model, coloured by what the cell
  does with each part (has a curve · changes the curve · in the value, no curve yet · reviewed, no direct damage ·
  outside the value), hazard by hazard.
  - Beside the picture the systems are listed in words; each part with a curve shows its curve in miniature and a
    link to it.
  - Below it is a systems × hazards table whose rows and cells select in the picture.
  - The picture has the twin's own tools (*Focus · Isolate · Fade others · Explode · See inside · Reset*) and a
    full-screen view (`DCD-D34`).
  - Every cell page shows the same picture for its hazard, and every curve page shows where its part sits.
  - The viewer is vendored and pinned (`public/twin/`). The colours come from the crosswalks at
    [`docs/contracts/twin_crosswalks/`](../docs/contracts/twin_crosswalks/README.md).
- **The cell page** opens on *How this curve was made* (`DCD-D33`): four steps, *What it covers · How it was
  derived · Where the numbers come from · Has it been checked*, each with its key items as chips. The derived step
  opens with why the curve has its shape, from the cell's own files.
  - Then comes the curve and *Why we believe it*: the main logic, how sure in words and the main references.
  - Then what the curve covers, then a *For Hazard* footer.
  - Evidence is said in words; the codes are under *Show the numbers*.
- **Around the pages.** One Review page and the [FAQ](../docs/faq.md). There is no build date and no *internal* chip.
  What the dashboard was built from (the commit, the build checks, the receipt) sits behind one *About this data*
  link in every page's footer (`DCD-D31`, `D32`).
- **Built from `main`** (`DCD-D30`): the data on `main` is built from `main`, at `01dbf18` since PR #9 merged. A branch
  carries a labelled preview of its own data until it merges.
- **Hosted** (`DCD-D36`, `D37`): the Cloud Run service `damage-curves`, behind IAP for aamani.ai and infrasure.ai
  accounts ([below](#hosted)).

Earlier records: iteration 2 at [`evidence/b0ff718/REVIEW.md`](../docs/plans/damage_curve_dashboard/evidence/b0ff718/REVIEW.md),
V0 (accepted 2026-10-20, `DCD-D17`) at [`evidence/3f9d516/`](../docs/plans/damage_curve_dashboard/evidence/3f9d516/REVIEW.md)
and the first V1 step at [`evidence/3ea7e02/`](../docs/plans/damage_curve_dashboard/evidence/3ea7e02/REVIEW.md).

## Hosted

**<https://damage-curves-wsd6lcl64q-uc.a.run.app>**. Sign in with an **aamani.ai** or **infrasure.ai** Google account; no one else gets in (`DCD-D36`, gate H1;
`DCD-D37`).
It runs on the team's Cloud Run as the service `damage-curves` (project `modeling-nonprod-svc-db5x`, `us-central1`)
behind IAP, live since 2026-10-22 (revision `damage-curves-00002-88l` from `e02fac8` since 2026-10-23).

- **What runs.** [`Dockerfile`](Dockerfile) builds the static export from the committed `data/` and serves `out/` with
  [`scripts/serve-static.mjs`](scripts/serve-static.mjs), on Cloud Run's `PORT`. The server gzips text, lets browsers
  keep Next's hashed files under `/_next/static/`, and never serves a file outside `out/`.
- **How it deploys.** [`.github/workflows/deploy-damage-curves.yml`](../.github/workflows/deploy-damage-curves.yml) runs on
  a push to the `deploy/damage-curves` branch, never on `main`. It refuses data not built from `main`, then builds and
  pushes the image, deploys it behind IAP, admits the accounts of the domains in `IAP_DOMAINS` and checks that an anonymous request is refused.
- **Who gets in.** Every Google account of the domains in the workflow's `IAP_DOMAINS`: `aamani.ai` and `infrasure.ai`
  (`DCD-D37`). Each deploy grants them IAP's web-app access. A grant only adds: to take a domain out, drop it from the
  list and remove its grant with `gcloud iap web remove-iam-policy-binding`.
- **Showing the team a new version.** Merge to `main`, then rebuild the data from `main` and commit it there
  (`DCD-D30`). Then move the deploy branch to `main`:
  `git push origin main:deploy/damage-curves`.
- **The team runbook** for this setup: `gt_models/docs/deployment/cloud-run-deploy-runbook.md`, and the skill
  `deploy-cloud-run-dashboard`.

## Run it

From the repository root, with the `python3.12` venv of [`AGENTS.md`](../AGENTS.md) and Node 22:

```bash
.venv/bin/python scripts/dashboard/build_dashboard_data.py
```

That builds from `origin/main`. On a branch whose work is not merged yet, build a labelled preview instead:

```bash
.venv/bin/python scripts/dashboard/build_dashboard_data.py --source worktree
```

```bash
cd dashboard && npm install && npm run dev
```

Open <http://localhost:3000>. The build step writes `dashboard/data/` and prints one line per failed check; it
exits 1 today because one *data* check fails (see below) — the data are still written and the pages show the
finding. A *structural* failure writes nothing.

- **The static site**, as the look review measures it: `npm run build && npm run start`, then
  <http://localhost:3211>. `npm run start` serves `out/` with `scripts/serve-static.mjs`; no server code ships.
  Another port: `PORT=3213 npm run start` (iteration 2 was checked on 3213 while the owner's build ran on 3211).
- **Checks only:** add `--check` to the build step to run every check and write nothing.
- **In a git worktree** the venv lives in the main checkout: `<main checkout>/.venv/bin/python
  scripts/dashboard/build_dashboard_data.py`, run from the worktree root.
- **Hazard's files** — its battery and substation twin crosswalks and the substation budget — are read through
  git on Hazard's `origin/main`, never its working tree (`DCD-D30`). By default that is GitHub's main: the build keeps
  a blobless clone of `aamani-ai/Hazard_Modeling` in the gitignored `.cache/hazard_main/` and fetches it at each build
  (offline, it uses the copy last fetched). `$HAZARD_MODELING` points it at a local checkout instead; with no copy and
  no network it falls back to the gitignored `Hazard_modeling` symlink or a checkout beside this repository. The
  real-estate building profile is read the same way. A file not on Hazard's main falls back
  to the copy committed in `data/`, checked against the same pin, and the receipt says so. Every Hazard path a page
  links to is looked up on Hazard's main too: kept when it is there; otherwise it is said to be *not on Hazard's main*
  and linked to where it is — its new place when Hazard archived it, or the Hazard branch that holds it (every branch
  is named; the link goes to the one where the file last changed). A path found nowhere on Hazard has no link.
- **The Digital Twin** is exported by `node scripts/dashboard/export_twin.mjs ["<Digital Twin checkout>"]`: the
  trees into `data/twin/trees.json` (an input the build keeps) and the viewer, models and three.js into
  `public/twin/` with a SHA manifest the build checks. Run it again when the twin changes.
- **If `npm install` fails with `EACCES` under `~/.npm`**, give it another cache: `npm install --cache
  /tmp/npm-cache` (any writable folder; never `sudo`).
- **Other scripts:** `npm run lint` · `npm run typecheck` · `npm run data` (the build step, from the main
  checkout).

## The build checks

`scripts/dashboard/build_dashboard_data.py` runs them in this order; `data/receipt.json` records each result,
and the *About this data* page (`/about`) lists them.

| Check | Passes when | Kind | Today |
|---|---|---|---|
| `counts` | The headline counts equal the catalogue's (13 live · 5 proposals · 3 reused · 4 gaps; 25 entries) | structural | pass |
| `pins` | Every artifact, index, value-binding and source SHA equals its pin (45 pins) | structural | pass |
| `twin_crosswalk` | Hazard's twin crosswalk SHA equals the battery value binding's pin | structural | pass |
| `substation_budget` | Hazard's substation reference budget SHA equals the substation flood binding's pin (the asset view's rows and dollars) | structural | pass |
| `curves` | Every curve record is sampled through a repository evaluator, or listed with the fixed *no evaluator* sentence; and no cell listed as having no evaluator has one in `scripts/reference_helpers/` | structural | pass — 104 drawn, 0 listed |
| `known_answers` | Every executable known answer reproduces within tolerance; a case not run carries its reason | data | pass — 1,852 of 1,852 run; 32 not run with reasons |
| `source_ids` | Every source ID shown resolves in the cell's own register (register-backed cells) | data | **fails** — 22 references in `tropical_cyclone_wind_wind`, `wildfire_solar`, `tropical_cyclone_wind_solar` |
| `source_links` | Every source has either a link (URL, DOI, a file in this repository, a Hazard file) or a locator; provenance markers and placeholder inputs are listed apart | data | **fails** — 5 sources with neither: the four rows of `tropical_cyclone_wind_wind`'s register and one review log in `wildfire_solar` |
| `extracted_sources` | Every source ID in an older cell's tier table matches a document read from its workbook or dossier | data | **fails** — 3 of 26 IDs: `ANZGEO_2023_SCOUR_CONTEXT` (flood × solar), `WIND_PRESSURE_PHYSICS` (convective wind × solar), `AWN_15_DECLARED_BRIDGE` (convective wind × wind) |
| `plain_layer` | Every drawn curve has its four-part caption and every cell its ten station paragraphs and its capability sentences | structural | pass |
| `domain` | Nothing is sampled outside a declared valid domain (each sampler asserts it; a violation stops the build) | structural | pass |
| `chain_files` | No trail station is marked *artifact* without a file behind it | structural | pass |
| `occurrence` | Every occurrence register names its catalogue entry and uses the shared bucket keys | structural | pass |
| `twin_viewer` | The vendored twin viewer, models and three.js equal the SHA-256 their manifest records | structural | pass — 16 files, twin `d01abd0` |
| `twin_crosswalks` | Every crosswalk row names a node of the pinned twin tree, a catalogue entry of its type and hazard, a known state and basis, and — for a curve — one of the entry's parts | structural | pass — 7 types |
| `twin_coverage` | Every part of each twin reference model is mapped for every hazard with a curve | data | pass |
| `hazard_links` | Every Hazard file the pages name exists on Hazard (main, archived on main, or a branch); the ones not on its main are listed with where they are | data | pass — 9 paths are not on Hazard's main and are listed: the battery crosswalk folder, the hurricane substation binding and the wildfire substation module are on Hazard branches (e.g. `codex/bess-conus`); three legacy notebooks cited in July were moved into `_archive/` on Hazard's main. It fails only for a path found nowhere on Hazard |
| `hazard_match` | Every curve a layer on Hazard's internal dashboard was computed with matches what the page shows in everything that can change a loss — curves, value shares, unit treatments (read from `scripts/dashboard/snapshots/hazard_dashboard.json`, refreshed by `hazard_dashboard_snapshot.py` while signed in to GCS) | data | **fails** for the one cell marked *Differs in Hazard's dashboard*: hail × solar (its layer was computed with model v1.0, docs r5, and Hazard multiplies the module curve by 35.54% of installed value; the artifact declares 26.00%). When the layers of one cell use more than one version, each version is judged by the curves it has: flood × real estate's warehouse layer keeps v1.0 while office and house use v1.1, and that is not a difference |
| `faq` | Every FAQ question has its date, owner, an answer of at most four sentences, an example and a *Read more* link that resolves | data | pass — 14 questions |
| `subcomponents` | Every expected subsystem × hazard has a curve/gap state, a completeness state, an evidence label, and its construction or the reason it has none | structural | pass |
| `formula_keys` | Every curve has a formula, written from its evaluator, whose key names each of its parameters | data | pass — 104 curves |
| `display_paths` | Nothing displayed carries a path on someone's machine; source rows that point at a local copy show the file's name only, with no link | structural | pass |

A data check is never loosened to make it pass: the failure is listed on *About this data*, its items reach the
cells' owners as tasks on the Review page (`/review`), and the affected cell's "Where the numbers come from" step
shows it, until the cell's registers are fixed.

**The older cells' evidence (iteration 2).** `hail_solar`, `flood_solar`, `strong_wind_solar` and
`wind_tornado_wind` keep their sources in workbook sheets (`Sources`, `Evidence_Log`, `*_Evidence_Params`,
`*Assumption_Register`, `Open_Seams*`; standard 02 §5) and the dossier's tables. The build reads them
(`dashboard_build/sources.py`), marks every item *extracted-from-workbook* or *from-dossier*, and matches the
tier table's source IDs to them by their words; what it could not match is on the page and in the queue. Hail
× solar went from *0 sources* in V0 to 21 documents, 20 of them linked. Placeholder rows (site inputs still
to be supplied) and provenance markers ("no direct source") are listed apart, never counted as sources.

**The two battery cells, drawn in the first V1 step.** V0 listed `tropical_cyclone_wind_bess` and
`wildfire_bess` as *Not drawn* because no evaluator for their forms existed here. Their reference evaluators
(PR #4) now sample them: the hurricane cell as nine lines, three records × three unweighted resistance
scenarios that are never averaged, with demand above a pressure ratio of 2 hatched as withheld; the wildfire
cell as seven marks per record at the exact FSim classes 0–6, side by side inside each class and never joined
by a line. The build replays their 104 known answers (20 + 84) through `evaluate_damage_call`, and every one
reproduces. `NO_EVALUATOR` is empty; the `curves` guard stays for any cell listed there later (`DCD-A06`).

## The look review

Every slice is judged by [`06` §4](../docs/extra/discussion/damage_curve_dashboard/06_look_and_usability.md):
screenshots at 1440 × 900 and 1024 × 768 in both themes, a greyscale print, the screenshot-escape check, a
keyboard-only walk, the fixed sentences, both themes, a cold read, the speed budget (library ≤ 1 s, cell page
≤ 1.5 s to usable) and the owner's acceptance. The measured half is scripted in
[`scripts/look-review/`](scripts/look-review/README.md); the evidence goes under
`docs/plans/damage_curve_dashboard/evidence/<commit>/` with a `REVIEW.md`. V0's record:
[`evidence/3f9d516/REVIEW.md`](../docs/plans/damage_curve_dashboard/evidence/3f9d516/REVIEW.md); the first V1
step's: [`evidence/3ea7e02/REVIEW.md`](../docs/plans/damage_curve_dashboard/evidence/3ea7e02/REVIEW.md).

## What iteration 3 covers, and what it does not

| Covered | Not yet |
|---|---|
| The library by category and type; real estate one row per building type, each tile opening the shared cell at its building | The chain lens and the gate view as library lenses |
| An asset page per type: the twin's 3D model coloured by coverage, hazard by hazard, block and plant, with the twin's tools and full screen; the systems in words, each part's curve in miniature beside it; click a part for its curve; the systems × hazards table, which selects in the picture; the cells' own part lists one control away | An office model in the twin (the Commercial picture is the retail building, `DCD-D22`); a reference budget for solar, wind and real estate, so no dollars there |
| Every cell page: four steps with their key items on top, the old steps in their side panels and why the curve has its shape (21 of 21 cells); the curve and why we believe it; what it covers in 3D (a building toggle for real estate); the open blocks; *For Hazard* | Lineage lighting, the version ghost and the chain diff |
| Every curve page: how sure in words, where its part sits on the twin | Digitised source points and the events rug |
| The crosswalks for seven types, drafted here (`DCD-D23`); rows marked *inferred* or *not named* are on the Review page as questions for each cell's owner | Hazard's co-ownership, and the cells aligning their part lists (`09` §3 row 7) |
| One Review page about curves; the FAQ; builds from `main` with labelled previews; builder information behind *About this data* | The one-pager (G8); hosting (H1) |

## How it is built

| Path | What |
|---|---|
| `app/` | The routes: `/`, `/assets/[asset]` (a type, or the real-estate index), `/cells/[entry]`, `/cells/[entry]/curves/[curve]`, `/occurrence/[asset]/[hazard]`, `/code/[code]`, `/review`, `/faq` and `/about` — all prerendered from `data/` |
> **Field reports are hidden for now.** `SHOW_FIELD_REPORTS` in `dashboard/lib/features.ts` and in `scripts/dashboard/dashboard_build/common.py` switch every field-report section off (the library's KPI and lens, header chips, the curve's *Seen in the field*, the research block under a gap, the Review line); the registers, their checks and the `/occurrence` pages are still built. Set both to `true` to show them again.

| `components/` | `nav` (the category menus), `library`, `twin-coverage` (the 3D picture, its tools, full screen, legend and systems list), `sparkline` (a curve in miniature), `asset-coverage` (the hazard picker and the systems × hazards table), `cell-coverage`, `part-picture`, `plain-rail` + `crumbs`, `curve-hero` (the curve and *Why we believe it*), `steps-strip` + `station-panel` (the four steps and their side panels), `ledger` (the pieces under Details), `plain-blocks`, `cell-footer` (*For Hazard*), `source-link`, `review-legend` (what the status, evidence, subcomponent and production words mean, read from the catalogue), `subcomponents` (every subsystem × hazard, curve or gap, with an *All hazards* side-by-side view on asset pages and each team's own part names in an opened row; real estate shows the four subsystems its curves price for each building — whole building, roof cover, walls and windows, contents — opening to its construction or the research behind the gap), `construction-view` (a curve back to front: formula and its key, each parameter and where its number came from, the files that built it), the plots |
| `public/twin/` | The Digital Twin's viewer, models and three.js r147, copied unchanged by `scripts/dashboard/export_twin.mjs` with a SHA manifest; not linted, never edited |
| `lib/` | Readers for `data/`, types, number formats, the series palette and line styles, URL state |
| `data/` | Written only by the build step ([README](data/README.md)) |
| `scripts/serve-static.mjs` | Serves `out/` for `npm run start` |
| `scripts/look-review/` | The look-review scripts |

- **Stack.** Next.js 16 (App Router, static export), React 19.2.4, Tailwind 4, ECharts 6 (tree-shaken, canvas
  renderer), next-themes; Geist and Geist Mono. Tokens follow the Hazard dashboard's `globals.css`
  (`DCD-D03`). The lock resolved Next 16.4.2; Hazard's baseline is 16.3.1 (`DCD-A02`).
- **The browser never evaluates a curve.** Every point on a plot was sampled by a repository evaluator during
  the build; the app draws the samples.
- **No sentence is typed in a component.** The plain chips, every curve's caption, the main logic, the four step
  facts, chips and paragraphs, why each curve has its shape, the asset sentences, the coverage words and the Review tasks are written by the build
  (`dashboard_build/plain.py`, `parts.py`, `twin.py`, `build.py`) from the files; the components lay them out.
  Evidence is said in words only — *field-calibrated*, *published*, *borrowed*, *our judgment* — and every tier
  code in a catalogue sentence is rewritten in words; the codes stay under *Show the numbers* (`DCD-D28`).
- **The ledger moved, nothing was removed (`DCD-D19`).** Register and claim IDs, tier codes, gate checklists,
  files and SHAs, known answers and capability values sit under each step's *Details*, under *Show the numbers*
  beside a curve, and in the footer's *Files · Registers · Known answers · Pins*.
- **The build chooses the encoding where a cell needs one.** A series may carry style hints — colour as a
  palette slot or ink, a line style, a mark — and a row and column in a grid legend; the plot draws them as
  written, so a series looks the same on the cell page and in its dossier. Past four lines only the build's
  chosen end labels are drawn; the grid legend names every line. On a class axis marked `dodge`, the records
  sharing a class stand side by side inside it (display only). The two battery cells use this; other cells
  keep the plot's default order.
- **View state lives in the URL** so a link reproduces what the sender saw: `?lens=` on the library and the
  part lists, `?row=` for an open part, `?hazard=`, `?view=` and `?sel=` for the coverage picture's hazard, model and
  selected system or part,
  `?building=` for a real-estate cell's building, `?step=` for an open step panel, `?part=` (an index or a part's
  name), `?v=` and `?compare=1` for the curve's part, variant and overlay, `?x=log` on a curve page's plot.
- **The 3D picture never traps the page.** The wheel zooms the model only after a click into it, and always in full
  screen; otherwise it scrolls the page. Choosing a part or a system highlights it and keeps the whole model in view;
  *Focus* zooms when asked. Every colour is repeated in words beside the picture, and the systems list is the
  keyboard way through it.
- **Dependencies.** `npm audit --omit=dev` reports none. The dev-only lint chain (`eslint-config-next` →
  `micromatch` → `braces`) carries five high-severity advisories with no non-breaking fix yet.
