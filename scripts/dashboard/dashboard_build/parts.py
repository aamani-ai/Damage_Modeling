"""The asset view for every asset (iteration 2, brief §3.4): the parts of the plant × the hazards, from each cell's own
failure units, catalogue rows, value linkage and crosswalk — and the finding that the cells of one asset split the
plant differently, shown side by side instead of smoothed over.

Rows are the canonical parts of the plant, declared here per asset; every cell's own part names are kept beside them
(`parts_by_cell`), and a unit that spans several rows is listed under each with the words "spans rows". Dollars appear
only where a pinned file states them (the battery value binding; Hazard's substation reference budget pinned by the
substation flood binding); shares only where the artifact states them. Twin leads appear only where a twin crosswalk
exists (batteries, substations); the other assets say so.
"""
from __future__ import annotations

import csv
import io
import re
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any

from .common import ROOT, SENTENCES, SHOW_FIELD_REPORTS, fmt_pct, fmt_usd_compact, humanise, load_json, read_csv, rel, sha256
from .plain import TIER_SHORT, _join, label_case, singular, tier_words
from .plain_reasons import plain as plain_reason, source_doc

try:
    import openpyxl  # type: ignore
except ImportError:  # pragma: no cover
    openpyxl = None

NO_TWIN = "No twin mapping yet — the Digital Twin's nodes have not been crosswalked to this asset's parts."
SUBSTATION_BUDGET_REL = "docs/plans/_cross_cutting/substation_conus/reference_budget.csv"
SUBSTATION_CROSSWALK_REL = "docs/plans/_cross_cutting/substation_conus/twin_crosswalk.csv"

# (row key, label, the subsystem / failure-unit words each cell uses for it)
ROWS: dict[str, list[tuple[str, str, list[str]]]] = {
    "solar": [
        ("pv_modules", "PV modules", ["PV_ARRAY", "PV array", "PV_ARRAY_MODULES_SOURCE_COHORT"]),
        ("mounting", "Mounting: trackers and racking", ["MOUNTING", "mounting"]),
        ("foundations", "Foundations", ["FOUNDATION", "foundation"]),
        ("inverters", "Inverters and combiners", ["INVERTER_SYSTEM"]),
        ("collection", "Collection cable", ["ELECTRICAL_COLLECTION"]),
        ("substation", "Transformers, switchgear and the GSU substation", ["SUBSTATION", "GSU and substation"]),
        ("scada", "SCADA and communications", ["SCADA", "SCADA and communications"]),
        ("grounding", "Grounding and lightning protection", ["GROUNDING_LIGHTNING"]),
        ("civil", "Civil works: roads, fencing, buildings", ["CIVIL_INFRA", "civil infrastructure"]),
        ("support", "Replacement support and fieldwork", ["replacement support", "SUPPORT"]),
    ],
    "wind": [
        ("rotor", "Rotor and blades", ["ROTOR_ASSEMBLY"]),
        ("tower", "Tower", ["TOWER", "REPEATED_TURBINE_SOURCE_NATIVE"]),
        ("nacelle", "Nacelle: gearbox, generator, yaw", ["NACELLE"]),
        ("foundation", "Turbine foundation", ["FOUNDATION"]),
        ("turbine_electrical", "Turbine-base and pad electrical", ["POWER_ELECTRONICS", "REPEATED_TURBINE_ELECTRICAL", "REPEATED_TURBINE_PAD_ELECTRICAL"]),
        ("collection", "Collection network", ["PLANT_COLLECTION"]),
        ("gsu", "GSU substation", ["FACILITY_GSU_SUBSTATION", "FACILITY_GSU_SUBSTATION_SOURCE_NATIVE", "SUBSTATION"]),
        ("control", "Control building, SCADA, met and O&M", ["CONTROL"]),
        ("civil", "Civil: roads, pads, buildings, fences", ["PLANT_CIVIL"]),
        ("support", "Fieldwork and transport support", ["SUPPORT"]),
    ],
    "real_estate": [
        ("house", "House (single-family, slab)", ["House"]),
        ("warehouse", "Warehouse", ["Warehouse"]),
        ("office", "Office (three storeys)", ["Office"]),
        ("retail", "Retail", ["Retail"]),
        ("contents", "Contents and inventory", ["CONTENTS"]),
    ],
}
# The solar and wind profiles' value budget: the repository's sourced value ledger (NREL benchmarks), read from its
# Solar_Map / Wind_Map sheets and grouped by the subsystem each line is filed under (installation labour stays with the
# hardware it installs, as in the battery and substation budgets). Each ledger subsystem names the rows it belongs to;
# a line filed under two rows (wind's "ELECTRICAL_COLLECTION + SUBSTATION") is counted once, on the first of them.
LEDGER_REL = "docs/method/value_basis/solar_wind_value_breakdown.xlsx"
LEDGER_ROWS: dict[str, dict[str, list[str]]] = {
    "solar": {"PV_ARRAY": ["pv_modules"], "MOUNTING": ["mounting"], "FOUNDATION": ["foundations"], "INVERTER_SYSTEM": ["inverters"],
              "ELECTRICAL_COLLECTION": ["collection"], "SUBSTATION": ["substation"], "GROUNDING_LIGHTNING": ["grounding"], "SCADA": ["scada"],
              "CIVIL_INFRA": ["civil"], "REPLACEMENT_FIELDWORK": ["support"], "SUNK_SOFT_NONPHYSICAL": []},
    "wind": {"ROTOR_ASSEMBLY": ["rotor"], "PITCH_SYSTEM": ["rotor"], "NACELLE": ["nacelle"], "POWER_ELECTRONICS": ["turbine_electrical"], "TOWER": ["tower"],
             "FOUNDATION": ["foundation"], "CIVIL_INFRA": ["civil"], "ELECTRICAL_COLLECTION + SUBSTATION": ["collection", "gsu"],
             "REPLACEMENT_FIELDWORK": ["support"], "REPLACEMENT_LOGISTICS": ["support"], "SUNK_SOFT_NONPHYSICAL": []},
}
LEDGER_SHEET = {"solar": ("Solar_Map", "Solar asset DC capacity", "MWdc"), "wind": ("Wind_Map", "Wind asset nameplate capacity", "MW")}
# the plant the ledger's $/kW is multiplied by: Hazard's settled reference (06_settled_reference_design.md, settled
# 2026-09-30), not the ledger's own editable default size, so the dashboard and Hazard name the same plant
SETTLED_REL = "docs/plans/_cross_cutting/canonical_asset_profile/06_settled_reference_design.md"
SETTLED_PLANT = {"solar": (120.0, "MWdc", "100 MWac / 120 MWdc single-axis tracker"), "wind": (100.0, "MW", "100 MW, twenty 5 MW turbines")}


def ledger_budget(aslug: str) -> dict[str, Any] | None:
    """The asset's value budget from the ledger: physical value per row, the groups of rows that share one line, the source."""
    if aslug not in LEDGER_ROWS or openpyxl is None:
        return None
    path = ROOT / LEDGER_REL
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sheet, cap_label, cap_unit = LEDGER_SHEET[aslug]
    capacity = next(r[1] for r in wb["Inputs"].iter_rows(values_only=True) if r and r[0] == cap_label)
    rows_ = list(wb[sheet].iter_rows(values_only=True))
    hdr = list(rows_[0])
    by_group: dict[tuple[str, ...], float] = {}
    installed = 0.0
    for r in rows_[1:]:
        d = dict(zip(hdr, r))
        if not d.get("subsystem"):
            continue
        installed += float(d.get("installed_usd_per_kw") or 0)
        if d["subsystem"] not in LEDGER_ROWS[aslug]:
            raise ValueError(f"{LEDGER_REL} {sheet}: subsystem {d['subsystem']!r} has no dashboard row; add it to LEDGER_ROWS")
        keys = tuple(LEDGER_ROWS[aslug][d["subsystem"]])
        if keys and d.get("physical_usd_per_kw"):
            by_group[keys] = by_group.get(keys, 0.0) + float(d["physical_usd_per_kw"])
    total = sum(by_group.values())
    plant_mw, plant_unit, plant_words = SETTLED_PLANT[aslug]
    return {"groups": [{"rows": list(k), "usd_per_kw": v, "share": v / total} for k, v in by_group.items()], "total_usd_per_kw": total,
            "capacity": plant_mw, "capacity_unit": plant_unit, "total_usd": total * plant_mw * 1000, "path": LEDGER_REL, "sha256": sha256(path),
            # the whole installed cost the physical value is part of (fees, design, permits, grid upgrade are never lost)
            "installed_usd_per_kw": installed, "installed_total_usd": installed * plant_mw * 1000,
            "ledger_default": f"{capacity:g} {cap_unit}",
            "label": f"{plant_words} (Hazard's settled reference) · {fmt_usd_compact(total * plant_mw * 1000)} physical replacement value",
            "note": f"the value ledger's ${total:,.0f}/kW × Hazard's settled plant of {plant_mw:g} {plant_unit}, not the ledger's own default size ({capacity:g} {cap_unit})"}


# how much of the asset's value each hazard's curves price, from the profile's budget and each subsystem's state
PRICED_STATES = {"curve", "whole"}


def value_split(subs: list[dict[str, Any]], groups: list[list[str]] | None, stated_partial: dict[str, float] | None = None) -> dict[str, Any] | None:
    """{priced, partly, no_damage, not_priced} as shares of the budget, for one hazard's subsystem rows; None without a budget.
    A row filed with others under one budget line is judged with them; a partly covered row whose cell states the covered
    dollars (stated_partial: row key -> share of the same budget) is split by them."""
    by_key = {s["key"]: s for s in subs}
    if not by_key or all(s.get("share") is None for s in subs):
        return None
    any_priced = any(s.get("cell_state") in ("curve", "whole", "partial") for s in subs)
    def kind(s: dict[str, Any]) -> str:
        # the Damage team's latest decision on a part with no curve wins over the cell's own call (team.damage_calls)
        if not s.get("curve_ids") and s.get("team_call") == "withheld":
            return "not_priced"
        if (s.get("gap") or {}).get("no_direct_damage") or (not s.get("curve_ids") and s.get("team_call") == "no_direct_damage"):
            return "no_damage"
        st = s.get("cell_state")
        # a curve exists, but Hazard's pin leaves every one of this row's units out of its loss (hazard_use.for_cell)
        left_out = {u for c in s.get("construction") or [] for u in (((c.get("production_use") or {}).get("hazard") or {}).get("excluded") or {})}
        if st in PRICED_STATES and left_out and s.get("failure_unit_ids") and set(s["failure_unit_ids"]) <= left_out:
            return "not_run"
        # no Hazard layer uses the cell (or binding) at all
        if (st in PRICED_STATES or st == "partial") and any((((c.get("production_use") or {}).get("hazard") or {}).get("unused")) for c in s.get("construction") or []):
            return "not_run"
        if s.get("cost_follows"):
            return "priced" if any_priced else "not_priced"
        return "priced" if st in PRICED_STATES else "partly" if st == "partial" else "not_priced"
    out = {"priced": 0.0, "partly": 0.0, "no_damage": 0.0, "not_priced": 0.0, "not_run": 0.0}
    # where each row's money ends up, so a row's colour matches the bar: priced / partly / no_damage / not_priced,
    # or no_value for a row the budget gives no line of its own
    rows: dict[str, str] = {}
    seen: set[str] = set()
    for key, s in by_key.items():
        if key in seen or s.get("share") is None:
            continue
        group = next((g for g in (groups or []) if key in g), [key])
        seen.update(group)
        kinds = {kind(by_key[k]) for k in group if k in by_key}
        # a line Hazard prices none of (one row's curve it does not use, the others with no curve) is not "partly priced"
        k = kinds.pop() if len(kinds) == 1 else "not_run" if "not_run" in kinds and kinds <= {"not_run", "not_priced"} else "partly"
        for k_ in group:
            rows[k_] = k
        share = float(s["share"])
        if k == "partly" and stated_partial and key in stated_partial:
            out["priced"] += stated_partial[key]
            out["not_priced"] += max(0.0, share - stated_partial[key])
        else:
            out[k] += share
    for key in by_key:
        rows.setdefault(key, "no_value")
    out["rows"] = rows
    return out


def labour_note(aslug: str, subs: list[dict[str, Any]], hz: list[dict[str, Any]], cells: dict[str, dict[str, Any]], budget: dict[str, Any] | None) -> str | None:
    """How each hazard's cell treats replacement labour (the 'support' row): they differ, and it changes what is priced."""
    if not budget:
        return None
    share = next((g["share"] for g in budget["groups"] if g["rows"] == ["support"]), None)
    parts_ = []
    for h in hz:
        s = next((x for x in subs if x["key"] == "support" and x["hazard"]["slug"] == h["slug"]), None)
        if not s or not s.get("entry_id") or s.get("cell_state") in (None, "gap", "unassessed_gap"):
            continue
        assumed = [a for a in cells[s["entry_id"]]["plain"]["blocks"]["assumed"] if "fieldwork" in a.lower() or "labour" in a.lower() or "labor" in a.lower()]
        if assumed:
            parts_.append(f"{h['label']}: no separate item; the cell's assumption: “{assumed[0]}”.")
        elif s.get("cost_follows"):
            parts_.append(f"{h['label']}: a separate item with no curve of its own; its cost follows the other parts' damage and is added once.")
        elif s["cell_state"] == "withheld":
            parts_.append(f"{h['label']}: withheld. The cell says labour should be added once, after the other parts' damage is known, but it does not add it yet, so replacement labour is not priced.")
        elif s["cell_state"] == "not_named":
            parts_.append(f"{h['label']}: not mentioned by the cell, so replacement labour is not priced.")
        elif (s.get("gap") or {}).get("reason"):
            parts_.append(f"{h['label']}: {s['gap']['reason']}")
    if not parts_:
        return None
    return ("Replacement labour (installation, inspection, logistics" + (f"; {fmt_pct(share)} of the plant in the value ledger" if share else "") +
            ") is treated differently by each hazard's cell, because Damage has no shared rule for it yet: each cell decided when it was written. " + " ".join(parts_))


# a unit whose component names several rows: it is listed under each of them
SPANS: dict[str, list[str]] = {
    # hurricane × solar: its value crosswalk files grounding and lightning protection under this unit too
    # (Value_Crosswalk row 9, SOLAR_VALUE_009_GROUNDING → PV_POWER_CONVERSION_AND_COLLECTION; JL, 1 Dec)
    "power conversion and collection": ["inverters", "collection", "grounding"],
    "REPEATED_TURBINE": ["rotor", "tower", "nacelle"],
    "WT_TURBINE_FIRE_ASSEMBLY": ["rotor", "tower", "nacelle"],
    "WT_TURBINE_EQUIPMENT_ASSEMBLY": ["rotor", "tower", "nacelle"],
}
# wildfire × wind files every withheld unit under one subsystem word; the failure-unit id says where it belongs
BY_UNIT_TOKEN: list[tuple[str, str]] = [
    ("COLLECTION", "collection"), ("GSU", "gsu"), ("CONTROL", "control"), ("FOUNDATION", "foundation"), ("CIVIL", "civil"),
    ("SUPPORT", "support"), ("PAD", "turbine_electrical"), ("TURBINE_BASE", "turbine_electrical"), ("SCADA", "scada"),
]
RE_BUILDING = {"RE_RES_SFD_1S_SLAB": "house", "RE_IND_WAREHOUSE": "warehouse", "RE_COM_OFFICE_3S_SLAB": "office", "RE_COM_RETAIL": "retail"}
SUBSTATION_SYSTEMS = [
    ("substation_hv_yard", "345 kV yard: breakers, disconnects, bus, instrument transformers, deadends"),
    ("substation_lv_yard", "138 kV yard: breakers, disconnects, bus, instrument transformers, deadends"),
    ("substation_transformation", "Autotransformers, oil containment and firewall"),
    ("substation_controls_auxiliaries", "Relays, control house, station battery, SCADA, station service, control cable"),
    ("substation_civil_support", "Site work, access road, drainage and lightning shielding"),
]


# ─── each cell's own split ────────────────────────────────────────────────────────────────────────────────────

def _rows_for(aslug: str, fu: dict[str, Any], catalogue_part: str | None) -> list[str]:
    subsystem = str(fu.get("subsystem") or "")
    fid = str(fu.get("id") or "")
    if aslug == "real_estate":
        if subsystem == "BUILDING" and str(fu.get("component") or "") == "CONTENTS":
            return ["contents"]
        return []  # buildings come from the catalogue rows, not the failure units
    if subsystem in SPANS:
        return SPANS[subsystem]
    if fid in SPANS:
        return SPANS[fid]
    for key, label, words in ROWS.get(aslug, []):
        if subsystem in words:
            return [key]
    if subsystem in ("WITHHELD_OR_SUPPORT", "PLANT_ELECTRICAL", "SUPPORT", "BESS_MV_AND_SHARED_ELECTRICAL", "BESS_CIVIL", "BESS_FIELDWORK") or not subsystem:
        for token, key in BY_UNIT_TOKEN:
            if token in fid:
                return [key]
    return []


def _flood_solar_shares(folder: Path | None) -> dict[str, float]:
    """The Flood × Solar workbook's Value_Link sheet is the only place the cell states its parts' value shares."""
    if openpyxl is None or folder is None:
        return {}
    books = sorted(folder.glob("*.xlsx"))
    if not books:
        return {}
    wb = openpyxl.load_workbook(books[-1], read_only=True, data_only=True)
    if "Value_Link" not in wb.sheetnames:
        return {}
    out: dict[str, float] = {}
    header: list[str] | None = None
    for r in wb["Value_Link"].iter_rows(values_only=True):
        cells = ["" if v is None else str(v).strip() for v in r]
        if header is None:
            if "value_id" in cells and "physical_share" in cells:
                header = cells
            continue
        row = dict(zip(header, cells))
        try:
            out[row["value_id"]] = float(row["physical_share"])
        except (KeyError, ValueError):
            continue
    return out


def unit_words(fu: dict[str, Any]) -> str:
    """'FW_ELEVATED_TURBINE_EQUIPMENT' → 'elevated turbine equipment'; a CONTENTS component → 'contents and inventory'."""
    if str(fu.get("component") or "") == "CONTENTS":
        return "contents and inventory"
    fid = str(fu.get("id") or "")
    fid = re.sub(r"^[A-Z]{2,5}\d?_(?=[A-Z])", "", fid) if not fid.startswith(("SUPPORT_", "BESS_")) else fid.replace("BESS_", "")
    return humanise(fid).lower()


def cell_parts(e: Any, cell: dict[str, Any], aslug: str, bess_values: dict[str, float] | None, fb_binding: dict[str, Any] | None) -> dict[str, Any]:
    """Every failure unit and catalogue row of one cell, each mapped to the asset's canonical rows, with its share where stated."""
    a = e.artifact or {}
    vl = a.get("value_linkage") or {}
    parts: list[dict[str, Any]] = []
    basis = None
    shares: dict[str, float] = {}
    share_basis = None
    if e.id == "hail_solar":
        prof = (vl.get("value_profiles") or [{}])[0]
        shares = {prof.get("failure_unit_id", ""): float(prof.get("failure_unit_share_physical_base", 0) or 0)}
        share_basis = "share of the physical replaceable base (direct module hardware profile)"
    elif e.id == "tropical_cyclone_wind_solar":
        prof = vl.get("screening_reference_profile") or {}
        denom = float(prof.get("physical_replacement_value_usd_per_kwdc") or 0) or None
        if denom:
            shares = {k: float(v) / denom for k, v in (prof.get("unit_values") or {}).items()}
            share_basis = "share of the physical replacement value, 2024 USD per kWdc (named reference profile)"
    elif e.id == "flood_solar":
        shares = _flood_solar_shares(e.folder)
        share_basis = "share of the physical replaceable base (workbook Value_Link sheet)"
    elif e.id == "tropical_cyclone_wind_wind":
        shares = {"WT_JAIMES_TURBINE_TOWER_EXPOSURE_UNIT": 0.16}
        share_basis = "share of project TIV (owner-approved tower proxy basis)"
    elif e.id in ("flood_bess", "tropical_cyclone_wind_bess", "wildfire_bess") and bess_values:
        total = sum(bess_values.values())
        share_basis = "share of the reference plant ($109.8M, reference budget r1)"
    fus = a.get("failure_units") or []
    if aslug == "real_estate":
        fus = [f for f in fus if str(f.get("component") or "") == "CONTENTS"]
    if e.kind == "binding" and aslug == "substation":
        # a binding names no failure units of its own: its catalogue rows are its parts, mapped through the ledger where one exists
        ledger = (a.get("value") or {}).get("ledger") or []
        modeled_rows = {l.get("row_id") for l in ledger if str(l.get("role", "")).startswith("modeled")}
        for r in e.data.get("rows") or []:
            covered = [k for k, _ in SUBSTATION_SYSTEMS]
            if modeled_rows:
                budget_rows = read_csv(ROOT / "dashboard" / "data" / "substation_reference_budget.csv") if (ROOT / "dashboard" / "data" / "substation_reference_budget.csv").exists() else []
                sys_of = {b["row_id"]: b["system"] for b in budget_rows}
                covered = sorted({sys_of[i] for i in modeled_rows if i in sys_of}, key=lambda k: [x for x, _ in SUBSTATION_SYSTEMS].index(k))
            parts.append({"failure_unit_id": a.get("failure_unit_id"), "subsystem": "FACILITY_GSU_SUBSTATION_SOURCE_NATIVE", "component": r["part"], "treatment": "reused",
                          "part": r["part"], "state": "curve", "rows": covered, "spans": False, "share": None, "share_basis": None, "dollars": None,
                          "shape": r.get("shape"), "cost": r.get("cost"), "curves": r.get("curves") or [], "drawn": True, "withheld_reasons": [], "whole_station": not modeled_rows,
                          "modeled_row_ids": sorted(modeled_rows)})
            if modeled_rows:
                rest = [k for k, _ in SUBSTATION_SYSTEMS if k not in covered]
                parts.append({"failure_unit_id": None, "subsystem": "FACILITY_GSU_SUBSTATION", "component": "rest of the fenced station", "treatment": "withheld",
                              "part": "rest of the fenced station", "state": "withheld", "rows": rest, "spans": False, "share": None, "share_basis": None, "dollars": None,
                              "shape": None, "cost": None, "curves": [], "drawn": False, "withheld_reasons": ["withheld by the binding"]})
    for fu in fus:
        sh = shares.get(fu.get("id")) if shares else None
        if sh is None and fu.get("default_value_share_physical_base") is not None:
            sh = float(fu["default_value_share_physical_base"])
            share_basis = share_basis or "share of the physical replaceable base (artifact default)"
        if sh is None and fu.get("direct_hardware_value_share_physical_base") is not None:
            sh = float(fu["direct_hardware_value_share_physical_base"])
        treatment = str(fu.get("treatment") or "")
        state = "withheld" if treatment.startswith("withheld") else ("exposure_modifier" if "exposure_modifier" in treatment else "curve")
        rows = _rows_for(aslug, fu, None)
        if aslug == "bess":
            rows = [fu.get("subsystem")] if fu.get("subsystem") in ("battery_enclosures", "pcs") else [{"BESS_MV_AND_SHARED_ELECTRICAL": "electrical_balance", "BESS_CIVIL": "civil_works", "BESS_FIELDWORK": "fieldwork"}.get(str(fu.get("id")), "")]
            rows = [r for r in rows if r]
            if bess_values and state == "curve":
                vb = fb_binding or {}
                if e.id == "flood_bess":
                    u = (vb.get("units") or {}).get(fu.get("subsystem")) or {}
                    dollars = float(u.get("count", 0)) * float(u.get("same_unit_value_usd", 0)) if u else None
                else:
                    other = load_json(ROOT / vl["value_binding_path"]) if vl.get("value_binding_path") else {}
                    u = (other.get("units") or {}).get(fu.get("id")) or {}
                    dollars = float(u.get("count", 0)) * float(u.get("value_usd_each", 0)) if u else None
                if dollars is not None:
                    fu = {**fu, "_dollars": dollars}
                    sh = dollars / total if total else None
        catalogue_row = next((r for r in e.data.get("rows") or [] if any(c in (r.get("curves") or []) for c in [c["curve_id"] for c in cell.get("_curves", []) if c.get("failure_unit_id") == fu.get("id")])), None)
        if aslug == "substation" and e.kind == "cell":
            rows = [k for k, _ in SUBSTATION_SYSTEMS]  # the Hazus assembly is the whole fenced station
        parts.append({"failure_unit_id": fu.get("id"), "subsystem": fu.get("subsystem"), "component": fu.get("component"), "treatment": treatment,
                      "part": (catalogue_row or {}).get("part") or unit_words(fu), "state": state, "rows": rows,
                      "spans": len(rows) > 1, "share": sh, "share_basis": share_basis if sh is not None else None, "dollars": fu.get("_dollars"),
                      "shape": (catalogue_row or {}).get("shape"), "cost": (catalogue_row or {}).get("cost"),
                      "curves": [c["curve_id"] for c in cell.get("_curves", []) if c.get("failure_unit_id") == fu.get("id")],
                      "drawn": any(c.get("drawn") for c in cell.get("_curves", []) if c.get("failure_unit_id") == fu.get("id")),
                      "withheld_reasons": fu.get("withheld_reason_codes") or []})
    if aslug == "real_estate":
        # the buildings are the catalogue rows; hail splits each into roof and walls with a share of the building's value
        for r in e.data.get("rows") or []:
            name = r["part"]
            key = next((k for k, lab, words in ROWS["real_estate"] if name.startswith(words[0])), None)
            fu_id = None
            share = None
            for fu in a.get("failure_units") or []:
                shares_rcn = fu.get("share_of_structure_rcn") or {}
                bid = next((b for b, k2 in RE_BUILDING.items() if k2 == key), None)
                comp = str(fu.get("component") or "")
                if bid in shares_rcn and ((comp == "ROOF_COVER" and "roof" in name.lower()) or (comp == "WALLS_AND_WINDOWS" and ("wall" in name.lower() or "window" in name.lower()))):
                    fu_id, share = fu.get("id"), float(shares_rcn[bid])
            sub = name[len(ROWS["real_estate"][[k for k, _, _ in ROWS["real_estate"]].index(key)][2][0]):].strip() if key else ""
            sub = re.sub(r"\s*\([^)]*\)", "", sub).strip()
            parts.append({"failure_unit_id": fu_id, "subsystem": "BUILDING", "component": sub or "whole building", "treatment": "primary_nonzero", "part": name,
                          "state": "curve", "rows": [key] if key else [], "spans": False, "share": share,
                          "share_basis": "share of the building's structure replacement cost new" if share is not None else None, "dollars": None,
                          "shape": r.get("shape"), "cost": r.get("cost"), "curves": r.get("curves") or [], "drawn": True, "withheld_reasons": [], "whole_building": not sub})
    return {"entry_id": e.id, "hazard": cell["hazard"], "status": e.status, "title": cell["title"], "parts": parts, "share_basis": share_basis,
            "n_named": len(parts), "n_curve": sum(1 for p in parts if p["state"] == "curve"), "n_withheld": sum(1 for p in parts if p["state"] == "withheld"),
            "not_covered": [re.sub(r"\s*\(\$[\d.,]+\s*[MBk]?\)\s*$", "", s) for s in e.data.get("not_covered") or []]}


# ─── substation: Hazard's reference budget and the bindings' ledgers ──────────────────────────────────────────

def _hazard_or_copy(rel_path: str, copy: Path) -> tuple[str | None, str | None, str | None]:
    """The file's text on Hazard's origin/main (G18), else the copy committed beside the data; with where it came from."""
    from . import hazard_main
    raw = hazard_main.read(rel_path)
    if raw is not None:
        return raw.decode("utf-8"), f"Hazard_modeling/{rel_path} at origin/main", "hazard_main"
    if copy.exists():
        why = "not on Hazard's main" if hazard_main.repo() is not None else "Hazard_modeling not found on this machine"
        return copy.read_text(encoding="utf-8"), f"dashboard/data/{copy.name}, the committed copy ({why})", "committed_copy"
    return None, None, None


def _rows_of(text: str) -> list[dict[str, str]]:
    import csv
    import io
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(io.StringIO(text))]


def substation_budget(pin_sha: str | None, out_dir: Path) -> dict[str, Any]:
    """Hazard's substation reference budget, read on Hazard's origin/main (never imported) and checked against the SHA
    the substation flood binding pins; a copy is kept beside the data so the build runs without Hazard, and says so."""
    import hashlib
    text, source, where = _hazard_or_copy(SUBSTATION_BUDGET_REL, out_dir / "substation_reference_budget.csv")
    if text is None:
        return {"available": False, "ok": None, "rows": [], "source": None, "sha256": None, "expected_sha256": pin_sha}
    actual = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return {"available": True, "ok": (actual == pin_sha) if pin_sha else None, "rows": _rows_of(text), "source": source, "read_from": where, "sha256": actual,
            "expected_sha256": pin_sha, "text": text}


def substation_crosswalk(out_dir: Path) -> dict[str, Any]:
    import hashlib
    text, source, where = _hazard_or_copy(SUBSTATION_CROSSWALK_REL, out_dir / "substation_twin_crosswalk.csv")
    if text is None:
        return {"available": False, "rows": [], "source": None, "sha256": None}
    return {"available": True, "rows": _rows_of(text), "source": source, "read_from": where, "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "text": text,
            "pin": "read, not pinned by any artifact in this repository"}


# ─── the asset view ───────────────────────────────────────────────────────────────────────────────────────────

def _state_words(state: str, tier_span: str | None, extra: str | None = None) -> str:
    words = {
        # the same words as the subsystem table and the picture: has a curve · partial · in the whole-… curve · no curve yet
        "curve": "has a curve · " + tier_words(tier_span) if tier_span and tier_span != "–" else "has a curve",
        "partial": "partial · " + tier_words(tier_span) if tier_span and tier_span != "–" else "partial",
        "whole": "in the whole-" + (extra or "asset") + " curve",
        "reused": "reused curve · " + tier_words(tier_span) if tier_span and tier_span != "–" else "reused curve",
        "withheld": "named, left out for now",
        "no_curve": "no curve yet",
        "not_named": "not named by this cell",
        "gap": "no curve yet",
        "exposure_modifier": "no curve of its own; takes other parts' damage",
    }
    return words.get(state, state)


def _span(codes: list[str | None]) -> str:
    tiers = sorted({c for c in codes if c})
    if not tiers:
        return "–"
    return tiers[0] if len(tiers) == 1 else f"{tiers[0]}–{tiers[-1][1]}"


def _tier_labels(codes: list[str | None]) -> list[str]:
    labels = {"T1": "field-calibrated", "T2": "published", "T3": "borrowed", "T4": "our judgment"}
    return [labels[c] for c in ("T1", "T2", "T3", "T4") if c in set(codes)]


def _rollup(subcomponents: list[dict[str, Any]]) -> dict[str, Any]:
    def counts(rows: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "expected": len(rows),
            "with_curve": sum(1 for r in rows if r["coverage"] == "curve"),
            "gap": sum(1 for r in rows if r["coverage"] == "gap"),
            "complete": sum(1 for r in rows if r["completeness"] == "complete"),
            "incomplete": sum(1 for r in rows if r["completeness"] == "incomplete"),
            "evidence_labels": {label: sum(1 for r in rows if label in r["evidence_labels"]) for label in ("field-calibrated", "published", "borrowed", "our judgment")},
        }
    hazards = sorted({r["hazard"]["slug"] for r in subcomponents})
    return {**counts(subcomponents), "by_hazard": {h: counts([r for r in subcomponents if r["hazard"]["slug"] == h]) for h in hazards}}


def _construction_ref(curve: dict[str, Any]) -> dict[str, Any]:
    """Compact pointer for the matrix; the curve JSON is the one detailed construction document."""
    block = curve.get("construction") or {}
    return {
        "curve_id": curve["curve_id"], "data_path": curve.get("data_path"), "curve_type": block.get("curve_type"),
        "curve_form": block.get("curve_form"), "formula": block.get("formula"), "artifact": block.get("artifact"),
        "parameter_count": len(block.get("parameters") or []) + len(block.get("additional_parameter_rows") or []),
        "source_ids": block.get("source_ids") or [], "production_use": block.get("production_use"),
        "entry_id": curve.get("entry_id"), "part": curve.get("part"), "scope_note": block.get("scope_note"),
    }


def shown_hazards(hazards: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The hazards an asset page lists: the five and heat. Icing and lightning have no curve and no research yet, so
    they are listed only with the field reports."""
    return [h for h in hazards if SHOW_FIELD_REPORTS or not h["outside_the_five"] or h["slug"] == "heat"]


def asset_view(aslug: str, a_def: dict[str, Any], entries: list[Any], cells: dict[str, dict[str, Any]], sl: dict[str, Any], registers: dict[tuple[str, str], Any],
               bess_values: dict[str, float] | None, fb_binding: dict[str, Any] | None, twin: dict[str, Any], sub_budget: dict[str, Any] | None,
               sub_crosswalk: dict[str, Any] | None, resolve_state: Any, all_curves: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    hz = shown_hazards(sl["hazards"])
    by_hazard: dict[str, Any] = {}
    for e in entries:
        by_hazard[next(h["slug"] for h in hz if h["catalogue"] == e.data["hazard"])] = e
    parts_by_cell = {e.id: cell_parts(e, cells[e.id], aslug, bess_values, fb_binding) for e in entries if e.kind != "gap"}
    budget: dict[str, Any] | None = None
    # ── rows
    rows: list[dict[str, Any]] = []
    if aslug == "bess":
        total = sum(bess_values.values()) if bess_values else None
        for b in sl["value_buckets"]["bess"]["buckets"]:
            v = (bess_values or {}).get(b["key"])
            rows.append({"key": b["key"], "label": b["label"], "value_usd": v, "share": (v / total) if v is not None and total else None, "twin_targets": b["twin_targets"], "subsystems": b["failure_unit_subsystems"], "cells": {}})
    elif aslug == "substation" and sub_budget and sub_budget.get("available"):
        by_sys: dict[str, float] = {}
        for r in sub_budget["rows"]:
            try:
                by_sys[r["system"]] = by_sys.get(r["system"], 0.0) + float(r["amount_usd"])
            except ValueError:
                pass
        total = sum(by_sys.values())
        for key, label in SUBSTATION_SYSTEMS:
            v = by_sys.get(key)
            rows.append({"key": key, "label": label, "value_usd": v, "share": (v / total) if v is not None and total else None, "twin_targets": [f"phy:substation:{key}"], "subsystems": [key], "cells": {}})
    else:
        budget = ledger_budget(aslug)
        for key, label, words in ROWS.get(aslug, []):
            g = next((g for g in (budget or {}).get("groups", []) if key in g["rows"]), None)
            first = bool(g) and g["rows"][0] == key
            rows.append({"key": key, "label": label, "value_usd": g["usd_per_kw"] * float(budget["capacity"]) * 1000 if first else None,
                         "share": g["share"] if first else None, "shared_with": [r for r in g["rows"] if r != key] if g and len(g["rows"]) > 1 else [],
                         "twin_targets": [], "subsystems": words, "cells": {}})
    # ── cells
    whole_word = {"substation": "fenced station", "real_estate": "building"}.get(aslug, "asset")
    for row in rows:
        for h in hz:
            e = by_hazard.get(h["slug"]) if h["catalogue"] else None
            reg = registers.get((aslug, h["slug"]))
            bucket_reg = (reg or {}).get("register", {}).get("buckets", {}).get(row["key"]) if reg else None
            occ = resolve_state(bucket_reg, reg["register"].get("surfaces", []), reg["register"].get("last_searched")) | {"bucket": row["key"]} if bucket_reg else None
            cellv: dict[str, Any] = {"entry_id": e.id if e else None, "effect": h["effect"], "outside_the_five": h["outside_the_five"],
                                     "twin_lead": (bucket_reg or {}).get("twin_lead", {}).get("level") if bucket_reg else None,
                                     "twin_nodes": (bucket_reg or {}).get("twin_lead", {}).get("nodes", []) if bucket_reg else [],
                                     "occurrence": occ, "state": None, "words": "—", "mark": "—", "parts": [], "curve_ids": [], "tier_span": None, "share": None, "dollars": None}
            if e is None:
                row["cells"][h["slug"]] = cellv
                continue
            if e.kind == "gap":
                cellv.update({"state": "gap", "words": _state_words("gap", None), "mark": "┈"})
                row["cells"][h["slug"]] = cellv
                continue
            pc = parts_by_cell[e.id]
            mine = [p for p in pc["parts"] if row["key"] in p["rows"]]
            if e.kind == "binding":
                src_cell = cells[e.id]
                tier = (_span([r.get("shape") for r in e.data.get("rows") or []]), _span([r.get("cost") for r in e.data.get("rows") or []]))
                span = _span([tier[0], tier[1]]) if tier[0] != "–" else "–"
                if aslug == "substation" and e.id.startswith("substation_wildfire"):
                    ledger = (e.artifact or {}).get("value", {}).get("ledger") or []
                    sys_of = {r["row_id"]: r["system"] for r in (sub_budget or {}).get("rows", [])}
                    rows_here = [l for l in ledger if sys_of.get(l.get("row_id")) == row["key"]]
                    modeled = [l for l in rows_here if str(l.get("role", "")).startswith("modeled")]
                    if rows_here and len(modeled) == len(rows_here):
                        st, words = "reused", _state_words("reused", span)
                    elif modeled:
                        st, words = "partial", f"partial: {_join([l['item'].lower() for l in modeled])} · {tier_words(span)}"
                    else:
                        st, words = "withheld", "in the station's value, withheld by this binding"
                    cellv.update({"state": st, "words": words, "mark": "▨" if st != "withheld" else "▢", "tier_span": span,
                                  "dollars": sum(float(l["amount_usd"]) for l in modeled) if modeled else 0.0, "parts": [l["item"] for l in rows_here],
                                  "curve_ids": sorted({cid for r_ in e.data.get("rows") or [] for cid in r_.get("curves") or []})})
                else:
                    cellv.update({"state": "whole", "words": _state_words("whole", span, whole_word) + f" · {tier_words(span)}", "mark": "▨", "tier_span": span,
                                  "parts": [r["part"] for r in e.data.get("rows") or []], "curve_ids": sorted({cid for r_ in e.data.get("rows") or [] for cid in r_.get("curves") or []}),
                                  "dollars": row.get("value_usd")})
                row["cells"][h["slug"]] = cellv
                continue
            if aslug == "substation" or (aslug == "real_estate" and row["key"] != "contents"):
                whole = [p for p in pc["parts"] if p.get("whole_building")] if aslug == "real_estate" else [p for p in pc["parts"] if p["state"] == "curve"]
                if aslug == "real_estate":
                    mine = [p for p in pc["parts"] if row["key"] in p["rows"]]
                    whole = [p for p in mine if p.get("whole_building")]
                if whole and not [p for p in mine if not p.get("whole_building")] and aslug == "real_estate":
                    span = _span([whole[0].get("shape"), whole[0].get("cost")])
                    cellv.update({"state": "whole", "words": _state_words("whole", span, whole_word) + f" · {tier_words(span)}", "mark": "■", "tier_span": span, "parts": [p["part"] for p in whole],
                                  "curve_ids": sorted({cid for p in whole for cid in p.get("curves") or []})})
                    row["cells"][h["slug"]] = cellv
                    continue
                if aslug == "substation" and whole:
                    span = _span([whole[0].get("shape"), whole[0].get("cost")])
                    cellv.update({"state": "whole", "words": _state_words("whole", span, whole_word) + f" · {tier_words(span)}", "mark": "■", "tier_span": span, "parts": [p["part"] for p in whole],
                                  "curve_ids": sorted({cid for p in whole for cid in p.get("curves") or []}), "dollars": row.get("value_usd")})
                    row["cells"][h["slug"]] = cellv
                    continue
            if mine:
                curves = [p for p in mine if p["state"] == "curve"]
                withheld = [p for p in mine if p["state"] == "withheld"]
                mods = [p for p in mine if p["state"] == "exposure_modifier"]
                span = _span([x for p in curves for x in (p.get("shape"), p.get("cost"))])
                if curves:
                    dollars = sum(p["dollars"] for p in curves if p.get("dollars") is not None) if any(p.get("dollars") is not None for p in curves) else None
                    partial = (aslug == "bess" and row.get("value_usd") is not None and dollars is not None and dollars < row["value_usd"] - 1.0) or (bool(withheld) and not curves) or (aslug == "real_estate" and all(not p.get("whole_building") for p in curves))
                    st = "partial" if partial else "curve"
                    words = _state_words(st, span)
                    if aslug == "real_estate" and st == "partial":
                        words = f"curve for {_join([str(p['component']).lower() for p in curves])} only · {tier_words(span)}"
                    cellv.update({"state": st, "words": words, "mark": "■" + ("◔" if partial else ""), "tier_span": span, "parts": [p["part"] for p in mine],
                                  "curve_ids": sorted({cid for p in curves for cid in p.get("curves") or []}),
                                  "share": sum(p["share"] for p in curves if p.get("share") is not None) if any(p.get("share") is not None for p in curves) else None, "dollars": dollars,
                                  "spans": [p["part"] for p in mine if p["spans"]], "drawn": any(p["drawn"] for p in curves)})
                elif withheld:
                    cellv.update({"state": "withheld", "words": _state_words("withheld", None), "mark": "▢", "parts": [p["part"] for p in mine], "spans": [p["part"] for p in mine if p["spans"]]})
                elif mods:
                    cellv.update({"state": "exposure_modifier", "words": _state_words("exposure_modifier", None), "mark": "–", "parts": [p["part"] for p in mine]})
            else:
                # not a named unit: is it in the cell's "no curve yet" list, or simply not mentioned?
                nc = pc["not_covered"]
                label_words = set(re.split(r"[^a-z]+", row["label"].lower())) - {"and", "the", "of", ""}
                hit = next((s for s in nc if label_words & (set(re.split(r"[^a-z]+", s.lower())) - {"and", "the", "of", ""})), None)
                if aslug == "bess" and e.id == "flood_bess" and row["key"] in ("electrical_balance", "civil_works", "fieldwork"):
                    hit = hit or row["label"]
                if hit:
                    cellv.update({"state": "no_curve", "words": _state_words("no_curve", None), "mark": "✕", "no_curve_text": hit,
                                  "sentence": SENTENCES["no_curve"]["page"].format(part=row["label"], value=fmt_usd_compact(row["value_usd"]) if row.get("value_usd") is not None else "an unstated share")})
                else:
                    cellv.update({"state": "not_named", "words": _state_words("not_named", None), "mark": "—"})
            row["cells"][h["slug"]] = cellv
    # ── the split-differently finding
    split = split_finding(aslug, a_def, rows, parts_by_cell, hz, sub_budget)
    # ── twin
    if aslug == "bess":
        twin_block = {"available": True, "sentence": f"Twin leads come from the Digital Twin through Hazard's crosswalk ({twin.get('rows')} rows, pinned by the battery value binding); a lead is design exposure, never evidence.",
                      "sha256": twin.get("sha256"), "rows": twin.get("rows"), "nodes": {}}
    elif aslug == "substation" and sub_crosswalk and sub_crosswalk.get("available"):
        nodes: dict[str, list[dict[str, str]]] = {}
        for r in sub_crosswalk["rows"]:
            tgt = r.get("candidate_target", "")
            key = tgt.split(":")[-1] if tgt.startswith("phy:substation:") else None
            if key:
                nodes.setdefault(key, []).append({"node": r.get("source_node_id", ""), "name": r.get("source_name", ""), "disposition": r.get("disposition", ""), "why": r.get("reason", "")})
        twin_block = {"available": True, "sentence": f"The Digital Twin's substation nodes are crosswalked to these rows ({len(sub_crosswalk['rows'])} rows, read from the Hazard repository, not pinned by any artifact here); no hazard leads are in a register for substations yet, so no lead letter is shown.",
                      "sha256": sub_crosswalk.get("sha256"), "rows": len(sub_crosswalk["rows"]), "nodes": nodes, "leads": False}
    else:
        twin_block = {"available": False, "sentence": NO_TWIN, "sha256": None, "rows": None, "nodes": {}}
    # One normalized record per expected plant part × hazard. This deliberately includes catalogue gaps,
    # occurrence-only hazards, withheld units, and parts a cell never names.
    subcomponents: list[dict[str, Any]] = []
    all_curve_lookup = {x["curve_id"]: x for x in (all_curves or {}).values()}
    all_curve_lookup.update({x["curve_id"]: x for cell_ in cells.values() for x in cell_.get("_curves") or []})
    for row in rows:
        for h in hz:
            c = row["cells"][h["slug"]]
            e = by_hazard.get(h["slug"]) if h["catalogue"] else None
            pc = parts_by_cell.get(e.id) if e else None
            mine = [p for p in (pc or {}).get("parts", []) if row["key"] in p["rows"]]
            tier_codes = [x for p in mine for x in (p.get("shape"), p.get("cost")) if x]
            if e and e.kind == "binding":
                tier_codes += [x for r_ in e.data.get("rows") or [] for x in (r_.get("shape"), r_.get("cost")) if x]
            curve_ids = c.get("curve_ids") or sorted({cid for p in mine for cid in p.get("curves") or []})
            curve_ids = sorted({actual for pattern in curve_ids for actual in all_curve_lookup if fnmatchcase(actual, pattern)})
            construction = [_construction_ref(all_curve_lookup[cid]) for cid in curve_ids if cid in all_curve_lookup]
            curve_states = {"curve", "whole", "reused"}
            coverage = "curve" if c.get("state") in curve_states | {"partial"} else "gap"
            completeness = "complete" if c.get("state") in curve_states else "incomplete"
            reg = registers.get((aslug, h["slug"]))
            gap_reason = None
            if coverage == "gap" or completeness == "incomplete":
                if e and e.kind == "gap":
                    gap_reason = e.data.get("reason")
                elif c.get("state") == "no_curve":
                    gap_reason = c.get("no_curve_text") or "This expected subsystem has no curve."
                elif c.get("state") == "withheld":
                    gap_reason = "; ".join(str(x) for p in mine for x in p.get("withheld_reasons") or []) or "The cell explicitly withholds this response."
                elif c.get("state") == "partial":
                    gap_reason = "A curve covers only part of this expected subsystem."
                elif c.get("state") == "exposure_modifier":
                    gap_reason = "This subsystem takes another part's damage ratio and has no curve of its own."
                elif e is None and h["effect"] != "damage":
                    gap_reason = (f"{h['label']} changes how this asset performs rather than destroying it, and a damage curve prices "
                                  "physical destruction only, so no curve is in scope. Whether it has ever physically damaged one in the field "
                                  "is the occurrence register's open question.")
                elif e is None:
                    gap_reason = "No catalogue entry or curve has been built for this asset × hazard."
                else:
                    gap_reason = "This expected subsystem is not named by the cell."
            states = {x["production_use"]["state"] for x in construction if x.get("production_use")}
            production_state = ("reused_binding" if e and e.kind == "binding" and curve_ids else
                                "runtime_indexed" if "runtime_indexed" in states else "not_runtime_indexed")
            borrowed_from = None
            if e and e.kind == "binding":
                b_ = cells[e.id].get("binding") or {}
                borrowed_from = {"entry_id": b_.get("source_entry_id"), "title": (cells.get(b_.get("source_entry_id") or "") or {}).get("title"), "curves": b_.get("reused_curves") or [], "rationale": b_.get("transfer_rationale"),
                                 "tier": b_.get("transfer_tier"), "tier_word": tier_words(b_.get("transfer_tier")) if b_.get("transfer_tier") else None}
            evidence_labels = _tier_labels(tier_codes)
            if e and e.kind == "binding" and "borrowed" not in evidence_labels:
                evidence_labels.insert(0, "borrowed")
            # the row's share of the asset's value where the asset has a value split; else what the cell's own units
            # declare for the parts of this row (a share of the cell's own basis, said with it)
            unit_shares = [p for p in mine if p.get("share") is not None]
            cell_share = sum(p["share"] for p in unit_shares) if unit_shares else None
            if row.get("share") is not None or row.get("shared_with"):
                labels = {r_["key"]: r_["label"] for r_ in rows}
                share = row.get("share")
                share_basis = ("share of the asset's reference value" if share is not None else
                               f"counted with {_join([labels[k] for k in row['shared_with']])}: the value budget gives one figure for both, with no split between them")
                if share is not None and row.get("shared_with"):
                    share_basis += f"; the value budget gives one figure for this and {_join([labels[k] for k in row['shared_with']])}, with no split between them"
                # the cell's own figure, where it states one on another basis: said beside the budget's, not instead of it
                if cell_share is not None and (share is None or abs(cell_share - share) > 0.005):
                    lines_ = [f"{p['part']}{' (' + p['failure_unit_id'] + ')' if p.get('failure_unit_id') and sum(1 for q in unit_shares if q['part'] == p['part']) > 1 else ''} {fmt_pct(p['share'])}" for p in unit_shares]
                    share_basis += (f". This cell's own value lines here ({unit_shares[0].get('share_basis')}): " + "; ".join(lines_[:4]) +
                                    (f"; and {len(lines_) - 4} more" if len(lines_) > 4 else "") + (" — listed as the cell gives them, not added up" if len(lines_) > 1 else ""))
            else:
                share, share_basis = (cell_share, unit_shares[0].get("share_basis")) if unit_shares else (None, None)
            # a part with no damage of its own whose cost the cell adds in proportion to the other parts' damage (replacement
            # support): priced through them, not left out
            cost_follows = (c.get("state") == "exposure_modifier"
                            # a withheld support row ("withheld_not_zero", the wind cells) is NOT priced: the cell says its
                            # cost will be allocated once when that is qualified, but emits nothing for it today
                            or (c.get("state") == "no_curve" and re.search(r"allocated once|added once", str(c.get("no_curve_text") or ""), re.I) is not None)
                            # a cell that folds general replacement fieldwork into another part's value (hail × solar: the modules)
                            or (row["key"] == "support" and e is not None and e.kind != "gap" and any(re.search(r"fieldwork|labou?r", a_, re.I) and re.search(r"assign|allocat|add", a_, re.I)
                                                                     for a_ in (cells[e.id].get("plain") or {}).get("blocks", {}).get("assumed", []))))
            subcomponents.append({
                "key": row["key"], "label": row["label"], "asset": {"slug": aslug, "label": a_def["label"]},
                "share": share, "share_basis": share_basis, "cost_follows": cost_follows,
                "hazard": {"slug": h["slug"], "label": h["label"], "effect": h["effect"], "outside_the_five": h["outside_the_five"]},
                "entry_id": e.id if e else None, "catalogue_status": e.status if e else "missing", "cell_state": c.get("state") or "unassessed_gap",
                "coverage": coverage, "completeness": completeness, "curve_ids": curve_ids,
                "failure_unit_ids": sorted({p["failure_unit_id"] for p in mine if p.get("failure_unit_id")}),
                "tier_span": _span(tier_codes), "evidence_labels": evidence_labels,
                "evidence_words": ("borrowed · " if e and e.kind == "binding" else "") + tier_words(_span(tier_codes)),
                "construction": construction, "borrowed_from": borrowed_from,
                "scope_notes": [x["scope_note"] for x in construction if x.get("scope_note")],
                "production_use": {"state": production_state, "consumer_pin": (cells[e.id]["identity"].get("consumer_pin") if e else None),
                                   "hazard": next((x["production_use"].get("hazard", {}).get("state") for x in construction if x.get("production_use")), None)},
                "gap": ({"reason": gap_reason, "occurrence": c.get("occurrence"), "effect": h["effect"],
                         "basis": ([{"label": "the occurrence register's effect field", "path": reg["path"]},
                                    {"label": "the curve's scope: physical destruction only", "path": "docs/scope/SCOPE_AND_STORY.md"}]
                                   if reg and e is None and h["effect"] != "damage" else []),
                         "register": ({"path": reg["path"], "sha256": reg["sha256"], "search_log": reg["register"].get("search_log"),
                                       "last_searched": reg["register"].get("last_searched"), "question": reg["register"].get("question")}
                                      if reg else None)} if gap_reason else None),
            })
    re_extra: dict[str, Any] = {}
    if aslug == "real_estate":
        subcomponents, re_extra = _real_estate_subsystems(hz, by_hazard, parts_by_cell, cells, registers, all_curve_lookup)
    for rec in subcomponents:  # every reason in plain words, linked to the research that ends in no curve
        if rec.get("gap") and rec["gap"].get("reason"):
            original = rec["gap"]["reason"]
            rec["gap"]["reason"], rec["gap"]["own_words"] = plain_reason(original)
            # the cell decided this hazard does not damage the part directly: no curve, on purpose (not a missing one)
            rec["gap"]["no_direct_damage"] = bool(re.search(r"no direct [\w ]*damage|DR\s*≈\s*0", original, re.I))
            cell_ = cells.get(rec["entry_id"] or "") or {}
            rec["gap"]["source"] = source_doc(original, rec["entry_id"], (cell_.get("files") or {}).get("write_up"),
                                              (rec["gap"].get("register") or {}).get("path") if SHOW_FIELD_REPORTS else None)
            if rec["gap"]["source"] is None and rec["hazard"]["effect"] != "damage":  # performance, not damage: the scope says why
                rec["gap"]["source"] = {"label": "the curve's scope (physical damage only)", "path": "docs/scope/SCOPE_AND_STORY.md"}
            if not SHOW_FIELD_REPORTS:
                rec["gap"]["basis"] = [b for b in rec["gap"].get("basis") or [] if "docs/evidence/occurrence/" not in b["path"]]
    return {"rows": rows, "parts_by_cell": parts_by_cell, "subcomponents": subcomponents, "subcomponent_rollup": _rollup(subcomponents),
            **re_extra, "split": split, "twin": twin_block,
            "budget": {k: budget[k] for k in ("groups", "label", "path", "sha256", "total_usd", "note", "total_usd_per_kw", "installed_usd_per_kw",
                                              "installed_total_usd")} if budget else None,
            "labour_note": labour_note(aslug, subcomponents, hz, cells, budget),
            "value_source": ({"label": "reference budget r1 (battery value binding)", "path": "docs/cells/flood_bess/current/value_binding.json"} if aslug == "bess"
                             else {"label": "the solar and wind value ledger (NREL benchmarks)", "path": LEDGER_REL, "sha256": ledger_budget(aslug)["sha256"]} if aslug in LEDGER_ROWS
                             else {"label": "Hazard's substation reference budget, pinned by the substation flood binding", "path": SUBSTATION_BUDGET_REL, "sha256": (sub_budget or {}).get("sha256"), "pin_ok": (sub_budget or {}).get("ok")} if aslug == "substation" and sub_budget and sub_budget.get("available")
                             else None)}


# ─── real estate: the subsystems Damage prices, per building ────────────────────────────────────────────────

RE_SUBSYSTEMS = [("building", "Whole building (structure)"), ("roof_cover", "Roof cover"), ("walls_windows", "Walls and windows"), ("contents", "Contents")]
RE_PROFILE_REL = "docs/plans/_cross_cutting/real_estate_conus/reference_candidates.yml"


def _lower_first(text: str) -> str:
    return text if text[:2].isupper() else text[:1].lower() + text[1:]


def _slice_of(part: dict[str, Any]) -> str | None:
    comp = str(part.get("component") or "").lower()
    return "roof_cover" if "roof" in comp else "walls_windows" if ("wall" in comp or "window" in comp) else None


def _value_crosswalk(entry_id: str) -> tuple[str | None, list[dict[str, str]]]:
    found = sorted((ROOT / "docs" / "cells" / entry_id).glob("*/VALUE_CROSSWALK_*.csv"))
    return (rel(found[-1]), read_csv(found[-1])) if found else (None, [])


def _anatomy_note() -> dict[str, Any] | None:
    """Hazard's reference profile names the building's systems for anatomy only; read on Hazard's origin/main."""
    from . import hazard_main
    raw = hazard_main.read(RE_PROFILE_REL)
    if raw is None:
        return {"sentence": "The Digital Twin breaks each building into its systems (the table \u201cWhich hazard has a curve for which part\u201d); "
                            "no system has a curve or a value share of its own except hail's roof cover and walls and windows, so the rows here are what the curves price.",
                "source": None}
    text = raw.decode("utf-8")
    block = re.search(r"^inventory_groups:\n((?:- .+\n)+)", text, re.M)
    rule = re.search(r"^inventory_rule:\s*(.+)$", text, re.M)
    if not block or not rule:
        return None
    groups = [humanise(g.strip("- ").strip()).lower() for g in block.group(1).splitlines()]
    return {"sentence": f"Hazard's reference profile describes each building as {len(groups)} systems ({_join(groups)}). "
                        f"In its own words: \u201c{rule.group(1).strip()}\u201d Only hail prices parts of a building, so the rows here are what the curves price.",
            "source": f"Hazard_modeling/{RE_PROFILE_REL} at origin/main"}


def _real_estate_subsystems(hz: list[dict[str, Any]], by_hazard: dict[str, Any], parts_by_cell: dict[str, Any], cells: dict[str, dict[str, Any]],
                            registers: dict[tuple[str, str], Any], all_curve_lookup: dict[str, dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Real estate's cells price one whole-building curve per building (hail: roof cover and walls/windows, each with a
    share of the building's structure replacement cost). The records follow that: four subsystems per building, so a
    building-type page shows what the loss actually multiplies, and the twin's anatomy stays a note."""
    buildings = [(k, lab) for k, lab, _ in ROWS["real_estate"] if k != "contents"]
    records: list[dict[str, Any]] = []
    for bkey, blabel in buildings:
        for skey, slabel in RE_SUBSYSTEMS:
            for h in hz:
                e = by_hazard.get(h["slug"]) if h["catalogue"] else None
                reg = registers.get(("real_estate", h["slug"]))
                pc = parts_by_cell.get(e.id) if e and e.kind != "gap" else None
                mine = [p for p in (pc or {}).get("parts", []) if bkey in p["rows"]]
                whole = [p for p in mine if p.get("whole_building")]
                slices = [p for p in mine if not p.get("whole_building") and p["state"] == "curve"]
                contents = [p for p in (pc or {}).get("parts", []) if "contents" in p["rows"]]
                used: list[dict[str, Any]] = []
                coverage, completeness, cell_state, reason, note, share, basis = "gap", "incomplete", "gap", None, None, None, []
                if e is None:
                    cell_state = "unassessed_gap"
                    reason = ((f"{h['label']} changes how this asset performs rather than destroying it, and a damage curve prices physical destruction "
                               "only, so no curve is in scope. Whether it has ever physically damaged one in the field is the occurrence register's open question.")
                              if h["effect"] != "damage" else "No catalogue entry or curve has been built for this asset \u00d7 hazard.")
                elif e.kind == "gap":
                    reason = e.data.get("reason") or "No curve yet."
                elif skey == "contents":
                    cell_state = "withheld"
                    codes = sorted({c for p in contents for c in p.get("withheld_reasons") or []})
                    reason = ("The cell declares contents as their own failure unit and withholds them (not zero): " + ", ".join(codes).lower().replace("_", " ") + "."
                              if contents else "This cell does not name contents.")
                elif skey == "building":
                    if whole:
                        used, coverage, completeness, cell_state = whole, "curve", "complete", "curve"
                        note = "One curve for the whole structure: a single damage ratio applied to 100% of the building's structure replacement cost."
                    elif slices:
                        coverage, cell_state = "curve", "partial"
                        cw_path, cw_rows = _value_crosswalk(e.id)
                        left = [r for r in cw_rows if r.get("role_in_loss") in ("not_priced", "withheld")]
                        priced = [lab.lower() for k, lab in RE_SUBSYSTEMS if any(_slice_of(p) == k for p in slices)]
                        reason = (f"{h['label']} prices only this building's {_join(priced)} (the rows below), each with its own "
                                  "share of the structure replacement cost. The rest has no curve here: "
                                  + "; ".join(f"{_lower_first(r['row_or_bucket_label'])} ({ {'withheld': 'left out for now', 'not_priced': 'no hail curve covers it'}.get(r['role_in_loss'], r['role_in_loss'].replace('_', ' ')) })" for r in left) + ".")
                        if cw_path:
                            basis = [{"label": "the cell's value crosswalk", "path": cw_path}]
                    else:
                        reason = "This cell has no curve for this building."
                else:
                    own = [p for p in slices if _slice_of(p) == skey]
                    if own:
                        used, coverage, completeness, cell_state = own, "curve", "complete", "curve"
                        share = sum(p["share"] for p in own if p.get("share") is not None) or None
                    elif whole:
                        used, coverage, completeness, cell_state = whole, "curve", "complete", "whole"
                        note = f"No curve of its own: the whole-building curve prices the {slabel.lower()} with the rest of the structure."
                    elif slices:
                        reason = f"{h['label']} prices other parts of this building, not its {slabel.lower()}."
                    else:
                        reason = "This cell has no curve for this building."
                curve_ids = sorted({actual for p in used for pattern in p.get("curves") or [] for actual in all_curve_lookup if fnmatchcase(actual, pattern)})
                construction = [_construction_ref(all_curve_lookup[cid]) for cid in curve_ids]
                tier_codes = [x for p in used for x in (p.get("shape"), p.get("cost")) if x]
                states = {x["production_use"]["state"] for x in construction if x.get("production_use")}
                records.append({
                    "key": f"{bkey}:{skey}", "label": slabel, "group": {"key": bkey, "label": blabel},
                    "asset": {"slug": "real_estate", "label": "Real Estate"},
                    "hazard": {"slug": h["slug"], "label": h["label"], "effect": h["effect"], "outside_the_five": h["outside_the_five"]},
                    "entry_id": e.id if e else None, "catalogue_status": e.status if e else "missing", "cell_state": cell_state,
                    "coverage": coverage, "completeness": completeness, "curve_ids": curve_ids,
                    "failure_unit_ids": sorted({all_curve_lookup[c].get("failure_unit_id") for c in curve_ids if all_curve_lookup[c].get("failure_unit_id")}),
                    "tier_span": _span(tier_codes), "evidence_labels": _tier_labels(tier_codes), "evidence_words": tier_words(_span(tier_codes)),
                    "construction": construction, "borrowed_from": None, "scope_notes": [x["scope_note"] for x in construction if x.get("scope_note")],
                    "production_use": {"state": "runtime_indexed" if "runtime_indexed" in states else "not_runtime_indexed",
                                       "consumer_pin": (cells[e.id]["identity"].get("consumer_pin") if e and e.id in cells else None),
                                       "hazard": next((x["production_use"].get("hazard", {}).get("state") for x in construction if x.get("production_use")), None)},
                    "share": share, "share_basis": "share of the building's structure replacement cost" if share is not None else None, "note": note,
                    "gap": ({"reason": reason, "occurrence": None, "effect": h["effect"],
                             "basis": basis or ([{"label": "the occurrence register's effect field", "path": reg["path"]},
                                                 {"label": "the curve's scope: physical destruction only", "path": "docs/scope/SCOPE_AND_STORY.md"}]
                                                if reg and e is None and h["effect"] != "damage" else []),
                             "register": ({"path": reg["path"], "sha256": reg["sha256"], "search_log": reg["register"].get("search_log"),
                                           "last_searched": reg["register"].get("last_searched"), "question": reg["register"].get("question")} if reg else None)}
                            if reason else None),
                })
    groups = {b: _rollup([r for r in records if r["group"]["key"] == b]) for b, _ in buildings}
    named = {b: sorted({r["hazard"]["label"] for r in records if r["group"]["key"] == b and r["coverage"] == "curve"}) for b, _ in buildings}
    notes = {"office": (f"Commercial is built on the office. The cells also price a retail building ({_join([n.lower() for n in named['retail']])}); "
                        "its rows show on those cells' pages, not on a building-type page.") if named.get("retail") else None}
    return records, {"subsystem_rows": [{"key": f"{b}:{s}", "label": sl_, "group": {"key": b, "label": bl}} for b, bl in buildings for s, sl_ in RE_SUBSYSTEMS],
                     "subsystem_groups": groups, "building_notes": notes, "anatomy_note": _anatomy_note()}


def split_finding(aslug: str, a_def: dict[str, Any], rows: list[dict[str, Any]], parts_by_cell: dict[str, Any], hz: list[dict[str, Any]], sub_budget: dict[str, Any] | None) -> dict[str, Any]:
    cols = [pc for pc in parts_by_cell.values()]
    if not cols:
        return {"differs": False, "sentence": "No cell names parts for this asset yet.", "columns": [], "table": [], "details": []}
    details: list[str] = []
    counts = {pc["hazard"]["label"].lower(): pc["n_named"] for pc in cols}
    if len(set(counts.values())) > 1:
        details.append("the cells name different numbers of parts: " + _join([f"{h} {n}" for h, n in counts.items()]))
    # rows named by some cells and not others
    for row in rows:
        named = [pc["hazard"]["label"].lower() for pc in cols if any(row["key"] in p["rows"] for p in pc["parts"])]
        listed = [pc["hazard"]["label"].lower() for pc in cols if pc["hazard"]["label"].lower() not in named and row["cells"].get(next(h["slug"] for h in hz if h["label"] == pc["hazard"]["label"]), {}).get("state") == "no_curve"]
        absent = [pc["hazard"]["label"].lower() for pc in cols if pc["hazard"]["label"].lower() not in named and pc["hazard"]["label"].lower() not in listed]
        if named and (listed or absent) and aslug not in ("real_estate", "substation"):
            d = f"{label_case(row['label'])} is a unit under {_join(named)}"
            if listed:
                d += f"; {_join(listed)} list{'s' if len(listed) == 1 else ''} it as no curve yet"
            if absent:
                d += f"; {_join(absent)} {'does' if len(absent) == 1 else 'do'} not mention it"
            details.append(d)
    # units that span rows
    for pc in cols:
        for p in pc["parts"]:
            if p["spans"]:
                details.append(f"{pc['hazard']['label'].lower()} treats {p['part'].lower()} as one unit that spans {_join([next(r['label'].lower() for r in rows if r['key'] == k) for k in p['rows']])}")
    # shares that disagree for the same row
    for row in rows:
        stated = []
        for pc in cols:
            sh = [p["share"] for p in pc["parts"] if row["key"] in p["rows"] and p.get("share") is not None and p["state"] == "curve"]
            dollars = [p["dollars"] for p in pc["parts"] if row["key"] in p["rows"] and p.get("dollars") is not None and p["state"] == "curve"]
            if dollars:
                stated.append((pc["hazard"]["label"].lower(), sum(dollars), "usd"))
            elif sh:
                stated.append((pc["hazard"]["label"].lower(), sum(sh), "share"))
        if len(stated) >= 2:
            kinds = {k for _, _, k in stated}
            if "usd" in kinds and len({round(v / 1e5) for _, v, k in stated if k == "usd"}) > 1:
                details.append(f"{label_case(row['label'])}: {_join([f'{h} covers {fmt_usd_compact(v)}' for h, v, k in stated if k == 'usd'])}")
            elif "share" in kinds and (max(v for _, v, _ in stated) - min(v for _, v, _ in stated)) > 0.02:
                details.append(f"{label_case(row['label'])}: {_join([f'{h} gives it {fmt_pct(v)}' for h, v, k in stated if k == 'share'])}" + " of the plant's value")
    bases = sorted({pc["share_basis"] for pc in cols if pc.get("share_basis")})
    if len(bases) > 1:
        details.append("the shares are not on one basis: " + "; ".join(bases))
    # real estate: hail splits buildings; retail only in some
    if aslug == "real_estate":
        for pc in cols:
            subs = [p for p in pc["parts"] if p.get("component") not in ("whole building", "CONTENTS") and p["state"] == "curve"]
            if subs:
                kinds = []
                for comp in sorted({str(p["component"]).lower() for p in subs}):
                    word = "the roof" if comp.startswith("roof") else ("the walls and windows" if "wall" in comp or "window" in comp else comp)
                    if word not in kinds:
                        kinds.append(word)
                details.append(f"{pc['hazard']['label'].lower()} splits each building into {_join(kinds)}, each a share of the building's value; the other hazards price the building as one")
        named_bldg = {pc["hazard"]["label"].lower(): sorted({r_["label"].split(" (")[0].lower() for r_ in rows if r_["key"] != "contents" and any(r_["key"] in p["rows"] for p in pc["parts"])}) for pc in cols}
        all_b = sorted({b for v in named_bldg.values() for b in v})
        for b in all_b:
            without = [h for h, v in named_bldg.items() if b not in v]
            if without:
                details.append(f"{b} has a curve under {_join([h for h, v in named_bldg.items() if b in v])} only; {_join(without)} {'does' if len(without) == 1 else 'do'} not name it")
    if aslug == "substation" and sub_budget and sub_budget.get("available"):
        sys_of = {r["row_id"]: r["system"] for r in sub_budget["rows"]}
        amount = {r["row_id"]: float(r["amount_usd"]) for r in sub_budget["rows"] if r.get("amount_usd")}
        for pc in cols:
            ids = next((p.get("modeled_row_ids") for p in pc["parts"] if p.get("modeled_row_ids")), None)
            if ids:
                bound = sum(amount.get(i_, 0.0) for i_ in ids)
                fenced = sum(v for k_, v in amount.items() if sys_of.get(k_) and k_ != "road")
                details.append(f"{pc['hazard']['label'].lower()} binds {len(ids)} equipment rows ({fmt_usd_compact(bound)}, {fmt_pct(bound / fenced) if fenced else '—'} of the fenced station) and withholds the rest; the other hazards use one curve for the whole station")
    no_budget = {"solar": "The value shares are the repository's value ledger (NREL benchmarks, priced per kW), grouped by subsystem with installation labour beside its hardware; the dollars are for Hazard's settled 120 MWdc plant. A cell's own value lines, on its own basis, are in each row's hover.",
                 "wind": "The value shares are the repository's value ledger (NREL benchmarks, priced per kW), grouped by subsystem, with the dollars for Hazard's settled 100 MW plant; the ledger gives the collection network and the GSU substation one figure together (NREL's \"electrical infrastructure\"), with no split between them, so the whole figure is shown under Collection network and the GSU substation row points there; it has no line of its own for the control building.",
                 "real_estate": "Buildings carry no dollar value here: every curve is a share of the building's structure replacement cost, which the consumer supplies.",
                 "substation": "Hazard's substation reference budget ($27.35M fenced station) sets the rows; three hazards use one curve for the whole station, wildfire binds the equipment rows only.",
                 "bess": "Hazard's battery reference budget ($109.8M) sets the rows."}
    table = []
    for row in rows:
        table.append({"key": row["key"], "label": row["label"], "by_cell": {pc["entry_id"]: [p["part"] + (" (withheld)" if p["state"] == "withheld" else "") for p in pc["parts"] if row["key"] in p["rows"]] for pc in cols}})
    differs = bool(details)
    lead = f"These cells split the {singular(a_def.get('noun', a_def['label']))} differently" if differs else f"The cells split the {singular(a_def.get('noun', a_def['label']))} the same way"
    sentence = lead + (": " + "; ".join(details[:6]) + ("; and more below" if len(details) > 6 else "") + ". " if details else ". ") + no_budget.get(aslug, "")
    # the asset page's short note under the subsystem table; each team's own names are in an opened row
    note = (lead + ", so one team's single unit can be several rows here, or one row can be several of its units. Open a row to see that team's own names for it. " + no_budget.get(aslug, "")).strip()
    return {"differs": differs, "sentence": sentence, "note": note, "details": details, "columns": [{"entry_id": pc["entry_id"], "hazard": pc["hazard"], "n_named": pc["n_named"], "n_curve": pc["n_curve"], "n_withheld": pc["n_withheld"], "share_basis": pc.get("share_basis"), "title": pc["title"]} for pc in cols], "table": table}


def asset_plain_sentence(a_def: dict[str, Any], rows: list[dict[str, Any]], hz: list[dict[str, Any]], entries_status: dict[str, str]) -> str:
    """'Hail is the one hazard with a lab-tested curve (modules); flood … Four parts of the plant have no curve under any hazard.'"""
    noun = singular(a_def.get("noun", a_def["label"]))
    five = [h for h in hz if not h["outside_the_five"]]
    groups: dict[str, list[tuple[str, str]]] = {}  # evidence words → [(hazard, what)]
    gaps: list[str] = []
    quals: list[str] = []
    for h in five:
        states = [row["cells"].get(h["slug"], {}) for row in rows]
        curves = [c for c in states if c.get("state") in ("curve", "partial", "whole", "reused")]
        status = entries_status.get(h["slug"])
        if status == "gap":
            gaps.append(h["label"].lower())
            continue
        if not curves:
            groups.setdefault("named parts but no drawn curve", []).append((h["label"].lower(), ""))
            continue
        tiers = sorted({t for c in curves for t in (c.get("tier_span") or "").replace("–", "–T").split("–") if t.startswith("T")})
        words = tier_words(f"{tiers[0]}–{tiers[-1][1]}" if len(tiers) > 1 else (tiers[0] if tiers else None))
        parts = [label_case(row["label"].split(":")[0]) for row in rows if row["cells"].get(h["slug"], {}).get("state") in ("curve", "partial")]
        if all(c.get("state") in ("whole", "reused") for c in curves):
            what = f"one curve for the whole {noun}"
        elif len(parts) == 1:
            what = f"{parts[0]} only"
        else:
            what = f"{len(parts)} parts"
        quals.append("proposal" if status == "proposal" else ("reused" if status == "reused" else "live"))
        qual = "" if len(set(quals)) <= 1 else (" · proposal" if status == "proposal" else (" · reused" if status == "reused" else ""))
        groups.setdefault(words, []).append((h["label"].lower(), what + qual))
    order = ["lab-tested", "field-calibrated", "transferred", "lab-tested and transferred", "transferred and our judgment", "our judgment"]
    keys = sorted(groups, key=lambda k_: (order.index(k_) if k_ in order else 50, k_))
    bits = []
    for k_ in keys:
        hs = groups[k_]
        names = _join([h for h, _ in hs])
        verb = "has" if len(hs) == 1 else "have"
        evidence = {"lab-tested": "lab-tested curves", "our judgment": "curves that are our judgment", "transferred": "transferred curves"}.get(k_, f"curves built from {k_} evidence")
        if k_ == "named parts but no drawn curve":
            evidence = "named parts but no drawn curve"
        whats = [w for _, w in hs if w]
        detail = (whats[0] + (" each" if len(hs) > 1 and not whats[0].endswith("only") else "")) if len(set(whats)) == 1 and whats else (_join([f"{h}: {w}" for h, w in hs if w]) if len(hs) > 1 else (hs[0][1] if hs[0][1] else ""))
        bits.append(f"{names} {verb} {evidence}" + (f" ({detail})" if detail else ""))
    if gaps:
        bits.append(f"{_join(gaps)} {'has' if len(gaps) == 1 else 'have'} no curve yet")
    s = "; ".join(bits)
    s = s[:1].upper() + s[1:] + "."
    if quals and len(set(quals)) == 1 and quals[0] != "live":
        s += " All of them are " + ("proposals, not in use yet." if quals[0] == "proposal" else "borrowed from another asset's curve.")
    u = uncovered_sentence(a_def, rows, hz)
    return s + (f" {u}" if u else "")


def uncovered_sentence(a_def: dict[str, Any], rows: list[dict[str, Any]], hz: list[dict[str, Any]]) -> str | None:
    """'4 parts of the wind farm have no curve under any hazard: …' — the one finding the per-hazard sections below
    do not state in one place."""
    noun = singular(a_def.get("noun", a_def["label"]))
    five = [h for h in hz if not h["outside_the_five"]]
    none_any = [label_case(row["label"].split(":")[0]) for row in rows if all(row["cells"].get(h["slug"], {}).get("state") in (None, "gap", "no_curve", "not_named", "withheld", "exposure_modifier") for h in five)]
    if not none_any:
        return None
    return f"{len(none_any)} part{'s' if len(none_any) != 1 else ''} of the {noun} {'have' if len(none_any) != 1 else 'has'} no curve under any hazard: {_join(none_any)}."
