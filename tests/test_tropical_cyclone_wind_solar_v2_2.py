"""Hurricane × solar model v2.2: above the approved range (x > 2) the event is counted and held at DR(2).

Decision 8 of the cell's decision log (JL, 2026-12-16), row TCWS2-P002. Model v2.1 rejected these requests.
"""

import json
import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts/reference_helpers"))

import tropical_cyclone_wind_solar_v2_1_curve_eval as v21  # noqa: E402
import tropical_cyclone_wind_solar_v2_2_curve_eval as v22  # noqa: E402
from build_tropical_cyclone_wind_solar_v2_1_package import (  # noqa: E402
    direct_gsu_request,
    full_fixed_request,
    full_tracker_request,
)
from build_tropical_cyclone_wind_solar_v2_2_release import gust_request  # noqa: E402

CELL = ROOT / "docs/cells/tropical_cyclone_wind_solar"
CURRENT = json.loads(
    (CELL / "current/tropical_cyclone_wind_solar__model_v2_2__docs_r1__curve_artifact.json").read_text()
)
ARCHIVED = json.loads(
    (
        CELL / "archive/model_v2_1__docs_r2/tropical_cyclone_wind_solar__model_v2_1__docs_r2__curve_artifact.json"
    ).read_text()
)


def plant(output):
    return {
        scenario: values["physical_replacement_dr"]
        for scenario, values in output["physical_damage_assembly"]["scenario_results"].items()
    }


def test_each_scenario_is_held_at_its_own_dr2():
    edge = plant(v22.evaluate_damage_call(CURRENT, full_fixed_request(2.0, 2.0)))
    assert {key: round(value, 2) for key, value in edge.items()} == {
        "lower_resistance": 0.94,
        "central_screening": 0.80,
        "upper_resistance": 0.58,
    }
    for x in (2.0001, 2.5, 3.0, 50.0):
        assert plant(v22.evaluate_damage_call(CURRENT, full_fixed_request(x, x))) == edge


def test_a_held_event_keeps_its_real_x_and_carries_the_flag_and_the_lower_bound_label():
    output = v22.evaluate_damage_call(CURRENT, full_fixed_request(2.6, 2.6))
    emit = output["damage_emit"]
    for axis in ("array_axis", "site_facility_axis"):
        used = emit["hazard_input_used"][axis]
        assert used["axis_value"] == 2.6
        assert used["evaluated_axis_value"] == 2.0
        assert used["range_flag_label"] == "above approved range, held at DR(2)"
    for flags in (emit["input_quality"]["limitation_flags"], output["physical_damage_assembly"]["limitation_flags"]):
        assert "ABOVE_APPROVED_RANGE_HELD_AT_DR2" in flags
        assert "LOWER_BOUND_UNDER_APPROVED_CURVE" in flags


def test_inside_the_range_nothing_is_flagged_and_the_numbers_are_model_v2_1s():
    for x in (0.0, 0.64, 1.0, 1.44, 2.0):
        new = v22.evaluate_damage_call(CURRENT, full_fixed_request(x, x))
        old = v21.evaluate_damage_call(ARCHIVED, full_fixed_request(x, x))
        assert plant(new) == plant(old)
        assert "ABOVE_APPROVED_RANGE_HELD_AT_DR2" not in new["damage_emit"]["input_quality"]["limitation_flags"]


def test_model_v2_1_still_rejects_above_2_after_model_v2_2_ran():
    v22.evaluate_damage_call(CURRENT, full_fixed_request(2.5, 2.5))
    with pytest.raises(v22.EVALUATION_ERRORS) as error:
        v21.evaluate_damage_call(ARCHIVED, full_fixed_request(2.5, 2.5))
    assert error.value.code == "AXIS_OUTSIDE_VALID_RANGE"
    with pytest.raises(v22.EVALUATION_ERRORS) as error:
        v21.evaluate_damage_call(ARCHIVED, direct_gsu_request(2.1))
    assert error.value.code == "SITE_AXIS_OUTSIDE_VALID_RANGE"


def test_tracker_axis_and_negative_demand_are_still_rejected():
    for request, code in (
        (full_tracker_request(2.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE"),
        (full_fixed_request(-0.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE"),
        (direct_gsu_request(-0.1), "SITE_AXIS_OUTSIDE_VALID_RANGE"),
    ):
        with pytest.raises(v22.EVALUATION_ERRORS) as error:
            v22.evaluate_damage_call(CURRENT, request)
        assert error.value.code == code


def test_gust_ratios_0p8_and_1p2_are_squared():
    """HWS-2 (Hazard review, 2 Dec 2026): tests where an unsquared ratio gives a different answer."""
    for ratio in (0.8, 1.2):
        from_gusts = v22.evaluate_damage_call(CURRENT, gust_request(ratio))
        assert math.isclose(
            from_gusts["damage_emit"]["hazard_input_used"]["array_axis"]["axis_value"], ratio**2, rel_tol=1e-12
        )
        squared = plant(v22.evaluate_damage_call(CURRENT, full_fixed_request(ratio**2, ratio**2)))
        unsquared = plant(v22.evaluate_damage_call(CURRENT, full_fixed_request(ratio, ratio)))
        assert math.isclose(plant(from_gusts)["central_screening"], squared["central_screening"], rel_tol=1e-9)
        assert abs(unsquared["central_screening"] - squared["central_screening"]) > 0.03


def test_the_curve_never_decreases_so_a_held_value_is_a_lower_bound_under_the_curve():
    previous = None
    for step in range(0, 41):
        current = plant(v22.evaluate_damage_call(CURRENT, full_fixed_request(step / 20, step / 20)))
        if previous:
            assert all(current[key] >= previous[key] for key in current)
        previous = current


def test_changelog_and_index_name_model_v2_2_and_keep_v2_1_reachable():
    changelog = json.loads((CELL / "CHANGELOG.json").read_text())
    index = json.loads((ROOT / "docs/contracts/machine_readable_artifact_index.json").read_text())
    entry = next(item for item in index["artifacts"] if item["cell_id"] == "tropical_cyclone_wind_solar")
    assert changelog["current_pin"] == entry["consumer_pin"] == "tropical_cyclone_wind_solar@model_v2_2__docs_r1"
    assert changelog["entries"][0]["runtime_behavior_changed"] is True
    for item in changelog["entries"]:
        assert (ROOT / item["artifact_path"]).exists(), item["consumer_pin"]
