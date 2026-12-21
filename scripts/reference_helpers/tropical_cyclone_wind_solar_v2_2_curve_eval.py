#!/usr/bin/env python3
"""Reference evaluator for TC-wind x solar model v2.2.

Model v2.2 keeps every curve, parameter and value of model v2.1. One rule changes
(decision 8, row TCWS2-P002): demand above the approved range, x > 2.

    model v2.1   x > 2  ->  rejected (AXIS_OUTSIDE_VALID_RANGE / SITE_AXIS_OUTSIDE_VALID_RANGE)
    model v2.2   x > 2  ->  counted, charged the damage at x = 2 ("hold at DR(2)"),
                            the real x is kept, and the result carries the flag
                            ABOVE_APPROVED_RANGE_HELD_AT_DR2
                            ("above approved range, held at DR(2)")

The rule applies to the fixed-tilt array axis and to the site-facility axis, in each
resistance scenario at that scenario's own DR(2). The tracker axis and the Perry
compatibility route are unchanged: they still reject outside their ranges. Negative
demand is still rejected everywhere.

Any result that includes a held event is a lower bound under the approved curve
(the curve never decreases, so the damage at the real x is at least DR(2)); such
results carry LOWER_BOUND_UNDER_APPROVED_CURVE.

For x <= 2 the numbers are those of model v2.1 by construction: this module calls
the v2.1 evaluator and changes only the range rule and the release identity.
"""

from __future__ import annotations

import argparse
import json
from contextlib import contextmanager
from typing import Any, Iterator, Mapping

import tropical_cyclone_wind_solar_v2_curve_eval as v20
import tropical_cyclone_wind_solar_v2_1_curve_eval as v21


PATHWAY = v21.PATHWAY
FIXED = v21.FIXED
TRACKER = v21.TRACKER
PERRY = v21.PERRY
REFERENCE_PROFILE_ID = v21.REFERENCE_PROFILE_ID
COMMON_CURVE_UNITS = v21.COMMON_CURVE_UNITS
SUPPORT_UNIT = v21.SUPPORT_UNIT
PHYSICAL_REPLACEMENT_VALUE_PER_KWDC = v21.PHYSICAL_REPLACEMENT_VALUE_PER_KWDC

MODEL = "model v2.2"
DAMAGE_CODE_ID = "TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_2"
APPROVED_RANGE_UPPER = 2.0
HOLD_FLAG = "ABOVE_APPROVED_RANGE_HELD_AT_DR2"
HOLD_FLAG_LABEL = "above approved range, held at DR(2)"
LOWER_BOUND_FLAG = "LOWER_BOUND_UNDER_APPROVED_CURVE"
LOWER_BOUND_LABEL = "lower bound under the approved curve"

_V21_VIEW = {
    "semantic_damage_model_version": "model v2.1",
    "documentation_revision": "docs r2",
    "damage_code_id": "TROPICAL_CYCLONE_WIND_SOLAR_SCREENING_COMPLETE_V2_1",
}

TropicalCycloneWindSolarV22EvaluationError = v21.TropicalCycloneWindSolarV21EvaluationError
EVALUATION_ERRORS = (
    v21.TropicalCycloneWindSolarV21EvaluationError,
    v20.TropicalCycloneWindSolarV2EvaluationError,
)


def load_artifact(path: str) -> dict[str, Any]:
    return v21.load_artifact(path)


@contextmanager
def _hold_above_approved_range(held: dict[str, float]) -> Iterator[None]:
    """Apply the v2.2 range rule while one request is evaluated, then restore v2.1's.

    The two range checks live in the v2.0 and v2.1 evaluators; they are swapped here for
    the length of one call so the response code is not copied. Not safe for concurrent
    calls in one interpreter; this is a reference helper, not a runtime API.
    """
    array_limits = v20._axis_limits
    site_limits = v21._site_axis_limits

    def hold_array(x: float, *, architecture: str, flags: list[str]) -> float:
        if architecture == FIXED and x > APPROVED_RANGE_UPPER:
            held["array"] = x
            flags.append(HOLD_FLAG)
            return APPROVED_RANGE_UPPER
        return array_limits(x, architecture=architecture, flags=flags)

    def hold_site(ratio: float, flags: list[str]) -> float:
        if ratio > APPROVED_RANGE_UPPER:
            held["site"] = ratio
            flags.append(HOLD_FLAG)
            return APPROVED_RANGE_UPPER
        return site_limits(ratio, flags)

    v20._axis_limits = hold_array
    v21._site_axis_limits = hold_site
    try:
        yield
    finally:
        v20._axis_limits = array_limits
        v21._site_axis_limits = site_limits


def _mark_axis(basis: dict[str, Any], real_x: float) -> None:
    basis["axis_value"] = real_x
    basis["evaluated_axis_value"] = APPROVED_RANGE_UPPER
    basis["above_approved_range"] = True
    basis["range_flag"] = HOLD_FLAG
    basis["range_flag_label"] = HOLD_FLAG_LABEL


def _add_flags(target: list[str], *flags: str) -> None:
    for flag in flags:
        if flag not in target:
            target.append(flag)


def _capability_ref(
    artifact: Mapping[str, Any], verified_artifact_sha256_hex: str | None
) -> dict[str, Any]:
    docs_stem = str(artifact["documentation_revision"]).replace(" ", "_")
    return {
        "path": f"tropical_cyclone_wind_solar__model_v2_2__{docs_stem}__capability.json",
        "semantic_damage_model_version": artifact["semantic_damage_model_version"],
        "documentation_revision": artifact["documentation_revision"],
        "artifact_schema_version": artifact["schema_version"],
        "artifact_sha256": verified_artifact_sha256_hex,
        "pin_status": (
            "verified_by_caller"
            if verified_artifact_sha256_hex is not None
            else "unbound_reference_evaluation"
        ),
    }


def _finish_emit(
    emit: dict[str, Any],
    artifact: Mapping[str, Any],
    held: Mapping[str, float],
    verified_artifact_sha256_hex: str | None,
) -> None:
    emit["damage_code_id"] = artifact["damage_code_id"]
    emit["model_version"] = artifact["semantic_damage_model_version"]
    emit["capability_declaration_ref"] = _capability_ref(
        artifact, verified_artifact_sha256_hex
    )
    if not held:
        return
    used = emit["hazard_input_used"]
    if "array_axis" in used or "site_facility_axis" in used:
        if "array" in held:
            _mark_axis(used["array_axis"], held["array"])
        if "site" in held:
            _mark_axis(used["site_facility_axis"], held["site"])
    else:
        _mark_axis(used, held.get("array", held.get("site")))
    flags = emit["input_quality"]["limitation_flags"]
    _add_flags(flags, HOLD_FLAG, LOWER_BOUND_FLAG)
    for result in emit["failure_unit_results"]:
        if HOLD_FLAG in result.get("metadata_flags", []):
            result["metadata_flags"] = list(
                dict.fromkeys([*result["metadata_flags"], LOWER_BOUND_FLAG])
            )


def evaluate_damage_call(
    artifact: Mapping[str, Any],
    request: Mapping[str, Any],
    *,
    verified_artifact_sha256_hex: str | None = None,
) -> dict[str, Any]:
    if artifact.get("semantic_damage_model_version") != MODEL:
        raise TropicalCycloneWindSolarV22EvaluationError(
            "MODEL_VERSION_MISMATCH", "v2.2 evaluator requires model v2.2"
        )
    if (
        artifact.get("canonical_runtime_artifact") is not True
        or artifact.get("damage_code_id") != DAMAGE_CODE_ID
    ):
        raise TropicalCycloneWindSolarV22EvaluationError(
            "CURVE_PAYLOAD_INVALID",
            "v2.2 evaluator requires the exact canonical model v2.2 artifact identity",
        )
    view = {**artifact, **_V21_VIEW}
    held: dict[str, float] = {}
    with _hold_above_approved_range(held):
        output = v21.evaluate_damage_call(
            view, request, verified_artifact_sha256_hex=verified_artifact_sha256_hex
        )
    if "damage_emit" in output:
        _finish_emit(output["damage_emit"], artifact, held, verified_artifact_sha256_hex)
        assembly = output["physical_damage_assembly"]
        assembly["damage_code_id"] = artifact["damage_code_id"]
        assembly["model_version"] = artifact["semantic_damage_model_version"]
        assembly["documentation_revision"] = artifact["documentation_revision"]
        if held:
            _add_flags(assembly["limitation_flags"], HOLD_FLAG, LOWER_BOUND_FLAG)
    else:
        _finish_emit(output, artifact, held, verified_artifact_sha256_hex)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact")
    parser.add_argument("request_json")
    args = parser.parse_args()
    artifact = load_artifact(args.artifact)
    request = json.loads(args.request_json)
    pin = request.pop("artifact_pin", None)
    if not isinstance(pin, Mapping):
        raise TropicalCycloneWindSolarV22EvaluationError(
            "ARTIFACT_PIN_INCOMPLETE", "CLI request must carry an exact artifact_pin"
        )
    digest = v20.artifact_sha256(args.artifact)
    v20.verify_artifact_pin(artifact, pin, artifact_sha256_hex=digest)
    print(
        json.dumps(
            evaluate_damage_call(artifact, request, verified_artifact_sha256_hex=digest),
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
