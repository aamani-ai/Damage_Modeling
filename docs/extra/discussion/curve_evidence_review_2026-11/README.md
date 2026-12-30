<!--
author: owner-directed (JL) · agent-drafted
created: 2026-12-16
updated: 2026-12-31
status: active
scope: The evidence-completeness review of the damage curve cells run in November 2026 (the files behind the 30 Nov regrading in the Team view), added to the repository at Hazard's request so the evidence can be read. Records what was found; changes no curve.
-->

# Curve evidence review, November 2026

**The question.** For each hazard × asset cell: is there evidence the curve does not use, numbers that exist
only in a chart, pages that were archived or replaced, or labels that say more than the evidence does?

**Why these files are here.** The Team view's 30 Nov 2026 entries cite `curve_reviews/*.md`. Those files were
on JL's computer only. SJ's 2 Dec 2026 review said the evidence behind the regrading could not be read and
asked for the files. This folder is that set, tidied.

**Verdict.** The review regraded cells and listed work; it decided no curve change. Each cell's grade and
reason are in [SUMMARY.md](SUMMARY.md). Nothing in this folder is a released curve, a source register or a
decision log: those stay in each cell's own folder under [`docs/cells/`](../../../cells/README.md).

## What is in the folder

| Path | What it is |
|---|---|
| [SUMMARY.md](SUMMARY.md) | One row per cell: grade, main finding, next step |
| [PART_MATRIX.md](PART_MATRIX.md) | Every part of every cell, with its grade |
| `<hazard>_x_<asset>_review.md` | The review report for one cell (19 cells) |
| `<hazard>_x_<asset>_review.csv` or `.xlsx` | That cell's data table: sources, values read, fits, label mismatches |
| `CWRE-12_*` | Three files on the office curve's slow section from 150 to 175 mph (CWRE-12 in SJ's review): the check, its data table, and a reading of Hazus Table 8-35 |
| [CWRE-10_design_gust_evidence_findings.md](CWRE-10_design_gust_evidence_findings.md) | Added 31 Dec 2026: what is known about house, warehouse and office loss near the design wind, 90 to 120 mph (CWRE-10 in SJ's review). Evidence only; no curve changes |
| [CWRE-11_foundation_shift_evidence_findings.md](CWRE-11_foundation_shift_evidence_findings.md) | Added 31 Dec 2026: whether a house that shifts off its foundation is repaired or a total loss (CWRE-11 in SJ's review). Evidence only; no curve changes |
| [ceferino_2023_check.md](ceferino_2023_check.md) | Added 17 Dec 2026: Ceferino, Lin & Xi (2023) read against the hurricane × solar curve. The field study behind reopen trigger 1 of the rule above x = 2. A check only; no curve parameter rests on it |
| [red_flags/](red_flags/) | Three checks opened because something looked wrong: two readings of the hurricane × wind farm curve's wind axis, and a trace of where each value share comes from (`VALUE_SHARE_TRACE`) |
| [parts_without_curves/](parts_without_curves/) | Parts that have no curve: which had never been researched (`no_research_trails_2026-12-01`), and the searches run for them on 1–2 Dec |

The searches in `parts_without_curves/to_do_parts_search_*` are **provisional: failure mechanisms and ratings,
not damage evidence**. They say how a part can fail and what it is rated for. They give no repair cost against
hazard intensity, so no curve rests on them.

### The 19 cells

| Asset | Hail | Flood | Hurricane wind | Convective wind | Wildfire |
|---|---|---|---|---|---|
| Solar farm | reviewed 24 Nov (see notes) | [report](flood_x_solar_review.md) | [report](tropical_cyclone_wind_x_solar_review.md) | [report](convective_wind_x_solar_review.md) | [report](wildfire_x_solar_review.md) |
| Wind farm | — | [report](flood_x_wind_review.md) | [report](tropical_cyclone_wind_x_wind_review.md) | [report](wind_tornado_x_wind_review.md) | [report](wildfire_x_wind_review.md) |
| Real estate | [report](hail_x_real_estate_review.md) | [report](flood_x_real_estate_review.md) | [report](tropical_cyclone_wind_x_real_estate_review.md) | [report](convective_wind_x_real_estate_review.md) | [report](wildfire_x_real_estate_review.md) |
| Substation | — | [report](flood_x_substation_review.md) | — | — | — |
| Battery storage | [report](hail_x_bess_review.md) | [report](flood_x_bess_review.md) | [report](tropical_cyclone_wind_x_bess_review.md) | [report](convective_wind_x_bess_review.md) | [report](wildfire_x_BESS_review.md) |

## Notes for the reader

- **Hail × solar is not here.** It was reviewed on 24 Nov 2026, before this report format existed. Its
  findings are in its plain-language explainer pages, which are kept outside this repository; in the
  repository, the nearest page is the cell's
  [sources-to-curves page](../../../cells/hail_solar/SOURCES_TO_CURVES.md).
- **The storm-report list SJ asked for** (the reports behind "96 mph cut-off contradicted by storm reports")
  is in [convective_wind_x_real_estate_review.md](convective_wind_x_real_estate_review.md) and its
  [data table](convective_wind_x_real_estate_review.csv).
- **CWRE-12 outcome** (the office curve's plateau near 50% from 150 to 175 mph, raised in SJ's 2 Dec review):
  degree of damage 6 should rise to about 60% (range 55–62%; Hazus Tables 8-35 and 8-36 put walls, windows and
  doors at 12.6–14.8% of building value). Degree 5 at 50% is likely high (about 30–48%) and is held for now.
  Both are to be revised together in a new version, after DP's real estate merge. The call is a Tier-4 judgment
  informed by Tier-3 cost shares. **No curve changes in this pull request.** The checks behind it are
  [CWRE-12_office_plateau_check.md](CWRE-12_office_plateau_check.md) with its
  [data table](CWRE-12_office_plateau_data.csv), and
  [CWRE-12_table_8-35_check.md](CWRE-12_table_8-35_check.md). The first also shows that the office curve is
  slow from 150 to 175 mph but not flat: the tornado curve rises from 46.1% to 61.3%.
- **CWRE-10 and CWRE-11 outcome.** Neither search found a number that settles the curve. For CWRE-10 no source gives a
  measured loss for a code-built building at a measured gust of 90 to 120 mph. For CWRE-11 no source says what a
  wind-shifted house costs to repair, so its 50% stays a judgment. FEMA P-908 chapter 4 is the main source still
  unread: the archive copy would not open.
- **Entergy and Williams (flood × substation and flood × wind farm).** These reports cite "Entergy Texas 2009";
  the same appendix is in Entergy's Dec 2007 hardening study, now registered with exact pages as `SUB-S101` in
  the [flood × substation source register](../../../cells/flood_substation/current/sources.csv), with Williams
  et al. 2025 as `SUB-S102`. Read against those: Entergy 2007 (storm surge) is 2–3 times the curve at 4–8 ft,
  and Williams 2025 is 3.5–5 times at 3 m. The Team view's 30 Nov wording ("below its 5th percentile",
  "3–4x higher") is corrected by Team view entries of 16 Dec 2026.
- **Screenshots are not included.** The reports name image files under `evidence/charts_archives_2026-11-30/`.
  Those are page images of published charts and tables and stay outside the repository. The values read from
  them are in the data tables.

## What was left out, and what was tidied

Left out: the prompts that ran the review, helper scripts, per-cell status files, the progress log, Team view
drafts and their event files, backups made before 1 Dec, earlier versions of the part searches, and the
screenshots.

Tidied before adding:

- people are named by initials only;
- paths on a personal computer were replaced by links inside this repository (in the convective wind, hail,
  hurricane and wildfire × real estate reports);
- nine long quotations were cut to their opening words;
- the link to the Jaimes et al. paper on wind-watch.org is kept and labelled as an unofficial copy, beside the
  official DOI;
- links to files that were left out became plain text.

Nothing else was changed: grades, numbers and findings are as they stood on 30 Nov to 2 Dec 2026. Later
decisions, such as hurricane × solar model v2.2 (16 Dec 2026), are not reflected in these reports. The
exceptions were written later: `ceferino_2023_check.md` (17 Dec 2026) and the CWRE-10 and CWRE-11 findings (searched
on 17 Dec, completed on 31 Dec 2026).

## Exit condition

This node is a record. It is superseded when each cell's findings have been carried into that cell's own
decision log or source register, or closed there with a reason.
