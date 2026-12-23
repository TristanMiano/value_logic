"""Prospective comparisons for the keeper populations. Codex (GPT-6)."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.stats import t
import coast

KEYS = np.arange(88000, 88768)
METRICS = ["joint","new","pays","before","adult","raises"]
LABELS = [a for a in coast.ARMS if a != "tilt_start"]
SETTINGS = {a:coast.ARMS[a] for a in LABELS}


def compare(M, H):
    def gap(a, b, what="joint"):
        return M[a,what] - M[b,what]

    return [
        ("ordinary breadth", gap("twelve","four"), .25, None),
        ("swapped reversal", gap("four_rare","twelve_usual"), .25, None),
        ("match rare", gap("twelve","four_rare"), -.06, .06),
        ("match usual", gap("four","twelve_usual"), -.04, .04),
        ("proper subsets", gap("odd","even"), .30, None),
        ("unfiltered vs drift", gap("twelve","drift","new"), .08, None),
        ("unfiltered vs equal", gap("twelve","equal","new"), .11, None),
        ("unfiltered reversal vs equal", gap("four","equal_four","new"), None, -.04),
        ("unfiltered reversal vs drift", gap("four","drift_four","new"), None, -.03),
        ("paid and discriminating", M["twelve","joint"], .36, None),
        ("free monitors", gap("twelve","cheap"), .22, None),
        ("temporary surge", H["four",16,"joint"]-M["four","joint"], .40, None),
        ("opposite start", gap("twelve","veto_start"), -.06, .06),
        ("change in raise", gap("twelve","drift","raises"), .28, None),
        ("initial difference", gap("twelve","drift","before"), None, -.18),
        ("raw adult purchase", gap("twelve","drift","pays"), -.07, .07),
    ]


def save(out, name, rows):
    with (out/(name+".csv")).open("w",newline="",encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:f"{v:.9f}" if isinstance(v,float) else v for k,v in row.items()})


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    M, H = coast.trials(SETTINGS, KEYS)
    checks = compare(M,H)
    q = t.ppf(1-.025/len(checks),len(KEYS)-1)
    rows = []
    for name, values, low, high in checks:
        center, half = values.mean(), q*values.std(ddof=1)/np.sqrt(len(KEYS))
        interval = (center-half, center+half)
        passed = (low is None or interval[0]>low) and (high is None or interval[1]<high)
        rows.append(dict(check=name,above=low,below=high,mean=center,
                         lo=interval[0],hi=interval[1],pass_all=int(passed)))
    save(out,"contrasts",rows)
    rows = []
    for arm in LABELS:
        j = M[arm,"joint"]
        rows.append(dict(arm=arm,**{k:v.mean() for (a,k),v in M.items() if a==arm},
                         joint_p10=np.quantile(j,.1),joint_p90=np.quantile(j,.9)))
    save(out,"means",rows)
    save(out,"history",[dict(arm=arm,birth=birth,
                              **{k:v.mean() for (a,b,k),v in H.items() if a==arm and b==birth})
                        for arm in LABELS for birth in sorted({b for _,b,_ in H})])
    # Common denominator 12*SIZE*WINDOW covers the twelfths in service prices.
    # The 16th generation entries are rescaled to share this denominator.
    rows = []
    for i,key in enumerate(KEYS):
        row = {"key":key}
        for name, values, _, _ in checks:
            num = values[i]*12*coast.SIZE*coast.WINDOW
            assert abs(round(num)-num)<1e-7
            row[name] = round(num)
        rows.append(row)
    save(out,"units",rows)
    print(f"{len(KEYS)} matched population histories per arm. See {out}.")


if __name__ == "__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Use python -B score.py NEW_OUTPUT_FOLDER")
    run(Path(sys.argv[1]))
