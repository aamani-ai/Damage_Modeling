"""Read-only measurement of the evidence-tier system, for docs/extra/discussion/evidence_tier_review/.

Run from the repository root:
    python3 docs/extra/discussion/evidence_tier_review/evidence/2026_12_04_tier_measure.py

Reads, never writes anything but the two outputs beside this script:
  - docs/cells/catalogue/*.json                     parts with a shape tier and a cost tier (the catalogue's rows)
  - docs/contracts/machine_readable_artifact_index.json and each live curve file's parameter_tier_table
  - dashboard/data/assets/*.json                    each part's share of the asset's reference value, per hazard

Writes 2026_12_04_tier_measure.json (the numbers the sheet and figure use) and 2026_12_04_tier_measure.txt.
"""
from __future__ import annotations

import collections
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
HERE = Path(__file__).resolve().parent
TIERS = ("T1", "T2", "T3", "T4")


def tier_digits(text: str | None, head: int | None = None) -> list[int]:
    """'T3' → [3]; 'T3–T4' and 'T3–4' → [3, 4] (a span names both ends)."""
    s = (text or "")[: head] if head else (text or "")
    found: set[int] = set()
    for lo, hi in re.findall(r"T([1-4])(?:\s*[–-]\s*T?([1-4]))?", s):
        found.add(int(lo))
        if hi:
            found.add(int(hi))
    return sorted(found)


def weakest(text: str | None) -> str | None:
    # the catalogue writes "T3 · ..." or "T3–T4 · ..."; read the tier codes before the first explanation
    d = tier_digits(text, head=8)
    return f"T{max(d)}" if d else None


out: dict = {}
lines: list[str] = []

# 1 · catalogue parts (one row per part; shape tier and cost tier as the catalogue states them)
parts = []
for f in sorted(glob.glob(str(ROOT / "docs/cells/catalogue/*.json"))):
    e = json.loads(Path(f).read_text())
    if e["kind"] == "gap":
        continue
    status = "reused" if e["kind"] == "binding" else ("proposal" if "/proposed/" in (e.get("artifact") or "") else "live")
    for r in e.get("rows", []):
        parts.append({"entry": e["entry_id"], "status": status, "part": r["part"],
                      "shape": weakest(r.get("shape")), "cost": weakest(r.get("cost"))})
out["parts"] = parts
for group, keep in (("live_and_reused", ("live", "reused")), ("proposal", ("proposal",))):
    rows = [p for p in parts if p["status"] in keep]
    shape = collections.Counter(p["shape"] for p in rows)
    cost = collections.Counter(p["cost"] for p in rows)
    weaker = collections.Counter(f"T{max(int(p['shape'][1]), int(p['cost'][1]))}" for p in rows if p["shape"] and p["cost"])
    out[f"parts_{group}"] = {"n": len(rows), "shape": {t: shape.get(t, 0) for t in TIERS},
                             "cost": {t: cost.get(t, 0) for t in TIERS}, "weaker_of_two": {t: weaker.get(t, 0) for t in TIERS}}
    lines.append(f"parts {group}: n={len(rows)} shape={out[f'parts_{group}']['shape']} cost={out[f'parts_{group}']['cost']} "
                 f"weaker={out[f'parts_{group}']['weaker_of_two']}")

# 2 · parameters in the live curve files (the level the tier is actually assigned at)
index = json.loads((ROOT / "docs/contracts/machine_readable_artifact_index.json").read_text())
params = []
for a in index["artifacts"]:
    art = json.loads((ROOT / a["path"]).read_text())
    for p in art.get("parameter_tier_table", []) or []:
        tier = p.get("tier")
        code = f"T{tier_digits(tier)[0]}" if tier and tier_digits(tier) else None
        params.append({"cell": a["cell_id"], "parameter": p.get("parameter"), "role": p.get("param_role"),
                       "tier": code, "tier_label": tier, "has_source": bool(p.get("source_ids"))})
out["parameters"] = {
    "cells": len(index["artifacts"]),
    "n": len(params),
    "by_tier": {str(k): v for k, v in sorted(collections.Counter(p["tier"] for p in params).items(), key=lambda kv: str(kv[0]))},
    "untiered": sum(1 for p in params if p["tier"] is None),
    "tier_labels_seen": sorted({str(p["tier_label"]) for p in params}),
    "t4_with_source": sum(1 for p in params if p["tier"] == "T4" and p["has_source"]),
    "t4_without_source": sum(1 for p in params if p["tier"] == "T4" and not p["has_source"]),
    "by_role_and_tier": {role: dict(collections.Counter(p["tier"] or "none" for p in params if str(p["role"]) == role))
                         for role in sorted({str(p["role"]) for p in params})},
    "roles_outside_the_skill_list": sorted({str(p["role"]) for p in params} - {
        "curve_fit_shape", "boundary_or_cap", "axis_bridge", "selector_default", "conditioner_adjustment",
        "exposure_or_value", "open_seam_placeholder"}),
}
P = out["parameters"]
lines.append(f"parameters in {P['cells']} live curve files: n={P['n']} by_tier={P['by_tier']} untiered={P['untiered']}")
lines.append(f"  T4 parameters citing at least one source: {P['t4_with_source']}; citing none: {P['t4_without_source']}")
for role, c in P["by_role_and_tier"].items():
    lines.append(f"  role {role}: {c}")

# 3 · value-weighted view per asset and hazard (the team view's own shares)
value = {}
for asset in ("solar", "wind", "bess", "substation"):
    d = json.loads((ROOT / f"dashboard/data/assets/{asset}.json").read_text())
    value[asset] = {}
    for h in d["hazards"]:
        if h["slug"] in ("heat", "icing", "lightning"):
            continue
        b = collections.Counter()
        for r in d["rows"]:
            c = r["cells"].get(h["slug"]); s = r.get("share") or 0
            if not c:
                b["not_named"] += s; continue
            st = c.get("state"); t = tier_digits(c.get("tier_span"))
            if st in ("curve", "partial", "whole", "reused") and t:
                b[f"T{max(t)}"] += s
            elif st in ("no_curve", "gap", "withheld"):
                b["no_curve"] += s
            else:
                b["not_named_or_modifier"] += s
        value[asset][h["slug"]] = {k: round(v, 4) for k, v in sorted(b.items())}
        lines.append(f"value {asset:10} {h['slug']:16} " + " ".join(f"{k}={v:.0%}" for k, v in sorted(b.items())))
out["value_share_by_weaker_tier"] = value

(HERE / "2026_12_04_tier_measure.json").write_text(json.dumps(out, indent=1))
(HERE / "2026_12_04_tier_measure.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
