<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-10-20
updated: 2026-12-31
status: active
scope: The branch register — every branch of aamani-ai/Damage_Modeling with who created it, when, when it was last touched, how it stands against main and what should happen to it — plus the branch policy proposed for the owner's confirmation. Refreshed with scripts/reference_helpers/branch_register.py in the same commit as any branch action.
-->

# Branch register

*Divy, 2026-10-20: "we have a lot of branches. Some of them are old and stale, and we need to have some idea
of who created that, when, when it was last edited, and whether it is something needed or it has become stale
and should be deleted." This file is that idea, kept current. The facts come from
[`scripts/reference_helpers/branch_register.py`](../../scripts/reference_helpers/branch_register.py); the
**What to do** column is judgment, and a branch is never deleted without its creator's agreement.*

## The register (2026-10-23, the dashboard hosted)

Every branch an agent session opened this week is merged or gone (below), except the dashboard's deploy branch and the open `dashboard` branch. What
remains on `origin` is `main`, that deploy branch `deploy/damage-curves` (`DCD-D36`), the `dashboard` branch of PR #11 and
Jung A's five branches. The
`dashboard` branch was merged as PR #8 and deleted on 2026-10-22; a new one carried the preview link fix (PR #9), merged
and deleted the same day. The next dashboard work starts a new `dashboard` from `main` (`DCD-D25`); the current one, from `092e777`, admits
infrasure.ai accounts to the hosted dashboard (`DCD-D37`). The owner asked on
2026-10-20 that no agent branch stay open once its work is merged, and that Jung A's branches are Jung A's to decide. The
deploy branch is the one exception: a push to it deploys the dashboard, so it stayed after its PR (#10) merged on 2026-10-23.

| Branch | Created by · on | Last by · on | Age (days) | Ahead / behind `main` | Merged | Files | What it is | What to do |
|---|---|---|---|---|---|---|---|---|
| `main` = `origin/main` | — | Divi-patel · 2026-10-23 | 0 | — | — | — | The line of record; pushed directly by the owner | — |
| `origin/dashboard` | Divi-patel (agent session) · 2026-10-23 | Divi-patel · 2026-10-23 | 0 | 2 / 0 | no | 9 | **The one dashboard branch** (`DCD-D25`), new from `main` at `092e777`: infrasure.ai accounts admitted to the hosted dashboard (`DCD-D37`). **PR #11**; the deploy branch points at its first commit (`e02fac8`) | **Active.** Merge PR #11 with a merge commit when the owner agrees (a squash would leave the deploy branch off `main`), then delete |
| `origin/deploy/damage-curves` | Divi-patel (agent session) · 2026-10-22 | Divi-patel · 2026-10-23 | 0 | 1 / 0 | no | 9 | **The dashboard's deploy branch** (`DCD-D36`): a push that touches the dashboard's files or the workflow deploys the Cloud Run service `damage-curves`. A release pointer, not a work branch. Its files reached `main` through **PR #10** (merge commit `54bcf28`, 2026-10-23). It now points at PR #11's first commit (`e02fac8`), which admits infrasure.ai accounts (`DCD-D37`), deployed ahead of `main` until PR #11 merges | **Keep.** Show the team a new version with `git push origin main:deploy/damage-curves`, which fast-forwards once PR #11 is merged with a merge commit |
| `origin/cell/real-estate` | jll-l · (fully contained) | jll-l · 2026-10-19 | 4 | 0 / — | **yes** | 0 | Jung A's working branch for the five Real Estate cells; merged into `main` on 2026-10-19 | **Merged — safe to delete whenever Jung A is done pushing to it.** Nothing is lost |
| `origin/cell/flood-real-estate` | jll-l · (fully contained) | jll-l · 2026-10-12 | 11 | 0 / — | **yes** | 0 | The first Real Estate cell, superseded by `cell/real-estate` | **Delete** (merged; with Jung A's OK) |
| `origin/cell/winter-storm-solar-wind` | jll-l · 2026-10-12 | jll-l · 2026-10-15 | 8 | 2 / — | no | 55 | Two proposed cells (`winter_storm_solar` screening proxy, `winter_storm_wind` fail-closed), five notebooks, five scripts | **Decision needed (RO3):** rebase onto `main` and merge as proposals, or close with a note. It falls further behind every day |
| `origin/validation/damage-core` | jll-l · 2026-09-15 | jll-l · 2026-09-15 | 38 | 1 / — | no | 1 | `docs/extra/learning_logs/damage_core/VALIDATION_REPORT.md` — docs only | **Merge as a doc, then delete.** No model change; review evidence that only lives on a branch is invisible |
| `origin/review/cell-curation-audit` | jll-l · 2026-08-27 | jll-l · 2026-08-27 | 57 | 1 / — | no | 2 | Standard-10 review scorecards and summary (2026-08-27) under `docs/extra/learning_logs/` — docs only | **Merge as docs, then delete.** Same reason |

### Current local work (2026-12-01)

The register above is the 2026-10-23 historical snapshot. The branch inventory was refreshed from
`origin` on 2026-11-27. `dashboard-team-view` was created from `main` at `a4867ec` and pushed on
2026-11-24. On 2026-11-27, the owner requested a local commit of the review dashboard work and a merge
of the newer `main` (`646836a`). Later that day, the owner corrected the dashboard target to hail × solar
model v1.1, docs r10, requested that the repeated cell review link be removed, and asked for the 13
cell-folder sources-to-curves pages in the 27 November prompt. Those changes are in local commits
`b682441` and `384912b`. The owner chose to leave the three reused substation binding pages out for now.
The owner requested that the finished branch be pushed to `origin` on 2026-11-27.

On 2026-11-29, documentation-only hail × solar corrections were requested on the existing `dashboard-team-view` branch after the model v1.1/docs r10 release: audit year labels and archive link, the 2024 source role, the current default-fit description, Kiwa PVEL lab identity, and the HSS step-rule caveat. Each fix is a separate local commit; no push, merge, rebase, or deployment is authorized for this work yet.


On 2026-12-01 the 30 November Damage review events, the `accepted_with_condition` event and the 19 November Hazard `review_started` events were pushed (`0e7761f` to `945c532`). Later that day JL asked that every `accepted_with_condition` event state its condition and why, and that four more convective wind value-share parts be logged `wrong`; that commit was pushed on JL's instruction, followed by clearer value-share notes. See `dashboard/BRANCH_CHANGES.md`.

On 2026-12-01 the owner requested that the Team view UI refinements be pushed: separate damage and curve status columns, clearer source notes and review labels, smaller disclosure triangles, contained help popovers, and grouped timeline entries for decisions shared by multiple curves. This commit records those UI changes.

The same push also corrects withheld wind-farm fieldwork and transport rows: they are unallocated support costs, not independently damageable components. The Team view now says “Cost unallocated” in place of “O”.

On 2026-12-01 the owner requested another push of the Team view refinements: distinguish included from unallocated support costs across cells, show the curve symbol as a letter O, define every damage/cost label, and replace the misleading workbook-mapping placeholder with verified workbook or catalogue notes. The local dashboard build and lint passed before this push.

On 2026-12-10 JL ruled on the five questions in DP's evidence-tier review. The rulings and JL's response (section 8) went in on `jl/evidence-tier-rulings` (**PR #29**, merged as `b23cf64`), and the five inline ruling lines followed on `jl/evidence-tier-ruling-lines` (**PR #30**). Both are documentation only. Their branches are to be deleted on GitHub: the agent session could not delete remote branches.

On 2026-12-10 JL asked for `dashboard-team-view` to be brought up to date with `main` and for one more Hazard entry. `main` (`3f46ae3`, PRs #29 and #30) was merged into the branch as `bfb8dd1`, which keeps `90b94b5` unchanged (a rebase would have rewritten it and needed a force-push). The new commit adds a Hazard "question" on flood × wind farm for `FW_HAZUS_2_1_SUBSTATION_SCREENING_PWL`, sourced to line 469 of SJ's 2 Dec review summary (`2026-12-02_damage_curve_review_pt1.md` at Hazard commit `a367db21`): findings 4 and 5 (FSS-3, FSS-4) and the test gap FSS-8 apply to this cell too. It also adds one line at the top of every review log on the dashboard. Only the Team view data was rebuilt; the flood × wind farm tile stays yellow and the count of red tiles stays at 11. The branches `jl/evidence-tier-rulings` and `jl/evidence-tier-ruling-lines` are no longer on `origin`.

On 2026-12-16 JL asked for a small pull request that adds DP's 16 Dec reply to the evidence-tier review (`docs/extra/discussion/evidence_tier_review/README.md`): a coverage note under J1, the two hurricane × wind farm rows assumed by their published author moved from bounded to placeholder, DP's response in section 8, the 15 owner-rule rows sorted (use rule 8 · grade shown 7, on JL's word) and the hurricane × wind farm tower finding; on 17 Dec JL extended it to apply the weakest-number rule in the catalogue (flood × BESS PCS and the hurricane × wind farm tower move to T4). The work is on `evidence-tier-clarifications`, created from `main` at `758669b`. It is documentation only and leaves the discussion index untouched, so it merges cleanly beside PR #32, which adds a row next to this node's row. JL is asked before any push, pull request or merge.

| Branch | Last commit | Created · last touched | Ahead / behind `main` | Merged | Files vs main | What to do |
|---|---|---|---|---|---|---|
| `dashboard-team-view` (local; `origin` still at `90b94b5`, 1 / 5) | this commit, on top of merge `bfb8dd1` (`main` at `3f46ae3` merged in) | 2026-11-24 · 2026-12-10 | 3 / 0 | **PR #28** merged on 2026-12-02 (`b947a6a`); `90b94b5`, the merge and the flood × wind farm commit reach `main` through PR #31 | 5 | Pushed and merged into `main` as **PR #31** on JL's word (2026-12-10). Delete the branch on GitHub (the agent session cannot). |
| `origin/deploy/damage-curves` | `5707858`, dashboard data rebuilt from `main` at `06b5c22` | 2026-10-22 · 2026-12-02 | 0 / 5 | yes | 0 | Deployment pointer. It does not yet carry the Team view's 2 Dec and 10 Dec entries; their data were built on Linux and are to be rebuilt on the Mac before deploy. |

#### Every branch on `origin`, 2026-12-16 (script output, facts only)

Printed by `branch_register.py` after every branch on `origin` was fetched explicitly (this checkout's fetch setting only fetches `main`). The script's clock read 2026-12-17 (UTC). Git author names are shown as initials (JL, DP). The row for `evidence-tier-clarifications` was read before its commit, so it shows `main`. Rows for branches not discussed above carry no recommendation here: their creators decide (see the policy below).

|---|---|---|---|---|---|---|---|
| `origin/jl/sj-review-reply-dec` | `eb32269` Team view: final 16 Dec conditions for the seven hurricane x solar cur | Claude · 2026-12-16 | 1 | Claude · 2026-12-16 | 8 / 0 | no | 142 |
| `evidence-tier-clarifications` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 7 | — (fully contained in main) | 0 / 0 | yes | 0 |
| `main` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 7 | — | — / — | — | — |
| `origin/deploy/damage-curves` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 7 | — (fully contained in main) | 0 / 0 | yes | 0 |
| `origin/main` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 7 | — | — / — | — | — |
| `origin/dashboard-team-view` | `1dc30ae` Branch register: dashboard-team-view merged as PR #31 on JL's word | Claude · 2026-12-11 | 6 | — (fully contained in main) | 0 / 1 | yes | 0 |
| `origin/claude/hail-solar-docs-r10` | `0113471` hail_solar docs r10 (model v1.1): the default 3.2 mm curve refit as a  | DP · 2026-11-24 | 23 | — (fully contained in main) | 0 / 74 | yes | 0 |
| `origin/cell/snow-freeze-real-estate` | `c573bfe` Re-derive snow office/warehouse loss shares; fix freeze Uri attributio | JL · 2026-11-17 | 30 | JL · 2026-11-17 | 2 / 329 | no | 53 |
| `origin/cell/winter-storm-solar-wind` | `2904466` State the tight-spread sensitivity result in the winter_storm_solar RE | JL · 2026-11-17 | 30 | JL · 2026-10-12 | 4 / 384 | no | 82 |
| `origin/derivation-dashboard` | `6963d09` Derivation dashboard: task history for the first build and hosting | DP · 2026-11-13 | 34 | DP · 2026-11-12 | 5 / 83 | no | 30 |
| `origin/deploy/derivation-dashboard` | `9235c7f` Derivation dashboard: open to anyone with the link, no sign-in | DP · 2026-11-13 | 34 | DP · 2026-11-12 | 4 / 83 | no | 25 |
| `origin/codex/warehouse-flood-admission` | `e94cfb5` Reconcile Damage improvements with the completed building screening sc | DP · 2026-10-26 | 52 | DP · 2026-10-25 | 14 / 246 | no | 102 |
| `origin/dashboard` | `1fcf439` Record the redeploy that admits infrasure.ai accounts (DCD-D37) | DP · 2026-10-23 | 55 | — (fully contained in main) | 0 / 244 | yes | 0 |
| `origin/cell/real-estate` | `d8f022a` catalogue: add damage-curve catalogue for all cells | JL · 2026-10-19 | 59 | — (fully contained in main) | 0 / 329 | yes | 0 |
| `origin/cell/flood-real-estate` | `bc27524` flood_real_estate: normalise CSV line endings to LF | JL · 2026-10-12 | 66 | — (fully contained in main) | 0 / 377 | yes | 0 |
| `origin/validation/damage-core` | `4bf4103` Add Damage Core validation report | JL · 2026-09-15 | 93 | JL · 2026-09-15 | 1 / 386 | no | 1 |
| `origin/review/cell-curation-audit` | `c094682` review checkinglist for curation | JL · 2026-08-27 | 112 | JL · 2026-08-27 | 1 / 391 | no | 2 |

*"Behind" is left blank for Jung A's rows because `main` moved by six merge commits on 2026-10-20; the script
prints the current number.* Tags: none. Pull requests on `origin`: #1 (`codex/publish-v2-5-implementation`,
merged 2026-06-25); #2, #3, #4, #5 and #6 merged 2026-10-20 (below); #7 closed when its branch was renamed to `dashboard`, its commits carried by #8; #8 and #9 merged 2026-10-22, and #10 on 2026-10-23 (below); #11 open (2026-10-23), from `dashboard`. Remotes: `origin` only
(`aamani-ai/Damage_Modeling`); the personal fork `Divi-patel/Damage_Modeling` is a dormant mirror at
`a71ac72`, not a remote. No extra worktrees remain from the October cleanup.

### 2026-12-31: PR #12 merged, dashboard deployed, one open release

What changed since the last entry, read from `origin` on 2026-12-31:

- **PR #12** (`codex/warehouse-flood-admission`, the five real estate cells) was merged into `main` on 2026-12-21 as
  merge commit `03a63eb`. The branch is fully contained in `main`.
- **The dashboard was deployed on 2026-12-27.** Its data were rebuilt from `main` (`e20ffcc`), and
  `deploy/damage-curves` points at that same commit.
- **PR #39** (`claude/tcww-v1-3-known-answer-tests`) is the one open release: known-answer tests for hurricane × wind farm
  model v1.3. DP reviews it.
- **`dashboard` is not finished, although earlier entries say it can be deleted.** Its tip is now `1c9735c`, three
  commits by DP (dated 2026-11-13) that are not in `main`: a quick guide to asset values and damage, with two figures,
  under `docs/method/value_basis/`. Do not delete it before DP decides.
- **`claude/method-current-telling`** holds DP's rewrite of the method (five commits, 70 files) and has no pull request.

| Branch | What to do |
|---|---|
| `origin/deploy/damage-curves`, `origin/dashboard-team-view` | **Keep.** The deployment pointer, and the staging branch for Team view changes. |
| `origin/claude/tcww-v1-3-known-answer-tests` | Keep until PR #39 is merged. |
| `origin/dashboard`, `origin/claude/method-current-telling`, `origin/derivation-dashboard`, `origin/deploy/derivation-dashboard` | DP's, not merged; DP decides. |
| `origin/cell/snow-freeze-real-estate`, `origin/cell/winter-storm-solar-wind` | **Keep.** JL's winter work, not merged. |
| `origin/validation/damage-core`, `origin/review/cell-curation-audit` | Review notes that were never merged. Read them, then decide. |
| `origin/codex/warehouse-flood-admission`, `origin/jl/sj-review-reply-dec`, `origin/evidence-tier-clarifications`, `origin/claude/hail-solar-docs-r10`, `origin/cell/real-estate`, `origin/cell/flood-real-estate` | Fully contained in `main`. Can be deleted when their creators (DP, JL) agree. |
| `origin/dependabot/…` (four branches), `origin/renovate/configure` | Opened by bots for dependency updates; not reviewed here. |

#### Every branch, 2026-12-31 (script output, facts only)

Printed by `branch_register.py` at `main` = `e20ffcc`, after every branch on `origin` was fetched. The script's clock
read 2026-12-30 (UTC). Git author names are shown as initials (JL, DP).

| Branch | Last commit | Last by · on | Age (days) | Created by · on (first commit off main) | Ahead / behind | Merged into main | Files vs main |
|---|---|---|---|---|---|---|---|
| `origin/dependabot/npm_and_yarn/dashboard/semver-7.8.6` | `d2c38c5` Bump semver from 7.8.5 to 7.8.6 in /dashboard | dependabot[bot] · 2026-12-28 | 2 | dependabot[bot] · 2026-12-28 | 1 / 0 | no | 1 |
| `origin/claude/tcww-v1-3-known-answer-tests` | `c53a410` Hurricane x wind farm v1.3: add its own known-answer test file | Claude · 2026-12-28 | 2 | Claude · 2026-12-28 | 1 / 0 | no | 3 |
| `main` | `e20ffcc` Rebuild dashboard data from main at 24dfbfb for the deploy | Claude · 2026-12-27 | 3 | — | — / — | — | — |
| `origin/deploy/damage-curves` | `e20ffcc` Rebuild dashboard data from main at 24dfbfb for the deploy | Claude · 2026-12-27 | 3 | — (fully contained in main) | 0 / 0 | yes | 0 |
| `origin/main` | `e20ffcc` Rebuild dashboard data from main at 24dfbfb for the deploy | Claude · 2026-12-27 | 3 | — | — / — | — | — |
| `origin/renovate/configure` | `73bc067` Add renovate.json | renovate[bot] · 2026-12-23 | 7 | renovate[bot] · 2026-12-23 | 1 / 2 | no | 1 |
| `origin/claude/method-current-telling` | `d4e55c1` Record trial 1 of the damage curve method and add five lines it earned | DP · 2026-12-21 | 9 | DP · 2026-12-21 | 5 / 18 | no | 70 |
| `origin/codex/warehouse-flood-admission` | `46bbcea` Merge main (PRs #32, #33, #37) into codex/warehouse-flood-admission | Claude · 2026-12-21 | 9 | — (fully contained in main) | 0 / 3 | yes | 0 |
| `origin/dashboard-team-view` | `7f76968` Team view: wildfire x solar support row says priced on expert judgment | Claude · 2026-12-21 | 9 | — (fully contained in main) | 0 / 19 | yes | 0 |
| `origin/dependabot/npm_and_yarn/dashboard/multi-d521f0f790` | `5ea65fb` Bump minimatch and typescript-eslint in /dashboard | dependabot[bot] · 2026-12-21 | 9 | dependabot[bot] · 2026-12-21 | 1 / 33 | no | 1 |
| `origin/dependabot/npm_and_yarn/dashboard/next-16.4.5` | `5651ade` Bump next from 16.4.2 to 16.4.5 in /dashboard | dependabot[bot] · 2026-12-21 | 9 | dependabot[bot] · 2026-12-21 | 1 / 33 | no | 2 |
| `origin/dependabot/npm_and_yarn/dashboard/cross-spawn-7.1.2` | `6330c25` Bump cross-spawn from 7.0.6 to 7.1.2 in /dashboard | dependabot[bot] · 2026-12-21 | 9 | dependabot[bot] · 2026-12-21 | 1 / 33 | no | 1 |
| `origin/evidence-tier-clarifications` | `7ae9d63` Catalogue: apply the weakest-number rule | JL · 2026-12-17 | 13 | — (fully contained in main) | 0 / 31 | yes | 0 |
| `origin/jl/sj-review-reply-dec` | `87f994f` Hurricane x solar: 17 Dec check of Ceferino et al. 2023; answer to que | Claude · 2026-12-17 | 13 | — (fully contained in main) | 0 / 24 | yes | 0 |
| `origin/claude/hail-solar-docs-r10` | `0113471` hail_solar docs r10 (model v1.1): the default 3.2 mm curve refit as a  | DP · 2026-11-24 | 36 | — (fully contained in main) | 0 / 107 | yes | 0 |
| `origin/cell/snow-freeze-real-estate` | `c573bfe` Re-derive snow office/warehouse loss shares; fix freeze Uri attributio | JL · 2026-11-17 | 43 | JL · 2026-11-17 | 2 / 260 | no | 53 |
| `origin/cell/winter-storm-solar-wind` | `2904466` State the tight-spread sensitivity result in the winter_storm_solar RE | JL · 2026-11-17 | 43 | JL · 2026-10-12 | 4 / 315 | no | 82 |
| `origin/derivation-dashboard` | `6963d09` Derivation dashboard: task history for the first build and hosting | DP · 2026-11-13 | 47 | DP · 2026-11-12 | 5 / 116 | no | 30 |
| `origin/dashboard` | `1c9735c` docs: add verified replacement-support example and PDF edition | DP · 2026-11-13 | 47 | DP · 2026-11-13 | 3 / 175 | no | 8 |
| `origin/deploy/derivation-dashboard` | `9235c7f` Derivation dashboard: open to anyone with the link, no sign-in | DP · 2026-11-13 | 47 | DP · 2026-11-12 | 4 / 116 | no | 25 |
| `origin/cell/real-estate` | `d8f022a` catalogue: add damage-curve catalogue for all cells | JL · 2026-10-19 | 72 | — (fully contained in main) | 0 / 260 | yes | 0 |
| `origin/cell/flood-real-estate` | `bc27524` flood_real_estate: normalise CSV line endings to LF | JL · 2026-10-12 | 79 | — (fully contained in main) | 0 / 308 | yes | 0 |
| `origin/validation/damage-core` | `4bf4103` Add Damage Core validation report | JL · 2026-09-15 | 106 | JL · 2026-09-15 | 1 / 317 | no | 1 |
| `origin/review/cell-curation-audit` | `c094682` review checkinglist for curation | JL · 2026-08-27 | 125 | JL · 2026-08-27 | 1 / 322 | no | 2 |

### 2026-12-21: DP's real estate branch brought up to date with `main` (`codex/warehouse-flood-admission`, PR #12)

On 2026-12-21 DP asked JL to resolve the conflicts and merge `codex/warehouse-flood-admission` (**PR #12**, a draft
since 26 Oct) into `main` once the checks pass, keeping both published flood versions available and leaving retail
flood as proposed. `main` at `26d8373` (PRs #32, #33 and #37) was merged into the branch with a merge commit; no
rebase and no force-push, so DP's 14 commits are unchanged. The merge into `main` waits for JL's word.

Six files conflicted:

| File | How it was resolved |
|---|---|
| `docs/cells/convective_wind_real_estate/README.md`, `docs/cells/hail_real_estate/README.md`, `docs/cells/tropical_cyclone_wind_real_estate/README.md`, `docs/cells/wildfire_real_estate/README.md` | DP's rewritten README kept; the one line `main` had added, the "Sources to curves" link, added at the end |
| `docs/cells/VERSION_REGISTRY.md` | Both kept: DP's `flood_real_estate` model v1.1 row and `main`'s `flood_substation` row (human docs r2, 16 Dec) |
| `docs/cells/CATALOGUE.md` | Rebuilt from the catalogue entries with `build_damage_curve_catalogue.py`, which carries both sides (flood × real estate live; the hurricane × wind farm tower T4 from PR #33) and sets the date |

Three fixes were needed for the checks to pass:

- **Catalogue entries.** The entries for convective wind, hail, hurricane and wildfire × real estate still pointed at
  the v0.1 (hurricane: v0.2) proposals. They now point at DP's admitted model v1.0 artifacts, with their SHA, the three
  value bindings and the "how to use" lines. The curve records are unchanged, so the rows and tiers are untouched.
- **A broken link.** `docs/cells/convective_wind_real_estate/archive/model_v1_0__docs_r1/admission.md`, line 18,
  was one folder short of `docs/extra/discussion/real_estate_conus/future_work.md`.
- **The wildfire v0.1 validator** still required that the cell have no current package. It now checks that the
  v0.1 proposal itself is not released, as DP's branch already does for the other real estate v0.1 validators.

Checked: flood × real estate model v1.0 (warehouse only, in `archive/model_v1_0__docs_r1/`) and model v1.1
(warehouse, office and house, in `current/`) both keep their published SHA, receipt and binding; retail is only in
the proposed v0.1 and v0.2 files and is not in the artifact index.

**Follow-up, not done here (JL, 21 Dec):** the real estate catalogue rows are not regraded under the weakest-number
rule that PR #33 put in the catalogue. That is a separate change.

Also on 21 Dec: **PR #37** (`dashboard-team-view`, the Team view wording for the wildfire × solar support row, the
dated index row and the register entries for PRs #32 and #33) was merged into `main` as merge commit `26d8373` on
JL's word. The dashboard data are not rebuilt yet: one rebuild from `main` follows this merge, and
`deploy/damage-curves` (still at `758669b`) is advanced only on JL's word.

| Branch | What to do |
|---|---|
| `origin/codex/warehouse-flood-admission` | Merge into `main` as PR #12 on JL's word; after that it can be deleted when DP agrees. |
| `origin/dashboard-team-view` | **Keep.** Staging branch for Team view changes; fully contained in `main` (PR #37). |
| `origin/jl/sj-review-reply-dec`, `origin/evidence-tier-clarifications` | Can be deleted. Fully contained in `main` (PRs #32, #33). |

### 2026-12-21: PR #32 and PR #33 merged; a small Team view follow-up (`dashboard-team-view`)

On 2026-12-21 JL asked for both open pull requests to be merged, in order, with merge commits. Both were open,
mergeable, had passed `validate` and had no reviews or comments.

- **PR #32** (`jl/sj-review-reply-dec`, the reply to Hazard's 2 Dec review and 14 Dec note) was merged into `main`
  as merge commit `f4978a6` on JL's word. `validate` passed on `main` after it.
- **PR #33** (`evidence-tier-clarifications`, DP's 16 Dec reply and the weakest-number rule in the catalogue) was
  merged into `main` as merge commit `1dae3dd` on JL's word. It merged without conflicts on top of PR #32, and
  `validate` passed on `main` after it.

Neither branch was deleted: JL asked that no branch be deleted and that the ones that can go be listed.

The follow-up JL asked for the same day is on `dashboard-team-view`, the staging branch for Team view changes,
fast-forwarded from `1dc30ae` to `main` at `1dae3dd` first (no force-push). It holds: the wildfire × solar
"Replacement support and fieldwork" row of the Team view worded "priced on expert judgment (T4 rule)" (the
evidence-tier review's coverage note under J1); the evidence-tier review row of the discussion index dated; and
this section. The dashboard data are not rebuilt in it; they are rebuilt from `main` after it merges, and
`deploy/damage-curves` is advanced only on JL's word.

| Branch | What to do |
|---|---|
| `origin/jl/sj-review-reply-dec` | **Can be deleted.** Fully contained in `main` (PR #32). |
| `origin/evidence-tier-clarifications` | **Can be deleted.** Fully contained in `main` (PR #33). |
| `origin/dashboard-team-view` | **Keep.** Staging branch for Team view changes; carries this follow-up until it merges. |
| `origin/deploy/damage-curves` | Keep. Deployment pointer, at `758669b` (13 commits behind `main`) until the rebuilt data are deployed. |
| `origin/claude/hail-solar-docs-r10`, `origin/dashboard`, `origin/cell/real-estate`, `origin/cell/flood-real-estate` | Fully contained in `main`; can be deleted when their creators (DP, JL) agree. |
| `origin/dependabot/…` (three branches, 21 Dec) | Dependabot's open dependency updates for the dashboard; not reviewed here. |
| `origin/codex/warehouse-flood-admission`, `origin/derivation-dashboard`, `origin/deploy/derivation-dashboard` | DP's, not merged; DP decides. |
| `origin/cell/snow-freeze-real-estate`, `origin/cell/winter-storm-solar-wind`, `origin/validation/damage-core`, `origin/review/cell-curation-audit` | JL's, not merged; JL decides. |

#### Every branch, 2026-12-21 (script output, facts only)

Printed by `branch_register.py` at `main` = `1dae3dd`, after every branch on `origin` was fetched explicitly. Git
author names are shown as initials (JL, DP). The row for `dashboard-team-view` was read before this commit, so it
shows `main`.

| Branch | Last commit | Last by · on | Age (days) | Created by · on (first commit off main) | Ahead / behind | Merged into main | Files vs main |
|---|---|---|---|---|---|---|---|
| `dashboard-team-view` (local, before this commit) | `1dae3dd` Merge pull request #33 from aamani-ai/evidence-tier-clarifications | JL · 2026-12-21 | 0 | — (fully contained in main) | 0 / 0 | yes | 0 |
| `main` | `1dae3dd` Merge pull request #33 from aamani-ai/evidence-tier-clarifications | JL · 2026-12-21 | 0 | — | — / — | — | — |
| `origin/main` | `1dae3dd` Merge pull request #33 from aamani-ai/evidence-tier-clarifications | JL · 2026-12-21 | 0 | — | — / — | — | — |
| `origin/dependabot/npm_and_yarn/dashboard/multi-d521f0f790` | `5ea65fb` Bump minimatch and typescript-eslint in /dashboard | dependabot[bot] · 2026-12-21 | 0 | dependabot[bot] · 2026-12-21 | 1 / 13 | no | 1 |
| `origin/dependabot/npm_and_yarn/dashboard/next-16.4.5` | `5651ade` Bump next from 16.4.2 to 16.4.5 in /dashboard | dependabot[bot] · 2026-12-21 | 0 | dependabot[bot] · 2026-12-21 | 1 / 13 | no | 2 |
| `origin/dependabot/npm_and_yarn/dashboard/cross-spawn-7.1.2` | `6330c25` Bump cross-spawn from 7.0.6 to 7.1.2 in /dashboard | dependabot[bot] · 2026-12-21 | 0 | dependabot[bot] · 2026-12-21 | 1 / 13 | no | 1 |
| `origin/evidence-tier-clarifications` | `7ae9d63` Catalogue: apply the weakest-number rule | JL · 2026-12-17 | 4 | — (fully contained in main) | 0 / 11 | yes | 0 |
| `origin/jl/sj-review-reply-dec` | `87f994f` Hurricane x solar: 17 Dec check of Ceferino et al. 2023; answer to que | Claude · 2026-12-17 | 4 | — (fully contained in main) | 0 / 4 | yes | 0 |
| `origin/deploy/damage-curves` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 11 | — (fully contained in main) | 0 / 13 | yes | 0 |
| `origin/dashboard-team-view` | `1dc30ae` Branch register: dashboard-team-view merged as PR #31 on JL's word | Claude · 2026-12-11 | 10 | — (fully contained in main) | 0 / 14 | yes | 0 |
| `origin/claude/hail-solar-docs-r10` | `0113471` hail_solar docs r10 (model v1.1): the default 3.2 mm curve refit as a  | DP · 2026-11-24 | 27 | — (fully contained in main) | 0 / 87 | yes | 0 |
| `origin/cell/snow-freeze-real-estate` | `c573bfe` Re-derive snow office/warehouse loss shares; fix freeze Uri attributio | JL · 2026-11-17 | 34 | JL · 2026-11-17 | 2 / 342 | no | 53 |
| `origin/cell/winter-storm-solar-wind` | `2904466` State the tight-spread sensitivity result in the winter_storm_solar RE | JL · 2026-11-17 | 34 | JL · 2026-10-12 | 4 / 397 | no | 82 |
| `origin/derivation-dashboard` | `6963d09` Derivation dashboard: task history for the first build and hosting | DP · 2026-11-13 | 38 | DP · 2026-11-12 | 5 / 96 | no | 30 |
| `origin/deploy/derivation-dashboard` | `9235c7f` Derivation dashboard: open to anyone with the link, no sign-in | DP · 2026-11-13 | 38 | DP · 2026-11-12 | 4 / 96 | no | 25 |
| `origin/codex/warehouse-flood-admission` | `e94cfb5` Reconcile Damage improvements with the completed building screening sc | DP · 2026-10-26 | 56 | DP · 2026-10-25 | 14 / 259 | no | 102 |
| `origin/dashboard` | `1fcf439` Record the redeploy that admits infrasure.ai accounts (DCD-D37) | DP · 2026-10-23 | 59 | — (fully contained in main) | 0 / 257 | yes | 0 |
| `origin/cell/real-estate` | `d8f022a` catalogue: add damage-curve catalogue for all cells | JL · 2026-10-19 | 63 | — (fully contained in main) | 0 / 342 | yes | 0 |
| `origin/cell/flood-real-estate` | `bc27524` flood_real_estate: normalise CSV line endings to LF | JL · 2026-10-12 | 70 | — (fully contained in main) | 0 / 390 | yes | 0 |
| `origin/validation/damage-core` | `4bf4103` Add Damage Core validation report | JL · 2026-09-15 | 97 | JL · 2026-09-15 | 1 / 399 | no | 1 |
| `origin/review/cell-curation-audit` | `c094682` review checkinglist for curation | JL · 2026-08-27 | 116 | JL · 2026-08-27 | 1 / 404 | no | 2 |

### 2026-12-16: reply to Hazard's 2 Dec review and 14 Dec note (`jl/sj-review-reply-dec`)

On 2026-12-16 JL asked for one pull request that answers SJ's 2 Dec review (Hazard commit `a367db21`) and SJ's
14 Dec note on hurricane × solar above x = 2. The work is on `jl/sj-review-reply-dec`, created from `main` at
`758669b`. It holds: hurricane × solar model v2.2 (demand above x = 2 counted and held at DR(2), flagged; model
v2.1/docs r2 archived unchanged); a promotion condition on the unused convective wind × solar v2.0 draft; the
flood × substation floor above 10 ft (decided, in force only with a later model v1.1), two registered sources, the price year and a corrected sentence; the
EF-scale gust basis in the convective wind × real estate proposal (CWRE-3); two correcting Damage entries in the
Team view; and the November review files under `docs/extra/discussion/curve_evidence_review_2026-11/`. No real
estate README, sources page or curve is touched. JL is asked before any push, pull request or merge. On JL's word (16 Dec 2026) the branch was pushed and **PR #32** opened against `main`; no reviewer is requested and it is not merged.

Two standing facts, recorded at JL's request:

- **`dashboard-team-view` is kept** as the staging branch for Team view changes. It is fully contained in
  `main` (PR #31) and is not to be deleted; the next Team view change starts from it after bringing it up to
  `main`.
- **`main` was deployed on 11 Dec 2026.** `origin/deploy/damage-curves` now points at `758669b`, the same
  commit as `main` (it pointed at `5707858` on 10 Dec). This pull request's Team view entries and the
  hurricane × solar v2.2 pages reach the hosted dashboard only after the dashboard data are rebuilt from `main`
  and the deploy branch is advanced.

`jl/evidence-tier-rulings` and `jl/evidence-tier-ruling-lines` (PRs #29 and #30) are no longer on `origin`.

Five files here are also changed on DP's open `codex/warehouse-flood-admission` (PR #12): `docs/cells/CATALOGUE.md`,
`docs/cells/VERSION_REGISTRY.md`, `docs/contracts/machine_readable_artifact_index.json`,
`docs/extra/guides/README.md` and `tests/test_curve_request_guides.py`. Whichever merges second resolves them;
the hurricane × solar rows and DP's real estate rows are different rows.

| Branch | What to do |
|---|---|
| `jl/sj-review-reply-dec` | Push, open the pull request and merge only on JL's word. Delete on GitHub after the merge (the agent session cannot delete remote branches). |
| `origin/dashboard-team-view` | **Keep.** Staging branch for Team view changes. |
| `origin/deploy/damage-curves` | Keep. Deployment pointer, at `main` since 11 Dec. |
| `origin/codex/warehouse-flood-admission` | DP's, PR #12 open. It changes the real estate READMEs and sources pages, which this work leaves alone. |
| `origin/claude/hail-solar-docs-r10`, `origin/dashboard`, `origin/cell/real-estate`, `origin/cell/flood-real-estate` | Fully contained in `main`; safe to delete when their creators (DP, JL) agree. |
| `origin/cell/snow-freeze-real-estate`, `origin/cell/winter-storm-solar-wind`, `origin/validation/damage-core`, `origin/review/cell-curation-audit` | JL's, not merged; JL decides. |
| `origin/derivation-dashboard`, `origin/deploy/derivation-dashboard` | DP's, not merged; DP decides. |

#### Every branch, 2026-12-16 (script output, facts only)

Printed by `branch_register.py` after every branch on `origin` was fetched explicitly (this checkout's fetch
setting only fetches `main`). Git author names are shown as initials (JL, DP). The row for
`jl/sj-review-reply-dec` was read before its final commit, so its commit and file count are the first commit's.

| Branch | Last commit | Last by · on | Age (days) | Created by · on (first commit off main) | Ahead / behind | Merged into main | Files vs main |
|---|---|---|---|---|---|---|---|
| `jl/sj-review-reply-dec` | `3ce0e2d` Hurricane x solar model v2.2: count demand above x = 2 and hold it at  | Claude · 2026-12-16 | 0 | Claude · 2026-12-16 | 1 / 0 | no | 66 |
| `main` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 6 | — | — / — | — | — |
| `origin/deploy/damage-curves` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 6 | — (fully contained in main) | 0 / 0 | yes | 0 |
| `origin/main` | `758669b` Merge pull request #31 from aamani-ai/dashboard-team-view | JL · 2026-12-10 | 6 | — | — / — | — | — |
| `origin/dashboard-team-view` | `1dc30ae` Branch register: dashboard-team-view merged as PR #31 on JL's word | Claude · 2026-12-11 | 5 | — (fully contained in main) | 0 / 1 | yes | 0 |
| `origin/claude/hail-solar-docs-r10` | `0113471` hail_solar docs r10 (model v1.1): the default 3.2 mm curve refit as a  | DP · 2026-11-24 | 22 | — (fully contained in main) | 0 / 74 | yes | 0 |
| `origin/cell/snow-freeze-real-estate` | `c573bfe` Re-derive snow office/warehouse loss shares; fix freeze Uri attributio | JL · 2026-11-17 | 29 | JL · 2026-11-17 | 2 / 329 | no | 53 |
| `origin/cell/winter-storm-solar-wind` | `2904466` State the tight-spread sensitivity result in the winter_storm_solar RE | JL · 2026-11-17 | 29 | JL · 2026-10-12 | 4 / 384 | no | 82 |
| `origin/derivation-dashboard` | `6963d09` Derivation dashboard: task history for the first build and hosting | DP · 2026-11-13 | 33 | DP · 2026-11-12 | 5 / 83 | no | 30 |
| `origin/deploy/derivation-dashboard` | `9235c7f` Derivation dashboard: open to anyone with the link, no sign-in | DP · 2026-11-13 | 33 | DP · 2026-11-12 | 4 / 83 | no | 25 |
| `origin/codex/warehouse-flood-admission` | `e94cfb5` Reconcile Damage improvements with the completed building screening sc | DP · 2026-10-26 | 51 | DP · 2026-10-25 | 14 / 246 | no | 102 |
| `origin/dashboard` | `1fcf439` Record the redeploy that admits infrasure.ai accounts (DCD-D37) | DP · 2026-10-23 | 54 | — (fully contained in main) | 0 / 244 | yes | 0 |
| `origin/cell/real-estate` | `d8f022a` catalogue: add damage-curve catalogue for all cells | JL · 2026-10-19 | 58 | — (fully contained in main) | 0 / 329 | yes | 0 |
| `origin/cell/flood-real-estate` | `bc27524` flood_real_estate: normalise CSV line endings to LF | JL · 2026-10-12 | 65 | — (fully contained in main) | 0 / 377 | yes | 0 |
| `origin/validation/damage-core` | `4bf4103` Add Damage Core validation report | JL · 2026-09-15 | 92 | JL · 2026-09-15 | 1 / 386 | no | 1 |
| `origin/review/cell-curation-audit` | `c094682` review checkinglist for curation | JL · 2026-08-27 | 111 | JL · 2026-08-27 | 1 / 391 | no | 2 |

### Recently closed

| When | Branch | What happened |
|---|---|---|
| 2026-12-21 | `codex/warehouse-flood-admission` — **PR #12**, the five real estate cells released for screening | Merged into `main` as merge commit `03a63eb`; branch kept, can be deleted when DP agrees |
| 2026-12-21 | `dashboard-team-view` — **PR #37**, the Team view wording for the wildfire × solar support row, the dated evidence-tier row in the discussion index, the register entries for PRs #32 and #33 | Merged into `main` as merge commit `26d8373` on JL's word; branch kept as the Team view staging branch |
| 2026-12-21 | `evidence-tier-clarifications` — **PR #33**, DP's 16 Dec reply in the evidence-tier review and the weakest-number rule in the catalogue | Merged into `main` as merge commit `1dae3dd` on JL's word; branch kept at JL's request, can be deleted |
| 2026-12-21 | `jl/sj-review-reply-dec` — **PR #32**, the reply to Hazard's 2 Dec review and 14 Dec note (hurricane × solar model v2.2, the Team view's 16 Dec entries) | Merged into `main` as merge commit `f4978a6` on JL's word; branch kept at JL's request, can be deleted |
| 2026-12-10 | `dashboard-team-view` — **PR #31**, Hazard's 2 Dec review in the Team view (`90b94b5`), `main` merged in (`bfb8dd1`), the flood × wind farm Hazard question and the review-log note (`ac8b656`) | Merged into `main` with a merge commit on JL's word; delete the branch on GitHub (the agent session could not) |
| 2026-12-10 | `jl/evidence-tier-ruling-lines` — **PR #30**, the five inline ruling lines in the evidence-tier review | Merged into `main` on JL's word; delete the branch on GitHub (the agent session could not) |
| 2026-12-10 | `jl/evidence-tier-rulings` — **PR #29**, JL's rulings table and response (section 8) in the evidence-tier review | Merged into `main` as merge commit `b23cf64` on JL's word; delete the branch on GitHub (the agent session could not) |
| 2026-10-23 | `deploy/damage-curves` — **PR #10**, the hosting setup (`DCD-D36`) | Merged into `main` as merge commit `54bcf28` on the owner's word ("Merge PR #10 into main with a merge commit and keep the deploy/damage-curves branch"); the branch kept as the deploy trigger, the one exception to the branch policy |
| 2026-10-22 | `dashboard` — **PR #9**, the preview build's source links stay inside the repository | Merged into `main` as merge commit `01dbf18` on the owner's word ("Merge PR #9 first"); branch deleted on `origin` and locally under the branch policy |
| 2026-10-22 | `dashboard` — **PR #8**, the damage-curve dashboard's iterations 2 and 3, accepted by the owner on the running app (`DCD-D35`) | Merged into `main` as merge commit `85aedf6`, which keeps every commit the review records name; branch deleted on `origin` and locally under the branch policy; the next dashboard iteration starts a new `dashboard` from `main` (`DCD-D25`) |
| 2026-10-21 | `claude/dashboard-iteration-2-8df11e` | **Renamed to `dashboard`** on GitHub (PR #7 follows it); the old local branch and its session worktree removed |
| 2026-10-21 | `claude/dashboard-iteration-2-da2f33` | A duplicate build of iteration 2 by a second session that had failed to start and was restarted; superseded by PR #7; deleted locally and on `origin`, worktree removed |
| 2026-10-21 | a detached scratch checkout of PR #6 under the V0 session's scratchpad | Worktree removed |
| 2026-10-20 | `claude/dashboard-v1-battery-75e6ea` — **PR #6**, the two battery cells drawn through their evaluators (stacked on PR #5) | Merged into `main` as one merge commit that carried PR #5's commits too; branch deleted on `origin`; the session's worktree and local branch removed |
| 2026-10-20 | `claude/dashboard-v0-5d463c` — **PR #5**, the dashboard's data build and the V0 battery slice (accepted by the owner on the running app, `DCD-D17`) | Merged into `main` through PR #6's branch; branch deleted on `origin`; worktree and local branch removed |
| 2026-10-20 | `claude/keen-sanderson-23b1d5` — **PR #3**, CI: validators, tests and link check | Merged into `main` (merge commit) once its workflow was green; branch deleted on `origin`; worktree and local branch removed |
| 2026-10-20 | `claude/ci-kat-diagnostic` | The CI session's temporary branch for the Ubuntu known-answer diagnostic; deleted by that session once the diagnosis was recorded |
| 2026-10-20 | `claude/modest-darwin-9c7792` — **PR #4**, reference evaluators for the two battery cells (G9) | Merged into `main` (merge commit); branch deleted on `origin`; worktree and local branch removed |
| 2026-10-20 | `claude/amazing-elgamal-e5550b` — **PR #2**, notebook coverage re-measured | Merged into `main` (merge commit); branch deleted on `origin`; worktree and local branch removed |
| 2026-10-20 | `claude/jolly-gauss-75e6ea` (local only) | The evaluator-wiring session's first worktree branch, never pushed and empty; removed with the worktree |
| 2026-10-19 | `codex/deep-damage-admission-v1` (local only, never pushed) | One commit of 2026-08-27 whose content `main` had superseded; deleted |
| 2026-10-19 | `codex/hurricane-solar-v2-1-admission` | Fully merged into `main`; deleted locally and on `origin` |
| 2026-10-19 | remote `divi` | Removed; the fork is dormant and the work account cannot push to it |

## The policy (proposed; the owner confirms)

| Rule | Why |
|---|---|
| **Names say the work.** `cell/<hazard>-<asset>` for cell curation; `review/…` and `validation/…` for review evidence; `claude/…` and `codex/…` for agent worktrees (short-lived); no personal-name branches | A name that says what the branch holds is half the register |
| **A branch lives until its PR merges or it is closed.** Merged branches are deleted within a week by their creator; turn on *Automatically delete head branches* in the GitHub repository settings. **An agent branch is deleted in the same action as its merge** (owner direction, 2026-10-20) | Merged branches are the ones that pile up |
| **Stale = not merged and no commit for 60 days.** A stale branch gets a row here with one of three outcomes: merge · archive · delete. The creator decides; after 90 days the owner decides | "Old" needs a number |
| **Archive before deleting anything unmerged:** `git tag archive/<branch>/<yyyy-mm-dd> <sha> && git push origin --tags`, then delete the branch | History stays reachable by tag; the branch list stays short |
| **Docs-only branches are merged as docs,** not kept hanging | A review or a validation report has no reason to wait for a model change |
| **No force-push to shared branches; an agent never deletes another person's branch** | Branches are other people's work |
| **This register changes in the same commit as the branch action** (merge, archive, delete), like the ledgers | A register that is refreshed "later" is a list of guesses |

## How to refresh

```bash
python3 scripts/reference_helpers/branch_register.py --fetch
```

Paste the table it prints over the one above, add the *What it is* and *What to do* columns by hand, and
record any branch action in *Recently closed*.
