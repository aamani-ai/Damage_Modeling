---
author: owner-directed (Divy) · agent-drafted
created: 2026-07-06
updated: 2026-11-13
status: active
scope: Reader entrypoints for physical-damage valuation and source value ledgers; existing index stamped on 2026-11-13.
---

# Value Basis And Physical-Damage Valuation

This folder holds the shallow method surface for value-basis work: how subsystem/component dollar values are
assigned before a damage ratio is applied.

These files are method support, not raw source drops and not runtime artifacts.

## Files

| File | Role |
|---|---|
| [Solar and Wind: project value, TIV and damage](asset_values_and_damage_quick_guide.html) · [Markdown source](asset_values_and_damage_quick_guide.md) | Start here: illustrated three-page draft covering valuation terms, insurance, source choices, Solar/Wind tables and a verified replacement-support calculation. The HTML and PDF export are generated from the Markdown source; PDF renders live under `outputs/pdf/`. |
| [`supporting_evaluation_guide.md`](supporting_evaluation_guide.md) | Explains financial valuation vs physical-damage valuation, basis selection, allocation, and at-risk fraction. |
| [`solar_wind_value_breakdown.xlsx`](solar_wind_value_breakdown.xlsx) | Sourced solar/wind value-breakdown workbook mapping public cost benchmarks into subsystem/component buckets. |

## Relationship To The v2.5 Source Drop

The raw v2.5 ZIP also contains `99_source_context/solar_wind_value_breakdown.xlsx`. That original copy is
preserved in `docs/source_drops/raw_zips/`.

This folder is the reader-facing method location for the value-basis workbook and its guide.

Do not treat the workbook as the runtime artifact store. Runtime JSON/package publishing remains deferred
until the cloud bucket layout, version pinning, artifact publishing, Hazard loading path, and repo
responsibility for code vs data are decided.
