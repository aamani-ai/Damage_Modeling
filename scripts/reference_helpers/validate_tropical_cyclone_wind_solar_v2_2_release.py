#!/usr/bin/env python3
"""Validate the canonical TC-wind x solar model v2.2/docs r1 release.

Model v2.2 changes one rule: demand above the approved range (x > 2) on the fixed-tilt array axis and the
site-facility axis is counted, held at DR(2) and flagged. This validator proves that nothing else changed
against the archived model v2.1/docs r2 release, and that the new rule does what decision 8 says.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
CELL = ROOT / "docs/cells/tropical_cyclone_wind_solar"
PRIOR = CELL / "archive/model_v2_1__docs_r2"
CURRENT = CELL / "current"
PRIOR_STEM = "model_v2_1__docs_r2"
STEM = "model_v2_2__docs_r1"
PRIOR_ARTIFACT = PRIOR / f"tropical_cyclone_wind_solar__{PRIOR_STEM}__curve_artifact.json"
ARTIFACT = CURRENT / f"tropical_cyclone_wind_solar__{STEM}__curve_artifact.json"
CAPABILITY = CURRENT / f"tropical_cyclone_wind_solar__{STEM}__capability.json"
KATS = CURRENT / f"known_answer_tests_tropical_cyclone_wind_solar__{STEM}.json"
PARAMETERS = CURRENT / f"PARAMETER_TIER_TABLE_tropical_cyclone_wind_solar__{STEM}.csv"
INDEX = ROOT / "docs/contracts/machine_readable_artifact_index.json"
CHANGELOG = CELL / "CHANGELOG.json"
SCHEMA_DIR = ROOT / "docs/contracts/schemas"

PRIOR_SHA = "2fbc34fbf8f91df408fe1b3c8d01d260d013119cbcba594b6a9a60044cd2113e"
PRIOR_CODE = "TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_1"
CODE = "TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_2"
# Decision 8: each scenario is held at its own DR(2); fixed tilt, both axes held.
DR2_ROUNDED = {"lower_resistance": 0.94, "central_screening": 0.80, "upper_resistance": 0.58}
SCENARIOS = tuple(DR2_ROUNDED)

sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts/reference_helpers"))
import tropical_cyclone_wind_solar_v2_1_curve_eval as v21  # noqa: E402
import tropical_cyclone_wind_solar_v2_2_curve_eval as evaluator  # noqa: E402
import tropical_cyclone_wind_solar_v2_curve_eval as v20  # noqa: E402
from build_tropical_cyclone_wind_solar_v2_1_package import (  # noqa: E402
    direct_gsu_request,
    full_fixed_request,
    full_tracker_request,
)
from build_tropical_cyclone_wind_solar_v2_2_release import (  # noqa: E402
    direct_fixed_module_request,
    gust_request,
)
import build_tropical_cyclone_wind_solar_v2_package as v20_builder  # noqa: E402


class ValidationFailure(AssertionError):
    pass


class Checks:
    count = 0


def require(condition: bool, message: str) -> None:
    Checks.count += 1
    if not condition:
        raise ValidationFailure(message)


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _json_differences(left: Any, right: Any, path: str = "") -> list[str]:
    if type(left) is not type(right):
        return [path]
    differences: list[str] = []
    if isinstance(left, dict):
        for key in sorted(set(left) | set(right)):
            child = f"{path}/{key}"
            if key not in left or key not in right:
                differences.append(child)
            else:
                differences.extend(_json_differences(left[key], right[key], child))
        return differences
    if isinstance(left, list):
        if len(left) != len(right):
            differences.append(f"{path}/length")
        for index, (left_item, right_item) in enumerate(zip(left, right)):
            differences.extend(_json_differences(left_item, right_item, f"{path}/{index}"))
        return differences
    return [] if left == right else [path]


def _as_prior(value: Any) -> Any:
    """Rewrite the v2.2 release identity back to v2.1 so the two outputs can be compared exactly."""
    if isinstance(value, dict):
        return {key: _as_prior(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_as_prior(item) for item in value]
    if value == CODE:
        return PRIOR_CODE
    if isinstance(value, str):
        return (
            value.replace(STEM, PRIOR_STEM)
            .replace("model_v2_2__docs_r1", PRIOR_STEM)
            .replace("model v2.2", "model v2.1")
            .replace("docs r1", "docs r2")
        )
    return value


def _kat_equal(actual: Any, expected: Any) -> bool:
    """Exact for everything but float leaves, which compare within rel 1e-9 / abs 1e-12 (platform libm)."""
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and actual.keys() == expected.keys()
            and all(_kat_equal(actual[key], value) for key, value in expected.items())
        )
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(_kat_equal(got, want) for got, want in zip(actual, expected))
        )
    if isinstance(expected, float) or isinstance(actual, float):
        return (
            all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (actual, expected))
            and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-12)
        )
    return actual == expected


def _plant(output: Mapping[str, Any]) -> dict[str, float]:
    return {
        scenario: values["physical_replacement_dr"]
        for scenario, values in output["physical_damage_assembly"]["scenario_results"].items()
    }


def _rejects(module: Any, artifact: Mapping[str, Any], request: Mapping[str, Any], code: str) -> bool:
    try:
        module.evaluate_damage_call(artifact, request)
    except evaluator.EVALUATION_ERRORS as error:
        return error.code == code
    return False


def validate_identity(prior: Mapping[str, Any], current: Mapping[str, Any], capability: Mapping[str, Any]) -> None:
    require(sha(PRIOR_ARTIFACT) == PRIOR_SHA, "archived model v2.1/docs r2 artifact bytes changed")
    require(prior["damage_code_id"] == PRIOR_CODE, "archived release identity changed")
    require(current["damage_code_id"] == CODE, "canonical damage-code identity")
    require(current["semantic_damage_model_version"] == "model v2.2", "model version")
    require(current["documentation_revision"] == "docs r1", "docs revision")
    require(current["schema_status"] == "released", "schema status")
    require(current["promotion_status"] == "released", "promotion status")
    require(current["lifecycle_state"] == "released_v2_2", "lifecycle")
    require(current["canonical_runtime_artifact"] is True, "release is not canonical")
    require(current["capability_declaration"] == capability, "embedded capability mismatch")
    require(capability["promotion_gate"]["status"] == "passed", "promotion gate not passed")
    for key in (
        "source_dossier", "source_workbook", "known_answer_tests", "source_register",
        "claim_parameter_register", "claim_supersession_map", "value_crosswalk", "screening_curve_table",
    ):
        require("/current/" in current[key] and (ROOT / current[key]).exists(), f"missing {key}: {current[key]}")


def validate_schemas(artifact: Mapping[str, Any], capability: Mapping[str, Any]) -> None:
    from jsonschema import Draft202012Validator
    from referencing import Registry, Resource

    names = (
        "curve_artifact_bundle.v3.schema.json",
        "capability_declaration.v3.schema.json",
        "damage_emit.v2.schema.json",
        "physical_damage_assembly.v1.schema.json",
        "cell_runtime_changelog.v1.schema.json",
    )
    schemas = [load(SCHEMA_DIR / name) for name in names]
    registry = Registry().with_resources(
        [(schema["$id"], Resource.from_contents(schema)) for schema in schemas if "$id" in schema]
    )
    for schema in schemas:
        Draft202012Validator.check_schema(schema)
    Draft202012Validator(schemas[1], registry=registry).validate(capability)
    Draft202012Validator(schemas[0], registry=registry).validate(artifact)
    Draft202012Validator(schemas[4], registry=registry).validate(load(CHANGELOG))
    for request in (
        full_fixed_request(1.0, 1.0),
        full_fixed_request(2.5, 2.5),
        full_fixed_request(3.0, 1.0),
        gust_request(1.5),
        full_tracker_request(1.0, 2.5),
    ):
        output = evaluator.evaluate_damage_call(artifact, request)
        Draft202012Validator(schemas[2], registry=registry).validate(output["damage_emit"])
        Draft202012Validator(schemas[3], registry=registry).validate(output["physical_damage_assembly"])
    for request in (direct_gsu_request(1.0), direct_gsu_request(2.1), direct_fixed_module_request(3.0)):
        Draft202012Validator(schemas[2], registry=registry).validate(
            evaluator.evaluate_damage_call(artifact, request)
        )
    Checks.count += 12


def validate_release_diff(prior: Mapping[str, Any], current: Mapping[str, Any]) -> None:
    """Every JSON path that differs between the two artifacts is listed here; anything else is a failure."""
    gate = "/capability_declaration/promotion_gate/required_before_canonical_use"
    annual = "/capability_declaration/consumer_annual_metrics"
    route = "/capability_declaration/pathway_capabilities/0"
    fixed = "/pathways/0/hazard_axis/architecture_input_contracts/fixed_tilt_ground_mount_tc_synthetic_t4_v1"
    tracker = "/pathways/0/hazard_axis/architecture_input_contracts/single_axis_tracker_tc_qualified_synthetic_t4_v1"
    expected = {
        "/damage_code_id",
        "/semantic_damage_model_version",
        "/documentation_revision",
        "/lifecycle_state",
        "/source_dossier",
        "/source_workbook",
        "/known_answer_tests",
        "/source_register",
        "/claim_parameter_register",
        "/value_crosswalk",
        "/screening_curve_table",
        "/derivation_rationale/model_v2_2_range_rule_revision",
        "/legacy_comparison/v2_1_to_v2_2",
        "/legacy_comparison/prior_canonical_pin",
        "/legacy_comparison/prior_canonical_artifact_sha256",
        "/evaluation_contract/above_approved_range_flags",
        "/pathways/0/hazard_axis/extrapolation_policy",
        f"{fixed}/above_range_treatment",
        f"{tracker}/above_range_treatment",
        "/pathways/0/site_facility_hazard_axis/extrapolation_policy",
        "/pathways/0/site_facility_hazard_axis/above_range_treatment",
        f"{route}/conditions/length",
        f"{route}/limitation_flags/length",
        f"{annual}/prerequisites/3",
        f"{annual}/prerequisites/length",
        f"{annual}/limitation_flags/length",
        *(f"{gate}/{index}" for index in range(4)),
    }
    actual = set(_json_differences(prior, current))
    require(actual == expected, f"unexpected v2.1-to-v2.2 artifact diff: {sorted(actual ^ expected)}")
    require(
        prior["pathways"][0]["curve_records"] == current["pathways"][0]["curve_records"],
        "curve records changed",
    )
    require(prior["value_linkage"] == current["value_linkage"], "value linkage changed")
    require(prior["emit_contract"] == current["emit_contract"], "emit contract changed")
    require(prior["failure_units"] == current["failure_units"], "failure units changed")
    require(prior["parameter_tier_table"] == current["parameter_tier_table"], "artifact tier table changed")
    for axis in (
        current["pathways"][0]["hazard_axis"],
        current["pathways"][0]["hazard_axis"]["architecture_input_contracts"][evaluator.FIXED],
        current["pathways"][0]["hazard_axis"]["architecture_input_contracts"][evaluator.TRACKER],
        current["pathways"][0]["site_facility_hazard_axis"],
    ):
        require(axis["valid_range"] == [0.0, 2.0], "the approved range itself must stay 0 to 2")
    rule = current["pathways"][0]["hazard_axis"]["architecture_input_contracts"][evaluator.FIXED][
        "above_range_treatment"
    ]
    require(rule["flag"] == evaluator.HOLD_FLAG, "hold flag missing from the fixed-tilt contract")
    require(rule["flag_label"] == "above approved range, held at DR(2)", "hold flag label")
    require(rule["result_label_text"] == "lower bound under the approved curve", "lower-bound label")
    require("interim" in rule["status"], "the hold rule must be marked interim")


def validate_supporting_tables() -> None:
    def text(folder: Path, name: str) -> str:
        return (folder / name).read_text()

    for prefix in ("SOURCE_REGISTER", "VALUE_CROSSWALK", "FULL_PLANT_SCREENING_CURVE_TABLE"):
        name = f"{prefix}_tropical_cyclone_wind_solar__{PRIOR_STEM}.csv"
        require(
            (PRIOR / name).read_bytes().replace(PRIOR_STEM.encode(), STEM.encode())
            == (CURRENT / name.replace(PRIOR_STEM, STEM)).read_bytes(),
            f"{prefix} changed beyond the release name",
        )
    supersession = "CLAIM_SUPERSESSION_MAP_tropical_cyclone_wind_solar__model_v2_0__docs_r1.csv"
    require(sha(PRIOR / supersession) == sha(CURRENT / supersession), "claim supersession map changed")

    def rows(folder: Path, name: str) -> list[dict[str, str]]:
        with (folder / name).open(newline="") as handle:
            return list(csv.DictReader(handle))

    name = f"CLAIM_PARAMETER_REGISTER_tropical_cyclone_wind_solar__{PRIOR_STEM}.csv"
    before = text(PRIOR, name).replace(PRIOR_STEM, STEM)
    after = text(CURRENT, name.replace(PRIOR_STEM, STEM))
    require(after.startswith(before), "existing claims changed")
    added = rows(CURRENT, name.replace(PRIOR_STEM, STEM))[len(rows(PRIOR, name)):]
    require([row["claim_id"] for row in added] == ["TCWS22-C001"], "exactly one new claim expected")

    name = f"PARAMETER_TIER_TABLE_tropical_cyclone_wind_solar__{PRIOR_STEM}.csv"
    before_rows = rows(PRIOR, name)
    after_rows = rows(CURRENT, name.replace(PRIOR_STEM, STEM))
    require(len(before_rows) == len(after_rows), "parameter row count changed")
    changed = [
        new["parameter"]
        for old, new in zip(before_rows, after_rows)
        if {key: value.replace(PRIOR_STEM, STEM) for key, value in old.items()} != new
    ]
    require(changed == ["TCWS2-P002 | generic demand range"], f"only TCWS2-P002 may change: {changed}")
    row = next(item for item in after_rows if item["parameter"].startswith("TCWS2-P002 "))
    require(row["tier"] == "T4_placeholder_or_expert_judgment", "TCWS2-P002 tier changed")
    require("interim" in row["status"], "TCWS2-P002 must be interim")
    for needle in ("f8b5ec3", "4f595e5", "No elicitation is on record", "not a physical limit"):
        require(needle in row["reasoning"], f"TCWS2-P002 reason lost: {needle}")
    for number in range(1, 8):
        require(f"({number})" in row["update_trigger"], f"TCWS2-P002 reopen trigger {number} missing")
    require("next model version" in row["update_trigger"], "TCWS2-P002 review point missing")


def validate_parity_within_range(prior: Mapping[str, Any], current: Mapping[str, Any]) -> int:
    """At and below x = 2, model v2.2 returns exactly what model v2.1 returns."""
    ratios = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0]
    comparisons = 0
    for factory in (full_fixed_request, full_tracker_request):
        for array_ratio in ratios:
            for site_ratio in ratios:
                request = factory(array_ratio, site_ratio)
                require(
                    v21.evaluate_damage_call(prior, request)
                    == _as_prior(evaluator.evaluate_damage_call(current, request)),
                    f"v2.1/v2.2 drift for {request['array_architecture']} at {array_ratio}, {site_ratio}",
                )
                comparisons += 1
    for site_ratio in ratios:
        request = direct_gsu_request(site_ratio)
        require(
            v21.evaluate_damage_call(prior, request)
            == _as_prior(evaluator.evaluate_damage_call(current, request)),
            f"GSU drift at {site_ratio}",
        )
        comparisons += 1
    for x in ratios:
        request = direct_fixed_module_request(x)
        require(
            v21.evaluate_damage_call(prior, request)
            == _as_prior(evaluator.evaluate_damage_call(current, request)),
            f"fixed module drift at {x}",
        )
        comparisons += 1
    return comparisons


def validate_hold_rule(prior: Mapping[str, Any], current: Mapping[str, Any]) -> int:
    edge_output = evaluator.evaluate_damage_call(current, full_fixed_request(2.0, 2.0))
    edge = _plant(edge_output)
    for scenario, rounded in DR2_ROUNDED.items():
        require(round(edge[scenario], 2) == rounded, f"DR(2) for {scenario} is not {rounded}")
    require(evaluator.HOLD_FLAG not in edge_output["damage_emit"]["input_quality"]["limitation_flags"],
            "x = 2 itself is inside the range and must not be flagged")
    below = [
        _plant(evaluator.evaluate_damage_call(current, full_fixed_request(x / 20, x / 20)))
        for x in range(0, 41)
    ]
    for earlier, later in zip(below, below[1:]):
        for scenario in SCENARIOS:
            require(later[scenario] >= earlier[scenario], "the curve must not decrease on 0 to 2")
    held_cases = 0
    for x in (2.0 + 1e-12, 2.0001, 2.25, 2.5, 3.0, 10.0, 1.0e6):
        request = full_fixed_request(x, x)
        require(
            _rejects(v21, prior, request, "AXIS_OUTSIDE_VALID_RANGE"),
            f"model v2.1 must still reject x = {x}",
        )
        output = evaluator.evaluate_damage_call(current, request)
        require(_plant(output) == edge, f"x = {x} is not held exactly at DR(2) in every scenario")
        emit = output["damage_emit"]
        for axis in ("array_axis", "site_facility_axis"):
            used = emit["hazard_input_used"][axis]
            require(used["axis_value"] == x, f"the real x was not kept at {x}")
            require(used["evaluated_axis_value"] == 2.0, "evaluated_axis_value must be 2.0")
            require(used["range_flag_label"] == "above approved range, held at DR(2)", "flag label")
        for flags in (
            emit["input_quality"]["limitation_flags"],
            output["physical_damage_assembly"]["limitation_flags"],
            *(result["metadata_flags"] for result in emit["failure_unit_results"]),
        ):
            require(evaluator.HOLD_FLAG in flags and evaluator.LOWER_BOUND_FLAG in flags, f"flags missing at {x}")
        require(
            emit["failure_unit_results"]
            == [
                {**result, "metadata_flags": held["metadata_flags"]}
                for result, held in zip(
                    edge_output["damage_emit"]["failure_unit_results"], emit["failure_unit_results"]
                )
            ],
            f"unit damage ratios or state probabilities at {x} differ from x = 2",
        )
        held_cases += 1

    # One axis above the range: only that axis's units are held and flagged.
    mixed = evaluator.evaluate_damage_call(current, full_fixed_request(3.0, 1.0))
    reference = evaluator.evaluate_damage_call(current, full_fixed_request(2.0, 1.0))
    require(_plant(mixed) == _plant(reference), "array-only hold differs from array at 2, site at 1")
    used = mixed["damage_emit"]["hazard_input_used"]
    require(used["array_axis"]["above_approved_range"] is True, "array axis not marked held")
    require("above_approved_range" not in used["site_facility_axis"], "site axis wrongly marked held")
    for result in mixed["damage_emit"]["failure_unit_results"]:
        is_array_unit = result["failure_unit_id"].startswith("PV_FIXED_TILT_")
        require((evaluator.HOLD_FLAG in result["metadata_flags"]) == is_array_unit, "hold flag on the wrong unit")

    site_only = evaluator.evaluate_damage_call(current, full_tracker_request(1.0, 2.5))
    require(
        _plant(site_only) == _plant(evaluator.evaluate_damage_call(current, full_tracker_request(1.0, 2.0))),
        "site-facility hold must apply at a tracker plant",
    )
    gsu = evaluator.evaluate_damage_call(current, direct_gsu_request(2.1))
    gsu_edge = evaluator.evaluate_damage_call(current, direct_gsu_request(2.0))
    require(
        gsu["failure_unit_results"][0]["scenario_drs"] == gsu_edge["failure_unit_results"][0]["scenario_drs"],
        "direct GSU request above 2 is not held at DR(2)",
    )
    require(gsu["hazard_input_used"]["axis_value"] == 2.1, "direct GSU request lost the real x")
    module = evaluator.evaluate_damage_call(current, direct_fixed_module_request(3.0))
    module_edge = evaluator.evaluate_damage_call(current, direct_fixed_module_request(2.0))
    require(
        module["failure_unit_results"][0]["scenario_drs"]
        == module_edge["failure_unit_results"][0]["scenario_drs"],
        "direct fixed-module request above 2 is not held at DR(2)",
    )
    speed = evaluator.evaluate_damage_call(current, gust_request(1.5))
    require(_plant(speed) == edge, "gust ratio 1.5 (x = 2.25) is not held at DR(2)")
    require(speed["damage_emit"]["hazard_input_used"]["array_axis"]["axis_value"] == 2.25, "real x from gusts")

    # Unchanged rules.
    require(
        _rejects(evaluator, current, full_tracker_request(2.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE"),
        "the tracker axis must still withhold above 2",
    )
    require(
        _rejects(evaluator, current, v20_builder.perry_request(40.0), "AXIS_OUTSIDE_VALID_RANGE"),
        "the Perry route must still withhold above 39.1 m/s",
    )
    require(
        _rejects(evaluator, current, v20_builder.perry_request(17.0), "AXIS_OUTSIDE_VALID_RANGE"),
        "the Perry route must still withhold below 17.4 m/s",
    )
    require(
        _rejects(evaluator, current, full_fixed_request(-0.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE"),
        "negative array demand must still be rejected",
    )
    require(
        _rejects(evaluator, current, direct_gsu_request(-0.1), "SITE_AXIS_OUTSIDE_VALID_RANGE"),
        "negative site demand must still be rejected",
    )
    require(
        _rejects(evaluator, current, full_fixed_request(float("nan"), 1.0), "PRESSURE_INDEX_REQUIRED"),
        "a non-finite demand must still be rejected",
    )
    # The temporary rule swap must not leak into the v2.1 evaluator.
    require(
        _rejects(v21, prior, full_fixed_request(2.5, 2.5), "AXIS_OUTSIDE_VALID_RANGE")
        and _rejects(v21, prior, direct_gsu_request(2.1), "SITE_AXIS_OUTSIDE_VALID_RANGE"),
        "model v2.1 behaviour changed after a model v2.2 call",
    )
    return held_cases


def validate_gust_ratio_tests(current: Mapping[str, Any]) -> None:
    """HWS-2: at gust ratios 0.8 and 1.2 the squared and unsquared readings give different answers."""
    for ratio in (0.8, 1.2):
        squared = evaluator.evaluate_damage_call(current, gust_request(ratio))
        used = squared["damage_emit"]["hazard_input_used"]
        for axis in ("array_axis", "site_facility_axis"):
            require(math.isclose(used[axis]["axis_value"], ratio**2, rel_tol=1e-12), "x must be the gust ratio squared")
        direct = evaluator.evaluate_damage_call(current, full_fixed_request(ratio**2, ratio**2))
        for scenario in SCENARIOS:
            require(
                math.isclose(_plant(squared)[scenario], _plant(direct)[scenario], rel_tol=1e-9),
                "gust mode and pressure-ratio mode disagree",
            )
        unsquared = _plant(evaluator.evaluate_damage_call(current, full_fixed_request(ratio, ratio)))
        require(
            abs(unsquared["central_screening"] - _plant(squared)["central_screening"]) > 0.03,
            f"the test at gust ratio {ratio} would not catch an unsquared ratio",
        )


def validate_kats(current: Mapping[str, Any]) -> tuple[int, int]:
    fixture = load(KATS)
    require(fixture["semantic_damage_model_version"] == "model v2.2", "KAT model version")
    by_id = {test["test_id"]: test for test in fixture["runtime_known_answer_tests"]}
    for test in fixture["runtime_known_answer_tests"]:
        actual = evaluator.evaluate_damage_call(current, test["request"])
        require(_kat_equal(actual, test["expected"]), f"{test['test_id']}: known-answer drift")
        if "held_axes" in test:
            emit = actual.get("damage_emit", actual)
            for flag in test["expected_flags"]:
                require(flag in emit["input_quality"]["limitation_flags"], f"{test['test_id']}: {flag} missing")
        if "scenario_results_equal_test_id" in test:
            other = by_id[test["scenario_results_equal_test_id"]]["expected"]
            require(_plant(test["expected"]) == _plant(other), f"{test['test_id']}: not equal to the edge test")
        if "gust_ratio" in test:
            require(
                math.isclose(test["expected_axis_value"], test["gust_ratio"] ** 2, rel_tol=1e-12),
                f"{test['test_id']}: expected axis value is not the squared ratio",
            )
    for test in fixture["rejection_tests"]:
        require(
            _rejects(evaluator, current, test["request"], test["expected_error_code"]),
            f"{test['test_id']}: rejection missing or wrong code",
        )
    held = [test for test in fixture["runtime_known_answer_tests"] if "held_axes" in test]
    gust = [test for test in fixture["runtime_known_answer_tests"] if "gust_ratio" in test]
    require(len(held) >= 5, "held-value known-answer tests missing")
    require(sorted(test["gust_ratio"] for test in gust) == [0.8, 1.2], "gust-ratio tests at 0.8 and 1.2 missing")
    require(
        not any("SITE-RANGE" in test["test_id"] for test in fixture["rejection_tests"]),
        "the model v2.1 'reject above 2' test must not survive as a rejection",
    )
    return len(fixture["runtime_known_answer_tests"]), len(fixture["rejection_tests"])


def validate_index_and_changelog(current: Mapping[str, Any]) -> None:
    entries = [
        entry for entry in load(INDEX)["artifacts"] if entry["cell_id"] == "tropical_cyclone_wind_solar"
    ]
    require(len(entries) == 1, "expected one artifact-index entry")
    entry = entries[0]
    require(entry["damage_code_id"] == CODE, "index damage-code identity")
    require(entry["semantic_damage_model_version"] == "model v2.2", "index model version")
    require(entry["documentation_revision"] == "docs r1", "index docs revision")
    require(entry["consumer_pin"] == f"tropical_cyclone_wind_solar@{STEM}", "index consumer pin")
    require(ROOT / entry["path"] == ARTIFACT, "index does not point at the current artifact")
    require(entry["sha256"] == sha(ARTIFACT), "index SHA mismatch")
    require(ROOT / entry["known_answer_tests_path"] == KATS, "index KAT path")
    v20.verify_artifact_pin(
        current,
        {
            "cell_id": current["cell_id"],
            "semantic_damage_model_version": current["semantic_damage_model_version"],
            "documentation_revision": current["documentation_revision"],
            "schema_version": current["schema_version"],
            "artifact_sha256": entry["sha256"],
        },
        artifact_sha256_hex=entry["sha256"],
    )
    changelog = load(CHANGELOG)
    require(changelog["current_pin"] == entry["consumer_pin"], "changelog current pin")
    first, second = changelog["entries"][0], changelog["entries"][1]
    require(first["consumer_pin"] == entry["consumer_pin"], "changelog first entry is not model v2.2")
    require(first["runtime_behavior_changed"] is True, "model v2.2 changes runtime behaviour")
    require(ROOT / first["artifact_path"] == ARTIFACT, "changelog artifact path")
    require(second["consumer_pin"] == f"tropical_cyclone_wind_solar@{PRIOR_STEM}", "changelog lost v2.1/docs r2")
    require(ROOT / second["artifact_path"] == PRIOR_ARTIFACT, "changelog must point v2.1/docs r2 at the archive")


def main() -> int:
    prior = load(PRIOR_ARTIFACT)
    current = load(ARTIFACT)
    capability = load(CAPABILITY)
    validate_identity(prior, current, capability)
    validate_schemas(current, capability)
    validate_release_diff(prior, current)
    validate_supporting_tables()
    comparisons = validate_parity_within_range(prior, current)
    held_cases = validate_hold_rule(prior, current)
    validate_gust_ratio_tests(current)
    runtime_kats, rejection_kats = validate_kats(current)
    validate_index_and_changelog(current)
    print("PASS tropical_cyclone_wind_solar model v2.2/docs r1 canonical screening release")
    print(f"checks={Checks.count}")
    print(f"prior_sha256={sha(PRIOR_ARTIFACT)}")
    print(f"canonical_sha256={sha(ARTIFACT)}")
    print(f"parity_comparisons_at_or_below_2={comparisons}")
    print(f"held_demand_values_checked={held_cases}")
    print(f"runtime_kats={runtime_kats}")
    print(f"rejection_kats={rejection_kats}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValidationFailure as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
