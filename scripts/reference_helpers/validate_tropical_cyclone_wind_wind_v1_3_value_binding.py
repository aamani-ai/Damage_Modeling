#!/usr/bin/env python3
"""Verify DD-G31 value binding against preserved responses and source bytes."""
from copy import deepcopy
import csv
import hashlib
import json
import math
from pathlib import Path

from openpyxl import load_workbook

from build_tropical_cyclone_wind_wind_v1_3_value_binding import (
    BASIS, CELL, DEST, PARENT, POLICY, PROFILE, ROOT, SHARE, STEM, build,
)
from tropical_cyclone_wind_wind_curve_eval import (
    SUPPORTED_FAILURE_UNIT, TropicalCycloneWindEvaluationError, evaluate_damage_call,
)
from validate_tropical_cyclone_wind_wind_v1_2_tower_proxy import (
    result, validate_reproduction, validate_schemas,
)


KATS_V1_3 = DEST / f"known_answer_tests_{STEM}.json"


def validate_own_kats(artifact: dict, kats_v1_2: dict, migrated: dict) -> dict:
    """Check v1.3's own known-answer file: its answers come from v1.2 and the workbook, then run them."""
    own = json.loads(KATS_V1_3.read_text())
    assert own["semantic_damage_model_version"] == "model v1.3" and own["documentation_revision"] == "docs r1"
    tol = own["absolute_tolerance"]
    # Expected damage ratios are v1.2's own answers, not this evaluator's output.
    assert own["v1_0_reproduction_tests"] == kats_v1_2["v1_0_reproduction_tests"]
    assert len(own["proxy_known_answer_tests"]) == len(kats_v1_2["proxy_known_answer_tests"])
    for mine, old, moved in zip(own["proxy_known_answer_tests"], kats_v1_2["proxy_known_answer_tests"],
                                migrated["proxy_known_answer_tests"]):
        assert mine["test_id"] == old["test_id"].replace("TCWW12_", "TCWW13_")
        assert mine["input"] == moved["input"], mine["test_id"]
        expected = dict(old["expected"], covered_value_share_of_project_tiv=SHARE)
        assert mine["expected"] == expected, mine["test_id"]
    assert [c["input"] for c in own["negative_contract_tests"][:-1]] == [c["input"] for c in migrated["negative_contract_tests"]]
    assert own["negative_contract_tests"][-1]["input"] == kats_v1_2["proxy_known_answer_tests"][0]["input"]
    for test in own["v1_0_reproduction_tests"]:
        answer = result(evaluate_damage_call(artifact, test["input"]), test["input"]["failure_unit_id"])
        assert answer["status"] == test["expected"]["status"], test["test_id"]
        assert answer["curve_id"] == test["expected"]["curve_id"], test["test_id"]
        assert math.isclose(answer["scalar_central_dr"], test["expected"]["failure_unit_damage_ratio"], rel_tol=0, abs_tol=tol), test["test_id"]
    for test in own["proxy_known_answer_tests"]:
        emit = evaluate_damage_call(artifact, test["input"])
        answer = result(emit, SUPPORTED_FAILURE_UNIT)
        expected = test["expected"]
        assert answer["status"] == expected["status"], test["test_id"]
        assert answer["curve_id"] == expected["curve_id"], test["test_id"]
        assert math.isclose(answer["scalar_central_dr"], expected["failure_unit_damage_ratio"], rel_tol=0, abs_tol=tol), test["test_id"]
        assert emit["exposure_used"]["covered_value_share_of_project_tiv"] == expected["covered_value_share_of_project_tiv"]
        assert emit["exposure_used"]["covered_subsystems"] == ["tower"]
        assert "NON_TOWER_PHYSICAL_VALUE_WITHHELD_NOT_ZERO" in answer["metadata_flags"]
        if expected.get("boundary_flag"):
            assert expected["boundary_flag"] in answer["metadata_flags"], test["test_id"]
    for test in own["negative_contract_tests"]:
        try:
            evaluate_damage_call(artifact, test["input"])
        except TropicalCycloneWindEvaluationError as exc:
            assert exc.code == test["expected_error_code"], test["test_id"]
        else:
            raise AssertionError(test["test_id"])
    # Dollar answers: from the workbook's USD/kW and the crosswalk, never from the evaluator.
    crosswalk = {row["scope"]: row for row in csv.DictReader((DEST / f"{STEM}__value_crosswalk.csv").open(newline=""))}
    tower_kw, full_kw = int(crosswalk["tower"]["usd_per_kw"]), int(crosswalk["full_physical"]["usd_per_kw"])
    for test in own["value_crosswalk_tests"]:
        assert test["covered_value_share"] == tower_kw / full_kw == SHARE
        tiv = test["project_tiv_usd"]
        assert math.isclose(test["expected_covered_value_usd"] + test["expected_uncovered_value_usd"], tiv, rel_tol=1e-15)
        assert math.isclose(tiv * SHARE, test["expected_covered_value_usd"], rel_tol=1e-12)
        if "tower_value_usd_per_kw" in test:
            assert (test["tower_value_usd_per_kw"], test["physical_value_usd_per_kw"]) == (tower_kw, full_kw)
            assert test["expected_covered_value_usd"] == int(crosswalk["tower"]["value_usd"])
            assert test["expected_uncovered_value_usd"] == int(crosswalk["other_physical"]["value_usd"])
            assert tiv == int(crosswalk["full_physical"]["value_usd"])
    return {
        "file": str(KATS_V1_3.relative_to(ROOT)),
        "source_reproduction": len(own["v1_0_reproduction_tests"]),
        "proxy": len(own["proxy_known_answer_tests"]),
        "negative_contracts": len(own["negative_contract_tests"]),
        "value_crosswalk": len(own["value_crosswalk_tests"]),
    }


def validate() -> dict:
    path = DEST / f"{STEM}__curve_artifact.json"
    artifact = json.loads(path.read_text())
    parent = json.loads(PARENT.read_text())
    assert artifact == build(), "generated artifact differs from source builder"
    assert artifact["pathways"][0]["curve_records"] == parent["pathways"][0]["curve_records"]
    capability = json.loads((DEST / f"{STEM}__capability.json").read_text())
    assert capability == artifact["capability_declaration"]
    kats = json.loads((CELL / "current/known_answer_tests_tropical_cyclone_wind_wind__model_v1_2__docs_r2.json").read_text())
    reproduction = validate_reproduction(parent, artifact, kats)
    migrated = deepcopy(kats)
    replacements = {
        "TCWW_OWNER_APPROVED_3P3MW_FOR_CANONICAL_5MW_TOWER_ONLY_V1": POLICY,
        "CONUS_WIND_FARM_REFERENCE_V1": PROFILE,
        "CONUS_WIND_FARM_TOWER_16PCT_V1": BASIS,
    }
    for group in ("proxy_known_answer_tests", "negative_contract_tests"):
        for case in migrated[group]:
            case["input"] = {k: replacements.get(v, v) if isinstance(v, str) else v
                             for k, v in case["input"].items()}
    own = validate_own_kats(artifact, kats, migrated)
    old_request = kats["proxy_known_answer_tests"][0]["input"]
    try:
        evaluate_damage_call(artifact, old_request)
    except TropicalCycloneWindEvaluationError as exc:
        assert exc.code == "OWNER_APPROVED_PROXY_IDENTITY_MISMATCH"
    else:
        raise AssertionError("old value identity accepted by new model")
    # Fine sweep includes both open transition boundaries and all source ranges.
    old_request = dict(old_request)
    new_request = dict(migrated["proxy_known_answer_tests"][0]["input"])
    for i in range(4001):
        old_request["tc_peak_gust_3s_10m_kmh"] = i / 10
        new_request["tc_peak_gust_3s_10m_kmh"] = i / 10
        old = result(evaluate_damage_call(parent, old_request), SUPPORTED_FAILURE_UNIT)
        new = result(evaluate_damage_call(artifact, new_request), SUPPORTED_FAILURE_UNIT)
        assert old["scalar_central_dr"] == new["scalar_central_dr"]
        assert 0 <= new["scalar_central_dr"] * 27_600_000 <= 27_600_000
    binding = artifact["value_linkage"]["owner_approved_proxy_value_basis"]
    workbook = ROOT / "docs/method/value_basis/solar_wind_value_breakdown.xlsx"
    assert hashlib.sha256(workbook.read_bytes()).hexdigest() == binding["source_workbook_sha256"]
    book = load_workbook(workbook, read_only=True, data_only=True)
    values = list(book["Wind_Map"].iter_rows(min_row=9, max_row=9, values_only=True))[0]
    assert "TOWER" in values and 276 in values
    book.close()
    assert math.isclose(162_300_000 * SHARE, 27_600_000, rel_tol=0, abs_tol=1e-8)
    assert 162_300_000 - 27_600_000 == binding["uncovered_value_usd_at_activation"]
    schemas = validate_schemas(artifact, capability, migrated)
    return {
        "status": "passed_proposal_contract_checks",
        "artifact_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "source_native_known_answers": reproduction,
        "proxy_known_answers": len(migrated["proxy_known_answer_tests"]),
        "own_known_answer_tests": own,
        "negative_contracts": len(migrated["negative_contract_tests"]) + 1,
        "exact_response_sweep": 4001, "source_workbook_sha256": binding["source_workbook_sha256"],
        "tower_usd": 27_600_000, "full_tiv_usd": 162_300_000,
        "schemas": schemas, "national_consumer_gate": "separate Hazard receipt required",
        "canonical": False,
    }


if __name__ == "__main__":
    receipt = validate()
    (DEST / f"{STEM}__verification.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))
