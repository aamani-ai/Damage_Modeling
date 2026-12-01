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
