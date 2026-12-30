"""Team view colours and checks for accepted_with_condition (JL, 2026-12-01)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "dashboard"))
from dashboard_build import team  # noqa: E402


def ev(team_name, event, date="2026-12-01"):
    return {"team": team_name, "event": event, "date": date}


def test_conditional_acceptance_by_both_teams_is_green_with_the_marker():
    events = [ev("Damage", "accepted_with_condition"), ev("Hazard", "accepted")]
    color = team._color(events, True)
    assert color == "green" and team._conditional(events, color)


def test_one_team_only_stays_yellow_without_the_marker():
    events = [ev("Damage", "accepted_with_condition")]
    color = team._color(events, True)
    assert color == "yellow" and not team._conditional(events, color)


def test_latest_event_wins_and_wrong_still_wins():
    events = [ev("Damage", "accepted_with_condition", "2026-11-30"), ev("Damage", "accepted", "2026-12-02"), ev("Hazard", "accepted")]
    color = team._color(events, True)
    assert color == "green" and not team._conditional(events, color)
    assert team._color([ev("Damage", "accepted_with_condition"), ev("Hazard", "wrong")], True) == "red"


def test_a_reported_problem_is_flagged_red():
    assert team._color([ev("Damage", "problem")], True) == "red"
    assert team._color([ev("Damage", "problem"), ev("Hazard", "review_started")], True) == "red"
    assert team._color([ev("Damage", "problem", "2026-11-19"), ev("Damage", "accepted", "2026-12-02"), ev("Hazard", "accepted")], True) == "green"


def test_every_logged_conditional_acceptance_states_its_condition_and_why():
    import json
    log = json.loads(team.REVIEW.read_text())
    bad = [(e["cell"], e["id"]) for e in log["events"] if e["event"] == "accepted_with_condition"
           and not all(isinstance(e.get(k), str) and e[k].strip() for k in ("condition", "discussion"))]
    assert bad == []


def test_yellow_says_which_side_it_waits_on():
    assert team._waiting([ev("Damage", "accepted"), ev("Hazard", "review_started")], False) == "Damage accepted · Hazard review open"
    assert team._waiting([ev("Hazard", "accepted_with_condition")], False) == "Hazard accepted · Damage review open"
    assert team._waiting([ev("Damage", "accepted"), ev("Hazard", "accepted")], {"review_type": "Version update"}) == "reopened · new curve version"
    assert team._waiting([], False) == "Damage cell review only"
    assert team._waiting([ev("Hazard", "review_started")], False) == "one team entered"


def test_a_part_without_curve_or_entry_is_not_in_review():
    assert team._color([], False) == "white"
    summary = team._summary([{"key": "civil", "share": 0.1, "color": "white", "condition": False}])
    assert summary["color"] == "white"


def test_a_no_curve_decision_needs_both_teams_on_the_same_call():
    def call(team_name, event, value, date="2026-12-01"):
        return {"team": team_name, "event": event, "date": date, "call": value}
    damage = call("Damage", "accepted", "withheld", "2026-08-14")
    assert team._color([damage], False) == "yellow"
    assert team._waiting([damage], None) == "Damage: no curve, withheld · Hazard not yet"
    assert team._waiting([call("Damage", "accepted", "no_direct_damage")], None) == "Damage: no direct damage · Hazard not yet"
    assert team._color([damage, call("Hazard", "accepted", "withheld")], False) == "green"
    assert team._color([damage, call("Hazard", "accepted", "no_direct_damage")], False) == "yellow"


def test_the_team_table_gives_the_no_curve_reason_in_a_few_words():
    from dashboard_build.plain_reasons import short
    assert short(["NO_RUNTIME_CURVE_FOR_PATHWAY_UNIT"]) == "No reason given."
    assert short(["NO_RUNTIME_CURVE_FOR_PATHWAY_UNIT", "GEOMETRY_SCREENED_NOT_UNIVERSAL_ZERO"]) == "Usually above the water, but not always."
    assert short(["WIND_SPECIFIC_EQUIPMENT_DECOMPOSITION_REQUIRED", "ELECTRICAL_VALUE_SPLIT_REQUIRED"]) == "Parts not split out yet; electrical value not split by part."


def test_a_part_explained_in_the_cells_own_words_gets_a_few_words_too():
    from dashboard_build.plain_reasons import short_words
    assert short_words("Inverters, substation, foundations, civil works and drainage (treated as no direct hail damage by coverage decision; no curve)") == "Hail does no direct damage."
    # wildfire × solar: the support share is priced by a judgment rule, so the row says so (evidence-tier review, J1 coverage note)
    assert short_words("Replacement support and fieldwork: no own curve; allocated once at the aggregate direct-and-civil damage ratio (T4 rule)") == "priced on expert judgment (T4 rule)"
    assert short_words("Civil works: roads, access and fencing (reviewed in the write-up; no curve)") == "No reason given."
    assert short_words("PV modules") is None


def test_every_no_curve_note_has_a_known_status_and_says_something():
    import json
    log = json.loads((Path(__file__).resolve().parents[1] / "dashboard/data/team_review.json").read_text())
    notes = log.get("no_curve_notes", [])
    assert notes
    assert all(n["status"] in team.NOTE_STATUS and n["cell_says"].strip() for n in notes)
    assert len({(n["cell"], n["part"]) for n in notes}) == len(notes)
    # a review line always names where it comes from
    assert all(n.get("review_source") for n in notes if n.get("review"))


def test_a_part_nobody_researched_is_a_damage_to_do_not_a_decision():
    todo = {"team": "Damage", "event": "to_do", "date": "2026-12-01", "call": "withheld"}
    assert team._color([todo], False) == "yellow"
    assert team._waiting([todo], None) == "Damage: to do · not researched"
    # a later Hazard acceptance does not turn an unresearched part green
    assert team._color([todo, {"team": "Hazard", "event": "accepted", "date": "2026-12-02", "call": "withheld"}], False) == "yellow"


def test_every_link_in_a_note_or_entry_points_at_a_file_or_folder_that_exists():
    import json, re
    root = Path(__file__).resolve().parents[1]
    log = json.loads((root / "dashboard/data/team_review.json").read_text())
    texts = [n.get(k, "") for n in log.get("no_curve_notes", []) for k in ("cell_says", "review")]
    texts += [e.get("discussion") or "" for e in log["events"]]
    paths = [m.group(1).split("#")[0] for t in texts for m in re.finditer(r"\]\((docs/[^)\s]+)\)", t)]
    assert paths
    assert all((root / p).exists() for p in paths), [p for p in paths if not (root / p).exists()]


def test_a_curve_hazard_leaves_out_is_not_counted_as_priced():
    from dashboard_build.parts import value_split
    not_run = {"production_use": {"hazard": {"excluded": {"FS_FOUND": "velocity axis not carried"}}}}
    subs = [{"key": "foundations", "share": 0.035, "cell_state": "curve", "failure_unit_ids": ["FS_FOUND"], "construction": [not_run]},
            {"key": "inverters", "share": 0.045, "cell_state": "curve", "failure_unit_ids": ["FS_INV"], "construction": [not_run]}]
    split = value_split(subs, None)
    assert round(split["not_run"], 3) == 0.035 and round(split["priced"], 3) == 0.045
    assert split["rows"] == {"foundations": "not_run", "inverters": "priced"}


def test_hazards_stand_in_curves_are_read_from_its_code():
    import pytest
    from dashboard_build import hazard_use
    if hazard_use.hazard_main.repo() is None:
        pytest.skip("no Hazard_modeling checkout with origin/main")
    found = hazard_use.stand_ins("tropical_cyclone_wind_solar")
    if not found:
        pytest.skip("Hazard's main no longer names a stand-in for hurricane × solar")
    # the tracker units run as the fixed-tilt response, and the satellite-data unit is inactive
    assert "fixed-tilt module field" in found["PV_TRACKER_MODULE_FIELD"]
    assert "fixed-tilt support structure" in found["PV_TRACKER_SBOS_ASSEMBLY"]
    assert "inactive" in found["PV_PERRY_GROUND_FIXED_VISIBLE_MODULE_HARDWARE_SOURCE_UNIT"]
    assert "PV_FIXED_TILT_MODULE_FIELD" not in found and hazard_use.stand_ins("flood_solar") == {}


def test_each_building_is_compared_with_the_flood_version_its_layer_uses():
    """The warehouse layer keeps flood model v1.0 (one curve) and the office and house layers use v1.1: that split is
    intended and is not a difference. A curve that no version in use supplies, or one whose numbers differ, still is."""
    from dashboard_build import hazard_use
    cell = hazard_use.ROOT / "docs/cells/flood_real_estate"
    artifact = next((cell / "current").glob("*curve_artifact.json"))
    use = hazard_use.for_cell("flood_real_estate", str(artifact.relative_to(hazard_use.ROOT)))
    assert use["state"] == "used" and use["differences"] == [], use["differences"]
    assert any("from another version the layers use" in line for line in use["sentences"])
    warehouse_only = {"records": {"warehouse": {"knots": [0, 1]}}}
    shown = {"records": {"warehouse": {"knots": [0, 1]}, "office": {"knots": [0, 2]}}}
    assert hazard_use._loss_diff(warehouse_only, shown, frozenset({"office"})) == []
    assert "drops 1 curve" in hazard_use._loss_diff(warehouse_only, shown)[0]
    changed = {"records": {"warehouse": {"knots": [0, 9]}}}
    assert "different parameters" in hazard_use._loss_diff(changed, shown, frozenset({"office"}))[0]


def test_battery_wildfire_repair_sensitivity_curves_are_read_as_not_run():
    import pytest
    from dashboard_build import hazard_use
    if hazard_use.hazard_main.repo() is None:
        pytest.skip("no Hazard_modeling checkout")
    ids = ("BWF01_ENC_approved_replacement_electronics_ordinal", "BWF01_ENC_noncell_repair_sensitivity_electronics_ordinal",
           "BWF01_PCS_ELECTRONICS")
    found = hazard_use.curve_stand_ins("wildfire_bess", ids)
    if not found:
        pytest.skip("Hazard's battery wildfire scenarios not found on any ref")
    assert set(found) == {"BWF01_ENC_noncell_repair_sensitivity_electronics_ordinal"}


def test_a_shared_value_line_hazard_prices_none_of_is_not_partly_priced():
    from dashboard_build.parts import value_split
    unused = {"production_use": {"hazard": {"unused": "No map layer in Hazard uses this cell yet"}}}
    subs = [{"key": "collection", "share": 0.044, "cell_state": "withheld"},
            {"key": "gsu", "share": None, "cell_state": "curve", "failure_unit_ids": ["GSU"], "construction": [unused]}]
    split = value_split(subs, [["collection", "gsu"]])
    assert round(split["not_run"], 3) == 0.044 and split["partly"] == 0


def test_the_damage_teams_call_on_a_no_curve_part_sets_its_value_split():
    from dashboard_build.parts import value_split
    subs = [{"key": "inverters", "share": 0.045, "cell_state": "gap", "gap": {"no_direct_damage": True}, "team_call": "withheld"},
            {"key": "foundations", "share": 0.035, "cell_state": "gap", "gap": {"no_direct_damage": True}, "team_call": "no_direct_damage"},
            {"key": "rotor", "share": 0.2, "cell_state": "withheld", "team_call": "no_direct_damage"}]
    split = value_split(subs, None)
    assert split["rows"] == {"inverters": "not_priced", "foundations": "no_damage", "rotor": "no_damage"}
