"""Validator for the proposed convective wind × real estate model v1.1 / docs r1 (office step 6 repriced).

Checks: every generated file matches its one input; schemas (when jsonschema is installed); the released v1.0 file is
untouched and is the starting point; house and warehouse records equal v1.0; the office curve equals a separate
calculation from the degree table; step costs sit inside their stated ranges and never go down; every known answer
passes the reference evaluator; the proposal is in neither the artifact index nor the version registry; local links.

Usage (from the repository root):
    python scripts/reference_helpers/validate_convective_wind_real_estate_v1_1_proposal.py
Exit code 0 when every check passes.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_convective_wind_real_estate_v1_1_proposal as builder  # noqa: E402
from convective_wind_real_estate_curve_eval import DamageCallError, evaluate_damage_call  # noqa: E402

ROOT, OUT, TAG, OFFICE = builder.ROOT, builder.OUT, builder.TAG, builder.OFFICE
SCHEMAS = ROOT / "docs/contracts/schemas"
results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, bool(ok), detail))


def records(art: dict) -> dict[tuple[str, str], dict]:
    return {(p["pathway_id"], r["selector_match"]["reference_building_id"]): r for p in art["pathways"] for r in p["curve_records"]}


def separate_office_dr(degrees: list[dict], v: float) -> float:
    """Written apart from the builder, from the formula in section 9 of the derivation dossier."""
    total, prev = 0.0, 0.0
    for d in degrees:
        beta = math.log(float(d["upper_bound_mph"]) / float(d["lower_bound_mph"])) / 3.29
        z = math.log(v / float(d["expected_mph"])) / beta
        total += (float(d["cost_ratio_v1_1"]) - prev) * 0.5 * (1 + math.erf(z / math.sqrt(2)))
        prev = float(d["cost_ratio_v1_1"])
    return total


def main() -> int:
    stale = [n for n, t in builder.files().items() if not (OUT / n).is_file() or (OUT / n).read_text() != t]
    check("generated files match the step cost input", not stale, ", ".join(stale))
    raw = builder.RELEASED.read_bytes()
    check("released v1.0 file unchanged", hashlib.sha256(raw).hexdigest() == builder.RELEASED_SHA)
    released, art = json.loads(raw), json.loads((OUT / f"{TAG}__curve_artifact.json").read_text())
    kats = json.loads((OUT / f"known_answer_tests_{TAG}.json").read_text())
    cap = json.loads((OUT / f"{TAG}__capability.json").read_text())
    check("capability copy equals the embedded one", cap == art["capability_declaration"])

    try:
        import jsonschema
        for name, obj in (("curve_artifact_bundle.v3", art), ("capability_declaration.v3", cap)):
            schema = json.loads((SCHEMAS / f"{name}.schema.json").read_text())
            cls = jsonschema.validators.validator_for(schema)
            try:
                from referencing import Registry, Resource
                store = Registry().with_resources(
                    [(s["$id"], Resource.from_contents(s)) for s in
                     (json.loads(f.read_text()) for f in SCHEMAS.glob("*.json")) if "$id" in s])
                errors = list(cls(schema, registry=store).iter_errors(obj))
            except ImportError:
                errors = list(cls(schema).iter_errors(obj))
            check(f"schema {name}", not errors, errors[0].message[:200] if errors else "")
    except ImportError:
        print("note: jsonschema is not installed; schema checks skipped")

    old, new = records(released), records(art)
    check("same six records", set(old) == set(new) and len(new) == 6)
    check("house and warehouse records equal v1.0", all(new[k] == old[k] for k in old if k[1] != OFFICE))
    check("both office records change", all(new[k]["parameters"] != old[k]["parameters"] for k in old if k[1] == OFFICE))

    with open(OUT / f"OFFICE_DEGREE_TABLE_{TAG}.csv", newline="") as fh:
        degrees = list(csv.DictReader(fh))
    costs = [float(d["cost_ratio_v1_1"]) for d in degrees]
    check("seven steps, costs never go down", len(costs) == 7 and costs == sorted(costs))
    check("only step 6 changes", [d["dod"] for d in degrees if d["changed"] == "yes"] == ["6"]
          and all(d["cost_ratio_v1_0"] == d["cost_ratio_v1_1"] for d in degrees if d["changed"] == "no"))
    steps = builder.step_costs()
    check("step costs inside their stated ranges", all(float(s["low"]) <= float(s["cost_ratio"]) <= float(s["high"]) for s in steps.values()))
    check("step costs graded T4", all(s["tier"].startswith("T4_") for s in steps.values()))

    d96 = separate_office_dr(degrees, 96.0)
    worst = 0.0
    for v in range(1, 256):
        t = separate_office_dr(degrees, float(v))
        s = max(0.0, (t - d96) / (1 - d96))
        for pathway, want in ((builder.v01.TOR, t), (builder.v01.SL, s)):
            x, y = new[(pathway, OFFICE)]["parameters"]["points"][v]
            worst = max(worst, abs(y - want) if x == v else 1.0)
    check("office curve equals a separate calculation", worst <= 6e-7, f"largest gap {worst:.1e}")
    for (pathway, b), r in new.items():
        ys = [y for _, y in r["parameters"]["points"]]
        check(f"{b} {pathway}: 0 to 1 and never falling", ys == sorted(ys) and 0 <= ys[0] and ys[-1] <= 1)

    bad = []
    for t in kats["formula_known_answer_tests"] + kats["withheld_tests"]:
        res = evaluate_damage_call(art, t["input"])["failure_unit_results"][0]
        want = t["expected"]
        if res["status"] != want["status"]:
            bad.append(t["test_id"])
        elif want["status"] == "withheld" and want["reason_code"] not in res["withheld_reason_codes"]:
            bad.append(t["test_id"])
        elif want["status"] != "withheld" and abs(res["scalar_central_dr"] - want["failure_unit_damage_ratio"]) > kats["absolute_tolerance"]:
            bad.append(t["test_id"])
    for t in kats["error_tests"]:
        try:
            evaluate_damage_call(art, t["input"])
            bad.append(t["test_id"])
        except DamageCallError as err:
            if err.code != t["expected_error_code"]:
                bad.append(t["test_id"])
    n = sum(len(kats[k]) for k in ("formula_known_answer_tests", "withheld_tests", "error_tests"))
    check(f"{n} known answers", not bad, ", ".join(bad[:5]))

    page = (OUT / "README.md").read_text()
    with open(OUT / f"OFFICE_STEP_COST_OPTIONS_{TAG}.csv", newline="") as fh:
        rows = list(csv.DictReader(fh))
    lines = [" | ".join(f"{100 * float(r[f'dr_{g}mph']):.1f}%" for g in builder.GUSTS) for r in rows]
    check("the page's tables show the computed values", len(lines) == 12 and all(x in page for x in lines),
          "; ".join(x for x in lines if x not in page))

    check("marked as a proposal", art["canonical_runtime_artifact"] is False and art["promotion_status"] == "proposed"
          and "NONCANONICAL_PROPOSAL" in art["evaluation_contract"]["metadata_flags_always"])
    pin = f"{builder.CELL_ID}__model_v1_1"
    listed = [p for p in ("docs/contracts/machine_readable_artifact_index.json", "docs/cells/VERSION_REGISTRY.md") if pin in (ROOT / p).read_text()]
    check("not in the artifact index or version registry", not listed, ", ".join(listed))
    broken = [m for md in OUT.glob("*.md") for m in re.findall(r"\]\((?!https?:|#)([^)#]+)", md.read_text()) if not (md.parent / m).exists()]
    check("local links resolve", not broken, ", ".join(broken))

    for name, ok, detail in results:
        if not ok:
            print(f"FAIL {name}{': ' + detail if detail else ''}")
    passed = sum(ok for _, ok, _ in results)
    print(f"{passed}/{len(results)} checks passed; {n} known answers; largest gap to the separate calculation {worst:.1e}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
