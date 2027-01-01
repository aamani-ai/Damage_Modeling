"""What does FEMA's own office model charge per damage state? A check on the office step costs, not a source for them.

FEMA's Hazus hurricane tables give, for one building type, the chance of each damage state and the average loss at every
wind speed. If each state had one average cost, then
    loss(v) = sum over states of  chance(state, v) * cost(state)
so the four costs can be solved for (least squares, none below zero). For the reference office this reproduces FEMA's
loss within about 1 point in open terrain, so the one-cost-per-state reading is a fair summary there.

Input: `fragility.csv` and `loss_repair.csv` from the SimCenter library's "Hazus v5.1 original" hurricane folder
(source TCRE-S003 of tropical_cyclone_wind_real_estate, commit 869423b9). They are not stored here. Needs numpy.

Usage (from the repository root):
    python scripts/reference_helpers/check_office_state_costs_against_hazus.py <folder with the two files>
"""
from __future__ import annotations

import csv
import itertools
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TAG = "convective_wind_real_estate__model_v1_1__docs_r1"
OUT = ROOT / f"docs/cells/convective_wind_real_estate/proposed/model_v1_1__docs_r1/HAZUS_OFFICE_CHECK_{TAG}.csv"
# steel, engineered, 3 to 5 storeys; single-ply roof; no shutters; debris B; standard deck; medium windows
OFFICE = "S.ECB.M.spm.0.B.std.med."
TERRAINS = {"3": "open", "15": "light suburban", "35": "suburban", "70": "light trees", "100": "trees"}
V = np.arange(50, 251, 5.0)


def read(path: Path) -> dict[str, dict]:
    csv.field_size_limit(10**9)
    with open(path, newline="") as fh:
        return {r["ID"]: r for r in csv.DictReader(fh) if r["ID"].startswith(OFFICE)}


def series(text: str, values_first: bool) -> np.ndarray:
    a, b = ([float(x) for x in part.split(",")] for part in text.split("|"))
    return np.interp(V, b, a) if values_first else np.interp(V, a, b)


def solve(shares: np.ndarray, loss: np.ndarray) -> np.ndarray:
    best, out = np.inf, np.zeros(4)
    for n in range(1, 5):
        for keep in map(list, itertools.combinations(range(4), n)):
            c, *_ = np.linalg.lstsq(shares[:, keep], loss, rcond=None)
            err = float(((shares[:, keep] @ c - loss) ** 2).sum())
            if (c >= -1e-12).all() and err < best - 1e-15:
                best, out = err, np.zeros(4)
                out[keep] = c
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    folder = Path(argv[1])
    frag, loss = read(folder / "fragility.csv"), read(folder / "loss_repair.csv")
    rows = [["terrain", "implied_cost_moderate", "implied_cost_extensive", "implied_cost_complete", "largest_gap_to_fema_loss",
             "fema_loss_120mph", "fema_loss_150mph", "fema_loss_160mph", "fema_loss_175mph"]]
    for code, name in TERRAINS.items():
        at_least = [series(frag[OFFICE + code][f"LS{k}-Theta_0"], False) for k in range(1, 5)]
        shares = np.array([at_least[0] - at_least[1], at_least[1] - at_least[2], at_least[2] - at_least[3], at_least[3]]).T
        y = series(loss[OFFICE + code + "-Cost"]["LossFunction-Theta_0"], True)
        c = solve(shares, y)
        rows.append([name] + [f"{x:.3f}" for x in c[1:]] + [f"{np.abs(shares @ c - y).max():.3f}"]
                    + [f"{np.interp(g, V, y):.4f}" for g in (120, 150, 160, 175)])
    with open(OUT, "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)
    print(OUT.read_text())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
