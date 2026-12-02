"""The hand-edited team event log and its curve/call roll-up for the library."""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from .common import OUT, ROOT, BuildError, load_json
from .plain_reasons import short as plain_short
from .plain_reasons import short_words as plain_words_short

REVIEW = OUT / "team_review.json"
HAIL_BOOK = "docs/cells/hail_solar/current/damage_curve_records_v1_3_hail_solar_derivation_audit.xlsx"
HAIL_DOSSIER = "docs/cells/hail_solar/current/hail_solar_curve_derivation_dossier_v1_3.md"
TC_SOLAR_BOOK = "docs/cells/tropical_cyclone_wind_solar/current/damage_curve_records_tropical_cyclone_wind_solar__model_v2_1__docs_r2.xlsx"
STRONG_SOLAR_BOOK = "docs/cells/strong_wind_solar/current/damage_curve_records_model_v1_0_docs_r1_strong_wind_solar.xlsx"
WT_WIND_BOOK = "docs/cells/wind_tornado_wind/current/damage_curve_records_v1_0_wind_tornado_wind.xlsx"
# Support and fieldwork that no curve in the cell carries: shown "cost unallocated · not counted" (JL, 1 Dec).
UNALLOCATED_SUPPORT = {
    ("strong_wind_solar", "support"): STRONG_SOLAR_BOOK,
    ("wind_tornado_wind", "support"): WT_WIND_BOOK,
}
WORKBOOK_NOTES = {
    **{("strong_wind_solar", key): (
        "Earlier r1 workbook lists this row; its treatment has not been reconciled with the current r3 artifact.",
        STRONG_SOLAR_BOOK + f" · StrongWind_Coverage!B{line}:F{line}")
       for key, line in {"collection": 7, "inverters": 8, "substation": 9, "civil": 12}.items()},
    **{key: ("Not allocated: the cell's workbook has no support or fieldwork row, so this cost is in no curve.", book + " · Value_Link")
       for key, book in UNALLOCATED_SUPPORT.items()},
}
# to_do: Damage owes work on a part with no curve that nobody has researched (JL, 1 Dec); never green, never "decided"
EVENTS = ("accepted", "accepted_with_condition", "wrong", "review_started", "question", "problem", "fix_posted", "to_do")
TO_DO_WORDS = "to do · not researched"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def _not_used(construction: dict, curve_id: str) -> str | None:
    """Why Hazard does not use this curve (hazard_use): its cell or binding is on no Hazard layer, its pin or code leaves
    the curve's unit out, or the release Hazard runs lacks the curve. None when Hazard uses it, or it is not checked."""
    hazard = (construction.get("production_use") or {}).get("hazard") or {}
    return (hazard.get("excluded_curves") or {}).get(curve_id) or hazard.get("unused")


CELL_LINES = re.compile(r"This cell's own value lines here \((?P<basis>[^)]*(?:\([^)]*\)[^)]*)*)\): (?P<lines>.+)$")


def _value_basis(aslug: str | None, reference: dict | None, subs: list[dict]) -> dict | None:
    """What a tile's "Asset value" percentages are shares of, for the button beside it: the reference value and, for
    solar and wind, that physical value as a share of the whole installed cost; and the parts where the cell's own value
    lines (the shares Hazard multiplies, where it uses the cell's) differ from the shared list the dashboard uses."""
    if not reference:
        return None
    out = {"asset": aslug, "label": reference.get("label"), "total_usd": reference.get("total_usd"), "source": reference.get("source"),
           "installed_usd": reference.get("installed_usd"), "physical_usd_per_kw": reference.get("physical_usd_per_kw"),
           "installed_usd_per_kw": reference.get("installed_usd_per_kw"), "note": reference.get("note"), "cell_lines": []}
    for sub in subs:
        m = CELL_LINES.search(sub.get("share_basis") or "")
        if m and sub.get("share") is not None:
            out["cell_lines"].append({"label": sub["label"], "share": sub["share"], "basis": m["basis"], "lines": m["lines"]})
    return out


def rollup(colors: list[str]) -> str:
    if "red" in colors:
        return "red"
    if colors and all(c == "green" for c in colors):
        return "green"
    if not colors or all(c == "white" for c in colors):
        return "white"
    return "yellow"


def _sheet_rows(path: Path, name: str) -> dict[int, dict[str, str]]:
    """Read literal workbook cells without recalculating or changing the source workbook."""
    with ZipFile(path) as book:
        wb = ET.fromstring(book.read("xl/workbook.xml"))
        relationships = ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
        targets = {r.attrib["Id"]: r.attrib["Target"] for r in relationships}
        shared = []
        if "xl/sharedStrings.xml" in book.namelist():
            shared = ["".join(t.text or "" for t in si.findall(".//m:t", NS))
                      for si in ET.fromstring(book.read("xl/sharedStrings.xml")).findall("m:si", NS)]
        sheet = next(s for s in wb.find("m:sheets", NS) if s.attrib["name"] == name)
        target = targets[sheet.attrib[f"{{{NS['r']}}}id"]].lstrip("/")
        target = target if target.startswith("xl/") else "xl/" + target
        result = {}
        for row in ET.fromstring(book.read(target)).findall(".//m:sheetData/m:row", NS):
            cells = {}
            for cell in row.findall("m:c", NS):
                value = cell.find("m:v", NS)
                inline = cell.find("m:is", NS)
                if value is not None:
                    content = shared[int(value.text)] if cell.attrib.get("t") == "s" else value.text or ""
                else:
                    content = "".join(t.text or "" for t in inline.findall(".//m:t", NS)) if inline is not None else ""
                cells["".join(ch for ch in cell.attrib["r"] if ch.isalpha())] = content
            result[int(row.attrib["r"])] = cells
        return result


def _hail_calls() -> dict[str, tuple[str, str]]:
    rows = _sheet_rows(ROOT / HAIL_BOOK, "Hail_Solar_Coverage")
    expected = {15: "inverters", 18: "collection"}
    for number, key in expected.items():
        row = rows[number]
        term = "COMBINER_BOX" if key == "inverters" else "CABLE_DC"
        if term not in row.get("B", "") or "DR≈0" not in row.get("C", ""):
            raise BuildError(f"Hail workbook coverage row {number} changed; check Team view mapping")
    return {"inverters": (rows[15]["C"], HAIL_BOOK + " · Hail_Solar_Coverage!C15"),
            "collection": (rows[18]["C"], HAIL_BOOK + " · Hail_Solar_Coverage!C18")}


def _verified_workbook_notes() -> dict[tuple[str, str], tuple[str, str]]:
    """Guard the row references used when the catalogue has no direct match."""
    tc = _sheet_rows(ROOT / TC_SOLAR_BOOK, "Value_Crosswalk")
    # grounding is priced inside the power conversion and collection unit (parts.SPANS); guard that filing
    if tc[9].get("C") != "SOLAR_VALUE_009_GROUNDING" or tc[9].get("H") != "PV_POWER_CONVERSION_AND_COLLECTION":
        raise BuildError("Hurricane wind × solar grounding crosswalk changed; check the grounding row in parts.SPANS")
    strong = _sheet_rows(ROOT / STRONG_SOLAR_BOOK, "StrongWind_Coverage")
    for line, token in ((7, "ELECTRICAL_COLLECTION"), (8, "INVERTER_SYSTEM"), (9, "SUBSTATION"), (12, "CIVIL_INFRA")):
        if token not in strong[line].get("B", "") or not ("no v1 curve" in strong[line].get("E", "") or "DR≈0" in strong[line].get("E", "")):
            raise BuildError(f"Convective wind × solar workbook coverage row {line} changed; check Team view note")
    for (cell, _), book in UNALLOCATED_SUPPORT.items():
        for sheet in ("Value_Link",):
            text = " ".join(v for row in _sheet_rows(ROOT / book, sheet).values() for v in row.values()).upper()
            if "SUPPORT_COST" in text or "FIELDWORK" in text or "REPLACEMENT SUPPORT" in text:
                raise BuildError(f"{cell} workbook now allocates support or fieldwork; check the Team view 'cost unallocated' call")
    return WORKBOOK_NOTES


REASON_CODE = re.compile(r"\b[A-Z][A-Z0-9]+(?:_[A-Z0-9]+)+\b")


def _code_source(cell: str, code: str, artifacts: list[str]) -> str | None:
    """Link to the first line that records this reason code: the cell's own curve file first, then any file of the
    cell (current before proposed)."""
    candidates = [a for a in artifacts if a] + sorted(
        str(p.relative_to(ROOT)) for sub in ("current", "proposed")
        for p in (ROOT / "docs" / "cells" / cell / sub).glob("*") if p.suffix in (".json", ".md"))
    for path in dict.fromkeys(candidates):
        file = ROOT / path
        if file.is_file():
            for line, content in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
                if code in content:
                    return f"{path}#L{line}"
    return None


def _catalogue_source(cell: str, wording: str) -> str | None:
    """Link to the catalogue line only when it contains the displayed wording."""
    path = f"docs/cells/catalogue/{cell}.json"
    file = ROOT / path
    if file.is_file():
        for line, content in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
            if wording in content:
                return f"{path}#L{line}"
    return None


def _latest(events: list[dict]) -> dict[str, str]:
    return {team_name: event["event"] for team_name, event in _latest_events(events).items()}


def _latest_events(events: list[dict]) -> dict[str, dict]:
    latest = {}
    for event in sorted(events, key=lambda x: x["date"]):
        latest[event["team"]] = event
    return latest


def damage_calls() -> dict[tuple[str, str], str]:
    """The Damage team's latest decision on each part with no curve, {(cell, part): "no_direct_damage" | "withheld"},
    so the value split follows the team's decision over the cell's own call (a to-do keeps the earlier call)."""
    out: dict[tuple[str, str], tuple[str, int, str]] = {}
    for order, event in enumerate(load_json(REVIEW).get("events", [])):
        if event.get("kind") != "call" or event.get("team") != "Damage" or event.get("event") == "to_do" or event.get("call") not in CALLS:
            continue
        key = (event["cell"], event["id"])
        if key not in out or (event["date"], order) >= out[key][:2]:
            out[key] = (event["date"], order, event["call"])
    return {k: v[2] for k, v in out.items()}


# What a team can decide about a part with no curve (JL, 1 Dec): it takes no direct damage from this hazard, or the
# cell leaves it without a curve for a stated reason ("withheld", which is not zero).
# what was done for a part with no curve, in the order the note's label reads
NOTE_STATUS = ("not_looked", "named", "searched", "found", "deferred", "no_damage", "elsewhere")
CALLS = ("no_direct_damage", "withheld")
CALL_WORDS = {"no_direct_damage": "no direct damage", "withheld": "no curve, withheld"}


def _agreed_call(events: list[dict]) -> bool:
    """Both teams' latest entries accept the same no-curve call."""
    latest = _latest_events(events)
    return len(latest) == 2 and len({e.get("call") for e in latest.values()}) == 1 and \
        next(iter(latest.values())).get("call") in CALLS


def _color(events: list[dict], has_curve: bool) -> str:
    """Either team's latest `wrong` or `problem` → red, "flagged" (JL, 1 Dec: a reported problem is flagged too).
    Both teams `accepted` → green. Both teams accepting, with at least one `accepted_with_condition`,
    → green with a condition marker (JL, 1 Dec)."""
    if not events:
        return "white"
    latest = _latest(events)
    states = set(latest.values())
    if states & {"wrong", "problem"}:
        return "red"
    if len(latest) == 2 and states <= {"accepted", "accepted_with_condition"}:
        return "green" if has_curve or _agreed_call(events) else "yellow"
    return "yellow"


def _conditional(events: list[dict], color: str) -> bool:
    """Green with at least one team's acceptance carrying a condition: shown with the condition marker."""
    return color == "green" and "accepted_with_condition" in _latest(events).values()


ACCEPTS = ("accepted", "accepted_with_condition")


def _waiting(events: list[dict], held: dict | bool | None) -> str:
    """Which side a yellow target is waiting on, from each team's latest entry. `held` is the status override that
    reopened the target, if any."""
    if held:
        version = isinstance(held, dict) and (held.get("review_type") or "").lower() == "version update"
        return "reopened · new curve version" if version else "reopened for review"
    latest = _latest(events)
    if latest.get("Damage") == "to_do":
        return f"Damage: {TO_DO_WORDS}"
    accepted = {team_name for team_name, state in latest.items() if state in ACCEPTS}
    if len(accepted) == 1:
        side = next(iter(accepted))
        other = "Hazard" if side == "Damage" else "Damage"
        call = _latest_events(events)[side].get("call")
        if call in CALL_WORDS:
            return f"{side}: {CALL_WORDS[call]} · {other} not yet"
        return f"{side} accepted · {other} review open"
    if not latest:
        return "Damage cell review only"
    return "one team entered" if len(latest) == 1 else "both teams reviewing"


def _building_review(cell_review: dict | None, building: str, entry_id: str) -> dict | None:
    """A real-estate tile shows its own building type's assessment when the cell records one per building."""
    assessment = (cell_review or {}).get("assessment") or {}
    by_building = assessment.get("by_building")
    if not by_building:
        return cell_review
    if building not in by_building:
        raise BuildError(f"Team cell review for {entry_id} has no assessment for building {building}")
    scoped = {k: v for k, v in assessment.items() if k != "by_building"} | by_building[building] | {"scope": building}
    return {**cell_review, "assessment": scoped}


def _summary(rows: list[dict], cell_review: dict | None = None) -> dict:
    counted = [r for r in rows if r["color"] != "not_counted"]
    denominator = sum(r["share"] or 0 for r in counted)
    green = sum(r["share"] or 0 for r in counted if r["color"] == "green")
    # No promotion from the cell review: a row nobody has entered anything on stays white (JL, 1 Dec).
    color = rollup([r["color"] for r in counted])
    return {"color": color, "rows": rows, "cell_review": cell_review,
            "agreed": sum(r["color"] == "green" for r in counted), "total": len(counted),
            "conditional": sum(r["color"] == "green" and r["condition"] for r in counted),
            "decided": sum(bool(r.get("decided")) for r in counted),
            "to_do": sum(bool(r.get("to_do")) for r in counted),
            "agreed_value": green / denominator if denominator else None,
            "problem": next((r["label"] for r in counted if r["color"] == "red"), None)}


def build(assets: dict, tiles: list[dict], library: list[dict]) -> None:
    log = load_json(REVIEW)
    workbook_notes = _verified_workbook_notes()
    cell_reviews = {item["cell"]: item for item in log.get("cell_reviews", [])}
    if len(cell_reviews) != len(log.get("cell_reviews", [])):
        raise BuildError("Duplicate cell-level Team review")
    events = defaultdict(list)
    for event in log["events"]:
        if event["team"] not in ("Damage", "Hazard") or event["kind"] not in ("curve", "call") or event["event"] not in EVENTS:
            raise BuildError("Invalid Team view event")
        # every conditional acceptance says what the condition is and why (JL, 2026-12-01)
        if event["event"] == "accepted_with_condition" and not all(
                isinstance(event.get(k), str) and event[k].strip() for k in ("condition", "discussion")):
            raise BuildError(f"Team view event accepted_with_condition needs a condition and a discussion (why): "
                             f"{event['cell']} {event['id']}")
        if event["kind"] == "call" and event.get("call") not in CALLS and event["event"] != "to_do":
            raise BuildError(f"Team view call entry needs call: one of {CALLS}: {event['cell']} {event['id']}")
        events[(event["cell"], event["kind"], event["id"])].append(event)
    used_calls = set()
    overrides = {}
    override_items = {}
    for item in log.get("status_overrides", []):
        if item["kind"] != "curve" or item["status"] != "in_review":
            raise BuildError("Invalid Team view status override")
        key = (item["cell"], item["kind"], item["id"])
        if key in overrides:
            raise BuildError(f"Duplicate Team view status override: {key}")
        overrides[key] = "yellow"
        override_items[key] = item
    used_overrides = set()
    # what was done for each part with no curve (hand-written from the cell's write-up and the 30 Nov reviews)
    notes = {}
    for item in log.get("no_curve_notes", []):
        key = (item["cell"], item["part"])
        if item.get("status") not in NOTE_STATUS or not str(item.get("cell_says") or "").strip() or key in notes:
            raise BuildError(f"Invalid or duplicate no-curve note: {key}")
        notes[key] = {k: item[k] for k in ("status", "cell_says", "source", "review", "review_source", "checked") if item.get(k)}
    used_notes = set()
    hail = _hail_calls()
    by_cell = defaultdict(list)
    reference_of = {}
    for aslug, asset in assets.items():
        for sub in asset["subcomponents"]:
            by_cell[sub["entry_id"]].append(sub)
            reference_of[sub["entry_id"]] = (aslug, asset.get("reference"))
    for tile in tiles:
        if tile["status"] == "gap":
            continue
        cell_review = cell_reviews.get(tile["entry_id"])
        rows = []
        for sub in by_cell[tile["entry_id"]]:
            curves = []
            for cid in sub["curve_ids"]:
                key = (tile["entry_id"], "curve", cid)
                if key in overrides:
                    used_overrides.add(key)
                reviewed_color = _color(events[key], True)
                review_basis = "cell" if reviewed_color == "white" and cell_review and key not in overrides else None
                curve_color = "red" if reviewed_color == "red" else overrides.get(key, "yellow" if review_basis else reviewed_color)
                curves.append({"id": cid, "color": curve_color,
                               "condition": _conditional(events[key], curve_color),
                               "waiting": _waiting(events[key], override_items.get(key)) if curve_color == "yellow" else None,
                               "review_basis": review_basis,
                               "source": next((c["artifact"] for c in sub.get("construction", []) if c["curve_id"] == cid), None),
                               # the curve exists, but Hazard's model never runs it (hazard_use.for_cell): why, or None
                               "not_run": next((_not_used(c, cid) for c in sub.get("construction", []) if c["curve_id"] == cid), None)})
            gap = sub.get("gap") or {}
            if sub["entry_id"] == "hail_solar" and sub["key"] in hail:
                wording, source = hail[sub["key"]]
            elif curves:
                wording = next((c["part"] for c in sub.get("construction", []) if c.get("part")), sub["label"])
                source = curves[0]["source"]
            elif sub["entry_id"] == "hail_solar" and sub["key"] == "grounding":
                wording, source = "not mentioned", None
            elif sub["entry_id"] == "hail_solar" and sub["key"] == "support":
                wording, source = "Module hardware plus all general replacement fieldwork", HAIL_DOSSIER + "#L842"
            elif sub["entry_id"] == "flood_solar" and sub["key"] == "support":
                wording = "Replacement fieldwork is not allocated to a flood curve in the workbook's Value_Link sheet"
                source = "docs/cells/flood_solar/current/damage_curve_records_v1_0_flood_solar.xlsx · Value_Link!K5"
            elif sub["entry_id"] == "hail_solar" and sub["key"] in ("mounting", "foundations", "substation", "scada", "civil"):
                wording = gap.get("own_words") or "unknown"
                source = _catalogue_source(sub["entry_id"], wording)
            elif sub["cell_state"] == "not_named":
                wording, source = workbook_notes.get(
                    (sub["entry_id"], sub["key"]),
                    ("No row-specific treatment in dashboard catalogue", f"docs/cells/catalogue/{sub['entry_id']}.json"),
                )
            else:
                wording = gap.get("own_words") or "unknown"
                source = _catalogue_source(sub["entry_id"], wording) or (gap.get("source") or {}).get("path")
            reason_codes = list(dict.fromkeys(REASON_CODE.findall(wording))) if not curves else []
            # the table shows a few words; the full reason (or the cell's own words) stays in the hover
            short = None if curves else plain_short(reason_codes) if reason_codes else plain_words_short(wording)
            if reason_codes:
                # the cell's own codes, said in plain words (plain_reasons), linked to the line that records them
                wording = (gap.get("reason") or wording).replace("The cell has no curve for this part. ", "")
                artifacts = list(dict.fromkeys(c.get("artifact") for s2 in by_cell[tile["entry_id"]]
                                               for c in s2.get("construction", []) if c.get("artifact")))
                source = _code_source(sub["entry_id"], reason_codes[0], artifacts) or source
            if curves:
                damage_call = "has_curve"
            elif sub.get("cost_follows"):
                damage_call = "cost_follows"
            elif ((sub["key"] == "support" and (sub["entry_id"] == "flood_solar" or sub["cell_state"] == "withheld"))
                  or (sub["key"] == "fieldwork" and sub["cell_state"] in ("no_curve", "withheld"))
                  or (sub["entry_id"], sub["key"]) in UNALLOCATED_SUPPORT):
                damage_call = "cost_unallocated"
            elif gap.get("no_direct_damage") or (sub["entry_id"] == "hail_solar" and sub["key"] == "collection"):
                damage_call = "no_direct_damage"
            elif "not a damaged part" in (gap.get("own_words") or ""):
                damage_call = "not_damage_unit"
            elif sub["cell_state"] == "partial":
                damage_call = "partly_covered"
            elif sub["cell_state"] == "not_named":
                damage_call = "unknown"
            else:
                damage_call = "possible_no_curve"
            condition = False
            waiting = None
            if damage_call in ("cost_follows", "cost_unallocated"):
                color = "not_counted"
                review_basis = None
            elif curves:
                color = rollup([c["color"] for c in curves])
                review_basis = "cell" if all(c["review_basis"] == "cell" for c in curves) else None
                condition = color == "green" and any(c["condition"] for c in curves)
                labels = {c["waiting"] for c in curves if c["color"] == "yellow"}
                waiting = labels.pop() if color == "yellow" and len(labels) == 1 else None
            else:
                # A part with no curve takes its colour from its own call entries only, never from the cell review.
                call_events = events[(tile["entry_id"], "call", sub["key"])]
                used_calls.add((tile["entry_id"], "call", sub["key"]))
                color = _color(call_events, False)
                review_basis = None
                condition = _conditional(call_events, color)
                waiting = _waiting(call_events, False) if color == "yellow" else None
            rows.append({"key": sub["key"], "label": sub["label"], "share": sub["share"], "wording": wording, "short": short,
                         "source": source, "damage_call": damage_call, "color": color, "condition": condition,
                         "waiting": waiting, "reason_codes": reason_codes, "review_basis": review_basis, "curves": curves,
                         # a no-curve decision one team has entered and the other has not (counted apart from curves in review)
                         "decided": bool(not curves and color == "yellow" and waiting and ": " in waiting
                                         and TO_DO_WORDS not in waiting),
                         "to_do": bool(not curves and color == "yellow" and waiting and TO_DO_WORDS in waiting),
                         "done": None if curves else notes.get((tile["entry_id"], sub["key"]))})
            if not curves and (tile["entry_id"], sub["key"]) in notes:
                used_notes.add((tile["entry_id"], sub["key"]))
        tile["team"] = _summary(rows, cell_review)
        tile["team"]["value_basis"] = _value_basis(*reference_of.get(tile["entry_id"], (None, None)), by_cell[tile["entry_id"]])
    by_id = {t["entry_id"]: t.get("team") for t in tiles}
    for cat in library:
        for row in cat["types"]:
            for t in row["tiles"].values():
                if t["entry_id"] in by_id:
                    team = by_id[t["entry_id"]]
                    if team and t.get("building"):
                        building = t["building"].lower()
                        scoped = [r for r in team["rows"] if r["key"].split(":", 1)[0] == building]
                        if not scoped:
                            raise BuildError(f"No Team rows for {t['entry_id']} building {building}")
                        team = {**_summary(scoped, _building_review(team.get("cell_review"), building, t["entry_id"])),
                                "value_basis": team.get("value_basis")}
                    t["team"] = team
    for tile in tiles:
        tile.pop("team", None)
    if stray := {k for k in events if k[1] == "call"} - used_calls:
        raise BuildError(f"Team view call entries name no counted part without a curve: {sorted(stray)[:5]}")
    if stray_notes := notes.keys() - used_notes:
        raise BuildError(f"No-curve notes for parts that have a curve or do not exist: {sorted(stray_notes)}")
    if unknown := overrides.keys() - used_overrides:
        raise BuildError(f"Team view status override names no curve: {sorted(unknown)}")
