"""Extract compact, paired measurements from the C003 replication folders."""
from pathlib import Path
import csv
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "notebook" / "P6-C003"))
import dual_run
import certain_run
import organize_report
import opinion
import numpy as np
from scipy.stats import t


def save(path, header, data):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        for row in data:
            writer.writerow([f"{x:.10g}" if isinstance(x, (float, np.floating)) else x for x in row])


def extract(dual, marker, groups, people, out):
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, name in enumerate(dual_run.NAMES):
        m, d, c = dual_run.files(dual, i)
        for j, seed in enumerate(dual_run.SEEDS):
            rows.append([seed, name, *d[j, -1, 0, [3, 0, 4]], *c[j, :, 6],
                         *m[j, -1, [1, 3], 2], *m[j, -1, [1, 3], 1],
                         m[j, 1, 8, 2], m[j, -1, 8, 2]])
    save(out / "buyer.csv", "seed arm single pair probe matched0 matched400 matched1600 matched4000 "
         "one mixed cost_one cost_mixed proof400 proof4000", rows)
    rows = []
    for arm in certain_run.ARMS:
        _, t0, _ = certain_run.files(marker, arm)
        for seed, z in zip(certain_run.SEEDS, t0[:, -1]):
            rows.append([seed, arm, *z[:5]])
    save(out / "markers.csv", "seed arm types single repeated mixed alternating", rows)
    _, _, v, _, inter, _ = organize_report.arrays(groups)
    rows = []
    for i, name in enumerate(organize_report.GROUPS):
        for j, seed in enumerate(organize_report.TRIALS):
            rows.append([seed, name, *v[i, j, :, 2], inter[i, j, -1]])
    save(out / "reuse.csv", "seed arm " + " ".join("n" + str(i) for i in range(10)) + " interspersed", rows)
    # No worker or item-level records leave the analysis directory.
    acts, _, _ = opinion.read(people)
    assert acts.shape[0] == 12 and acts.shape[-1] == 1390
    panel = acts.mean(0)[:, 1]
    gap = panel[opinion.RULES.index("gap"), 2]
    rows = []
    for name, result in zip(opinion.RULES, panel):
        diff = gap - result[2]
        half = t.ppf(1 - .05/28, len(diff)-1) * diff.std(ddof=1) / len(diff)**.5
        rows.append([name, *result[:3].mean(1), diff.mean(), diff.mean()-half, diff.mean()+half])
    save(out / "opinions.csv", "method buy peer reference gap_minus lower upper", rows)


if __name__ == "__main__":
    if len(sys.argv) != 6:
        raise SystemExit("python extract.py DUAL CERT ORG PEOPLE OUTPUT")
    extract(*map(Path, sys.argv[1:]))
