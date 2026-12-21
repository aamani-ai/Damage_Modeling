<!--
author: Divi-patel (2026-06-21) · revision 2026-08-26 owner-directed (Divy) · agent-drafted
created: 2026-06-21
updated: 2026-12-21
status: active
scope: reasoning-log index — the ledger over every discussion node/package, the discussion → plan progression, the stamp, the closed status vocabulary and the node template.
-->

# Discussion index

Discussion notes are the P2 surface for unresolved reasoning before a plan or governed cell decision is
committed. They are inputs to plans and cell packages, not runtime authority. A node opens for **one bounded
decision question**, records the options weighed and the pressure tests run, and ends in a **verdict** — even
"we chose to defer, and here is the trigger". Start a new node from [`_templates/`](_templates/README.md).

## The discussion ledger — newest first

*`Date` and `Created by` are copied from each node's own stamp (the authority); this table is an index over
it. `Related to` is the teammate a node is routed to — blank until assigned. `Status` uses the closed
vocabulary for stamped nodes; rows that predate the stamp keep the status phrase they were recorded with (in
italics) until backfilled, and their `Date` / `Created by` come from the file's first git commit (or the
date the document names).*

| Date | Topic | Created by | Related to | Status | Purpose |
|---|---|---|---|---|---|
| **2026-12-16** | [`curve_evidence_review_2026-11/`](curve_evidence_review_2026-11/README.md) | owner-directed (JL) · agent-drafted | SJ (Hazard) | active | The files behind the 30 Nov 2026 regrading in the Team view, which Hazard's 2 Dec review could not read: 19 per-cell evidence-completeness reports with their data tables, the summary and part matrix, three red-flag checks, and the searches for parts without curves (provisional). Records findings, including the CWRE-12 outcome; changes no curve. |
| **2026-12-04** · rulings 2026-12-10 · DP's reply 2026-12-16 · updated 2026-12-17 | [`evidence_tier_review/`](evidence_tier_review/README.md) | owner-directed (DP) · agent-drafted | JL | active | The 3 Dec Risk Modeling Call asked for one plain support category per curve. Reviews the T1–T4 tier system in use since June instead of starting over: what to keep (R1–R5), what is weak, measured (38 of 51 live parts T4 on shape; 77 of 79 T4 parameters cite a source; no word for a hazard × asset box), and five questions J1–J5 for JL to rule. Figure and read-only scripts in `evidence/`. **JL ruled J1–J5 on 10 Dec** (sections 7 and 8). **DP's reply of 16 Dec** is recorded in section 8: a coverage note under J1, the 15 owner-rule rows sorted (use rule 8 · grade shown 7) and the tower finding; on 17 Dec the weakest-number rule was applied in the catalogue (flood × BESS separate PCS and the hurricane × wind farm tower move to T4). Merged as PRs #29, #30 and #33. |
| **2026-10-20** | [`2026-10-20_repo_observations.md`](2026-10-20_repo_observations.md) | owner-directed (Divy) · agent-drafted | Divy | draft | Seventeen verified observations about the repository noticed while preparing the dashboard — uneven derivation chain across three cell generations, no CI (and an unrun 19-test suite), stale `AGENTS.md` claims, agent-only catalogue reads, "partial" ambiguity, evaluators only in Hazard, hazard-name drift, stale notebook matrix, a July registry seed, link rot, the winter-storm branch, two dependency files, personal e-mail on work commits, an unignored `tmp/`, branches without a register, a canonical release's known answers that held only on macOS at exact equality — each with what · why · where · fix; gates RO1–RO5. |
| **2026-10-19** · it. 4 2026-10-21 · 09 on 2026-10-21 · 08 ruled 2026-10-21 | [`damage_curve_dashboard/`](damage_curve_dashboard/README.md) | owner-directed (Divy) · agent-drafted | Divy / Jung A | settled | **Reopened 2026-10-21** by Divy's review of the running iteration 2: [`08`](damage_curve_dashboard/08_categories_and_construction.md) put gates G13–G19 to him — the Digital Twin's taxonomy as the asset spine, the curve and its main logic before a four-step strip, tier words without codes, one meaning of review, the dashboard built from `main` only. **Ruled the same day:** G13, then G14–G18 "as recommended", then all of G19 (`DCD-D20`, `D26`–`D32`), built as iteration 3; **settled** again 2026-10-21. **Amended 2026-10-21** by the owner's review of the running iteration 3, and built the same day: G15's order (the four steps above the curve, renamed, with chips, and why each curve has its shape) and G20's picture (the twin's tools, full screen, curves in miniature, a clickable table) (`DCD-D33`, `D34`). Iteration 3 accepted and merged 2026-10-22 (`DCD-D35`). Before that: what the damage-curve dashboard should be before any build: brief in Divy's words, reasons, reference audit (seen in a browser on 10-20), wireframes and trade-offs, "does it happen?" occurrence evidence, the look-and-usability rules with every inherited principle's path, the derivation chain (ten stations, measured against every cell) and a build brief (P1–P25). Gates G1–G12 ruled 2026-10-20 ("I agree with your recommendation"); plan at `docs/plans/damage_curve_dashboard/`; principle promoted to Hazard. |
| **2026-10-18** | [`bess_damage/`](bess_damage/README.md) | owner-directed (Divy) · agent-researched | Divy / Hazard | active | Bounded Flood source/claim and value review, five source curves / 95 checks, explicit BESS transfer limits and next candidate. |
| **2026-10-16** | [`substation_damage/`](substation_damage/README.md) | owner-directed (Divy) · agent-researched | Divy / Hazard | active | Pinned Flood assembly reuse review, 93 numerical cases, 31-row value accounting, open source/profile/denominator qualification and skill 0.8. |
| **2026-10-15** | [`real_estate_conus/`](real_estate_conus/README.md) | owner-directed (Divy) · agent-drafted | — | active | Warehouse/office/house scope, skill revision 0.7, pinned Junga Flood proposal intake, office source check and consumer gaps; linked warehouse-first Hazard plan; no current release changes. |
| **2026-08-29** | [`tornado_solar/`](tornado_solar/README.md) | owner-directed (Divy) · agent-drafted | Divy | active | What Damage research, pathway contract and promotion evidence are required before Tornado × Solar can replace the current aerodynamic lower-bound sensitivity; current versions remain unchanged. |
| **2026-08-26** | [`cell_notebook_coverage/`](cell_notebook_coverage/README.md) | owner-directed (Divy) · agent-drafted | — | active | Should every hazard × asset cell carry companion notebooks, in what shape and order — and why the two existing pairs no longer run. Verdict recorded; owner gates G1–G4 open; executes through [`plans/cell_notebook_coverage/`](../../plans/cell_notebook_coverage/README.md). |
| 2026-08-18 | [`2026-08-18_damage_modeling_architecture_and_flow.md`](2026-08-18_damage_modeling_architecture_and_flow.md) | Divi-patel | — | *reference (unstamped review)* | Walkthrough of the repository at commit `9009770`: navigation, file lifecycle, consumer flows A–D, the version convention, and the Part IV gap list (missing CI, 2-of-10 notebook coverage, bespoke validators, no spread standard). |
| 2026-07-28 | [`hazard_asset_coverage/`](hazard_asset_coverage/README.md) | Divi-patel | — | *accepted planning input* | Separate structural coverage from runtime-curve maturity and define the coverage-first sequence. |
| 2026-07-28 | [`flood_wind_shared_electrical/`](flood_wind_shared_electrical/README.md) | Divi-patel | — | *active decision record* | Frame flood × wind, GSU/substation reuse, ownership, value, and the non-runtime shared electrical substrate. |
| 2026-07-06 | [`repo_information_architecture.md`](repo_information_architecture.md) | Divi-patel | — | *executed decision* | Explain the repository information architecture adopted by the corresponding plan. |
| 2026-06-25 | [`drive_docs_review/`](drive_docs_review/README.md) | Divi-patel | — | *active/reference* | Review imported Drive methodology material. |
| 2026-06-25 | [`implementation_improvements.md`](implementation_improvements.md) | Divi-patel | — | *reference* | Track general implementation improvements. |
| 2026-06-21 | [`evidence_harvest/`](evidence_harvest/README.md) | Divi-patel | — | *active/reference* | Review and classify legacy curve evidence. |
| 2026-06-21 | [`archive/`](archive/README.md) | Divi-patel | — | *archive* | Preserve superseded discussion without making it current authority. |

## Progression

```text
discussion -> plan -> governed implementation -> validation -> task history
```

A discussion can recommend a change. Only the applicable method standard, cell package, contract, or released
artifact can authorize it. When the question is answered, the verdict lands as a `<PREFIX>-D*` row in the
plan's `decisions.md` (or in the cell package / contract that authorizes it) and the node flips to `settled`.

## The stamp and the status vocabulary

Every node carries a five-field stamp in an HTML comment at the top — `author · created · updated · status ·
scope`. Agent-drafted work is stamped `owner-directed (<name>) · agent-drafted`. The vocabulary is **closed**:
`draft · proposed · active · settled · superseded · done` — `active` while gates are open, `settled` when the
answer is written in the node, `superseded` only with a forward link.

## Ledger duty

Add a node's row to this table **in the same commit** as the node, newest first; update the row in the same
edit that changes the stamp. If the row and the stamp disagree, the stamp wins.
