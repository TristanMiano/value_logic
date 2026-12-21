"""Run the prospective institutional comparisons and regenerate the compact CSV."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.stats import binomtest, t

from desks import home


def collect(start, n):
    rows = [home(i) for i in range(start, start+n)]
    digest = sha256()
    for key, r in enumerate(rows, start):
        digest.update((str(key)+","+",".join(f"{r[k]:.10f}" for k in sorted(r))+"\n").encode())
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}, digest.hexdigest()


def contrasts(d):
    yield ("three", "rate", ">", .95,
           (d["large_outside"] == 0)
           & (d["large_error_state"] < .012) & (d["large_error_safe"] < .012)
           & (d["large_error_fee"] < .012))
    yield "separation", "rate", ">", .90, d["large_separate"]
    yield "scale", "mean", ">", .73, d["large_separate"]-d["small_separate"]
    yield "audit", "mean", ">", .58, d["long_separate"]-d["short_separate"]
    yield "paid_profile", "rate", ">", .95, d["joint"]*d["desks"]
    yield "earn96", "mean", ">", .010, d["actual96"]
    own = d["service"]
    yield ("rivals", "rate", ">", .95,
           (d["role"]-own > .008) & (d["authority_blind"]-own > .011)
           & (d["fresh"]-own > .023) & (d["keep"]-own > .005))
    yield "paired_brokers", "rate", ">", .93, d["binding512"]*(1-d["paper512"])
    yield "earn512", "mean", ">", .024, d["actual512"]
    yield "profit_lift", "mean", ">", .020, d["actual512"]-d["actual16"]
    yield "earn16", "mean", "<", .010, d["actual16"]


def report(d):
    tests = list(contrasts(d))
    assert len(tests) == 11
    alpha = .05/len(tests)
    yield ["field", "kind", "mean", "sd", "lower", "upper", "criterion", "passes"]
    for name, kind, side, margin, x in tests:
        n = len(x)
        avg, sd = x.mean(), x.std(ddof=1)
        if kind == "rate":
            assert np.all((x == 0) | (x == 1))
            lo, hi = binomtest(int(x.sum()), n).proportion_ci(1-alpha)
        else:
            width = t.ppf(1-alpha/2, n-1)*sd/np.sqrt(n)
            lo, hi = avg-width, avg+width
        success = (lo > margin if side == ">" else hi < margin)
        yield [name, kind, *(f"{v:.8f}" for v in (avg, sd, lo, hi)), side+str(margin), int(success)]
    for name, x in d.items():
        yield [name, "descriptive", f"{x.mean():.8f}", f"{x.std(ddof=1):.8f}", "", "", "", ""]


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("run", choices=["pilot", "fresh"])
    arg.add_argument("--save", action="store_true", help="write fresh summary beside this script")
    cfg = arg.parse_args()
    if cfg.run == "pilot" and cfg.save:
        arg.error("Pilot runs only print to stdout")
    start, n = (870000, 64) if cfg.run == "pilot" else (871000, 1024)
    data, trace = collect(start, n)
    print("keys", start, start+n-1, "SHA-256", trace)
    results = list(report(data))
    for row in results:
        print(",".join(map(str, row)))
    if cfg.save:
        with Path(__file__).with_name("summary.csv").open("w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(results)
