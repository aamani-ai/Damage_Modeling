"""Build the proposed convective wind × real estate model v1.1 / docs r1 (office damage step 6 repriced).

Only the office changes. House and warehouse records are copied from the released v1.0 file, digit for digit.

One input decides the office curve: the `cost_ratio` column of
    docs/cells/convective_wind_real_estate/proposed/model_v1_1__docs_r1/OFFICE_STEP_COSTS_<tag>.csv
To try another step 5 or step 6 value, change that number and run this script again. Every other file it writes follows.

Reads the released v1.0 artifact and the v0.1 EF degree-of-damage table (speeds and all other costs). Writes, in the
same folder: the artifact, its capability copy, known answers, the office degree table, the office ordinates and the
comparison of candidate values. Released files are never touched. Standard library only.

Usage (from the repository root):
    python scripts/reference_helpers/build_convective_wind_real_estate_v1_1_proposal.py [--check]
--check writes nothing and exits 1 when a file on disk differs from what the inputs give.
"""
from __future__ import annotations

import copy
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_convective_wind_real_estate_v0_1_package as v01  # noqa: E402
import derive_convective_wind_real_estate_ef_curves as derive  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CELL_ID = "convective_wind_real_estate"
TAG = f"{CELL_ID}__model_v1_1__docs_r1"
REL = f"docs/cells/{CELL_ID}/proposed/model_v1_1__docs_r1"
OUT = ROOT / REL
RELEASED = ROOT / f"docs/cells/{CELL_ID}/current/{CELL_ID}__model_v1_0__docs_r2__curve_artifact.json"
RELEASED_SHA = "891114053febb90a3c69968f87e5834732b9902e0b80feeaf76436863bd09ba3"
COSTS = OUT / f"OFFICE_STEP_COSTS_{TAG}.csv"
OFFICE = "RE_COM_OFFICE_3S_SLAB"
CHANGED_FLAG = "OFFICE_STEP_6_COST_REPRICED_T4"
GUSTS = (100, 120, 150, 160, 175, 188)
CANDIDATES = ((0.50, 0.55), (0.50, 0.60), (0.50, 0.65), (0.50, 0.70), (0.40, 0.60))  # (step 5, step 6)


def step_costs() -> dict[int, dict[str, str]]:
    with open(COSTS, newline="") as fh:
        return {int(r["dod"]): r for r in csv.DictReader(fh)}


def office_rows() -> list[dict]:
    return copy.deepcopy(derive.dod_table()[OFFICE])


def office_curve(pathway: str, overrides: dict[int, float] | None):
    """The office response with the given step costs; None = the released v1.0 costs."""
    rows = office_rows()
    for r in rows:
        if overrides and int(r["dod"]) in overrides:
            r["cost_ratio"] = str(overrides[int(r["dod"])])
    costs = [float(r["cost_ratio"]) for r in rows]
    if costs != sorted(costs):
        raise SystemExit(f"step costs must not go down: {costs}")
    return derive.curve(rows, pathway)


def points(pathway: str, overrides) -> list[list[float]]:
    f = office_curve(pathway, overrides)
    return [[float(v), float(f"{round(f(float(v)), derive.DECIMALS):.6f}")] for v in range(derive.V_MAX + 1)]


def to_csv(rows: list[list]) -> str:
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def degree_table(chosen: dict[int, dict]) -> str:
    out = [["ef_damage_indicator", "dod", "description", "expected_mph", "lower_bound_mph", "upper_bound_mph",
            "cost_ratio_v1_0", "cost_ratio_v1_1", "changed", "cost_basis_v1_1"]]
    for r in office_rows():
        d = int(r["dod"])
        new = chosen.get(d)
        out.append([r["ef_damage_indicator"], d, r["damage_description"], r["expected_mph"], r["lower_bound_mph"],
                    r["upper_bound_mph"], f"{float(r['cost_ratio']):.2f}",
                    f"{float(new['cost_ratio'] if new else r['cost_ratio']):.2f}", "yes" if new and float(new["cost_ratio"]) != float(r["cost_ratio"]) else "no",
                    new["basis"] if new else r["cost_basis"]])
    return to_csv(out)


def comparison() -> str:
    cases = [("released v1.0", 0.50, 0.50, None)]
    cases += [(f"roof {a:.0%}, walls {b:.0%}", a, b, {5: a, 6: b}) for a, b in CANDIDATES]
    out = [["pathway_id", "case", "step_5_cost", "step_6_cost"] + [f"dr_{g}mph" for g in GUSTS]]
    for pathway in (v01.TOR, v01.SL):
        for name, a, b, ov in cases:
            f = office_curve(pathway, ov)
            out.append([pathway, name, f"{a:.2f}", f"{b:.2f}"] + [f"{f(float(g)):.6f}" for g in GUSTS])
    return to_csv(out)


def artifact(chosen: dict[int, dict]) -> dict:
    raw = RELEASED.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RELEASED_SHA:
        raise SystemExit("the released v1.0 file is not the one this proposal starts from")
    art = json.loads(raw)
    overrides = {d: float(r["cost_ratio"]) for d, r in chosen.items()}
    draft = v01.artifact(v01.ordinates())  # the not-released wording of the same cell
    art.update({
        "schema_status": "proposed_draft",
        "damage_code_id": "CONVECTIVE_WIND_REAL_ESTATE_EF_SCREENING_V1_1",
        "semantic_damage_model_version": "model v1.1", "documentation_revision": "docs r1",
        "lifecycle_state": draft["lifecycle_state"], "promotion_status": "proposed", "review_status": "not_yet_reviewed",
        "package_inclusion_status": "not_included", "canonical_runtime_artifact": False,
        "known_answer_tests": f"{REL}/known_answer_tests_{TAG}.json",
    })
    for pathway in art["pathways"]:
        for rec in pathway["curve_records"]:
            if rec["selector_match"]["reference_building_id"] == OFFICE:
                rec["parameters"]["points"] = points(pathway["pathway_id"], overrides)
                rec["metadata_flags"].append(CHANGED_FLAG)
                rec["source_parameter_refs"].append("Hazus_5.1_Hurricane_TM#Table_8-35")
    art["value_linkage"] = draft["value_linkage"]
    for row in art["parameter_tier_table"]:
        if row["parameter"] == "damage_state_costs":
            row["reasoning"] += " In v1.1 the office step 6 no longer sits on this ladder (rows below)."
    for d, r in sorted(chosen.items()):
        art["parameter_tier_table"].append({
            "parameter": f"office_step_{d}_cost", "pathway_id": f"{v01.SL};{v01.TOR}", "curve_id": "CWRE_OFF_EF_LRB_*",
            "value": f"{float(r['cost_ratio']):.2f} of structure RCN (range {float(r['low']):.2f} to {float(r['high']):.2f}; v1.0 used {float(r['released_v1_0']):.2f})",
            "param_role": "cost_mapping", "tier": r["tier"], "source_ids": "CWRE-S003", "reasoning": r["basis"],
            "status": "proposed", "update_trigger": "A priced repair scope or claims for a three-storey steel office."})
    art["evaluation_contract"]["metadata_flags_always"].insert(0, "NONCANONICAL_PROPOSAL")
    cap = draft["capability_declaration"]
    cap["promotion_gate"]["required_before_canonical_use"] = [
        "DP and SJ review the office step 6 cost",
        "Hazard reruns the office rows on the exact new pin before any use"]
    art["capability_declaration"] = cap
    art["derivation_rationale"] = {
        **{k: v for k, v in art["derivation_rationale"].items() if k not in ("screening_admission", "nri_check")},
        "nri_check": "Not rerun for v1.1. The v0.1 check covers the released costs.",
        "v1_1_change": f"Office only: step 6 cost 0.50 to {overrides[6]:.2f}. Step 5 was reviewed with it and stays at {overrides[5]:.2f}. "
                       "Speeds, spread, onset and every other cost are as released."}
    art["legacy_comparison"] = {
        "prior_cell_state": "model v1.0 docs r2 (released)", "prior_artifact_sha256": RELEASED_SHA,
        "changes_from_prior": [f"office step {d} cost 0.50 to {c:.2f}" for d, c in sorted(overrides.items()) if c != 0.50],
        "legacy_arrays_used": "house and warehouse records unchanged", "canonical_or_consumer_change": False}
    return art


def known_answers(art: dict) -> dict:
    pts = {(r["selector_match"]["reference_building_id"], p["pathway_id"]): r["parameters"]["points"]
           for p in art["pathways"] for r in p["curve_records"]}
    kats = v01.known_answer_tests(pts)
    kats.update({"semantic_damage_model_version": "model v1.1", "documentation_revision": "docs r1"})
    return kats


def ordinates(art: dict) -> str:
    out = [["curve_id", "reference_building_id", "pathway_id", "gust_3s_10m_mph", "damage_ratio_v1_0", "damage_ratio_v1_1"]]
    for p in art["pathways"]:
        for r in p["curve_records"]:
            if r["selector_match"]["reference_building_id"] == OFFICE:
                old = points(p["pathway_id"], None)
                out += [[r["curve_id"], OFFICE, p["pathway_id"], int(x), f"{o:.6f}", f"{y:.6f}"]
                        for (x, y), (_, o) in zip(r["parameters"]["points"], old)]
    return to_csv(out)


def files() -> dict[str, str]:
    chosen = step_costs()
    if sorted(chosen) != [5, 6]:
        raise SystemExit("the step cost file must hold exactly steps 5 and 6")
    art = artifact(chosen)
    dump = lambda o: json.dumps(o, indent=2, ensure_ascii=False) + "\n"  # noqa: E731
    return {
        f"{TAG}__curve_artifact.json": dump(art),
        f"{TAG}__capability.json": dump(art["capability_declaration"]),
        f"known_answer_tests_{TAG}.json": dump(known_answers(art)),
        f"OFFICE_DEGREE_TABLE_{TAG}.csv": degree_table(chosen),
        f"OFFICE_CURVE_ORDINATES_{TAG}.csv": ordinates(art),
        f"OFFICE_STEP_COST_OPTIONS_{TAG}.csv": comparison(),
    }


def main(argv: list[str]) -> int:
    out = files()
    if "--check" in argv:
        stale = [n for n, t in out.items() if not (OUT / n).is_file() or (OUT / n).read_text() != t]
        print("stale: " + ", ".join(stale) if stale else f"{len(out)} files match their inputs")
        return 1 if stale else 0
    for name, text in out.items():
        (OUT / name).write_text(text)
    print(f"wrote {len(out)} files to {REL}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
