#!/usr/bin/env python3
"""Build the machine files of TC-wind x solar model v2.2 / docs r1 from the archived model v2.1 / docs r2.

Model v2.2 changes one rule (decision 8, row TCWS2-P002): demand above the approved range, x > 2, is
counted and held at DR(2) with a flag, on the fixed-tilt array axis and the site-facility axis. Every curve
record, parameter and value is copied unchanged from model v2.1; the script fails if they differ.

    .venv/bin/python scripts/reference_helpers/build_tropical_cyclone_wind_solar_v2_2_release.py

Writes into docs/cells/tropical_cyclone_wind_solar/current/: curve artifact, capability, known-answer tests,
the six CSV registers and tables, and the workbook. The Markdown pages of the release are written by hand.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any, Mapping

from openpyxl import Workbook

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts/reference_helpers"))

import build_tropical_cyclone_wind_solar_v2_package as v20_builder  # noqa: E402
import build_tropical_cyclone_wind_solar_v2_1_package as v21_builder  # noqa: E402
import tropical_cyclone_wind_solar_v2_2_curve_eval as evaluator  # noqa: E402

CELL = ROOT / "docs/cells/tropical_cyclone_wind_solar"
SOURCE = CELL / "archive/model_v2_1__docs_r2"
CURRENT = CELL / "current"
OLD_STEM = "model_v2_1__docs_r2"
NEW_STEM = "model_v2_2__docs_r1"
MODEL = evaluator.MODEL
DOCS = "docs r1"
OLD_ARTIFACT_SHA = "2fbc34fbf8f91df408fe1b3c8d01d260d013119cbcba594b6a9a60044cd2113e"
FIXED = evaluator.FIXED
TRACKER = evaluator.TRACKER
DESIGN_GUST_MPS = 50.0  # known-answer fixture only; any positive design gust gives the same ratios

ARTIFACT = CURRENT / f"tropical_cyclone_wind_solar__{NEW_STEM}__curve_artifact.json"
CAPABILITY = CURRENT / f"tropical_cyclone_wind_solar__{NEW_STEM}__capability.json"
KATS = CURRENT / f"known_answer_tests_tropical_cyclone_wind_solar__{NEW_STEM}.json"
WORKBOOK = CURRENT / f"damage_curve_records_tropical_cyclone_wind_solar__{NEW_STEM}.xlsx"
OLD_NEW = CURRENT / f"OLD_VS_NEW_COMPARISON_tropical_cyclone_wind_solar__{NEW_STEM}.csv"

P002_VALUE = (
    "0.0 to 2.0 approved range. Above 2.0: fixed-tilt array axis and site-facility axis count the event, "
    "hold it at DR(2.0) and flag it ABOVE_APPROVED_RANGE_HELD_AT_DR2; tracker axis still withholds above 2.0"
)
P002_REASONING = (
    "The 0 to 2 range is where the approved Tier-4 placeholder curve ends. It is not a physical limit and "
    "not an evidence limit. It came from DP's 12 Jul 2026 strong_wind_solar model v2.0 proposal (commit "
    "f8b5ec3, row SWS2-P013) and was adopted for this cell on 29 Jul 2026 (commit 4f595e5). No elicitation "
    "is on record. Model v2.2 (decision 8, JL, 16 Dec 2026): events above 2 are counted and charged the "
    "damage at x = 2, per scenario at its own DR(2) (fixed tilt, both axes at 2: lower-resistance 0.94, "
    "central 0.80, upper-resistance 0.58); the real x is kept and the result is flagged. The curve never "
    "decreases, so a held value is a lower bound under the approved curve. The tracker axis and the Perry "
    "compatibility route are unchanged."
)
P002_STATUS = "adopt_synthetic_T4_interim_rule_reviewed_at_next_model_version"
P002_TRIGGERS = (
    "Interim rule, reviewed at the next model version. Reopen on any of: (1) field or claims evidence "
    "mapped onto x, for example a checked reading of Ceferino, Lin & Xi 2023 (TCWS-S002); (2) a formal "
    "elicitation; (3) any change to the curve at or near x = 2; (4) PML or TVaR delivered to a client; "
    "(5) above-edge loss share beyond the levels in SJ's 14 Dec 2026 note (about 4% of national Solar EAL, "
    "53% in the worst cell); (6) a consumer starts using the tracker curve; (7) SJ's three-scenario run "
    "shows a surprise."
)
NEW_CLAIM = {
    "claim_id": "TCWS22-C001",
    "pathway_id": "tropical_cyclone_wind",
    "claim_text": (
        "Above the approved range (x > 2) the fixed-tilt array axis and the site-facility axis count the "
        "event, charge the damage at x = 2 in each resistance scenario, keep the real x and flag the "
        "result; annual and tail metrics that include such events are lower bounds under the approved curve."
    ),
    "claim_type": "governed_model_decision",
    "source_ids": "TCWS2_CELL_LOCAL_SYNTHETIC_DECISION;NO_DIRECT_TC_CALIBRATION_SOURCE",
    "exact_locator": f"DECISION_LOG_tropical_cyclone_wind_solar__{NEW_STEM}.md#decision-8",
    "evidence_tier": "T4",
    "parameter_or_rule": "TCWS2-P002 above_approved_range_hold_at_dr2",
    "adoption_status": "adopted_model_v2_2_interim",
    "permitted_inference": (
        "a counted, flagged lower-bound damage ratio for an event above x = 2 on the fixed-tilt and "
        "site-facility axes"
    ),
    "prohibited_inference": (
        "that damage stops growing above x = 2, that x = 2 is a physical or evidence limit, or that the "
        "tracker and Perry routes accept demand outside their ranges"
    ),
    "reasoning": (
        "Dropping these events removed near-total losses from annual sums (SJ, 14 Dec 2026: about 4% of "
        "national Solar EAL, up to 53% in one cell) and made results jump when a wind threshold moved by "
        "0.1 m/s. Holding at DR(2) counts them without inventing curve shape beyond the approved range."
    ),
    "update_trigger": P002_TRIGGERS,
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _restem(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _restem(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_restem(item) for item in value]
    if isinstance(value, str):
        return value.replace(OLD_STEM, NEW_STEM)
    return value


def read_csv(name: str) -> tuple[list[str], list[dict[str, str]]]:
    path = SOURCE / name.replace(NEW_STEM, OLD_STEM)
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), [dict(row) for row in reader]


def write_csv(name: str, fields: list[str], rows: list[Mapping[str, Any]]) -> None:
    """Write a table with the line ending of its model v2.1 file, so unchanged rows stay byte-identical."""
    source = SOURCE / name.replace(NEW_STEM, OLD_STEM)
    crlf = source.exists() and b"\r\n" in source.read_bytes()
    with (CURRENT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fields, extrasaction="raise", lineterminator="\r\n" if crlf else "\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def hold_rule(dr_at_upper_bound: Mapping[str, float] | None) -> dict[str, Any]:
    rule: dict[str, Any] = {
        "rule": "hold_at_dr_at_upper_bound_with_explicit_flag",
        "upper_bound": evaluator.APPROVED_RANGE_UPPER,
        "above_upper_bound": "the event is counted and evaluated at x = 2.0 in every resistance scenario",
        "axis_value_reported": "the real x; evaluated_axis_value reports 2.0",
        "flag": evaluator.HOLD_FLAG,
        "flag_label": evaluator.HOLD_FLAG_LABEL,
        "result_label": evaluator.LOWER_BOUND_FLAG,
        "result_label_text": evaluator.LOWER_BOUND_LABEL,
        "below_zero": "rejected, unchanged",
        "status": "interim; reviewed at the next model version",
        "decision": "decision 8",
        "parameter_row": "TCWS2-P002",
    }
    if dr_at_upper_bound is not None:
        rule["fixed_tilt_full_plant_dr_when_both_axes_are_held"] = dict(dr_at_upper_bound)
    return rule


def build_artifact(old: Mapping[str, Any]) -> dict[str, Any]:
    artifact = _restem(deepcopy(dict(old)))
    artifact["damage_code_id"] = evaluator.DAMAGE_CODE_ID
    artifact["semantic_damage_model_version"] = MODEL
    artifact["documentation_revision"] = DOCS
    artifact["lifecycle_state"] = "released_v2_2"
    artifact["review_status"] = "reviewed_owner_approved_screening_release"
    artifact["derivation_rationale"]["model_v2_2_range_rule_revision"] = {
        "reason": (
            "model v2.1 withheld every event above x = 2; a consumer that integrates annual losses then "
            "drops near-total losses, and results jump when a wind threshold crosses the edge"
        ),
        "change": (
            "above x = 2 the fixed-tilt array axis and the site-facility axis count the event, hold it at "
            "DR(2) per scenario, keep the real x and flag it; results that include held events are lower "
            "bounds under the approved curve"
        ),
        "preserved_boundaries": (
            "all ten curve records, all parameters and the value profile are unchanged; the tracker axis "
            "and the Perry compatibility route still withhold outside their ranges; outputs at or below "
            "x = 2 are numerically those of model v2.1"
        ),
        "status": "interim; reviewed at the next model version; reopen triggers in row TCWS2-P002",
    }
    pathway = artifact["pathways"][0]
    axis = pathway["hazard_axis"]
    axis["extrapolation_policy"] = (
        "fixed tilt: above 2.0 the event is counted and held at DR(2.0) with flag "
        "ABOVE_APPROVED_RANGE_HELD_AT_DR2 (interim, decision 8, TCWS2-P002); tracker: withhold above 2.0; "
        "Perry compatibility: withhold outside 17.4-39.1 m/s"
    )
    axis["architecture_input_contracts"][TRACKER]["above_range_treatment"] = {
        "rule": "withhold_above_upper_bound",
        "note": "unchanged from model v2.1; reopen when a consumer starts using the tracker curve",
    }
    site = pathway["site_facility_hazard_axis"]
    site["extrapolation_policy"] = (
        "above 2.0 hold at DR(2.0) with flag ABOVE_APPROVED_RANGE_HELD_AT_DR2 (interim, decision 8, "
        "TCWS2-P002); reject below 0"
    )
    contract = artifact["evaluation_contract"]
    contract["above_approved_range_flags"] = {
        evaluator.HOLD_FLAG: (
            f"{evaluator.HOLD_FLAG_LABEL}: carried in input_quality.limitation_flags, in metadata_flags of "
            "each held failure unit and in the plant assembly limitation_flags; hazard_input_used keeps the "
            "real axis_value and adds evaluated_axis_value = 2.0"
        ),
        evaluator.LOWER_BOUND_FLAG: (
            f"{evaluator.LOWER_BOUND_LABEL}: carried with every result that includes a held event; a "
            "consumer labels EAL, PML and TVaR that include such events the same way"
        ),
    }
    artifact["legacy_comparison"]["v2_1_to_v2_2"] = (
        "identical curve records, parameters, values and outputs for x <= 2; above 2 the fixed-tilt and "
        "site-facility axes return the held DR(2) with a flag where v2.1 rejected the request"
    )
    artifact["legacy_comparison"]["prior_canonical_pin"] = f"tropical_cyclone_wind_solar@{OLD_STEM}"
    artifact["legacy_comparison"]["prior_canonical_artifact_sha256"] = OLD_ARTIFACT_SHA

    capability = artifact["capability_declaration"]
    route = capability["pathway_capabilities"][0]
    route["conditions"].append(
        "demand above 2 on the fixed-tilt or site-facility axis is counted, held at DR(2) and flagged; "
        "tracker demand above 2 is withheld"
    )
    route["limitation_flags"].append("ABOVE_APPROVED_RANGE_HELD_AT_DR2_IS_AN_INTERIM_RULE")
    annual = capability["consumer_annual_metrics"]
    annual["prerequisites"] = [
        item.replace("screening-grade v2.1", "screening-grade v2.2") for item in annual["prerequisites"]
    ] + [
        "EAL, PML and TVaR that include an event flagged ABOVE_APPROVED_RANGE_HELD_AT_DR2 are labelled "
        "'lower bound under the approved curve'"
    ]
    annual["limitation_flags"].append(
        "ANNUAL_AND_TAIL_METRICS_WITH_HELD_EVENTS_ARE_LOWER_BOUNDS_UNDER_THE_APPROVED_CURVE"
    )
    capability["promotion_gate"]["required_before_canonical_use"] = [
        "owner (JL) decided the hold-at-DR(2) rule above x = 2 on 2026-12-16 (decision 8)",
        "model v2.1 to model v2.2 parity at and below x = 2 passed for fixed, tracker and GSU requests",
        "known-answer tests passed, including held values above 2 and gust ratios 0.8 and 1.2",
        "rollback is the archived model v2.1/docs r2 artifact; Hazard has not yet run model v2.2",
    ]

    # The DR(2) values the rule holds at, read from the unchanged curve records.
    edge = evaluator.evaluate_damage_call(artifact, v21_builder.full_fixed_request(2.0, 2.0))
    dr2 = {
        scenario: values["physical_replacement_dr"]
        for scenario, values in edge["physical_damage_assembly"]["scenario_results"].items()
    }
    axis["architecture_input_contracts"][FIXED]["above_range_treatment"] = hold_rule(dr2)
    site["above_range_treatment"] = hold_rule(None)
    return artifact


def gust_request(ratio: float) -> dict[str, Any]:
    """Full-plant fixed-tilt request in speed mode: both axes from event and design 3-second gusts."""
    request = v21_builder.full_fixed_request(1.0, 1.0)
    request.pop("tc_fixed_event_to_design_net_pressure_ratio")
    request.pop("tc_site_event_to_design_wind_pressure_ratio")
    request.update(
        {
            "tc_array_height_3s_gust_mps": ratio * DESIGN_GUST_MPS,
            "qualified_design_array_height_3s_gust_mps": DESIGN_GUST_MPS,
            "tc_peak_gust_3s_10m_mps": ratio * DESIGN_GUST_MPS,
            "qualified_site_design_3s_gust_mps": DESIGN_GUST_MPS,
        }
    )
    return request


def direct_fixed_module_request(x: float) -> dict[str, Any]:
    return {**v20_builder.fixed_request(x), "failure_unit_id": "PV_FIXED_TILT_MODULE_FIELD"}


def build_kats(artifact: Mapping[str, Any]) -> dict[str, Any]:
    def run(request: Mapping[str, Any]) -> dict[str, Any]:
        return evaluator.evaluate_damage_call(artifact, request)

    runtime: list[dict[str, Any]] = []
    for test_id, request in (
        ("TCWS22-FIXED-ZERO", v21_builder.full_fixed_request(0.0, 0.0)),
        ("TCWS22-FIXED-CENTRAL", v21_builder.full_fixed_request(1.0, 1.0, capacity=100000.0)),
        ("TCWS22-FIXED-EDGE", v21_builder.full_fixed_request(2.0, 2.0)),
        ("TCWS22-TRACKER-CENTRAL", v21_builder.full_tracker_request(1.0, 1.0)),
        ("TCWS22-GSU-DIRECT", v21_builder.direct_gsu_request(1.0)),
    ):
        runtime.append({"test_id": test_id, "request": request, "expected": run(request)})

    # HWS-2 (Hazard review, 2 Dec 2026): gust ratios where squaring matters. G/Vd = 0.8 gives x = 0.64 and
    # G/Vd = 1.2 gives x = 1.44; a consumer that feeds the unsquared ratio fails both.
    for test_id, ratio in (("TCWS22-FIXED-GUST-RATIO-0P8", 0.8), ("TCWS22-FIXED-GUST-RATIO-1P2", 1.2)):
        request = gust_request(ratio)
        expected = run(request)
        unsquared = run(v21_builder.full_fixed_request(ratio, ratio))
        runtime.append(
            {
                "test_id": test_id,
                "purpose": (
                    "pressure ratio from two gust speeds: x = (event gust / design gust)^2; "
                    "catches an unsquared ratio"
                ),
                "gust_ratio": ratio,
                "expected_axis_value": ratio**2,
                "central_physical_dr_if_the_ratio_were_not_squared": unsquared["physical_damage_assembly"][
                    "scenario_results"
                ]["central_screening"]["physical_replacement_dr"],
                "request": request,
                "expected": expected,
            }
        )

    # Above the approved range: model v2.1 rejected these; model v2.2 expects the held value and the flag.
    held_cases = (
        ("TCWS22-FIXED-HELD-BOTH-AXES-2P5", v21_builder.full_fixed_request(2.5, 2.5), "TCWS22-FIXED-EDGE", ["array", "site"]),
        ("TCWS22-FIXED-HELD-ARRAY-ONLY-3P0", v21_builder.full_fixed_request(3.0, 1.0), None, ["array"]),
        ("TCWS22-FIXED-HELD-GUST-RATIO-1P5", gust_request(1.5), "TCWS22-FIXED-EDGE", ["array", "site"]),
        ("TCWS22-GSU-DIRECT-HELD-2P1", v21_builder.direct_gsu_request(2.1), None, ["site"]),
        ("TCWS22-FIXED-MODULE-DIRECT-HELD-3P0", direct_fixed_module_request(3.0), None, ["array"]),
        ("TCWS22-TRACKER-SITE-HELD-2P5", v21_builder.full_tracker_request(1.0, 2.5), None, ["site"]),
    )
    for test_id, request, same_as, axes in held_cases:
        test = {
            "test_id": test_id,
            "purpose": "above approved range: expect the held value at x = 2, the real x and the flag",
            "held_axes": axes,
            "expected_flags": [evaluator.HOLD_FLAG, evaluator.LOWER_BOUND_FLAG],
            "request": request,
            "expected": run(request),
        }
        if same_as:
            test["scenario_results_equal_test_id"] = same_as
        runtime.append(test)

    rejections: list[tuple[str, dict[str, Any], str]] = []
    missing_site = v21_builder.full_fixed_request(1.0, 1.0)
    missing_site.pop("tc_site_event_to_design_wind_pressure_ratio")
    rejections.append(("TCWS22-REJECT-MISSING-SITE-AXIS", missing_site, "SITE_AXIS_PAYLOAD_REQUIRED"))
    wrong_profile = v21_builder.full_fixed_request(1.0, 1.0)
    wrong_profile["value_profile_id"] = "UNKNOWN"
    rejections.append(("TCWS22-REJECT-VALUE-PROFILE", wrong_profile, "VALUE_PROFILE_UNSUPPORTED"))
    rejections.append(("TCWS22-REJECT-NO-MODE-OR-UNIT", v20_builder.fixed_request(1.0), "OUTPUT_MODE_REQUIRED"))
    support = v21_builder.direct_gsu_request(1.0)
    support["failure_unit_id"] = evaluator.SUPPORT_UNIT
    rejections.append(("TCWS22-REJECT-DIRECT-SUPPORT", support, "DERIVED_ASSEMBLY_RULE_ONLY"))
    # Unchanged range rules: the tracker axis, the Perry route and negative demand still reject.
    rejections.append(
        ("TCWS22-REJECT-TRACKER-ABOVE-RANGE", v21_builder.full_tracker_request(2.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE")
    )
    rejections.append(("TCWS22-REJECT-PERRY-ABOVE-RANGE", v20_builder.perry_request(40.0), "AXIS_OUTSIDE_VALID_RANGE"))
    rejections.append(
        ("TCWS22-REJECT-NEGATIVE-ARRAY-DEMAND", v21_builder.full_fixed_request(-0.1, 1.0), "AXIS_OUTSIDE_VALID_RANGE")
    )
    rejections.append(
        ("TCWS22-REJECT-NEGATIVE-SITE-DEMAND", v21_builder.direct_gsu_request(-0.1), "SITE_AXIS_OUTSIDE_VALID_RANGE")
    )
    return {
        "cell_id": artifact["cell_id"],
        "semantic_damage_model_version": MODEL,
        "documentation_revision": DOCS,
        "runtime_known_answer_tests": runtime,
        "rejection_tests": [
            {"test_id": test_id, "request": request, "expected_error_code": code}
            for test_id, request, code in rejections
        ],
    }


def old_new_rows(old: Mapping[str, Any], new: Mapping[str, Any]) -> list[dict[str, Any]]:
    import tropical_cyclone_wind_solar_v2_1_curve_eval as v21

    rows = []
    for label, factory in (("fixed_tilt", v21_builder.full_fixed_request), ("tracker", v21_builder.full_tracker_request)):
        for x in (0.0, 0.5, 1.0, 1.5, 2.0, 2.25, 2.5, 3.0):
            request = factory(x, x)

            def central(module: Any, artifact: Mapping[str, Any]) -> dict[str, float] | str:
                try:
                    out = module.evaluate_damage_call(artifact, request)
                except evaluator.EVALUATION_ERRORS as error:
                    return f"REJECTED:{error.code}"
                return {
                    scenario: values["physical_replacement_dr"]
                    for scenario, values in out["physical_damage_assembly"]["scenario_results"].items()
                }

            before = central(v21, old)
            after = central(evaluator, new)
            row: dict[str, Any] = {"architecture": label, "array_demand_ratio": x, "site_demand_ratio": x}
            for scenario in ("lower_resistance", "central_screening", "upper_resistance"):
                row[f"model_v2_1_{scenario}_physical_dr"] = before if isinstance(before, str) else before[scenario]
                row[f"model_v2_2_{scenario}_physical_dr"] = after if isinstance(after, str) else after[scenario]
            if x <= 2.0:
                row["reason"] = "unchanged: within the approved range"
            elif label == "fixed_tilt":
                row["reason"] = "model v2.2 counts the event and holds it at DR(2), flagged; a lower bound"
            else:
                row["reason"] = "unchanged: the tracker axis still withholds above 2"
            rows.append(row)
    return rows


def build_workbook(
    artifact: Mapping[str, Any],
    kats: Mapping[str, Any],
    tables: Mapping[str, list[Mapping[str, Any]]],
) -> None:
    def cells(rows: list[Mapping[str, Any]]) -> list[dict[str, Any]]:
        return [
            {key: (json.dumps(value, sort_keys=True) if isinstance(value, (dict, list)) else value) for key, value in row.items()}
            for row in rows
        ]

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "README"
    sheet.append(["TC wind x solar", MODEL, DOCS])
    sheet.append(["Purpose", "coverage-complete screening physical DR and scenario loss"])
    sheet.append(["Canonical", True])
    sheet.append(["Curve records", len(artifact["pathways"][0]["curve_records"])])
    sheet.append(["Physical value coverage", 1.0])
    sheet.append(["Above x = 2", "fixed-tilt and site-facility axes: counted, held at DR(2), flagged (interim, TCWS2-P002)"])
    for title, rows in (
        ("Curve_Records", artifact["pathways"][0]["curve_records"]),
        ("Value_Crosswalk", tables["values"]),
        ("Parameter_Tiers", tables["parameters"]),
        ("Sources", tables["sources"]),
        ("Claims", tables["claims"]),
        ("Old_vs_New", tables["old_new"]),
        ("Plant_Curve_Table", tables["curve_table"]),
    ):
        v20_builder.append_mapping_table(workbook.create_sheet(title), cells(list(rows)))
    worksheet = workbook.create_sheet("KATs")
    worksheet.append(["test_id", "type", "status_or_error"])
    for test in kats["runtime_known_answer_tests"]:
        worksheet.append([test["test_id"], "runtime", "PASS_EXPECTED"])
    for test in kats["rejection_tests"]:
        worksheet.append([test["test_id"], "rejection", test["expected_error_code"]])
    worksheet = workbook.create_sheet("QA")
    worksheet.append(["check", "observed", "expected", "status"])
    qa = [
        ("model", artifact["semantic_damage_model_version"], MODEL),
        ("curve records", len(artifact["pathways"][0]["curve_records"]), 10),
        ("physical value", evaluator.PHYSICAL_REPLACEMENT_VALUE_PER_KWDC, 877.7957023626668),
        ("runtime KATs", len(kats["runtime_known_answer_tests"]), 13),
        ("rejection KATs", len(kats["rejection_tests"]), 8),
        ("held-value KATs", sum(1 for test in kats["runtime_known_answer_tests"] if "held_axes" in test), 6),
        ("gust-ratio KATs", sum(1 for test in kats["runtime_known_answer_tests"] if "gust_ratio" in test), 2),
    ]
    for name, observed, expected in qa:
        worksheet.append([name, observed, expected, "PASS" if observed == expected else "FAIL"])
        if observed != expected:
            raise AssertionError(f"workbook QA failed: {name}: {observed!r} != {expected!r}")
    for worksheet in workbook.worksheets:
        v20_builder.style_sheet(worksheet)
    v20_builder.save_deterministic_workbook(workbook, WORKBOOK)


def main() -> int:
    old_path = SOURCE / f"tropical_cyclone_wind_solar__{OLD_STEM}__curve_artifact.json"
    if digest(old_path) != OLD_ARTIFACT_SHA:
        raise AssertionError("the archived model v2.1/docs r2 artifact bytes changed")
    old = json.loads(old_path.read_text())
    CURRENT.mkdir(parents=True, exist_ok=True)
    artifact = build_artifact(old)
    for key in ("failure_units", "value_linkage", "emit_contract", "parameter_tier_table"):
        if _restem(old[key]) != artifact[key]:
            raise AssertionError(f"{key} changed; model v2.2 changes the range rule only")
    if old["pathways"][0]["curve_records"] != artifact["pathways"][0]["curve_records"]:
        raise AssertionError("curve records changed; model v2.2 changes the range rule only")

    tables: dict[str, list[Mapping[str, Any]]] = {}
    plain_copies = {
        "sources": f"SOURCE_REGISTER_tropical_cyclone_wind_solar__{NEW_STEM}.csv",
        "values": f"VALUE_CROSSWALK_tropical_cyclone_wind_solar__{NEW_STEM}.csv",
        "curve_table": f"FULL_PLANT_SCREENING_CURVE_TABLE_tropical_cyclone_wind_solar__{NEW_STEM}.csv",
    }
    for key, name in plain_copies.items():
        fields, rows = read_csv(name)
        rows = [_restem(row) for row in rows]
        write_csv(name, fields, rows)
        tables[key] = rows

    name = f"CLAIM_PARAMETER_REGISTER_tropical_cyclone_wind_solar__{NEW_STEM}.csv"
    fields, rows = read_csv(name)
    rows = [_restem(row) for row in rows] + [NEW_CLAIM]
    write_csv(name, fields, rows)
    tables["claims"] = rows

    name = f"PARAMETER_TIER_TABLE_tropical_cyclone_wind_solar__{NEW_STEM}.csv"
    fields, rows = read_csv(name)
    rows = [_restem(row) for row in rows]
    changed = [row for row in rows if row["parameter"].startswith("TCWS2-P002 ")]
    if len(changed) != 1:
        raise AssertionError("expected exactly one TCWS2-P002 row")
    changed[0].update(
        {"value": P002_VALUE, "reasoning": P002_REASONING, "status": P002_STATUS, "update_trigger": P002_TRIGGERS}
    )
    write_csv(name, fields, rows)
    tables["parameters"] = rows

    supersession = "CLAIM_SUPERSESSION_MAP_tropical_cyclone_wind_solar__model_v2_0__docs_r1.csv"
    (CURRENT / supersession).write_bytes((SOURCE / supersession).read_bytes())

    v20_builder.write_json(CAPABILITY, artifact["capability_declaration"])
    v20_builder.write_json(ARTIFACT, artifact)
    kats = build_kats(artifact)
    v20_builder.write_json(KATS, kats)
    tables["old_new"] = old_new_rows(old, artifact)
    write_csv(OLD_NEW.name, list(tables["old_new"][0]), tables["old_new"])
    build_workbook(artifact, kats, tables)

    print(f"artifact_sha256={digest(ARTIFACT)}")
    print(f"capability_sha256={digest(CAPABILITY)}")
    print(f"known_answer_tests_sha256={digest(KATS)}")
    print(f"workbook_sha256={digest(WORKBOOK)}")
    print(f"runtime_kats={len(kats['runtime_known_answer_tests'])}")
    print(f"rejection_kats={len(kats['rejection_tests'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
